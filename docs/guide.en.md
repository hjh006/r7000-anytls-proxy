# AnyTLS on the NETGEAR R7000

[Project home](../README.md) · [简体中文](guide.zh-CN.md) · [Downloads](../README.md#downloads) · [Build from source](build.md) · [Android app](../android/README.en.md)

Set up the router proxy first. Then choose which devices should skip it and which should keep using UU for games. The menu paths below match the Chinese labels in the router interface.

| Get connected | Set up your devices | Check and maintain |
| --- | --- | --- |
| [1. Check compatibility](#setup) | [4. Keep a computer’s own VPN](#vpn) | [6. Read the health panel](#health) |
| [2. Install the plugin](#install) | [5. Use YouTube and UU on PS5](#ps5) | [7. Set up failover and ad filtering](#options) |
| [3. Add an AnyTLS server](#node) | | [8. Troubleshoot and recover](#recovery) |

<a name="setup"></a>

## 1. Check compatibility

| Component | Supported setup |
| --- | --- |
| Router | NETGEAR R7000 |
| Firmware | Merlin `380.70_0-X7.9.1` with the Koolshare Software Center (软件中心) |
| Kernel and CPU | Linux `2.6.36.4`, `armv7l` |
| Plugin | Fresh installation with the full package, or an update to the matching cary-sas Fancyss 4.38.3 installation |
| Device routing | IPv4 clients on the main LAN bridge, `br0` |

This plugin requires an existing Software Center. Stock NETGEAR firmware, OpenWrt, Merlin 386/388, other routers and guest networks fall outside the tested setup. Installing the plugin does not flash the router.

### Before you start

- Back up your server list, access controls and router settings. Keep these backups private.
- Connect a computer to the LAN and sign in at your router’s management address. You can install the full release with a browser. Only a [source build](build.md) needs a compiler.
- Get the AnyTLS host, port, password, TLS server name (SNI), certificate requirements and any required Hosts mappings from your provider. Packages contain no accounts, servers or subscriptions.
- For PS5 game acceleration, set up UU separately and check that it already works. Have the MAC address of the console’s active network interface ready.

Leave the computer’s VPN or TUN client, global IPv6 settings and system DNS as they are.

<a name="install"></a>

## 2. Install the plugin

### Choose one package

The [download table](../README.md#downloads) lists the router and Android files separately. **The published router packages are r3.** Choose a [source build of r5](build.md) if you need automatic failover, the newer UU routing controls, DNS ad filtering or TCP latency tests.

| Current setup | What to install |
| --- | --- |
| Compatible firmware and no Fancyss installation | Use the full package, `4.38.3-r7000.3-full.1`. It includes the matching baseline and takes one upload. |
| Stock cary-sas Fancyss 4.38.3 without enhancements | Use the full package or the smaller r3 update. The full installer detects the baseline and runs the update procedure. |
| Already running r3 | Build r5 if you want the newer features. Reinstalling the r3 package will leave you on r3. |
| Already running r4 or r5 | Check the version in the plugin header. Avoid installing r3 over a newer build, even if Software Center still lists 4.38.3. |
| Different version, fork or incomplete installation | Back up the existing configuration and follow that version’s migration or recovery instructions before proceeding. |

The full r3 package is a prerelease. Its fresh installation path passed sandbox tests. A first installation on a separate, clean R7000 remains unverified.

Both the full package and the update are named `shadowsocks.tar.gz`. Check **which release** you downloaded. GitHub’s source ZIP, the Android APK and the `latency.tar.gz` add-on cannot install the router plugin.

### Verify the archive

Download `SHA256SUMS` from the **same release**. In the folder containing the archive, run the command for your computer and compare the result with the `shadowsocks.tar.gz` entry. Stop if the hashes differ.

| System | Command |
| --- | --- |
| macOS | `shasum -a 256 shadowsocks.tar.gz` |
| Linux | `sha256sum shadowsocks.tar.gz` |
| Windows PowerShell | `Get-FileHash .\shadowsocks.tar.gz -Algorithm SHA256` |

For a local build, use the archive and checksum from that build. The default full archive is `build/r7000-full-generic/shadowsocks.tar.gz`. The update is `build/r7000-update-generic/shadowsocks.tar.gz`.

### Upload and confirm

1. In the router admin page, open **软件中心 → 离线安装** (Software Center → Offline installation).
2. Select `shadowsocks.tar.gz` as downloaded. Keep the filename and leave the archive intact. Click **上传并安装** (Upload and install).
3. Wait for the installer log to finish. Look for `Full installation completed (proxy disabled)` on a fresh installation, or `Enhancement installed` on an update. Save the private backup path printed in the log. If the message is missing, [check the log](#recovery) before retrying.
4. Open **科学上网** and refresh the page. Check the header for the enhancement version, the HTTPS panel and the two device lists under **访问控制**. The underlying plugin may still report `4.38.3`. The r3 header shows **R7000 增强 r3** and the current source build shows **4.38.3-r7000.5**.

A fresh install leaves the proxy and automatic updates off, with empty device lists and Hosts mappings. It registers the plugin without running the upstream cleanup script, restarting UU or changing shared DNS hooks. An update keeps existing settings and attempts to restore the previous proxy state. Check both automatic update settings after an upgrade.

<a name="node"></a>

## 3. Add and test an AnyTLS server

The plugin calls a saved server a *node* (节点). Use **one** of the following methods, then check how the router resolves the server and enable the proxy.

### Enter a server manually

Open **节点管理 → 添加节点 → 添加Trojan配置**. The form supports several protocols. Select **AnyTLS** in the protocol list. Manual entry is the simplest option for a first connection or a password containing special characters.

| Field | What to enter |
| --- | --- |
| 节点别名 | A recognizable name for the server. A region label also helps with failover. |
| 使用模式 | Start with `gfwlist` for rule-based browsing, then adjust to your needs. |
| 服务器地址、端口 | The provider’s hostname or IP address and port. Omit `https://`. |
| 密码 | Your AnyTLS password. The provider website password and subscription URL serve different purposes. |
| tls/xtls域名 (SNI) | The provider’s TLS server name. It can differ from the connection address. |
| 允许不安全 | Leave off for a trusted certificate. Check the provider’s certificate requirements if validation fails. |

Click **添加** (Add). Select the saved server under **账号设置** and click **保存&应用** (Save and apply).

### Import server links

Open **更新管理 → 通过 … anytls 链接添加服务器**. Paste one `anytls://` link per line and click **解析并保存为节点**. Replace all placeholders in this example with your own details.

```text
anytls://REPLACE_WITH_PASSWORD@node.example.com:443?sni=tls.example.com#HK-Example
```

The parser reads `sni=`, `insecure=1` and `insecure=true`. It ignores aliases such as `allowInsecure` and `skip-cert-verify`. Enter passwords containing `@`, `#` or `&` manually to avoid parsing errors. Check the imported host, password, SNI and certificate settings.

### Import a subscription

Open **更新管理 → 节点订阅设置 → 订阅地址管理**. Use a subscription URL that returns a list of supported server URIs, optionally encoded in Base64. Select **禁用订阅计划任务** to disable scheduled updates. Click **保存并订阅** to fetch the list once. **仅保存设置** only saves the settings.

**If you have a Clash or Mihomo YAML file**, enter the AnyTLS entry’s `server`, `port`, `password` and `sni` manually. Check `skip-cert-verify` against the certificate option. The importer cannot read a full YAML profile or transfer `dns`, `proxy-groups`, `rules` or `hosts`. Enter the required Hosts mappings separately.

### Resolve the server before the proxy starts

Under **全局设定 → 节点域名解析DNS服务器**, choose a resolver that the router can reach directly while the proxy is off.

Source builds from r4 onward support **自定义** (Custom). Enter up to four comma-separated IPv4 resolvers with ports or DNS-over-HTTPS URLs. The following reserved addresses illustrate the format only.

```text
192.0.2.53:5353,https://dns.example.test/custom-path
```

The router verifies HTTPS certificates against public CAs. It tries each upstream in order on failure, sharing one timeout across all attempts. If a Clash profile points `proxy-server-nameserver` at a local listener such as `127.0.0.1`, look up the actual upstream under `dns.nameserver` before copying anything.

If your provider requires Hosts mappings, open **全局设定 → AnyTLS 高级连接设置 → 服务商 Hosts 映射（节点解析）**. Otherwise leave the field empty. Use one mapping per line.

```text
node.example.com=connect.example.com
another-node.example.com=192.0.2.10
```

Use at most 32 mappings. Each source has one destination, either a hostname or an IPv4 address. Chains may include up to four hops and cannot loop. A mapping changes the connection destination while preserving the explicit SNI or, if blank, the original server name. It only affects how the router finds this server. Global DNS, Clash DNS overrides and the computer’s TUN settings stay separate.

### Review connection defaults and updates

Open **全局设定 → AnyTLS 高级连接设置**. Existing values survive an update. Start with these defaults unless your provider specifies otherwise.

| Setting | Default | Supported values |
| --- | --- | --- |
| 最少空闲连接 · Minimum idle connections | 0 | 0–20. Zero reduces idle resource use. |
| 空闲连接检查间隔 · Idle check interval | 30 s | 5–300 s |
| 空闲连接回收时间 · Idle timeout | 30 s | 5–600 s |
| 握手超时 · Handshake timeout | 8 s | 3–20 s |
| ALPN 协商协议 · ALPN | `h2` | `h2`, `http/1.1`, a comma-separated combination, or blank for automatic negotiation |
| TLS 指纹 · TLS fingerprint | Chrome | Chrome or 标准 TLS (standard TLS) |

Under **更新管理**, save both settings separately.

1. Turn off **规则自动更新** (automatic rule updates) and click **保存设置** in the rule section.
2. In the subscription section, select **禁用订阅计划任务** and click **仅保存设置**.
3. Reopen the page and verify that both schedules are off.

Use the matching offline package for future updates. A fresh full installation replaces the original online updater with an offline update notice. Older installations may still show **检查并更新**, which can overwrite the enhancements.

### Enable and verify

1. Under **账号设置**, select your server and confirm the routing mode. Turn on **科学上网**, then click **保存&应用**. Moving the switch alone leaves the change pending.
2. Wait for startup to finish. Check the active server name and the first [HTTPS results](#health).
3. On a regular LAN device without a local VPN or a bypass rule, try Google, YouTube and Telegram. Keep any existing VPN on other devices running.
4. Once this works, set up the devices below. You can also [switch saved servers from Android](../android/README.en.md).

<a name="vpn"></a>

## 4. Keep a computer’s own VPN or TUN

Add a computer to the bypass list when its own VPN or TUN client, such as Clash Verge, should keep handling TCP and DNS.

1. Leave the computer’s VPN running. In the router’s client list, find the MAC address of the **active interface**.
2. Open **访问控制 → 自带 VPN 设备旁路**. Enter the MAC address and click **保存&应用**.
3. Confirm that the local client still reports an active tunnel and open a site that uses it. The router’s health panel only tests the router proxy.

Ethernet and Wi-Fi usually have different MAC addresses. Check the address again after changing interfaces or rotating a private Wi-Fi address. To return a device to router proxy rules later, remove its MAC from the bypass list and apply the change. The bypass remains in effect even if the local VPN stops.

<a name="ps5"></a>

## 5. Stream YouTube and use UU for PS5 games

**Add the PS5 to the UU list only.** The VPN bypass list would also bypass the router’s video proxy. Each list accepts up to 32 MAC addresses, separated by commas or line breaks. A MAC can belong to only one list.

1. In the UU controller, confirm that the router service is running, the PS5 is recognized and the selected game works with acceleration. UU can run in the background without a separate router dashboard icon.
2. Connect the PS5 to the main LAN. Check the active Ethernet or Wi-Fi MAC in the console’s network status or the router’s client list.
3. Open **访问控制 → PS5 / UU 共存设备**. Enter the MAC, choose a policy if available and click **保存&应用**.
4. Play an actual YouTube video on the console. Then select your game in UU, sign in and join an online session. Check the UU controller during play.
5. Repeat both checks after UU starts, switches games or rebuilds its rules. Allow a rule check to finish before diagnosing a failure.

### Choose how to route other TCP connections

The r3 release uses the overseas TCP policy. Source builds from r4 onward expose **其他 TCP 流量策略** and **UU 规则检查间隔**. The check interval defaults to 5 seconds and can range from 2 to 30 seconds.

| Policy | When to use it |
| --- | --- |
| **gfwlist 分流（依赖路由器 DNS）** · Rule-based, default on r5 | Use when the router resolves the console’s DNS requests. Matching destinations use AnyTLS. Unmatched traffic, including unmatched PSN services, follows the original route. Try this first if PSN sign-in or uploads fail. |
| **境外 IPv4 TCP 代理** · Overseas TCP | Try when UU handles DNS and video destinations never reach the router’s rule set. This routes other overseas IPv4 TCP connections through AnyTLS and may include PSN traffic. |
| **直连（跳过本插件）** · Direct | Skip this plugin for the console’s remaining TCP traffic while keeping UU active. |

UU’s existing address translations and identified game destinations take priority. UDP stays on UU or the original network path. Other devices follow the main plugin mode and existing access controls. These policies match destinations, so they cannot reliably distinguish apps or fix every ISP or UU NAT issue.

The plugin learns addresses from the main LAN neighbor table and DHCP leases. The background watcher checks for changes to rules and routes, then replaces its destination sets atomically. A minute-by-minute task can restart the watcher without restarting UU or updating subscriptions.

If UU is inactive for the device, video routing can continue. If UU has claimed the device but the plugin cannot read its address, rules or destinations, it prioritizes the game path. Video proxying may pause. Bring the console online and check UU and the plugin logs. Leave the firewall rules intact.

This behavior has been tested with the observed UU rules on `br0`. Other UU versions, guest networks and IPv6 may behave differently. AnyTLS transparent proxying here covers IPv4 TCP only.

<a name="health"></a>

## 6. Read the health panel

The router sends HTTPS requests through the active proxy to Google, YouTube and Telegram. The timing includes connection setup, TLS and the response. Google and YouTube use lightweight connectivity endpoints. Telegram uses GET in the modern probe and HEAD in the legacy curl fallback.

| Metric | How to read it |
| --- | --- |
| 最近 HTTPS 延迟 | Median time across successful targets in the latest round. Individual results appear below. |
| 中位延迟 / P95 延迟 | Median and 95th percentile of valid round times. P95 highlights slower rounds. |
| 延迟波动 | Mean absolute change between consecutive valid round times. Lower values generally indicate steadier performance. |
| 完整通过率 | Share of rounds in which all three targets passed. A round with two successes still counts as incomplete. |

| Status | Meaning |
| --- | --- |
| 等待采样 / 检测中 | Waiting for a sample or running a check, often after a server change. |
| 连接正常 | All three targets passed in the latest round. |
| 连接波动 | Some targets failed, or consecutive complete failures remain below the threshold. |
| 连接检测失败 | The failure threshold was reached or the local proxy listener is unavailable. |
| 数据过期 | The latest result is stale. Wait for a fresh sample. |

In **附加功能 → 健康检测设置**, choose a check interval of 30, 60 or 120 seconds, a per-target timeout of 6, 8 or 10 seconds and a threshold of 1–5 consecutive failed rounds. Defaults are **30 seconds, 10 seconds and 3 rounds**. Frequent checks use more traffic.

The panel keeps 20 rounds in RAM. A server change or service restart clears them. It samples at startup and continues while the management page is open. The panel itself never switches servers or restarts the service. [Automatic failover](#options) runs separately.

**Test each path independently.** An HTTPS pass says little about throughput, streaming quality, account login, a computer’s TUN or an active UU session. The [Android app’s entry TCP measurement](../android/README.en.md) only times the router’s connection to a server. It cannot verify authentication or reachability through that server.

In a previous test on one R7000, all three targets passed in 16 out of 16 rounds. The user also verified PS5 playback and UU gaming separately. Those results describe that setup and test period only.

<a name="options"></a>

## 7. Optional features in r5

Both features below start disabled on a fresh installation. They require a [source build](build.md) and are absent from the r3 release.

### Automatic failover

Available since r4. Save working AnyTLS servers first. Open **附加功能 → 自动故障切换设置**, enable **自动故障切换** and apply the settings. The background task checks once per minute even when the browser is closed.

| Setting | Behavior |
| --- | --- |
| 优先国家/地区 | `auto` follows the current server’s region label. You can specify a two-letter code such as `HK` or `JP`. The label comes from the server name or flag. Entry IP addresses can differ from exit locations. |
| 节点国家/地区映射 | Override ambiguous labels with one mapping per line, such as `1=HK`. Find the IDs under **AnyTLS 节点 ID 对照**. |
| 候选节点 ID | Leave blank to consider all saved AnyTLS servers, or enter up to 128 IDs separated by commas or newlines. KCP candidates are unsupported. Tests leave saved server details unchanged. |
| 线路连续失败次数 / 候选连续成功次数 | Set the number of consecutive failures before scanning and successes before recovery. Defaults are 3 and 2. |
| 切换冷却时间 | Limit repeated switches. The default is 120 seconds. |
| 候选检测超时 / 每轮检测预算 | Default to 5 seconds per target and 60 seconds per round. Allow at least `3 × per-target timeout + 8` seconds per round. |
| 直连保护 | On confirmed failure, withdraw this plugin’s forwarding and DNS rules while searching for a replacement. Traffic that can connect directly may then leave the network without the router proxy. |

After the failure threshold, the router tests the preferred region first. If that group has no usable server, it tries other regions. It favors lower HTTPS times among candidates that pass at least two of three certificate-verified site checks. Probes run in batches on isolated SOCKS ports. A large list can take several rounds. Untested servers remain pending.

If a candidate fails a repeat check, the next healthy candidate must complete its own recovery checks. The status card shows scan progress, the active server, direct fallback, recovery, cooldown and errors. Changing settings or manually selecting a server invalidates earlier results.

With **直连保护** enabled, direct access continues if all candidates fail. The router keeps looking for recovery without changing UU or a device’s TUN. Sites that require a proxy remain unavailable until a server recovers. Manually switching off the proxy prevents automatic reactivation.

### DNS ad filtering

Open **附加功能 → 域名广告过滤**, enable filtering and click **仅保存广告设置**. This reloads the filter rules without restarting the proxy or UU. Filtering pauses when the proxy is off or direct fallback is active.

- **Coverage.** The filter handles ordinary IPv4 DNS requests over UDP or TCP port 53 on the main LAN. It excludes both device lists, IPv6 and encrypted DNS.
- **Lists.** Add one complete ASCII domain per line under **额外屏蔽域名** or **放行域名**. Each list allows 256 entries and 8,192 bytes. Names are lowercased and include subdomains. Allow rules take priority. Omit URLs, IPs, wildcards, trailing dots, Hosts entries and Adblock Plus syntax.
- **Exceptions.** Protected domains include YouTube and Google media dependencies, PSN and UU. If a custom entry breaks another site, allow the affected domain or disable filtering.
- **Updates and privacy.** The small built-in list changes through manual upgrades. The plugin downloads no remote filter lists, creates no update schedule and keeps no device DNS query history.
- **Pending changes.** Existing DNS connections may continue through an unfiltered forwarder until they close. A client can reuse a socket indefinitely. Changes to either device list may also wait for older DNS mappings to expire. The module leaves other network connections intact, including during removal.

The status line shows whether filtering is off, active, waiting for connections to drain or in error, plus counts for blocked domains and excluded devices. Test an ad domain, an ordinary site, video playback, UU and the computer’s VPN separately.

**YouTube in-stream ads** can share domains with video content. Blocking all of `googlevideo.com` can break playback. See [the limits of DNS filtering](https://github.com/AdguardTeam/AdGuardHome#known-limitations).

For browser playback, desktop Chrome users can try [uBlock Origin Lite](https://chromewebstore.google.com/detail/ublock-origin-lite/ddkjiahejlhfcafbddmgiahcphecmpfh) with site access limited to `https://*.youtube.com/*` and the Optimal filtering mode. On Android, [install an extension in Firefox](https://support.mozilla.org/en-US/kb/find-and-install-add-ons-firefox-android) and try [uBlock Origin](https://addons.mozilla.org/en-US/android/addon/ublock-origin/) with its default lists. Results can change as sites evolve. These browser options do not cover the official YouTube apps on Android or PS5.

<a name="recovery"></a>

## 8. Troubleshoot and recover

| Symptom | First check |
| --- | --- |
| `Base archive SHA256 does not match` | Download the upstream v4.38.3 installer from Assets again. Keep the expected checksum intact. |
| `Destination already exists` | Pass an unused directory to `--dest`, then run the build command printed by the script. |
| Patch failure or an existing clone directory | Use a fresh checkout at the pinned commit. Apply each patch once. See the [build guide](build.md). |
| `An installed fancyss 4.38.3 is required` | You likely selected an update. Use the full package for a fresh installation. |
| `Unrecognized plugin`, leftover nodes or incomplete registration | Preserve the existing configuration and follow the upstream recovery or migration steps. |
| A binary fails to run, a helper is missing or space is low | Read the preflight log. Verify architecture, available space and the required Go toolchain for local builds. Resolve failures before installing. |
| Missing version label or health panel | Confirm that the enhanced installer finished successfully. Force-refresh the browser or sign in again. |
| A server works on a phone but fails on the router | Check the host, SNI, certificate option, required Hosts mappings and DNS reachability before proxy startup. |
| Subscription or YAML import fails | Check that the provider returns a URI list. For a YAML profile, [enter the server manually](#node). |
| TLS handshake or certificate errors | Verify router time, SNI, the server certificate and the provider’s instructions. Leave certificate checks enabled for trusted certificates. |
| A computer stopped using its local TUN and cannot use the router proxy | Remove its MAC from the bypass list and apply. |
| The router still proxies a VPN computer | Check the active interface, randomized MAC and selected list. |
| Games work but PS5 video fails | Check the UU list, VPN bypass list, console address, DNS policy and UU destination detection. Wait one rule-check interval and inspect the logs. |
| PS5 video works but games fail | Check console detection, the game selected in UU and the coexistence logs. Preserve the UU rules and avoid forcing all game traffic through the proxy. |
| Stale results or a reset pass rate | Reopen the admin page. A recent restart or server change clears the sample history. Wait for a new round. |

### Restore after a failed installation

The installer prints the exact backup path. The directory contains private settings. Keep it off GitHub and out of public logs.

| Installation type | Private directory |
| --- | --- |
| Fresh full installation | `/jffs/.r7000-full-backups/<run>/` |
| Update to an existing 4.38.3 installation | `/jffs/.r7000-backups/<run>/` |

1. If preflight failed, fix the reported issue first. If installation failed after a service change, the installer attempts to restore files and settings and **leaves the router proxy off**. Check the log for rollback errors.
2. For manual recovery, stop the proxy using the **enhanced plugin’s safe stop**. Follow `RESTORE.txt` in that specific backup directory to run `restore-files.sh`. This requires router administration and SSH experience. If unsure, retain the backup and a redacted log for diagnosis.
3. **Keep the restored legacy service stopped.** Its original startup and shutdown scripts can erase rules shared with UU. Avoid uninstalling UU, flushing the firewall or resetting the router during plugin recovery.

When reporting a problem, include the router model, firmware, enhancement version, routing mode, affected device list and relevant error text. Remove passwords, subscription tokens, real MAC addresses, private Hosts mappings and identifying information from screenshots.
