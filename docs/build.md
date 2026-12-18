# R7000 AnyTLS 插件本地构建 · Build the R7000 AnyTLS plugin

[返回项目首页 · Project home](../README.md) · [来源与许可 · Third-party notices](../THIRD_PARTY_NOTICES.md)

在电脑上构建 **r5**，目标设备为网件 R7000，运行 Koolshare Merlin `380.70_0-X7.9.1` 和 Linux `2.6.36.4`。构建过程不会连接路由器。先完成第 1–4 步，再按设备现状选择第 5 步中的一种打包方式。

Build **r5** on your computer for a NETGEAR R7000 running Koolshare Merlin `380.70_0-X7.9.1` and Linux `2.6.36.4`. The build never connects to the router. Complete steps 1–4, then choose one package in step 5.

| 设备状态 · Router setup | 构建目标 · Package | 输出文件 · Output |
| --- | --- | --- |
| 已安装匹配的 Fancyss 4.38.3 · Matching Fancyss 4.38.3 installed | 增量包 · Update `4.38.3-r7000.5` | `build/r7000-update-generic/shadowsocks.tar.gz` |
| 首次安装或更新上述版本 · Fresh install or update of that same base | 完整包 · Full installer `4.38.3-r7000.5-full.2` | `build/r7000-full-generic/shadowsocks.tar.gz` |

两个产物和上游原版包都叫 `shadowsocks.tar.gz`。上传前核对**目录**，`downloads/` 中的原版包只用于构建。其他插件版本请先按上游说明迁移。

All three archives share the name `shadowsocks.tar.gz`. **Check the directory** before uploading. The original archive in `downloads/` is a build input. If you have another plugin version, follow its upstream migration instructions first.

## 1. 准备工具链 · Set up the toolchain

使用 macOS、Linux 或 Windows 上的 WSL2。准备 Python 3.8+、Git、`patch`、curl 和 **Go 1.23.12**。运行测试建议使用 Python 3.9+，界面测试另需 Node.js。已有仓库时直接在仓库根目录打开终端，跳过前两行。

Use macOS, Linux or WSL2 on Windows. Install Python 3.8+, Git, `patch`, curl and **Go 1.23.12**. Use Python 3.9+ for the test suite and Node.js for the UI test. If you already have a clone, open a terminal at its root and skip the first two lines.

```sh
git clone https://github.com/hjh006/r7000-anytls-proxy.git
cd r7000-anytls-proxy
python3 --version
git --version
patch --version
curl --version
GOTOOLCHAIN=local go version
```

最后一行应显示 `go1.23.12`。项目为旧内核固定了工具链。需要切换时，从 [Go 下载存档](https://go.dev/dl/)取得适合电脑的版本，调整当前终端的 `PATH` 后复查。后续命令都从仓库根目录执行，遇到错误先停下排查。

The last command should report `go1.23.12`. This project pins the toolchain for the [older Linux kernel](https://go.dev/doc/go1.23#linux). If needed, get the host toolchain from the [Go archives](https://go.dev/dl/), update `PATH` in this terminal and check again. Run each block below from the repository root. Stop if a command fails.

## 2. 下载原版插件和 CA 证书包 · Download the base plugin and CA bundle

从 [Fancyss 4.38.3 发布页](https://github.com/cary-sas/v2ray_bin/releases/tag/v4.38.3)选择 **Assets → shadowsocks.tar.gz**。自动生成的源码压缩包不适用。HTTPS 证书校验使用 [curl 发布的 Mozilla CA 证书包](https://curl.se/docs/caextract.html)，请保留原始文件头和许可说明。

Use **Assets → shadowsocks.tar.gz** from the [Fancyss 4.38.3 release](https://github.com/cary-sas/v2ray_bin/releases/tag/v4.38.3). The generated source archives will fail verification. Keep the original header and license notice in [curl’s Mozilla CA bundle](https://curl.se/docs/caextract.html), which the plugin uses for HTTPS verification.

```sh
mkdir -p downloads
curl -fL https://github.com/cary-sas/v2ray_bin/releases/download/v4.38.3/shadowsocks.tar.gz \
  -o downloads/shadowsocks.tar.gz
curl -fL https://curl.se/ca/cacert.pem -o downloads/cacert.pem
```

下载失败可从上方页面手动下载到相同路径，保留 TLS 校验。第 4 步会强制检查原版包的 SHA-256。CA 可用官方最新版，[provenance.json](../provenance.json) 中的 CA 哈希只对应当时的快照。

If a download fails, save the files manually from the pages above to the same paths and keep TLS verification enabled. Step 4 enforces the following SHA-256 for the base archive. You can use the current CA bundle. Its hash in [provenance.json](../provenance.json) identifies an earlier snapshot.

```text
05a30314c8c6d8f33ae9c027b42927e9d17e6e648c75ac7b419282fe5c1c2adf
```

## 3. 交叉编译四个 ARM 程序 · Cross-compile the four ARM binaries

### AnyTLS 客户端 · AnyTLS client

插件 r5 沿用 `anytls/0.0.13-r7000.3` 客户端。按固定提交应用一次补丁。若已有 `build-client/anytls`，请先确认其版本和补丁状态，或在全新仓库中构建，保留旧工作目录。

Plugin r5 uses the `anytls/0.0.13-r7000.3` client. Apply the patch once to the pinned commit. If `build-client/anytls` already exists, verify its revision and patches or start from a fresh project clone to preserve your work.

```sh
(
  set -e
  mkdir -p build-client
  git clone https://github.com/cary-sas/anytls-go-add-nat.git build-client/anytls
  git -C build-client/anytls checkout 1a08fcf52fa56c0c1531a76839cd81cd1757dd4c
  git -C build-client/anytls apply ../../patches/anytls-r7000.3.patch
  cp client/overlay/cmd/client/reuse_test.go build-client/anytls/cmd/client/
  cd build-client/anytls
  GOTOOLCHAIN=local CGO_ENABLED=0 GOOS=linux GOARCH=arm GOARM=5 go build \
    -trimpath -buildvcs=true \
    -ldflags='-s -w -X anytls/util.ProgramVersionName=anytls/0.0.13-r7000.3' \
    -o ../anytls-client-linux-armv5-r7000.3 ./cmd/client
)
```

### 路由器工具 · Router utilities

三个工具独立安装，保留系统原有工具。`ss-flock` 提供文件锁、临时文件和权限检查，`ss-https-probe` 验证 HTTPS 证书，`ss-tcp-probe` 只读核对出口路径并测量三次 TCP 建连。无法排除代理截获时，它返回 `path_unverified`，不显示延迟值。

These utilities leave the firmware’s tools intact. `ss-flock` handles locks, temporary files and permission checks. `ss-https-probe` verifies HTTPS certificates. `ss-tcp-probe` checks the outbound path without changing rules and times three TCP connections. If it cannot rule out proxy interception, it returns `path_unverified` and withholds the latency.

```sh
(
  set -e
  mkdir -p build-tools
  cd runtime-tools
  export GOTOOLCHAIN=local CGO_ENABLED=0 GOOS=linux GOARCH=arm GOARM=5
  for tool in ss-flock ss-https-probe ss-tcp-probe
  do
    go build -trimpath -ldflags='-s -w' \
      -o "../build-tools/${tool}-linux-armv5" "./cmd/${tool}"
  done
)
```

## 4. 准备工作目录 · Prepare the build tree

脚本校验并解压原版包，试应用补丁后再正式应用，最后合并仓库中的新增文件、CA 证书和四个 ARM 程序。输入须为普通文件。脚本只在本地操作，不执行输入的二进制程序。

The script checks and extracts the base archive, runs a patch dry run, applies the patch, then copies the project files, CA bundle and four ARM binaries into place. Supply regular files. This step works offline and never executes the input binaries.

```sh
python3 scripts/prepare.py \
  --base downloads/shadowsocks.tar.gz \
  --anytls-binary build-client/anytls-client-linux-armv5-r7000.3 \
  --flock-binary build-tools/ss-flock-linux-armv5 \
  --https-probe-binary build-tools/ss-https-probe-linux-armv5 \
  --tcp-probe-binary build-tools/ss-tcp-probe-linux-armv5 \
  --ca-bundle downloads/cacert.pem
```

若 `build/` 已存在，脚本会停止。可在命令末尾追加 `--dest build/retry`，指定尚不存在的目录。后续打包、测试与产物路径中的 `build/` 都相应改为 `build/retry/`。

If `build/` already exists, the script stops. Append `--dest build/retry` to select a new directory. Replace `build/` with `build/retry/` in the remaining build commands, tests and output paths.

## 5. 选择安装包 · Choose a package

### A. 已有 4.38.3，构建增量包 · Update an existing 4.38.3 installation

增量包包含 25 个运行文件，启动脚本会在路由器重启后重建测速所需的内存状态。已包含入口 TCP 测速组件，无需另装 `latency.tar.gz`。

The update contains 25 runtime files. Its startup script restores the in-memory state for latency checks after a reboot. The TCP probe is included, so you can skip the separate `latency.tar.gz` add-on.

```sh
python3 build/r7000-enhanced/build-enhancement.py
```

**增量包 · Update** — `build/r7000-update-generic/shadowsocks.tar.gz`

### B. 首次安装，构建完整包 · Build the full installer for a fresh setup

完整包会自动构建并嵌入同版增量包，可直接从第 4 步进入此处。下列两个旧版发布附件仅提供许可材料。打包脚本会重新生成对应的产物目录，请把要保留的旧包另存。

The full installer rebuilds and embeds the matching update, so you can come straight here from step 4. The two older release assets below supply license materials only. The builders recreate their output directories. Save any previous packages you need elsewhere first.

```sh
(
  set -e
  mkdir -p downloads/full-notices
  cp LICENSE THIRD_PARTY_NOTICES.md licenses/Go-LICENSE.txt downloads/full-notices/
  curl -fL https://github.com/hjh006/r7000-anytls-proxy/releases/download/v4.38.3-r7000.3/MPL-2.0.txt \
    -o downloads/full-notices/MPL-2.0.txt
  curl -fL https://github.com/hjh006/r7000-anytls-proxy/releases/download/v4.38.3-r7000.3/third-party-licenses.tar.gz \
    -o downloads/full-notices/third-party-licenses.tar.gz
  python3 build/r7000-enhanced/build-full.py --notices downloads/full-notices
)
```

**完整包 · Full installer** — `build/r7000-full-generic/shadowsocks.tar.gz`

首次安装后，代理、自动故障切换、广告过滤、规则和订阅自动更新均关闭。请自行配置节点、设备名单和必要的 Hosts 或 DNS。已有匹配版本的设备会转入增量更新流程。

Fresh installs leave the proxy, failover, ad filtering and automatic rule and subscription updates off. Supply your own nodes, device lists and any required Hosts or DNS settings. A matching installation takes the update path.

## 6. 核验产物并运行测试 · Verify the archive and run tests

核对打包日志中的 `package`、`sha256` 和 `personal_settings`。通用包应显示 `false`。构建完整包时先输出增量包记录，再输出完整包记录。把目标文件的校验结果与对应记录比对。

Check `package`, `sha256` and `personal_settings` in the build output. The generic packages should report `false`. A full build prints the update record first, then the full installer record. Compare the checksum of the archive you plan to upload with its own record.

```sh
shasum -a 256 build/r7000-update-generic/shadowsocks.tar.gz
```

完整包请改用 `build/r7000-full-generic/shadowsocks.tar.gz`。Linux 也可用 `sha256sum`。构建机上的可选测试如下。

For a full install, substitute `build/r7000-full-generic/shadowsocks.tar.gz`. On Linux you can also use `sha256sum`. Run these optional checks on the build host.

```sh
(
  set -e
  python3 -m unittest discover -s tests -p 'test_*.py'
  (cd runtime-tools && GOTOOLCHAIN=local go test ./...)
  (cd build-client/anytls && GOTOOLCHAIN=local go test ./...)
  cd build/r7000-enhanced
  python3 -m unittest discover -s tests -p 'test_*.py'
  python3 -m unittest discover -s shadowsocks/tests -p 'test_*.py'
  node tests/ss-health.test.js
)
```

如需检查客户端并发问题，在支持 Go 竞态检测的电脑上运行下列命令。首次安装流程已在模拟文件系统和 DBus 中验证，尚未在独立的空白 R7000 上实测。安装与分流验收见[项目首页](../README.md)。

For additional concurrency checks, run the following on a host that supports the Go race detector. Fresh installs have been tested with a simulated filesystem and DBus. A clean install on a separate R7000 still needs hardware verification. See [project home](../README.md) for installation and routing checks.

```sh
(cd build-client/anytls && GOTOOLCHAIN=local go test -race ./cmd/client ./proxy/session)
```

## 源码与分发边界 · Source layout and redistribution

| 路径 · Path | 内容 · Contents |
| --- | --- |
| [plugin/overlay/](../plugin/overlay/) | 脚本、安装器、界面资源与测试 · Scripts, installers, UI assets and tests |
| [patches/](../patches/) | Fancyss 4.38.3 和 AnyTLS 补丁 · Patches for Fancyss 4.38.3 and AnyTLS |
| [client/overlay/](../client/overlay/) | 客户端连接复用测试 · Client connection reuse tests |
| [runtime-tools/](../runtime-tools/) | 三个 Go 工具及测试，仅依赖标准库 · Three Go utilities and tests using only the standard library |
| [scripts/prepare.py](../scripts/prepare.py) | 校验输入，准备工作目录 · Input checks and build tree preparation |
| [tests/](../tests/) | 构建与安装测试 · Build and installer tests |
| [provenance.json](../provenance.json) | 上游版本、工具链与历史发布校验值 · Upstream versions, toolchain and historical release checksums |

[MIT 许可](../LICENSE)仅覆盖本项目可授权的原创内容。请将重建的上游源码、二进制和安装包留在本地，未经授权不得公开分发。详见[第三方来源与许可](../THIRD_PARTY_NOTICES.md)。打包脚本会清除归档中的本机用户名、属主 ID、时间戳和扩展元数据。提交前仍须排除订阅、密码、真实 MAC、私有 Hosts、设备日志和未脱敏截图。

The [MIT license](../LICENSE) covers this project’s original contributions only. Keep reconstructed upstream sources, binaries and packages local unless you have permission to redistribute them. See [third-party notices](../THIRD_PARTY_NOTICES.md). The builders clear local usernames, owner IDs, timestamps and extended archive metadata. Keep subscriptions, passwords, device MAC addresses, private Hosts entries, logs and unredacted screenshots out of commits.
