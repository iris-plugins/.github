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

## 收录新插件

想让你的插件进入本组织、出现在 Iris 的社区目录里，需要满足：

- **独立的公开仓库**，使用 OSI 认可的开源许可证。
- **插件 ID** 不使用 `iris.*`（留给官方插件），推荐 `community.<名称>` 或 `<作者>.<名称>`。
- **发布格式**：GitHub Releases 上传 `<id>-v<version>.irisplugin` 和 `SHA256SUMS`，构建可复现。
- **最小权限**：只申请用到的能力；网络访问尽量收窄到具体域名。
- **README** 写明功能、每项权限的用途、兼容的 Iris 版本和已验证的平台。
- **合规**：遵守目标服务的使用条款和适用法律；不把用户数据发往插件功能以外的地方。

流程：

1. 在 [iris-plugins/.github](https://github.com/iris-plugins/.github/issues/new) 开 Issue，标题写「收录申请：插件名」，附上仓库地址、插件 ID、权限清单和一个可安装的 Release。
2. 维护者审核代码、权限和发布包。
3. 通过后把仓库**转移**进组织（GitHub 会保留 Star、Issue 和 Release，旧地址自动跳转，已安装的用户照常收到更新），你继续作为仓库维护者。
4. 维护者把插件加入社区目录。

## 行为准则

参与本组织即表示同意遵守 [行为准则](CODE_OF_CONDUCT.md)。

---

## English summary

- **Bugs**: open an issue in the plugin's repository with your Iris version, plugin version, OS and steps. Player bugs go to [Alpenl/iris](https://github.com/Alpenl/iris/issues). Security issues: see [SECURITY.md](SECURITY.md).
- **Pull requests**: one change per PR; explain the problem, the fix and how you verified it. Run the tests and the reproducible package build first (see the repository README; usually `cargo test --locked` and `python3 -B package.py --locked --verify-reproducible`). Call out any permission or network-scope change.
- **Adding a plugin to the org**: public repo with an OSI license, an ID outside `iris.*`, releases with `<id>-v<version>.irisplugin` plus `SHA256SUMS`, least-privilege permissions, and a README listing features, permission rationale and verified platforms. Open an issue titled "收录申请 / Submission: <name>" in [iris-plugins/.github](https://github.com/iris-plugins/.github/issues/new). Accepted repositories are transferred into the org (stars, issues, releases and old URLs carry over) and listed in the community directory.
