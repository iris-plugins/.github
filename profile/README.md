# Iris Plugins

[Iris](https://github.com/Alpenl/iris) 播放器的社区插件与主题。

Iris 是基于 mpv 的跨平台照片、视频和音频播放器（macOS / Windows）。插件运行在 WebAssembly 沙箱里，权限要经用户审核，可以添加远程片源、主题皮肤、侧栏面板和视口叠层，而不改动播放器本身。

## 安装插件

在 Iris 里打开「设置 → 插件 → 发现」，在「手动安装」里点「GitHub 仓库…」，输入 `iris-plugins/<仓库名>`。Iris 会校验 Release 里 `.irisplugin` 的 SHA-256 摘要，然后弹出权限审核，你批准后才会运行插件。

## 社区插件

| 插件 | 说明 |
|---|---|
| [iris-plugin-slate](https://github.com/Alpenl/iris-plugin-slate) | Slate 极简：冷灰直角极简深色主题 |
| [iris-plugin-youtube](https://github.com/Alpenl/iris-plugin-youtube) | YouTube 片源 |
| [iris-plugin-bilibili](https://github.com/Alpenl/iris-plugin-bilibili) | Bilibili 片源 |
| [iris-plugin-baidupan](https://github.com/Alpenl/iris-plugin-baidupan) | 百度网盘片源 |

## 开发插件

- [插件开发指南](https://github.com/Alpenl/iris/blob/main/docs/PLUGINS.md)：用 `scripts/iris-plugin.py init` 生成项目，用公开的 `iris-plugin-sdk` 构建。
- [社区目录规范](https://github.com/Alpenl/iris/blob/main/docs/PLUGIN_REGISTRY.md)：让插件出现在 Iris 的「发现」页。
- 发布：在 GitHub Releases 上传 `<id>-v<version>.irisplugin` 和 `SHA256SUMS`，用户就能安装并自动更新。

社区插件不能使用 `iris.*` 这个 ID 前缀，它留给官方插件。

---

**English** — Community plugins and themes for the [Iris](https://github.com/Alpenl/iris) media player. Install one in Iris via *Settings → Plugins → Discover → GitHub repository…* with `iris-plugins/<repo>`. To write your own, start with the [plugin guide](https://github.com/Alpenl/iris/blob/main/docs/PLUGINS.md). Website: [alpenl.github.io/iris-website](https://alpenl.github.io/iris-website/).
