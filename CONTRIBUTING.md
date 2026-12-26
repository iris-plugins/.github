# 参与贡献 · Contributing

感谢你愿意参与 Iris 社区插件。本文适用于 `iris-plugins` 组织下的所有仓库；某个仓库若有自己的 `CONTRIBUTING.md`，以那个为准。

*English summary at the end.*

## 报告问题

- **插件的问题**：在对应插件仓库开 Issue，写明 Iris 版本、插件版本、系统（macOS / Windows）和复现步骤。插件详情页「运行诊断」里的日志已经脱敏，可以直接贴。
- **播放器本体的问题**：到 [Alpenl/iris](https://github.com/Alpenl/iris/issues) 开 Issue。
- **安全漏洞**：不要公开开 Issue，按 [安全政策](SECURITY.md) 私下报告。

## 提交改动

1. 先开 Issue 或在已有 Issue 下说明打算怎么改，较大的改动先对齐方向。
2. 一个 PR 只做一件事。描述里写清：解决什么问题、怎么改的、怎么验证的。
3. 提交前在本地跑通测试和可复现打包（具体命令以仓库 README 为准，常见的是）：

   ```bash
   cargo test --locked
   python3 -B package.py --locked --verify-reproducible
   ```

   纯主题仓库没有 Rust 代码，跑 `package.py` 即可。
4. 改动涉及权限（`permissions`）或网络范围时，在 PR 里单独说明为什么需要——用户更新时会重新审核新增权限。
5. 只写你实际验证过的平台；没验证的写「未验证」。

## 写一个新插件或主题

- 从模板开始：Rust 插件用 [iris-plugin-template](https://github.com/iris-plugins/iris-plugin-template)，纯主题用 [iris-theme-template](https://github.com/iris-plugins/iris-theme-template)。点「Use this template」建到**你自己的账号**下，不需要 clone Iris 仓库。
- `plugin.json` 的 `api_version` 写插件至少需要的接口版本。推荐写 `0.0.3`，SDK 用 `iris-plugin-sdk = "=0.0.3"`，这样 Iris v0.0.43 及之后的版本都能装。Iris v0.0.59 的接口是 `0.1.1`，仍能运行 `0.0.3` 的插件。怎么选、怎么从旧接口升级，见 [插件开发概览](https://iris-plugins.github.io/iris-website/plugins/overview/#兼容性)。
- 想做什么插件还没想好：到 [讨论区](https://github.com/iris-plugins/.github/discussions) 看看大家想要什么，或者先发帖说说你的想法。
- 写的过程中卡住了：在讨论区提问，或在 [iris-website](https://github.com/iris-plugins/iris-website) 开 Issue 指出文档哪里没讲清楚。

## 收录进社区目录

仓库留在你自己的账号下，不需要转移。收录只是在本仓库的 [`registry.json`](registry.json) 里加一条记录，Iris 的「设置 → 插件 → 发现」就会列出它。

收录要求：

- **公开仓库**，使用 OSI 认可的开源许可证。
- **插件 ID** 不使用 `iris.*`（留给官方插件），推荐 `<你的用户名>.<名称>`。
- **发布格式**：GitHub Releases 上传 `<id>-v<version>.irisplugin` 和 `SHA256SUMS`。模板自带的 `release.yml` 推送 `v*` 标签时会自动完成。
- **最小权限**：只申请用到的能力；网络访问尽量收窄到具体域名。
- **README** 写明功能、每项权限的用途、兼容的 Iris 版本和已验证的平台。
- **合规**：遵守目标服务的使用条款和适用法律；不把用户数据发往插件功能以外的地方。

流程：

1. Fork 本仓库，在 `registry.json` 的 `entries` 末尾加一条记录（字段说明见 [社区目录规范](https://github.com/Alpenl/iris/blob/main/docs/PLUGIN_REGISTRY.md)），`author` 写你的名字或 GitHub 用户名，`permissions_hint` 照抄 `plugin.json` 里的 `permissions`，`api_version` 和 `plugin.json` 里的一致，`min_iris_version` 写对应的 Iris 版本：`0.0.3` 对应 `0.0.43`，`0.1.0` 对应 `0.0.44`，`0.1.1` 对应 `0.0.54`。
2. 本地自查（可选，CI 也会跑）：

   ```bash
   python3 scripts/validate_registry.py registry.json --online
   ```

3. 提 PR。CI 会按 Iris 的同一套规则校验字段，并检查仓库是公开的、有许可证、最新 Release 里有安装包和 `SHA256SUMS`。
4. 维护者审核代码、权限和发布包，通过后合并，目录随即生效。

之后你照常在自己的仓库里发版，用户会自动收到更新。更新若新增权限，用户会被重新询问。插件接口升级后，发布新版时也要提 PR 更新目录里的 `api_version` 和 `min_iris_version`，否则 Iris 不让安装。

说明：Iris v0.0.29 及更早的版本只显示 `iris-plugins` 组织下的条目，其余条目会被跳过，不影响整个目录；之后的版本显示全部条目。卡片上会显示仓库地址，`author` 只是署名，用户以仓库地址为准。

如果你更希望把仓库交给组织托管（比如想找人一起维护），也可以在收录 PR 里说明，我们再商量转移。

## 一起维护现有插件

组织里的插件目前都由一位维护者负责，欢迎分担：

- 带 [`good first issue`](https://github.com/search?q=org%3Airis-plugins+label%3A%22good+first+issue%22+state%3Aopen&type=issues) 和 [`help wanted`](https://github.com/search?q=org%3Airis-plugins+label%3A%22help+wanted%22+state%3Aopen&type=issues) 标签的 Issue 是可以直接认领的活，在 Issue 下留言说一声即可。
- 持续贡献过几个 PR 后，可以申请成为该插件的共同维护者（获得仓库写权限）。在插件仓库开 Issue 或在讨论区说一声。
- 不写代码也能帮忙：补英文翻译、改文档、在讨论区回答问题、在新版本上实机验证并反馈。

## 行为准则

参与本组织即表示同意遵守 [行为准则](CODE_OF_CONDUCT.md)。

---

## English summary

- **Bugs**: open an issue in the plugin's repository with your Iris version, plugin version, OS and steps. Player bugs go to [Alpenl/iris](https://github.com/Alpenl/iris/issues). Security issues: see [SECURITY.md](SECURITY.md).
- **Pull requests**: one change per PR; explain the problem, the fix and how you verified it. Run the tests and the reproducible package build first (see the repository README; usually `cargo test --locked` and `python3 -B package.py --locked --verify-reproducible`). Call out any permission or network-scope change.
- **Writing a plugin or theme**: start from [iris-plugin-template](https://github.com/iris-plugins/iris-plugin-template) or [iris-theme-template](https://github.com/iris-plugins/iris-theme-template) ("Use this template", in your own account; no Iris checkout needed). Set `api_version` to the lowest plugin API your plugin needs. We recommend `0.0.3` with `iris-plugin-sdk = "=0.0.3"`, which installs on Iris v0.0.43 and later; Iris v0.0.59 has API `0.1.1` and still runs `0.0.3` plugins. See [Compatibility](https://iris-plugins.github.io/iris-website/en/plugins/overview/#compatibility). Ideas and questions go to [Discussions](https://github.com/iris-plugins/.github/discussions).
- **Listing it in the community directory**: keep the repository in your own account. Add an entry to [`registry.json`](registry.json) and open a PR; CI checks the fields with the same rules as Iris and checks that the repository is public, licensed and has a release with `<id>-v<version>.irisplugin` plus `SHA256SUMS`. Requirements: OSI license, an ID outside `iris.*`, least-privilege permissions, and a README listing features, permission rationale and verified platforms. Set `api_version` to the value in your `plugin.json`, and `min_iris_version` to the matching Iris release: `0.0.43` for `0.0.3`, `0.0.44` for `0.1.0`, `0.0.54` for `0.1.1`. When you release a version with a different API, update both with a PR. Iris v0.0.29 and earlier only show entries under `iris-plugins`; later versions show all of them.
- **Co-maintaining**: issues labelled `good first issue` / `help wanted` are open to claim. After a few merged PRs you can ask to become a co-maintainer of that plugin.

## 可选依赖 / Optional dependencies

目录使用 `schema_version` 2。插件声明了 `dependencies` 时，请把发布包里完整的数组原样写入目录。声明至少需要接口 0.1.7，交付文本需要 0.1.8。社区依赖必须指定不带版本标签的 `owner/repo`，内嵌插件与本体通用笔记目标 `iris.notes` 省略仓库。影音纪要使用 `notes.append` v1，最低接口为 `0.1.8`，无需另列笔记插件。用户在下载前可看到配套功能，安装和授权仍以各包自己的审核窗口为准。

Use schema 2. Copy the complete `dependencies` array from the published package, in order. The online check verifies SHA256SUMS and compares the archive identity, API and optional dependencies. Each package requires separate approval. The built-in general notes target `iris.notes` uses `notes.append` v1 with `min_version` set to `0.1.8`. Omit `github_spec` and do not list a separate notes package.
