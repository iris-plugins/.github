<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iris-plugins/.github/main/profile/assets/banner-dark.svg">
  <img alt="Iris Plugins — sandboxed plugins and themes for the Iris media player" src="https://raw.githubusercontent.com/iris-plugins/.github/main/profile/assets/banner-light.svg" width="100%">
</picture>

<br>

[![Iris](https://img.shields.io/github/v/release/Alpenl/iris?style=flat-square&label=Iris&color=FF703B)](https://github.com/Alpenl/iris/releases/latest)
[![Plugin protocol](https://img.shields.io/badge/plugin%20protocol-2-1F2430?style=flat-square)](https://iris-plugins.github.io/iris-website/en/plugins/overview/)
[![Runtime](https://img.shields.io/badge/runtime-WebAssembly-654FF0?style=flat-square&logo=webassembly&logoColor=white)](https://iris-plugins.github.io/iris-website/en/plugins/overview/)
[![Platforms](https://img.shields.io/badge/platform-macOS%20%7C%20Windows-1F2430?style=flat-square)](https://iris-plugins.github.io/iris-website/en/guide/install/)
[![Docs](https://img.shields.io/badge/docs-iris--website-1F2430?style=flat-square)](https://iris-plugins.github.io/iris-website/en/)

**[Website](https://iris-plugins.github.io/iris-website/en/)** · **[Installing plugins](https://iris-plugins.github.io/iris-website/en/guide/plugins/)** · **[Developer docs](https://iris-plugins.github.io/iris-website/en/plugins/overview/)** · **[Iris repository](https://github.com/Alpenl/iris)**

<sub><a href="https://github.com/iris-plugins">简体中文</a> · English</sub>

</div>

<br>

[Iris](https://github.com/Alpenl/iris) is an mpv-based photo, video and audio player for macOS and Windows. This organization hosts its community plugins and themes. Each plugin lives in its own repository, compiles to WebAssembly and runs in a sandbox, and only after you approve its permissions.

Everything listed here needs **Iris v0.0.43** or later (plugin API `0.0.3`) and works on v0.0.59 without an update. After upgrading Iris from v0.0.42 or earlier, update your plugins in **Settings → Plugins**. Don't uninstall them first: updating keeps your accounts and settings.

## Plugins and themes

### Sources

| Plugin | What it does | Version |
|---|---|:-:|
| **[Bilibili](https://github.com/iris-plugins/iris-plugin-bilibili)** | QR sign-in; recommendations, trending, feed, favorites, bangumi and live; DASH quality and codec selection, CC subtitles, live danmaku, resume playback | [![](https://img.shields.io/github/v/release/iris-plugins/iris-plugin-bilibili?style=flat-square&label=&color=1F2430)](https://github.com/iris-plugins/iris-plugin-bilibili/releases/latest) |
| **[Hongguo Drama](https://github.com/iris-plugins/iris-plugin-hongguo)** | Poster library, charts and genres; full episode lists with resume; portrait, landscape and immersive binge layouts; QR sign-in with synced favorites | [![](https://img.shields.io/github/v/release/iris-plugins/iris-plugin-hongguo?style=flat-square&label=&color=1F2430)](https://github.com/iris-plugins/iris-plugin-hongguo/releases/latest) |
| **[YouTube](https://github.com/iris-plugins/iris-plugin-youtube)** | Open links directly, up to 4K60; live streams, multi-language subtitles, chapters and SponsorBlock segment skipping | [![](https://img.shields.io/github/v/release/iris-plugins/iris-plugin-youtube?style=flat-square&label=&color=1F2430)](https://github.com/iris-plugins/iris-plugin-youtube/releases/latest) |
| **[Baidu Netdisk](https://github.com/iris-plugins/iris-plugin-baidupan)** | QR, cookie or OAuth sign-in; full drive browsing plus video, photo and audio views; original-quality links or transcoded HLS, with subtitles from the same folder | [![](https://img.shields.io/github/v/release/iris-plugins/iris-plugin-baidupan?style=flat-square&label=&color=1F2430)](https://github.com/iris-plugins/iris-plugin-baidupan/releases/latest) |

### Themes

| Theme | Style | Version |
|---|---|:-:|
| **[Slate](https://github.com/iris-plugins/iris-plugin-slate)** | Cool-gray, square-cornered dark theme; fully declarative, runs no plugin code | [![](https://img.shields.io/github/v/release/iris-plugins/iris-plugin-slate?style=flat-square&label=&color=1F2430)](https://github.com/iris-plugins/iris-plugin-slate/releases/latest) |

## Install

In Iris, open **Settings → Plugins → Discover**:

- **Community Directory**: click **Install…** next to a plugin.
- **Manual Install → GitHub Repository…**: enter `iris-plugins/<repo>`, for example `iris-plugins/iris-plugin-bilibili`. Installs without a pinned version update automatically in the background.
- **Manual Install → Local Package…**: pick a `.irisplugin` file downloaded from the repository's Releases.

## Why it is safe to install

| Guarantee | How |
|---|---|
| **Sandboxed** | Plugins compile to WebAssembly and can only call the interfaces Iris exposes. They cannot reach your files or other processes, and memory, storage and requests are all under quotas. |
| **Verified packages** | Packages are checked against the release's `SHA256SUMS` while they download; a mismatch stops the install. |
| **Permissions first** | Iris shows a native permission review on install, and asks again whenever an update wants more. |
| **Controlled network** | Iris makes requests on the plugin's behalf, within the scope the plugin declares and you approve; local-network addresses need a separate grant. |
| **Isolated credentials** | Sign-ins are stored in the system credential store (macOS Keychain, Windows Credential Manager), never in plain text, and logs are redacted. |

## Build a plugin

| You want to | Start here |
|---|---|
| Write a source or tool plugin (Rust → Wasm) | [iris-plugin-template](https://github.com/iris-plugins/iris-plugin-template) ("Use this template") · [Rust quickstart](https://iris-plugins.github.io/iris-website/en/plugins/rust-quickstart/) |
| Make a theme without code | [iris-theme-template](https://github.com/iris-plugins/iris-theme-template) ("Use this template") · [Theme quickstart](https://iris-plugins.github.io/iris-website/en/plugins/theme-quickstart/) · see [Slate](https://github.com/iris-plugins/iris-plugin-slate) |
| Build a custom workbench, a complete window layout | [Workbench guide](https://iris-plugins.github.io/iris-website/en/plugins/workbench/), Iris v0.0.43 and later |
| Look up manifest fields and permissions | [`plugin.json` reference](https://iris-plugins.github.io/iris-website/en/reference/manifest/) |
| Package, publish and ship updates | [Publishing guide](https://iris-plugins.github.io/iris-website/en/plugins/publish/) |

Keep the repository in your own account. To appear in the Iris community directory, open a PR against `registry.json` in this repository; there is no need to transfer the repository. See the [contributing guide](https://github.com/iris-plugins/.github/blob/main/CONTRIBUTING.md). Community plugins cannot use the `iris.*` ID prefix, which is reserved for official plugins.

## Get involved

- **Ideas and requests**: post in [Discussions](https://github.com/iris-plugins/.github/discussions).
- **Pick up work**: issues labeled [`good first issue`](https://github.com/search?q=org%3Airis-plugins+label%3A%22good+first+issue%22+state%3Aopen&type=issues) are open to claim.
- **Maintain**: every plugin here currently has one maintainer; the Bilibili and YouTube plugins are looking for co-maintainers.
- **No code needed**: translations, docs fixes and testing new releases all help.

Found a mistake or a gap in the docs? Open an issue or a pull request in [iris-website](https://github.com/iris-plugins/iris-website).

## Feedback and support

- A plugin stops Iris from starting: launch with `--safe-mode`, then disable or remove it. See [Troubleshooting](https://iris-plugins.github.io/iris-website/en/guide/troubleshooting/).
- Problems with a plugin: open an issue in that plugin's repository.
- Problems with the player itself: open an issue in [Alpenl/iris](https://github.com/Alpenl/iris/issues).
- Security vulnerabilities: report them privately as described in the [security policy](https://github.com/iris-plugins/.github/blob/main/SECURITY.md), not in a public issue.

<br>

<div align="center">
<sub>Each repository is released under its own license.</sub>
</div>
