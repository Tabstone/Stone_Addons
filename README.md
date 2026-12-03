# Stone_Addons

English | [中文](README_CN.md)

A Home Assistant add-on repository for services that are usually deployed with Docker or docker-compose.

This repository follows a thin-wrapper approach: each add-on reuses the upstream image and runtime behavior as much as possible, then adds the Home Assistant-specific directory mappings, option injection, startup wrapper, documentation, icons, and version synchronization.

The add-on wrappers in this repository are maintained here. The core applications, trademarks, copyrights, and release artifacts belong to their upstream projects and image maintainers.

## Installation

1. Open Home Assistant.
2. Go to **Settings** -> **Add-ons** -> **Add-on Store**.
3. Open the top-right menu and choose **Repositories**.
4. Add this repository URL:

```text
https://github.com/Tabstone/Stone_Addons
```

## Add-ons

| Add-on | Directory | Description | Upstream project | Upstream image |
| --- | --- | --- | --- | --- |
| TabS Cleaner | `tabs-cleaner/` | CleanMyMac-style HAOS storage dashboard with safe and deep cleanup workflows | [Stone_Addons](https://github.com/Tabstone/Stone_Addons/tree/main/tabs-cleaner) | Built from Home Assistant base image |
| TrendRadar | `trendradar/` | Trend analysis service with Web UI and notification support | [sansan0/TrendRadar](https://github.com/sansan0/TrendRadar) | [wantcat/trendradar](https://hub.docker.com/r/wantcat/trendradar) |
| TrendRadar MCP | `trendradar-mcp/` | MCP service for TrendRadar, sharing the main add-on data | [sansan0/TrendRadar](https://github.com/sansan0/TrendRadar) | [wantcat/trendradar-mcp](https://hub.docker.com/r/wantcat/trendradar-mcp) |
| CLI Proxy API | `cli-proxy-api/` | CLI Proxy API service with persistent config and auth directories | [router-for-me/CLIProxyAPI](https://github.com/router-for-me/CLIProxyAPI) | [eceasy/cli-proxy-api](https://hub.docker.com/r/eceasy/cli-proxy-api) |
| CPA Manager Plus Full | `cpa-manager-plus-full/` | Full CPA Manager Plus Docker/Manager Server mode with SQLite analytics, model prices, and hosted panel | [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus) | [seakee/cpa-manager-plus](https://hub.docker.com/r/seakee/cpa-manager-plus) |
| CPA Manager Plus Panel | `cpa-manager-plus-panel/` | CPA Manager Plus panel helper add-on for standalone CPA panel hosting without Manager Server analytics | [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus) | [seakee/cpa-manager-plus](https://hub.docker.com/r/seakee/cpa-manager-plus) |
| atvloadly | `atvloadly/` | Apple TV IPA sideloading and refresh service with persistent pairing and signing data | [bitxeno/atvloadly](https://github.com/bitxeno/atvloadly) | [ghcr.io/bitxeno/atvloadly](https://github.com/bitxeno/atvloadly/pkgs/container/atvloadly) |
| drpy-node | `drpy-node/` | drpyS Node.js service with persistent config, subscriptions, source files, and cache | [hjdhnx/drpy-node](https://github.com/hjdhnx/drpy-node) | [ghcr.io/hjdhnx/drpy-node](https://github.com/users/hjdhnx/packages/container/package/drpy-node) |
| Microsoft Rewards Script | `microsoft-rewards-script/` | Microsoft Rewards automation script running on cron with persistent config and browser sessions | [TheNetsky/Microsoft-Rewards-Script](https://github.com/TheNetsky/Microsoft-Rewards-Script) | [ghcr.io/thenetsky/microsoft-rewards-script](https://github.com/TheNetsky/Microsoft-Rewards-Script/pkgs/container/microsoft-rewards-script) |
| TVBox Auxiliary | `tvbox-auxiliary/` | TVBox JSON formatter and automation helper with persistent Json data | [nuu987/tvbox-auxiliary](https://github.com/nuu987/tvbox-auxiliary) | [ghcr.io/nuu987/tvbox-auxiliary](https://github.com/nuu987/tvbox-auxiliary/pkgs/container/tvbox-auxiliary) |
| Mihomo | `mihomo/` | Mihomo core with persistent config directory and host networking capabilities | [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo) | [metacubex/mihomo](https://hub.docker.com/r/metacubex/mihomo) |
| MetaCubeXD | `metacubexd/` | Web UI for Mihomo | [MetaCubeX/metacubexd](https://github.com/MetaCubeX/metacubexd) | [ghcr.io/metacubex/metacubexd](https://github.com/MetaCubeX/metacubexd/pkgs/container/metacubexd) |
| Sub2API | `sub2api/` | Standalone Sub2API gateway wrapper using external PostgreSQL and Redis services | [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api) | [weishaw/sub2api](https://hub.docker.com/r/weishaw/sub2api) |
| WorkBuddy Manager | `workbuddy-manager/` | CodeBuddy account pool manager and OpenAI-compatible gateway console with persistent SQLite data | [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager) | [ghcr.io/ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager) |
| Magpie | `magpie/` | Model gateway and web console for configuring coding agents on other machines | [yetone/magpie](https://github.com/yetone/magpie) | [ghcr.io/yetone/magpie](https://github.com/yetone/magpie/pkgs/container/magpie) |
| Side Impactor | `sideimpactor/` | Browser-based IPA signing and installation over WebUSB with a private Apple-only WISP relay | [lbr77/SideImpactor](https://github.com/lbr77/SideImpactor) | [ghcr.io/tabstone/stone_addons-sideimpactor](https://github.com/Tabstone/Stone_Addons/pkgs/container/stone_addons-sideimpactor) |
| SideRelay | `siderelay/` | iPhone and iPad app signing, installation, and auto-refresh portal with persistent data and secrets | [arkemys-consulting/SideRelay](https://github.com/arkemys-consulting/SideRelay) | [ghcr.io/tabstone/stone_addons-siderelay](https://github.com/Tabstone/Stone_Addons/pkgs/container/stone_addons-siderelay) |

## Maintenance

- Each add-on follows its upstream image version where possible and avoids rewriting upstream business logic.
- TabS Cleaner is built in this repository and published to GHCR by `.github/workflows/tabs-cleaner-image.yml` for the architectures declared in its `config.yaml`.
- Side Impactor is built from its upstream commit; SideRelay is wrapped from its upstream Docker release archive. Both are published as prebuilt GHCR images by their add-on image workflows.
- The repository-level GitHub Actions workflow checks upstream image tags, releases, and commits, then updates the relevant add-on metadata and `CHANGELOG.md`.
- Sync pull requests wait for metadata validation and any affected add-on image builds before they are squash-merged automatically.
- SideImpactor tracks upstream commits with date-based wrapper versions, while SideRelay tracks `docker-v*` releases with upstream-version-prefixed wrapper versions.
- Changelog entries generated by the sync workflow now try to include upstream release or tag links. When upstream release notes are unavailable, the entry falls back to the upstream project and image links.
- For usage details, persistent directories, ports, and options, see each add-on's `DOCS.md`.
