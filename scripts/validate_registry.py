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
import json
import os
import re
import sys
import urllib.error
import urllib.request

MAX_BYTES = 512 * 1024
MAX_ENTRIES = 256
TOP_KEYS = {"schema_version", "updated_at", "entries"}
ENTRY_KEYS = {
    "id", "name", "name_en", "summary", "summary_en", "kind", "github_spec",
    "author", "tags", "homepage", "min_iris_version", "api_version", "permissions_hint",
}
REQUIRED = {"id", "name", "summary", "kind", "github_spec"}
KINDS = {"theme", "source", "tool"}
CAPABILITIES = {
    "read_state", "control_playback", "media_source", "url_resolver", "media_enhance",
    "annotations", "secrets", "notifications", "ui_sidebar", "ui_status", "ui_overlay",
    "ui_toolbar", "ui_modal", "ui_theme", "net_http", "net_ws", "net_tcp",
}
BIDI = {0x061C, 0x200E, 0x200F, *range(0x202A, 0x202F), *range(0x2066, 0x206A)}
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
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
        if ord(ch) < 0x20 or ord(ch) == 0x7F or ord(ch) in BIDI:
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


def check_entry(e: dict) -> tuple[str, str, str, str | None]:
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
        if key in e and not SEMVER.match(text(f"{eid}.{key}", e[key], 32)):
            raise Invalid(f"{eid}: {key} must be major.minor.patch")
    caps = e.get("permissions_hint", [])
    if not isinstance(caps, list) or any(c not in CAPABILITIES for c in caps):
        raise Invalid(f"{eid}: permissions_hint has an unknown capability")
    return eid, m.group(1), m.group(2), m.group(3)


def validate(raw: bytes) -> list[tuple[str, str, str, str | None]]:
    if len(raw) > MAX_BYTES:
        raise Invalid(f"registry is larger than {MAX_BYTES} bytes")
    doc = json.loads(raw, object_pairs_hook=no_dup_keys)
    if not isinstance(doc, dict):
        raise Invalid("top level must be an object")
    unknown = set(doc) - TOP_KEYS
    if unknown:
        raise Invalid(f"unknown top-level field(s) {sorted(unknown)}")
    if doc.get("schema_version") != 1:
        raise Invalid("schema_version must be 1")
    if "updated_at" in doc:
        text("updated_at", doc["updated_at"], 64)
    entries = doc.get("entries")
    if not isinstance(entries, list) or len(entries) > MAX_ENTRIES:
        raise Invalid(f"entries must be a list of at most {MAX_ENTRIES}")
    out, seen = [], set()
    for e in entries:
        row = check_entry(e)
        if row[0] in seen:
            raise Invalid(f"duplicate id `{row[0]}`")
        seen.add(row[0])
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


def check_online(eid: str, owner: str, repo: str, tag: str | None) -> list[str]:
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
    names = [a["name"] for a in rel.get("assets", [])]
    if "SHA256SUMS" not in names:
        problems.append(f"{eid}: release {rel.get('tag_name')} has no SHA256SUMS")
    if not any(n.startswith(f"{eid}-v") and n.endswith(".irisplugin") for n in names):
        problems.append(f"{eid}: release {rel.get('tag_name')} has no `{eid}-v<version>.irisplugin`")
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
