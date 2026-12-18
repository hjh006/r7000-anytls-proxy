<p align="center">
  <img src="plugin/overlay/shadowsocks/res/icon-shadowsocks.png" width="64" height="64" alt="">
</p>

<h1 align="center">网件 R7000 AnyTLS 代理插件<br>AnyTLS Proxy for NETGEAR R7000</h1>

<p align="center">
  <a href="#downloads" title="查看安装包与版本区别 · Choose a router package"><img src="https://img.shields.io/github/v/release/hjh006/r7000-anytls-proxy?filter=v*-r7000.*&amp;label=Router%20Release&amp;logo=github&amp;logoColor=white&amp;color=0969DA&amp;labelColor=26364A" alt="路由器正式版 · Router release"></a>
  <a href="https://github.com/hjh006/r7000-anytls-proxy/releases" title="所有版本的附件累计下载次数 · Total downloads of all release assets"><img src="https://img.shields.io/github/downloads/hjh006/r7000-anytls-proxy/total?label=Asset%20Downloads&amp;color=0969DA&amp;labelColor=26364A" alt="发布附件总下载量 · Asset downloads"></a>
  <a href="https://github.com/hjh006/r7000-anytls-proxy/stargazers" title="查看星标用户 · View stargazers"><img src="https://img.shields.io/github/stars/hjh006/r7000-anytls-proxy?style=flat&amp;label=Stars&amp;color=0969DA&amp;labelColor=26364A" alt="GitHub 星标数 · Stars"></a>
  <a href="LICENSE" title="MIT 仅适用于原创贡献 · MIT covers original contributions only"><img src="https://img.shields.io/github/license/hjh006/r7000-anytls-proxy?label=License&amp;color=0969DA&amp;labelColor=26364A" alt="原创部分采用 MIT 许可 · MIT for original contributions"></a><br>
  <a href="docs/guide.zh-CN.md#setup" title="适用机型 · Supported router"><img src="https://img.shields.io/badge/NETGEAR-R7000-475E78?style=flat&amp;labelColor=26364A" alt="网件 NETGEAR R7000"></a>
  <a href="docs/guide.zh-CN.md#setup" title="固件与软件中心要求 · Firmware and Software Center requirements"><img src="https://img.shields.io/badge/Merlin-380-475E78?style=flat&amp;labelColor=26364A" alt="梅林 Merlin 380"></a>
  <a href="docs/guide.zh-CN.md#node" title="配置 AnyTLS 节点 · Configure an AnyTLS server"><img src="https://img.shields.io/badge/Proxy-AnyTLS-475E78?style=flat&amp;labelColor=26364A" alt="AnyTLS 代理 · AnyTLS proxy"></a>
  <a href="android/README.md" title="安装安卓管理端 · Install the Android app"><img src="https://img.shields.io/badge/Android-8.0%2B-475E78?logo=android&amp;logoColor=white&amp;labelColor=26364A" alt="安卓管理端 · Android 8.0+"></a>
  <a href="https://github.com/hjh006/r7000-anytls-proxy/actions/workflows/tests.yml" title="查看完整测试结果 · View test runs"><img src="https://github.com/hjh006/r7000-anytls-proxy/actions/workflows/tests.yml/badge.svg?branch=main&amp;event=push" alt="主分支自动测试 · Tests on main"></a>
</p>

<p align="center">
  <strong>在梅林 380 上按设备分流，用安卓手机切换节点。</strong><br>
  Route traffic by device on Merlin 380 and switch proxy servers from Android.
</p>

<p align="center">
  <a href="#downloads">下载 · Downloads</a> &nbsp;·&nbsp;
  <a href="docs/guide.zh-CN.md">中文指南</a> &nbsp;·&nbsp;
  <a href="docs/guide.en.md">English guide</a> &nbsp;·&nbsp;
  <a href="docs/build.md">源码构建 · Build</a>
</p>

在同一台 **PS5** 上，看 YouTube 走 AnyTLS，玩游戏继续用 **UU 加速器**。有独立 VPN 的电脑可以绕过路由器代理，其他设备按路由器规则上网。

Stream YouTube through AnyTLS and use **UU Game Booster** for games on the same **PS5**. Computers with their own VPN can bypass the proxy. Other devices follow the router’s rules.

> **适用环境** · 网件 R7000，Koolshare 梅林 `380.70_0-X7.9.1`，带软件中心。请自备 AnyTLS 节点。游戏加速需另行配置 UU。<br>
> **Requirements** · NETGEAR R7000 with Koolshare Merlin `380.70_0-X7.9.1` and Software Center. Supply your own AnyTLS server details. Set up UU separately for gaming.

<a name="downloads"></a>

## 选哪个包？ · Which package do I need?

| 使用场景 · Your setup | 下载或构建 · Get the right package |
| --- | --- |
| **首次安装**，无需编译<br>**First install** without compiling | [**r3 完整包 · Full installer**][full] · [SHA-256][full-sha]<br>预发布版，一次上传 · Pre-release, one upload |
| 已装原版 Fancyss 4.38.3，尚未增强<br>Stock Fancyss 4.38.3 without enhancements | [r3 增量包 · Update][update] · [SHA-256][update-sha]<br>保留现有配置 · Keeps your settings |
| 需要自动故障切换、域名过滤或入口 TCP 测速<br>Need failover, domain filtering or TCP latency tests | [从源码构建 r5 · Build r5 from source](docs/build.md)<br>可构建完整包或增量包 · Full installer or update |
| 用安卓手机管理路由器（Android 8.0+）<br>Manage the router from Android 8.0+ | [Android 1.4.0 APK][apk] · [SHA-256][app-sha]<br>[使用说明](android/README.md) · [App guide](android/README.en.md) |

**两个 r3 包都叫 `shadowsocks.tar.gz`。** 首装请认准 [`full.1` 完整包][full-release]。首装流程已通过沙箱测试，仍待空白 R7000 实机验证。GitHub 的 Download ZIP 只含源码。

**Both r3 archives are named `shadowsocks.tar.gz`.** For a first install, look for [`full.1` in the release tag][full-release]. Fresh installation has passed sandbox tests but has yet to be tested on a clean R7000. GitHub’s Download ZIP contains only source code.

<details>
<summary>已装 r5，手机上看不到入口延迟？ · Already on r5 but missing TCP latency tests?</summary>

当前 r5 源码已包含测速组件。只有缺少该功能的兼容 r5 才需要通过软件中心补装 [`latency.tar.gz`][addon]。该包无法用于首装或把 r3 升到 r5。详情见 [Android 1.4.0 发布说明][app-release]。

Current r5 builds include the probe. Only compatible r5 installations missing it need [`latency.tar.gz`][addon] through Software Center. It cannot install the plugin or upgrade r3 to r5. See the [Android 1.4.0 release][app-release].

</details>

## 首次使用 · Quick start

| 步骤 · Step | 中文 | English |
| --- | --- | --- |
| **1** | 备份路由器和插件配置。对照同一版本的 `SHA256SUMS` 校验完整包。 | Back up the router and plugin settings. Verify the full installer against its release’s `SHA256SUMS`. |
| **2** | 连接家庭局域网，在 **软件中心 → 离线安装** 上传下载的完整包，无需解压。首装完成后代理保持关闭。 | Connect to your home network. In **Software Center → Offline Install**, upload the full installer without unpacking it. The proxy stays off until you enable it. |
| **3** | 在 **节点管理 → 添加节点 → 添加Trojan配置** 中选 **AnyTLS**，填写地址、端口、密码和 SNI。 | Under **Node Management → Add Node → Add Trojan Configuration**, select **AnyTLS** and enter the host, port, password and SNI. |
| **4** | 在 **账号设置** 选节点，开启代理并点 **保存&应用**。先用没有 VPN 的设备验证访问，再配置分流。 | Under **Account Settings**, select the server, enable the proxy and click **Save & Apply**. Test on a device without a VPN before setting up routing. |

[安装与校验](docs/guide.zh-CN.md#install) · [Install and verify](docs/guide.en.md#install) · [导入节点与 Hosts](docs/guide.zh-CN.md#node) · [Import servers and configure Hosts](docs/guide.en.md#node)

## 设备怎么分流？ · How is traffic routed?

| 设备 · Device | 路由策略 · Routing | 设置 · Guide |
| --- | --- | --- |
| **PS5 + UU** | 已识别的游戏目标优先走 UU，其他 IPv4 TCP 按策略分流。UDP 保留原路径。<br>UU takes priority for known game destinations. The policy handles other IPv4 TCP traffic. UDP keeps its existing path. | [中文](docs/guide.zh-CN.md#ps5) · [EN](docs/guide.en.md#ps5) |
| **电脑 · PC / Mac** | 把当前网卡的 MAC 加入整机旁路，保留设备自己的 VPN 和 DNS 路径。<br>Add the active network adapter’s MAC to the bypass list to keep the computer’s VPN and DNS paths. | [中文](docs/guide.zh-CN.md#vpn) · [EN](docs/guide.en.md#vpn) |
| **其他设备 · Other devices** | 按主模式和访问控制规则分流。可用 HTTPS 面板检查 Google、YouTube 和 Telegram 的连通性。<br>The main mode and access rules apply. Check Google, YouTube and Telegram connectivity on the HTTPS panel. | [中文](docs/guide.zh-CN.md#health) · [EN](docs/guide.en.md#health) |

分流范围为主局域网 `br0` 的 IPv4 TCP。插件根据网络规则处理流量，无法识别具体应用。PS5 视频播放和 UU 联机已有实测记录，换网络或游戏后请分别复测。

Routing covers IPv4 TCP on the main LAN (`br0`). The plugin matches network destinations and cannot identify individual apps. PS5 video playback and UU gaming were tested on one setup. Retest both when changing networks or games.

## 深入使用 · Guides

- [自动故障切换与域名过滤](docs/guide.zh-CN.md#options) · [Automatic failover and domain filtering](docs/guide.en.md#options)
- [常见问题与恢复](docs/guide.zh-CN.md#recovery) · [Troubleshooting and recovery](docs/guide.en.md#recovery)
- [源码构建与测试 · Build and test](docs/build.md) · [版本与校验记录 · Version and checksum records](provenance.json)

<a name="tests"></a>

**自动测试 · Automated tests** · [GitHub Actions](https://github.com/hjh006/r7000-anytls-proxy/actions/workflows/tests.yml)

每次推送都会运行完整测试。徽章显示 `main` 分支的结果，点击可查看打包与安装、插件集成、健康检测、网页界面、Go 普通与竞态测试及 Android JVM 测试的日志。测试在隔离环境中运行，实机联机效果需另行验证。

Every push runs the full suite. The badge shows the result for `main`. Open it for packaging, installation, plugin integration, health checks, web UI, Go tests with and without the race detector, and Android JVM tests. These checks run in isolation. Live devices and gaming sessions require separate verification.

反馈问题时请附机型、固件、插件版本和脱敏日志。请删去密码、订阅链接、MAC 和私有 Hosts。<br>
When reporting an issue, include the model, firmware, plugin version and redacted logs. Remove passwords, subscription URLs, MAC addresses and private Hosts entries.

[MIT](LICENSE) 仅适用于本项目的原创贡献。上游代码、补丁上下文及依赖保留各自权利，详见[第三方说明](THIRD_PARTY_NOTICES.md)。<br>
The [MIT license](LICENSE) covers original contributions only. Upstream code, patch context and dependencies retain their respective terms. See [third-party notices](THIRD_PARTY_NOTICES.md).

[full]: https://github.com/hjh006/r7000-anytls-proxy/releases/download/v4.38.3-r7000.3-full.1/shadowsocks.tar.gz
[full-sha]: https://github.com/hjh006/r7000-anytls-proxy/releases/download/v4.38.3-r7000.3-full.1/SHA256SUMS
[full-release]: https://github.com/hjh006/r7000-anytls-proxy/releases/tag/v4.38.3-r7000.3-full.1
[update]: https://github.com/hjh006/r7000-anytls-proxy/releases/download/v4.38.3-r7000.3/shadowsocks.tar.gz
[update-sha]: https://github.com/hjh006/r7000-anytls-proxy/releases/download/v4.38.3-r7000.3/SHA256SUMS
[apk]: https://github.com/hjh006/r7000-anytls-proxy/releases/download/android-v1.4.0/router-control-1.4.0.apk
[addon]: https://github.com/hjh006/r7000-anytls-proxy/releases/download/android-v1.4.0/latency.tar.gz
[app-sha]: https://github.com/hjh006/r7000-anytls-proxy/releases/download/android-v1.4.0/SHA256SUMS
[app-release]: https://github.com/hjh006/r7000-anytls-proxy/releases/tag/android-v1.4.0
