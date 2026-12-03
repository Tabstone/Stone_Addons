# Stone_Addons

[English](README.md) | 中文

这是一个 Home Assistant add-on 仓库，用于收口一些原本需要单独通过 Docker 或 docker-compose 部署的服务。

仓库中的 add-on 采用薄封装思路：尽量直接复用上游镜像和启动逻辑，只补 Home Assistant 所需的目录映射、配置注入、启动包装、文档、图标和版本同步。

这里维护的是 add-on wrapper。各项目的核心实现、商标、版权和发布产物仍归原始上游仓库或镜像维护者所有。

## 安装

1. 打开 Home Assistant。
2. 进入 **设置** -> **加载项** -> **加载项商店**。
3. 打开右上角菜单，选择 **仓库**。
4. 添加以下仓库地址：

```text
https://github.com/Tabstone/Stone_Addons
```

## Add-ons

| Add-on | 目录 | 说明 | 上游项目地址 | 上游镜像地址 |
| --- | --- | --- | --- | --- |
| TabS Cleaner | `tabs-cleaner/` | CleanMyMac 风格的 HAOS 存储仪表盘，提供安全自动清理和勾选式深度清理 | [Stone_Addons](https://github.com/Tabstone/Stone_Addons/tree/main/tabs-cleaner) | 基于 Home Assistant base image 构建 |
| TrendRadar | `trendradar/` | 趋势分析服务，提供 Web UI 与通知能力 | [sansan0/TrendRadar](https://github.com/sansan0/TrendRadar) | [wantcat/trendradar](https://hub.docker.com/r/wantcat/trendradar) |
| TrendRadar MCP | `trendradar-mcp/` | TrendRadar 的 MCP 服务，复用主 add-on 数据 | [sansan0/TrendRadar](https://github.com/sansan0/TrendRadar) | [wantcat/trendradar-mcp](https://hub.docker.com/r/wantcat/trendradar-mcp) |
| CLI Proxy API | `cli-proxy-api/` | CLI Proxy API 服务，保留配置与鉴权目录 | [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI) | [eceasy/cli-proxy-api](https://hub.docker.com/r/eceasy/cli-proxy-api) |
| CPA Manager Plus Full | `cpa-manager-plus-full/` | CPA Manager Plus 完整 Docker/Manager Server 模式，提供 SQLite 请求统计、模型价格和内置面板 | [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus) | [seakee/cpa-manager-plus](https://hub.docker.com/r/seakee/cpa-manager-plus) |
| CPA Manager Plus Panel | `cpa-manager-plus-panel/` | CPA Manager Plus 的 CPA panel 模式辅助 add-on，用于区分纯 CPA 自托管面板，不运行 Manager Server | [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus) | [seakee/cpa-manager-plus](https://hub.docker.com/r/seakee/cpa-manager-plus) |
| atvloadly | `atvloadly/` | Apple TV IPA 侧载与自动刷新服务，保留配对和签名数据 | [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly) | [ghcr.io/bitxeno/atvloadly](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly) |
| drpy-node | `drpy-node/` | drpyS Node.js 服务，保留配置、订阅、源文件和缓存目录 | [hjdhnx/drpy-node](https://github.com/hjdhnx/drpy-node) | [ghcr.io/hjdhnx/drpy-node](https://github.com/users/hjdhnx/packages/container/package/drpy-node) |
| Microsoft Rewards Script | `microsoft-rewards-script/` | Microsoft Rewards 自动任务脚本，后台 cron 运行并保留配置与浏览器会话 | [TheNetsky/Microsoft-Rewards-Script](https://github.com/TheNetsky/Microsoft-Rewards-Script) | [ghcr.io/thenetsky/microsoft-rewards-script](https://github.com/TheNetsky/Microsoft-Rewards-Script/pkgs/container/microsoft-rewards-script) |
| TVBox Auxiliary | `tvbox-auxiliary/` | TVBox JSON 格式化与自动聚合辅助服务，持久化 Json 数据目录 | [nuu987/tvbox-auxiliary](https://github.com/nuu987/tvbox-auxiliary) | [ghcr.io/nuu987/tvbox-auxiliary](https://github.com/nuu987/tvbox-auxiliary/pkgs/container/tvbox-auxiliary) |
| Mihomo | `mihomo/` | Mihomo 核心，保留配置目录并映射宿主网络能力 | [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo) | [metacubex/mihomo](https://hub.docker.com/r/metacubex/mihomo) |
| MetaCubeXD | `metacubexd/` | Mihomo 的 Web UI | [MetaCubeX/metacubexd](https://github.com/MetaCubeX/metacubexd) | [ghcr.io/metacubex/metacubexd](https://github.com/MetaCubeX/metacubexd/pkgs/container/metacubexd) |
| Sub2API | `sub2api/` | Sub2API 独立网关封装，依赖外部 PostgreSQL 与 Redis | [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api) | [weishaw/sub2api](https://hub.docker.com/r/weishaw/sub2api) |
| WorkBuddy Manager | `workbuddy-manager/` | 腾讯 CodeBuddy 账号池管理与 OpenAI 兼容网关控制台，持久化 SQLite 数据 | [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager) | [ghcr.io/ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager) |
| Magpie | `magpie/` | 面向其他机器上编码 Agent 的模型网关与 Web 管理界面 | [yetone/magpie](https://github.com/yetone/magpie) | [ghcr.io/yetone/magpie](https://github.com/yetone/magpie/pkgs/container/magpie) |
| Side Impactor | `sideimpactor/` | 基于 WebUSB 的浏览器端 IPA 签名与安装页面，内置仅允许 Apple 域名的 WISP 中继 | [lbr77/SideImpactor](https://github.com/lbr77/SideImpactor) | [ghcr.io/tabstone/stone_addons-sideimpactor](https://github.com/Tabstone/Stone_Addons/pkgs/container/stone_addons-sideimpactor) |
| SideRelay | `siderelay/` | iPhone 与 iPad 应用签名、安装和自动续签门户，持久化数据与密钥 | [arkemys-consulting/SideRelay](https://github.com/arkemys-consulting/SideRelay) | [ghcr.io/tabstone/stone_addons-siderelay](https://github.com/Tabstone/Stone_Addons/pkgs/container/stone_addons-siderelay) |

## 维护方式

- 每个 add-on 都尽量跟随上游镜像版本，不重写上游业务逻辑。
- TabS Cleaner 在本仓库内构建，并通过 `.github/workflows/tabs-cleaner-image.yml` 发布到 GHCR，构建架构以它的 `config.yaml` 为准。
- Side Impactor 从上游 commit 构建，SideRelay 从上游 Docker release 归档封装；二者均由各自的 add-on 镜像工作流发布为 GHCR 预构建镜像。
- 仓库级 GitHub Actions 会检查上游镜像标签、release 与 commit，并自动同步对应的 add-on 元数据与 `CHANGELOG.md`。
- 同步 PR 会等待元数据校验和受影响的 add-on 镜像构建通过，再自动执行 squash merge。
- SideImpactor 跟踪上游 commit，使用基于日期的包装版本；SideRelay 跟踪 `docker-v*` release，使用“上游版本-包装序号”的版本格式。
- 同步 workflow 生成 changelog 时会优先补充上游 release 或 tag 链接；如果上游没有发布说明，则降级写入上游项目地址和镜像地址。
- 具体的使用方式、持久化目录、端口和配置项说明，请查看各 add-on 目录下的 `DOCS.md`。
