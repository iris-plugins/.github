<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iris-plugins/.github/main/profile/assets/banner-dark.svg">
  <img alt="Iris Plugins — Iris 播放器的社区插件与主题" src="https://raw.githubusercontent.com/iris-plugins/.github/main/profile/assets/banner-light.svg" width="100%">
</picture>

<br>

[![Iris](https://img.shields.io/github/v/release/Alpenl/iris?style=flat-square&label=Iris&color=FF703B)](https://github.com/Alpenl/iris/releases/latest)
[![Plugin protocol](https://img.shields.io/badge/plugin%20protocol-2-1F2430?style=flat-square)](https://alpenl.github.io/iris-website/plugins/overview/)
[![Runtime](https://img.shields.io/badge/runtime-WebAssembly-654FF0?style=flat-square&logo=webassembly&logoColor=white)](https://alpenl.github.io/iris-website/plugins/overview/)
[![Platforms](https://img.shields.io/badge/platform-macOS%20%7C%20Windows-1F2430?style=flat-square)](https://alpenl.github.io/iris-website/guide/install/)
[![Docs](https://img.shields.io/badge/docs-iris--website-1F2430?style=flat-square)](https://alpenl.github.io/iris-website/)

**[官网](https://alpenl.github.io/iris-website/)** · **[安装插件](https://alpenl.github.io/iris-website/guide/plugins/)** · **[开发文档](https://alpenl.github.io/iris-website/plugins/overview/)** · **[Iris 主仓库](https://github.com/Alpenl/iris)** · **[English](#english)**

</div>

<br>

[Iris](https://github.com/Alpenl/iris) 是基于 mpv 的跨平台照片、视频与音频播放器。这里是它的社区插件与主题：每个插件都是独立仓库，编译成 WebAssembly 在沙箱里运行，经你审核权限后才会启用。

## 插件与主题

| | 插件 | 说明 | 最新版本 |
|:-:|---|---|---|
| 📺 | **[哔哩哔哩](https://github.com/iris-plugins/iris-plugin-bilibili)**<br><sub>`community.bilibili` · 片源</sub> | 扫码登录；推荐、热门、动态、收藏、番剧、直播；DASH 画质与编码选流，CC 字幕与实时弹幕，断点续播 | [![](https://img.shields.io/github/v/release/iris-plugins/iris-plugin-bilibili?style=flat-square&label=&color=1F2430)](https://github.com/iris-plugins/iris-plugin-bilibili/releases/latest) |
| 🎬 | **[红果短剧](https://github.com/iris-plugins/iris-plugin-hongguo)**<br><sub>`hongguo.drama` · 片源</sub> | 海报片库、榜单与分类；全集选集与续播；竖屏 / 横屏 / 沉浸三套刷剧预设，扫码登录同步收藏 | [![](https://img.shields.io/github/v/release/iris-plugins/iris-plugin-hongguo?style=flat-square&label=&color=1F2430)](https://github.com/iris-plugins/iris-plugin-hongguo/releases/latest) |
| ▶️ | **[YouTube](https://github.com/iris-plugins/iris-plugin-youtube)**<br><sub>`community.youtube` · 片源</sub> | 链接直达播放，最高 4K60；直播、多语言字幕、章节与 SponsorBlock 片段跳过 | [![](https://img.shields.io/github/v/release/iris-plugins/iris-plugin-youtube?style=flat-square&label=&color=1F2430)](https://github.com/iris-plugins/iris-plugin-youtube/releases/latest) |
| ☁️ | **[百度网盘](https://github.com/iris-plugins/iris-plugin-baidupan)**<br><sub>`community.baidupan` · 片源</sub> | 扫码 / Cookie / OAuth 登录；全盘目录与视频、照片、音频分类；原画直链与转码 HLS 切换，同目录字幕自动挂载 | [![](https://img.shields.io/github/v/release/iris-plugins/iris-plugin-baidupan?style=flat-square&label=&color=1F2430)](https://github.com/iris-plugins/iris-plugin-baidupan/releases/latest) |
| 🎨 | **[Slate 极简](https://github.com/iris-plugins/iris-plugin-slate)**<br><sub>`community.slate` · 主题</sub> | 冷灰直角深色主题，纯声明式，不运行任何插件代码 | [![](https://img.shields.io/github/v/release/iris-plugins/iris-plugin-slate?style=flat-square&label=&color=1F2430)](https://github.com/iris-plugins/iris-plugin-slate/releases/latest) |

## 安装

打开 Iris 的 **设置 → 插件 → 发现**：

- **社区目录**：直接在列表里点「安装」。
- **GitHub 仓库…**：输入 `iris-plugins/<仓库名>`，例如 `iris-plugins/iris-plugin-bilibili`。不锁定版本时会在后台自动更新。
- **本地安装包…**：从仓库的 Releases 下载 `.irisplugin` 后选择它。

## 为什么可以放心装

| | |
|---|---|
| 🧱 **沙箱运行** | 插件编译成 WebAssembly，只能调用 Iris 开放的接口，碰不到你的文件和其他进程；内存、存储、请求都有配额。 |
| 🔏 **完整性校验** | 安装包按 Release 里的 `SHA256SUMS` 流式校验，摘要对不上就拒绝安装。 |
| 🛂 **权限先审后用** | 安装时弹出系统原生的权限审核；更新若要新权限，会重新请你确认。 |
| 🌐 **网络受控** | 请求由 Iris 代发，访问范围由插件声明、经你审核；局域网地址需要你单独授权。 |
| 🔑 **凭据隔离** | 登录信息存进系统凭据库（macOS 钥匙串 / Windows 凭据管理器），不写明文；日志统一脱敏。 |

## 开发插件

| 想做什么 | 从这里开始 |
|---|---|
| 片源、工具类插件（Rust → Wasm） | [Rust 快速上手](https://alpenl.github.io/iris-website/plugins/rust-quickstart/) |
| 纯主题，不写代码 | [主题快速上手](https://alpenl.github.io/iris-website/plugins/theme-quickstart/) · 参考 [Slate](https://github.com/iris-plugins/iris-plugin-slate) |
| 查清单字段与权限 | [`plugin.json` 参考](https://alpenl.github.io/iris-website/reference/manifest/) |
| 打包、发布、自动更新 | [发布指南](https://alpenl.github.io/iris-website/plugins/publish/) |

想让插件收录进本组织、出现在 Iris 的社区目录里，请阅读 [贡献指南](https://github.com/iris-plugins/.github/blob/main/CONTRIBUTING.md)。社区插件不能使用 `iris.*` 前缀，它留给官方插件。

## 反馈与支持

- 插件本身的问题：到对应插件仓库开 Issue。
- 播放器本体的问题：到 [Alpenl/iris](https://github.com/Alpenl/iris/issues) 开 Issue。
- 安全漏洞：请按 [安全政策](https://github.com/iris-plugins/.github/blob/main/SECURITY.md) 私下报告，不要公开开 Issue。

<br>

<a id="english"></a>

## English

**Iris Plugins** hosts community plugins and themes for [Iris](https://github.com/Alpenl/iris), an mpv-based photo, video and audio player for macOS and Windows. Each plugin lives in its own repository, compiles to WebAssembly and runs in a sandbox only after you approve its permissions.

- **Install** — in Iris open *Settings → Plugins → Discover*, then pick one from the community directory, or choose *GitHub repository…* and enter `iris-plugins/<repo>`. Unpinned installs update automatically.
- **Trust model** — Wasm sandbox with resource quotas, SHA-256 verified packages, native permission review on install and on any permission increase, host-mediated networking scoped by the manifest you review, and credentials kept in the system keychain.
- **Build your own** — [Rust quickstart](https://alpenl.github.io/iris-website/en/plugins/rust-quickstart/) · [Theme quickstart](https://alpenl.github.io/iris-website/en/plugins/theme-quickstart/) · [Manifest reference](https://alpenl.github.io/iris-website/en/reference/manifest/) · [Publishing](https://alpenl.github.io/iris-website/en/plugins/publish/) · [Contributing](https://github.com/iris-plugins/.github/blob/main/CONTRIBUTING.md)
- **Report a vulnerability** privately — see the [security policy](https://github.com/iris-plugins/.github/blob/main/SECURITY.md).

<br>

<div align="center">
<sub>每个仓库按各自的许可证发布 · Each repository is released under its own license.</sub>
</div>
