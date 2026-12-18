# R7000 AnyTLS for Android · 自用路由线路

[简体中文](README.md) · **English** · [Router plugin and installation guide](../README.md)

Switch AnyTLS servers on your NETGEAR R7000, check connectivity and adjust routing per device from your Android phone. The router runs the proxy. The app manages it without routing phone traffic or creating a VPN.

[Download the Android 1.4.0 APK](https://github.com/hjh006/r7000-anytls-proxy/releases/download/android-v1.4.0/router-control-1.4.0.apk) · [Source and SHA256SUMS](https://github.com/hjh006/r7000-anytls-proxy/releases/tag/android-v1.4.0) · [Release details and test coverage](release.json)

## Check your router before installing

You need **Android 8.0 or later** and a **NETGEAR R7000** running the enhanced plugin on Koolshare Merlin `380.70_0-X7.9.1`. Other firmware and plugin interfaces are untested.

| Installed on your router | What you can do |
| --- | --- |
| No enhanced plugin yet | Follow the [router installation guide](../docs/guide.en.md#install) and add your own AnyTLS servers first. Install the APK on your phone. |
| Enhanced r3 | View and switch saved servers and check HTTPS connectivity through the current server. |
| Enhanced r5 built from current source | Also manage device routing, automatic failover and ad filtering. This build includes the TCP latency probe. |
| Compatible earlier r5 without the TCP probe | For latency measurements, download [`latency.tar.gz`](https://github.com/hjh006/r7000-anytls-proxy/releases/download/android-v1.4.0/latency.tar.gz) and upload it under **软件中心 → 离线安装** (Software Center → Offline Install). Keep the filename unchanged. This add-on cannot install the plugin or upgrade r3. |

Check downloads against `SHA256SUMS` on the same release page. Version 1.4.0 uses the same signing certificate as the earlier public release, so you can update in place. The source archive includes the app, router overlay, patches and runtime tools. It excludes private working directories.

## Connect and switch servers

1. Connect your phone to a network that can reach the router's admin page, typically your home Wi-Fi. Install the APK and sign in with your own router address and credentials. HTTP requires a literal IPv4 address on the LAN. HTTPS uses the system's certificate checks. The APK includes no router address, account or servers.
2. Expand a country or region to see saved servers. Flags and counts reflect the names of your servers. Verify the actual exit location separately. Cards use two columns by default and one on small screens or with larger text.
3. To compare connection times, tap **测延迟** (Measure latency) beside a group. The router tests one server at a time while the phone shows progress and results. The app never starts a batch in the background. It warns you if the router has an older plugin or an HTTPS-only probe.
4. Tap **切换** (Switch) on the server you want and confirm. If the proxy is on, wait for the router to apply the change and run a fresh HTTPS check. If it is off, the router saves your selection and leaves the proxy off. Refresh before retrying if the result is unclear.
5. To add, edit or remove servers, open **直连 / 代理 · 插件控制 → 打开原插件完整面板** (Plugin controls → Open full plugin panel). The native server list lets you select saved entries.

The phone encrypts the login session locally and disables app backups. Server configuration stays in memory. Signing in to the router on another device may invalidate the session. Sign in again if needed. Keep admin credentials, private settings and any screenshots showing them out of the repository.

## Manage the plugin

Open **直连 / 代理 · 插件控制** (Direct / Proxy · Plugin controls) on the home screen. The app uses the capabilities reported by r5 to determine which groups you can save.

| Native controls | Available settings |
| --- | --- |
| Direct and proxy modes | Turn the router proxy on or off. Choose an existing mode such as gfwlist, mainland China bypass or global proxy. |
| Devices and UU | Bypass the proxy for devices with their own VPN. Set the UU coexistence MAC list, how to route other TCP traffic (rules, overseas proxy or direct) and the check interval. |
| Access control | Change the default host policy or the policy and ports of existing IP rules. Add or remove rules in the full panel. |
| Automatic failover | Set region preference, candidate IDs, region mappings, failure and recovery thresholds, cooldown, timeouts, probe budget and direct fallback. Check current status. |
| Ad filtering | Toggle filtering, edit blocked and allowed domains, apply changes live and check whether the filter is running or draining connections. |
| Connections and health checks | Configure idle connections, handshake, ALPN, TLS fingerprint, Hosts mappings and the HTTPS check interval, timeout and failure threshold. |
| Server address resolution | Select a DNS preset or custom upstream resolvers for server addresses. |

### When traffic goes direct

- **Global direct mode** turns the router proxy off. Automatic failover leaves it off.
- **Direct fallback** lets traffic go direct after a confirmed failure while the router looks for a working server.
- **Direct mode for a UU device** bypasses this plugin and keeps UU running. The AnyTLS proxy handles supported IPv4 TCP traffic only.

### Save and restore settings

Before saving, the app reads the current configuration again and submits only the groups you edited. If a browser or background task changed the current server or the same settings group, the app asks you to refresh. Other settings, unedited bypass lists, server entries and automatic update settings for subscriptions and rules stay unchanged.

The app tells you if saving may briefly reload services. Ad filtering uses `ss_adblock.sh` to apply changes live. Other settings use `ss_config.sh`, which can briefly reload the proxy and plugin DNS. The app leaves UU processes alone and never calls internal failover commands.

The proxy and ad filtering toggles wait for the router to confirm their runtime state. If the firmware is still applying a change, refresh when prompted. The app avoids automatic retries and reloads server and status information when you return home. Reading back the saved values confirms the settings. Test proxy connectivity and gaming separately.

**打开原插件完整面板** (Open full plugin panel) opens the router's original interface for other DNS options, rules, logs and maintenance. It keeps the plugin's own save behavior, so avoid simultaneous edits on multiple clients. Import grants access only to the selected file through Android's system picker. Restoring a backup can overwrite settings and reload services. Export reads the plugin's designated backup endpoint and opens the system save dialog. Backups may include passwords and device details. Store them privately.

## Read latency and health results

| Indicator | What the router measures | How to use it |
| --- | --- | --- |
| **入口 TCP** on each server card | Time to establish a TCP connection from the router to that server's entry point | Compare connection setup times. This check skips authentication and cannot tell you whether the proxy exit works or how fast downloads will be. |
| **HTTPS** on the home screen | The firmware's HTTPS health check through the active server | Check reachability of the test sites. The app reads the status every 30 seconds in the foreground and pauses polling in the background. |

Each job allows 25 seconds for address resolution, path checks and three TCP connection attempts of up to five seconds each. The app shows the median (0–5000 ms) only when all three succeed and the router can confirm that a transparent proxy did not intercept the connections. Otherwise an unverified path shows **路径待确认** (Path unverified) without a latency value.

The router tests one server at a time with its existing resolver and Hosts mappings. Tests leave the active server, proxy switch, resolver, Hosts, UU, bypass rules, DNS and firewall unchanged. The probe cleans up its own temporary state when it finishes. Results in RAM contain the server ID, job ID, status, elapsed time and sample timestamp. They exclude the server address and password.

The app accepts only results matching the current job and server. A change to the entry point, Hosts mappings or resolver settings invalidates cached results. After five minutes, the app stops highlighting results in green and prompts you to retest.

Tap **停止测速** (Stop testing) to request cancellation and clear the remaining queue. The app confirms completion only after reading the router's final status. If the phone disconnects, completed results stay visible and polling resumes when connectivity returns. Unconfirmed results remain pending instead of being marked as server timeouts.

## Router latency add-on

The standalone package installs four runtime files (measurement script, launcher, TCP probe and capability descriptor) and initializes state in RAM. It leaves the existing plugin installation, running services, server entries and network settings intact.

<details>
<summary>Request protocol and standalone package build</summary>

This firmware dispatches tasks by script name alone. The app uploads a request containing only the job and server IDs to an authenticated endpoint backed by RAM. Once the upload is confirmed, the app invokes a fixed script name. It keeps parameters out of the command line and DBus. The router validates and atomically claims each request. The result must match both IDs.

Version 1.4.0 requires `method=router_tcp`, `target=entry` and `transport=ram_mailbox_v1` in both the capability descriptor and the result. The app rejects legacy HTTPS readings as TCP measurements. The terminal state `path_unverified` cannot include a successful latency value. Optional sample details do not affect these checks.

Follow the [router build guide](../docs/build.md) to run `scripts/prepare.py` first. Run the command below from the repository root. If you used `--dest`, replace `build` with that destination.

```sh
python3 scripts/build_latency_addon.py --prepared-plugin build/r7000-enhanced
```

The build requires `r7000-client/dist/ss-tcp-probe-linux-armv5` under the same destination. By default, it writes `outputs/r7000-latency/latency.tar.gz` and a SHA-256 checksum file. The archive includes the four runtime files, installer, checksum manifest and license materials. It excludes upstream binaries and user settings.

</details>

## Build the APK from source

Run the following commands from the repository root on macOS or Linux. You need Python 3, JDK 17 or later and a local Android SDK. The defaults are SDK Platform `android-36.1` and Build Tools `36.1.0`. The script uses no Gradle and downloads no dependencies.

```sh
python3 android/build.py
```

The build checks `--sdk`, `ANDROID_SDK_ROOT` and `ANDROID_HOME` in that order. It falls back to `~/Library/Android/sdk` on macOS or `~/Android/Sdk` on Linux. For the JDK, it checks `JAVA_HOME` first, then uses `java_home` on macOS or looks for `javac` on the Linux `PATH`.

```sh
python3 android/build.py --sdk "$ANDROID_SDK_ROOT" \
  --platform android-36.1 --build-tools 36.1.0 \
  --signing-dir "$HOME/.local/share/router-control/signing" \
  --output /tmp/router-control-local.apk
```

The default outputs are `android/build/router-control-<version>.apk` and its `.apk.sha256` file. Git ignores the build cache and artifacts in `android/build/`.

### Keep your signing identity for updates

Set the signing directory with `--signing-dir` or `ROUTER_ANDROID_SIGNING_DIR`. It must sit outside the checkout and cannot contain it. The default on macOS is `~/Library/Application Support/RouterControl/signing`. On Linux it is `$XDG_DATA_HOME/router-control/signing`, falling back to `~/.local/share/router-control/signing`. The directory uses mode `0700` and the key and random password files use `0600`. The password stays out of the command line and logs.

Keep `router-control.p12` and `signing-password` together. You need the same signing identity for future updates. A fresh local build generates a different identity and cannot replace the public APK in place. Uninstalling it clears the local login session. Never share or commit your signing directory.

## Run local tests

The JVM tests use synthetic settings and loopback addresses only. They never connect to a real router or proxy server. They cover allowed settings fields, validation, Base64 encoding, stale edits, minimal per-group submissions, the dedicated ad filtering save path and legacy server controls. Supply the JAR for Maven artifact `org.json:json:20240303` separately. The script verifies its SHA-256 without downloading or copying the file.

```sh
python3 android/test.py --json-jar /path/to/json-20240303.jar
```

The expected SHA-256 for the JAR is

```text
3cf6cd6892e32e2b4c1c39e0f52f5248a2f5b37646fdfbb79a66b46b618414ed
```

## What was tested in 1.4.0

**Local build.** All 568 JVM checks passed (86 original API, 185 settings API, 125 settings validation, 22 legacy phone TCP/Hosts, 17 region grouping and 133 router latency API). Coverage included the new TCP protocol, rejection of legacy HTTPS results, unverified paths without a latency value, the 0–5000 ms range, job matching and avoiding retries after uncertain submissions. APK build and v2/v3 signature checks passed with the same certificate as the public 1.1.0 release. These checks did not exercise a phone, a live network path or active UU game traffic.

**R7000.** With the standalone add-on installed, three runs on the active Hong Kong server gave 25, 20 and 24 ms. Two other saved Hong Kong servers measured 26 and 37 ms. Each reading was the median of three successful connections with read-only path checks before and after sampling. The active server stayed selected. The router confirmed cancellation for the matching job and left no probe process running. All 682 plugin settings, firewall rules apart from counters, policy rules, the main routing table and five key processes matched the original snapshot.

**OPPO phone.** The in-place update matched the local APK's SHA-256. Hong Kong server cards showed 26 and 23 ms, then 25 and 24 ms in the last run. Each run started a fresh queue and the router acknowledged every stop request. All 625 compared fields, including resolver, Hosts, UU and bypass settings, matched the preceding router snapshot. Firewall rules apart from counters, policy rules, the main routing table and five key processes also matched. The legacy web probe's cached results and target fields changed and were excluded from the comparison. The test kept the active server, phone network and display settings unchanged. It did not cover active UU game traffic or every saved server. The temporary test helper was removed. The app remained on the TCP results screen with a separate HTTPS health indicator.

<details>
<summary>Earlier versions and test limits (1.1.0 through 1.3.0)</summary>

### 1.1.0

All 125 local checks passed (86 API, 22 TCP/Hosts and 17 region grouping), along with v2/v3 APK signature verification. A live server switch and switch back included 23 state comparisons covering UU processes, the order of firewall rules outside the plugin, bypass priority, DNS, Hosts, automatic updates, routing mode and server definitions. These tests predated the settings added in 1.2.0.

Testing covered that session only. There was no active UU game traffic, and the results cannot establish long-term stability or game performance. The layout supported landscape and larger text, but screenshots covered portrait only.

### 1.2.0

All 435 synthetic and loopback checks passed (86 original API, 185 settings API, 125 settings validation, 22 TCP/Hosts and 17 region grouping). APK build and v2/v3 signature verification passed with the 1.1.0 signing identity. Requests supported the legacy firmware's CGI and distinguished saved values from asynchronous runtime confirmation.

An OPPO phone was used to sign in, switch servers and back, toggle direct and proxy modes, save and clear the ad filter allowlist, and toggle filtering. The alternate and restored servers each returned fresh, matching HTTPS health results. All 682 plugin settings matched the original values, and 10 configuration and runtime checks passed. Filtering, proxy and automatic failover returned to their original states. Portrait, landscape and 1.4× font scaling were checked before restoring the phone's display settings.

Testing excluded active UU game traffic and a full round trip through the system import and export picker. Complete before-and-after process ID and firewall snapshots were unavailable. Version 1.2.0 had no GitHub release.

### 1.2.1

The phone's TCP connection timeout increased from two to five seconds. The DNS timeout remained two seconds. All 22 loopback checks and the APK signature check passed. The in-place update on the OPPO phone matched the local APK's SHA-256. TCP timeouts still appeared in the app. The test submitted no router configuration and left UU, bypass and phone network settings unchanged. Version 1.2.1 had no GitHub release.

### 1.3.0

All 555 JVM checks passed, including 120 new router latency API checks, along with 19 measurement script tests and six standalone install and rollback tests. Existing update, full installation and package build checks passed. The new file list and offline package build were verified separately. The APK passed v2/v3 signature checks and was installed over the previous version on the OPPO phone.

The router reported 615 ms for a matching job on the active server. Phone cards showed 582 and 572 ms, then 599 ms in a repeat check. The router acknowledged cancellation and completed results stayed visible. All 682 settings matched the original values, including the current server, proxy switch and mode, resolver, Hosts, UU and bypass rules. Testing did not cover active UU game traffic or every saved server. These readings measured HTTPS requests. Version 1.4.0 measures TCP connection setup separately. Version 1.3.0 had no GitHub release.

</details>

## License

Original code is covered by the repository's [MIT license](../LICENSE). See [third-party notices](../THIRD_PARTY_NOTICES.md) for other components.
