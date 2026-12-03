# Changelog

## 2.12.2-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.2](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.2](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.2).
- Upstream changelog summary:
  - **请求日志可按账号筛选**：绑定多个账号时，不必再在列表里肉眼找某个号的记录。
  - 筛选区新增「账号」下拉，可只看某一个账号的请求（例如排查它被打了多少次 429、
  - 什么时候打的），也可选「未采集」只看本该有账号却还没回填的记录——被 IP 拦截、
  - 鉴权失败这类本来就没有账号的请求不会混进来；「未采集」不限时间范围，比页面顶部
  - 只看最近几分钟的账号回填提示能看到更早的积压。重名账号在下拉里会附带显示账号
  - ID 的前 8 位以作区分。下拉只列出默认分组的账号（请求日志的账号本身也只来自


## 2.12.1-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.1](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.1](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.1).
- Upstream changelog summary:
  - **账号列表的排序记住了**：换排序方式、切升降序后，刷新或重开浏览器都保持最后的选择；「清除筛选」会一并复位回默认。偏好存在浏览器本地，不同浏览器各记各的。
  - **国际版账号 `/v1/models` 可能返回空列表（#502）**：global 模型目录探测的
  - `/v3/config` 主路仍用默认桌面单段 UA，被上游 400 后只剩企业端点补缺，模型少的
  - 账号直接空列表；现在该路也强制三段式 CLI UA（与 `fetchV3Models`、面板模型中心
  - 一致）。需要配套上游更新。
  - **积分收支折线图的量级差看不出来（#500）**：折线视图原先用左右双 Y 轴各自缩放，


## 2.12.0-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.0](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.0](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.0).
- Upstream changelog summary:
  - **请求日志区分「首帧」与「首字」**：新增首帧延迟（上游开始回话的时刻），
  - 与原有的首字延迟（第一个正文 token）并列显示。两者相差很大时，说明时间花在
  - 上游排队或模型思考上，而不是生成慢。
  - **账号页每页条数可选**：20 / 25 / 50 / 100，选择记在浏览器本地，刷新后保留。
  - **账号预警补齐详情**：每条预警现在带账号备注、触发的具体任务、HTTP 状态码与
  - 翻译后的错误说明；主页与账号页只在有「当前暂停」或未确认的新预警时显示顶栏。


## 2.11.23-2

- Persist upstream account credentials, gateway configuration, and state under `/config/workbuddy2api` so recreating or updating the add-on does not discard them.
- Translate the `WB_TRUST_PROXY` option to the upstream-required `1`/`0` values.
- Document the equivalent Docker Compose configuration and repository-prefixed Home Assistant data paths.

## 2.11.23-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.11.23](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.11.23](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.11.23).
- Upstream changelog summary:
  - **Docker 部署起不来：容器反复重启，日志里只有一行 `su-exec: not found`**。
  - 2.11.22 的镜像漏装了两个启动时必需的工具，容器启动几毫秒后即以状态码 127
  - 退出，`restart: unless-stopped` 下无限重启、面板打不开。拉取新镜像并重建
  - 容器即可：
  - > 临时绕过：如果挂载目录属主已经是 `10001:10001`，可以在 `.env` 里设
  - > `WB_FIX_OWNERSHIP=0`，面板能先起来。
