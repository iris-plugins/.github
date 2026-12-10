# 安全政策 · Security Policy

## 报告漏洞

**请不要在公开 Issue 里报告安全问题。**

在出问题的仓库页面点 **Security → Report a vulnerability**，通过 GitHub 的私密漏洞报告提交。报告里请写明：

- 受影响的仓库、插件版本和 Iris 版本；
- 问题的影响（例如越权访问、凭据泄露、沙箱逃逸、安装包校验绕过）；
- 复现步骤或概念验证。

我们会尽快确认收到，修复发布后在对应仓库的 Security Advisory 中公开细节并致谢（除非你希望匿名）。

问题若出在播放器本体（沙箱、权限审核、安装校验、网络代理等），请到 [Alpenl/iris](https://github.com/Alpenl/iris/security/advisories/new) 私下报告。

## 支持的版本

只有各插件的最新 Release 接收安全修复。开启自动更新的用户会在后台收到修复版本。

---

## Reporting a vulnerability

**Do not open a public issue.** Use **Security → Report a vulnerability** on the affected repository to file a private report with the affected versions, impact and reproduction steps. We acknowledge reports as soon as we can and publish an advisory with credit once a fix ships. Issues in the Iris host itself (sandbox, permission review, package verification, network proxy) go to [Alpenl/iris](https://github.com/Alpenl/iris/security/advisories/new). Only the latest release of each plugin receives security fixes.
