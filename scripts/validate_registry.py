#!/usr/bin/env python3
"""Validate registry.json the way Iris does, then check each listed repository.

Field rules mirror `parse_registry_json_for` in
Alpenl/iris crates/iris-plugin-host/src/github/registry.rs; keep them in step.
An entry that fails here would make Iris reject the whole directory, so CI
blocks the merge.

    python3 scripts/validate_registry.py registry.json            # field rules only
    python3 scripts/validate_registry.py registry.json --online   # + GitHub checks
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import sys
import urllib.error
import urllib.request
import zipfile

MAX_BYTES = 512 * 1024
MAX_ENTRIES = 256
TOP_KEYS = {"schema_version", "updated_at", "entries"}
ENTRY_KEYS = {
    "id", "name", "name_en", "summary", "summary_en", "kind", "github_spec",
    "author", "tags", "homepage", "min_iris_version", "api_version", "permissions_hint", "dependencies",
}
REQUIRED = {"id", "name", "summary", "kind", "github_spec", "api_version"}
KINDS = {"theme", "source", "tool"}
CAPABILITIES = {
    "read_state", "control_playback", "media_source", "url_resolver", "media_enhance",
    "annotations", "secrets", "notifications", "ui_sidebar", "ui_status", "ui_overlay",
    "ui_dock_panel", "ui_text_changes", "insert_video_frame", "read_subtitle_cue",
    "transcribe_audio", "read_media_audio", "read_local_files", "upload_selection",
    "read_chapters", "subtitle_translate",
    "ui_toolbar", "ui_modal", "ui_theme", "net_http", "net_ws", "net_tcp",
}
BIDI = {0xFEFF, 0x061C, 0x200E, 0x200F, *range(0x202A, 0x202F), *range(0x2066, 0x206A)}
SEMVER = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")
# The directory accepts `owner/repo` with an optional `#tag` / `@tag` pin.
GH_NAME = r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})"
SPEC = re.compile(rf"^(?:github:)?({GH_NAME})/([A-Za-z0-9._-]{{1,100}})(?:[#@]([A-Za-z0-9._+-]{{1,128}}))?$")


class Invalid(Exception):
    pass


def no_dup_keys(pairs):
    seen = {}
    for k, v in pairs:
        if k in seen:
            raise Invalid(f"duplicate JSON key `{k}`")
        seen[k] = v
    return seen


def text(where: str, value, limit: int) -> str:
    if not isinstance(value, str) or not value.strip():
        raise Invalid(f"{where}: must be a non-empty string")
    if len(value.encode()) > limit:
        raise Invalid(f"{where}: longer than {limit} bytes")
    for ch in value:
        if ord(ch) < 0x20 or 0x7F <= ord(ch) <= 0x9F or ord(ch) in BIDI:
            raise Invalid(f"{where}: contains a control or bidi character (U+{ord(ch):04X})")
    return value


def valid_id(s: str) -> bool:
    if not s or len(s) > 64 or ".." in s:
        return False
    if not (s[0].isascii() and s[0].isalnum() and s[-1].isascii() and s[-1].isalnum()):
        return False
    if not all(c.isascii() and (c.isalnum() or c in ".-_") for c in s):
        return False
    for stem in s.split("."):
        u = stem.upper()
        if u in {"CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$"}:
            return False
        if len(u) == 4 and u[3].isdigit() and u[:3] in {"COM", "LPT"}:
            return False
    return True


def version(where: str, value) -> tuple[int, ...]:
    if not SEMVER.fullmatch(text(where, value, 32)):
        raise Invalid(f"{where}: expected major.minor.patch")
    numbers = tuple(map(int, value.split(".")))
    if max(numbers) >= 2**64:
        raise Invalid(f"{where}: version component out of range")
    return numbers


def check_dependencies(entry: dict) -> None:
    eid = entry["id"]
    items = entry.get("dependencies", [])
    if not isinstance(items, list) or len(items) > 8:
        raise Invalid(f"{eid}: expected at most 8 optional dependencies")
    api = version(eid, entry["api_version"])
    if items and not ((0, 1, 7) <= api <= (0, 1, 8) or (0, 0, 9) <= api < (0, 1, 0)):
        raise Invalid(f"{eid}: dependencies need API 0.1.7")
    seen = {eid.lower()}
    for dep in items:
        if not isinstance(dep, dict) or set(dep) - {
            "id", "github_spec", "min_version", "feature", "feature_en", "contract"
        }:
            raise Invalid(f"{eid}: invalid dependency fields")
        key = text(f"{eid}.dependency.id", dep.get("id"), 64).lower()
        if not dep["id"].isascii() or not valid_id(key) or key in seen:
            raise Invalid(f"{eid}: invalid, duplicate or self dependency")
        seen.add(key)
        if key.startswith("iris."):
            if "github_spec" in dep:
                raise Invalid(f"{key}: built-in dependencies have no repository")
        else:
            source = text(f"{key}.github_spec", dep.get("github_spec"), 140)
            match = re.fullmatch(rf"({GH_NAME})/([A-Za-z0-9._-]{{1,100}})", source)
            if (not match or "--" in match[1] or match[1].endswith("-")
                    or match[2] in (".", "..") or match[2].lower().endswith(".git")):
                raise Invalid(f"{key}: expected unpinned owner/repo")
        version(f"{key}.min_version", dep.get("min_version"))
        text(f"{key}.feature", dep.get("feature"), 120)
        if "feature_en" in dep:
            text(f"{key}.feature_en", dep["feature_en"], 120)
        if "contract" in dep:
            c = dep["contract"]
            if (not isinstance(c, dict) or set(c) != {"id", "version"}
                    or not isinstance(c["id"], str) or not valid_id(c["id"])
                    or type(c["version"]) is not int or not 1 <= c["version"] <= 65535):
                raise Invalid(f"{key}: invalid delivery contract")


def check_entry(e: dict) -> tuple[dict, str, str, str | None]:
    if not isinstance(e, dict):
        raise Invalid("entry is not an object")
    eid = e.get("id", "?")
    unknown = set(e) - ENTRY_KEYS
    if unknown:
        raise Invalid(f"{eid}: unknown field(s) {sorted(unknown)}")
    missing = REQUIRED - set(e)
    if missing:
        raise Invalid(f"{eid}: missing field(s) {sorted(missing)}")
    text(f"{eid}.id", eid, 64)
    if not valid_id(eid):
        raise Invalid(f"{eid}: not a valid plugin id")
    if eid.lower().startswith("iris."):
        raise Invalid(f"{eid}: `iris.*` ids are reserved for official plugins")
    spec = text(f"{eid}.github_spec", e["github_spec"], 512)
    m = SPEC.match(spec)
    if not m:
        raise Invalid(f"{eid}: github_spec must be `owner/repo` (optionally `#tag`)")
    text(f"{eid}.name", e["name"], 80)
    text(f"{eid}.summary", e["summary"], 280)
    for key, limit in (("name_en", 80), ("summary_en", 280), ("author", 64)):
        if key in e:
            text(f"{eid}.{key}", e[key], limit)
    if e["kind"] not in KINDS:
        raise Invalid(f"{eid}: kind must be one of {sorted(KINDS)}")
    tags = e.get("tags", [])
    if not isinstance(tags, list) or len(tags) > 8:
        raise Invalid(f"{eid}: tags must be a list of at most 8")
    for t in tags:
        text(f"{eid}.tags", t, 32)
    if "homepage" in e:
        hp = text(f"{eid}.homepage", e["homepage"], 512)
        if not re.match(r"^https://[^/@\s]+(/\S*)?$", hp):
            raise Invalid(f"{eid}: homepage must be an https:// URL without credentials")
    for key in ("min_iris_version", "api_version"):
        if key in e:
            version(f"{eid}.{key}", e[key])
    check_dependencies(e)
    caps = e.get("permissions_hint", [])
    if not isinstance(caps, list) or any(c not in CAPABILITIES for c in caps):
        raise Invalid(f"{eid}: permissions_hint has an unknown capability")
    return e, m.group(1), m.group(2), m.group(3)


def validate(raw: bytes) -> list[tuple[dict, str, str, str | None]]:
    if len(raw) > MAX_BYTES:
        raise Invalid(f"registry is larger than {MAX_BYTES} bytes")
    doc = json.loads(raw, object_pairs_hook=no_dup_keys)
    if not isinstance(doc, dict):
        raise Invalid("top level must be an object")
    unknown = set(doc) - TOP_KEYS
    if unknown:
        raise Invalid(f"unknown top-level field(s) {sorted(unknown)}")
    if type(doc.get("schema_version")) is not int or doc["schema_version"] != 2:
        raise Invalid("schema_version must be 2")
    if "updated_at" in doc:
        text("updated_at", doc["updated_at"], 64)
    entries = doc.get("entries")
    if not isinstance(entries, list) or len(entries) > MAX_ENTRIES:
        raise Invalid(f"entries must be a list of at most {MAX_ENTRIES}")
    out, seen = [], set()
    for e in entries:
        row = check_entry(e)
        if e["id"].lower() in seen:
            raise Invalid(f"duplicate id `{e['id']}`")
        seen.add(e["id"].lower())
        out.append(row)
    return out


def gh(path: str):
    req = urllib.request.Request(f"https://api.github.com{path}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "iris-registry-check")
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def download(url: str, limit: int) -> bytes:
    # Public release files never need the GitHub API credential.
    with urllib.request.urlopen(url, timeout=60) as response:
        data = response.read(limit + 1)
    if len(data) > limit:
        raise Invalid("release asset exceeds size limit")
    return data


def check_archive(entry: dict, archive: bytes, name: str, sums: str) -> None:
    digest = hashlib.sha256(archive).hexdigest()
    hashes = re.findall(rf"^([a-f0-9]{{64}})[ \t]+\*?{re.escape(name)}\r?$", sums, re.M)
    if hashes != [digest]:
        raise Invalid("missing, ambiguous or mismatched SHA256SUMS")
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        files = [item for item in z.infolist() if item.filename == "plugin.json"]
        if len(files) != 1 or files[0].file_size > MAX_BYTES:
            raise Invalid("expected one bounded plugin.json")
        manifest = json.loads(z.read(files[0]), object_pairs_hook=no_dup_keys)
    if not isinstance(manifest, dict) or any(
        manifest.get(key) != entry[key] for key in ("id", "api_version")
    ) or name != f"{entry['id']}-v{manifest.get('version')}.irisplugin":
        raise Invalid("release identity, filename or API differs from directory")
    check_dependencies(manifest)
    if manifest.get("dependencies", []) != entry.get("dependencies", []):
        raise Invalid("release dependencies differ from directory")


def check_online(entry: dict, owner: str, repo: str, tag: str | None) -> list[str]:
    eid = entry["id"]
    problems = []
    try:
        meta = gh(f"/repos/{owner}/{repo}")
    except urllib.error.HTTPError as err:
        return [f"{eid}: repository {owner}/{repo} not reachable (HTTP {err.code})"]
    if meta.get("private"):
        problems.append(f"{eid}: repository must be public")
    if meta.get("archived"):
        problems.append(f"{eid}: repository is archived")
    if not (meta.get("license") or {}).get("spdx_id") or meta["license"]["spdx_id"] == "NOASSERTION":
        problems.append(f"{eid}: repository has no recognised open-source license")
    try:
        rel = gh(f"/repos/{owner}/{repo}/releases/" + (f"tags/{tag}" if tag else "latest"))
    except urllib.error.HTTPError as err:
        return problems + [f"{eid}: no published release (HTTP {err.code})"]
    assets = {a["name"]: a["browser_download_url"] for a in rel.get("assets", [])}
    packages = [n for n in assets if re.fullmatch(rf"{re.escape(eid)}-v[0-9.]+\.irisplugin", n)]
    if "SHA256SUMS" not in assets or len(packages) != 1:
        return problems + [f"{eid}: expected SHA256SUMS and one versioned plugin archive"]
    try:
        name = packages[0]
        sums = download(assets["SHA256SUMS"], 65536).decode()
        check_archive(entry, download(assets[name], 64 << 20), name, sums)
    except (OSError, Invalid, ValueError, zipfile.BadZipFile) as error:
        problems.append(f"{eid}: {error}")
    return problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    ap.add_argument("--online", action="store_true", help="also check each repository on GitHub")
    args = ap.parse_args()
    with open(args.path, "rb") as f:
        raw = f.read()
    try:
        rows = validate(raw)
    except (Invalid, json.JSONDecodeError) as err:
        print(f"::error file={args.path}::{err}")
        return 1
    print(f"{args.path}: {len(rows)} entries pass the Iris field rules")
    if not args.online:
        return 0
    problems = [p for row in rows for p in check_online(*row)]
    for p in problems:
        print(f"::error file={args.path}::{p}")
    if not problems:
        print("every listed repository is public, licensed and has an installable release")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
