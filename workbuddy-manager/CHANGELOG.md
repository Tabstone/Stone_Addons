# Changelog

## 2.19.4-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.19.4](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.19.4](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.19.4).
- Upstream changelog summary:
  - **计划任务启动**。修复 Windows 安装版的开学季和夜猫任务找不到 `python3` 的问题。安装版会使用自带的 Python。完整 Compose 部署也能正确找到脚本和账号目录。
  - **签到记录**。国内版和国际版分别显示自动签到汇总。签到成功后即使查询余额失败，也能看到这两步各自的结果。账号页会识别配套网关确认的今日签到，避免重复签到。
  - **修改计划后遗漏账号**。保存时间或间隔后，正在等待的账号按本批计划继续。当日重启后可接续未开始的账号。关闭任务会取消剩余排期，已发出的请求不会自动重发。
  - **临期积分优先与保底积分**。默认组可用面板查到的余额更新配套网关。修复耗时超过五分钟的签到批次中，前几个账号失去临期优先、已补充积分的账号仍被旧余额挡住的问题。排序明细最长有效 24 小时，到账情况以实际查账为准。
  - **Linux 新装**。中英文快速安装命令现在会下载并校验完整正式包，避免只下载脚本后提示「发布包里没有 upstream/」。
  - 请同时更新面板和配套网关。Windows 安装版请用新版安装器覆盖安装，再启动网关。使用容器时，请保留共享账号目录和网关状态文件所在的整个数据目录。升级后可以在账号页查一次积分，让网关取得当前余额。

## 2.19.3-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.19.3](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.19.3](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.19.3).
- Upstream changelog summary:
  - **账号级保留积分**。修复开启保留后，余额充足的账号仍可能全部返回 503 的问题。国内版和国际版均可识别新版账单。冻结积分只扣一次，模型专属积分与通用积分分开核算。付费请求仍须满足通用余额高于保留值。
  - **按额度排队**。修复账号页能查到积分，排队却全部显示「余额未知」的问题。现在可查看本轮未核实的原因和账号数。查询期间遇到重新登录、余额到期或账单不一致时，不根据旧结果切换账号状态。
  - **手动冷却**。设置了冷却时间的账号会显示「冷却中」和剩余时间，仍可查看积分。到期清理会保留后来延长的冷却和其他限流或停用状态。
  - **渠道校验失败**。当服务端明确拒绝本次调用时，面板和网关会停止该请求，区分渠道校验、内容审核和其他请求拒绝。修复流式回复中途被拒绝时仍显示完成、账号误入冷却的问题。遇到渠道校验提示，请使用官方支持的客户端。
  - **积分明细**。在电脑或手机的账号页点击余额，查看通用可用、已冻结、套餐、加量包及模型专属等已核实金额，以及查询时间和最近一笔到期时间。展开明细不会再次查分。
  - **请求日志**。保留积分拦截会显示发生在面板还是网关，区分余额不足、账单无法核实、等待超时和并发占用。旧记录缺少依据时保留未知状态。

## 2.18.0-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.18.0](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.18.0](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.18.0).
- Upstream changelog summary:
  - **请一起更新面板和 workbuddy2api**。升级前请备份数据库、账号目录和配置。Windows 用户可覆盖安装，Docker 用户请拉取两份新镜像并重建容器。
  - 新增的接单人数限制默认关闭。原来已启用「单账号接单」的用户无需改动设置。
  - **固定接单人数**。在「设置 → 上游配置 → 并发与熔断」可指定每个版本固定接单的账号数。例如填 2，国内版和国际版各最多固定 2 个。手动停用或移除成员后，网关等在途请求结束再补位。限流、需重登和受限的账号仍占名额。定时任务不受影响。
  - **复制脱敏诊断**。在请求日志中可复制状态码、耗时、错误类别和已知的等待秒数，方便反馈 503 和 429。诊断不包含账号标识、密钥、模型名、IP 或请求原文。
  - **猫猫旅行**。修复已领养的猫处于空闲状态时，任务仍显示「无法确认旅行状态，已跳过」的问题。记录会标出哪一步未完成。遇到未开放的地点、次数已用完或无法确认状态时，仍会跳过。只有确认领奖成功才累计积分。
  - **反复要求重登**。服务端明确提示访问令牌已过期时，即使本地显示还没到期，网关也会在下次使用前尝试为原账号续期。原请求不会自动重发。已撤销、拒绝续期或明确受限的账号仍需按提示处理。

## 2.15.0-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.15.0](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.15.0](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.15.0).
- Upstream changelog summary:
  - **请同时更新面板和 workbuddy2api**。Docker 用户请更新两份镜像并重建容器，Windows 用户请用新版安装包覆盖安装。有多个上游实例时请逐个更新。升级前请备份账号目录、配置和面板数据。
  - **个人积分直接使用新版汇总接口**。需要时再查付费与免费套餐的到期明细。企业账号查询企业额度。接口不支持、回执缺项或套餐对不上时会提示查询失败，保留积分保护会暂停放行，不再切回旧接口重试。
  - **活动脚本需要同步更新**。旧脚本和失效的镜像缓存不会再执行。已配置的线路无法沿用时，脚本会跳过该账号。旅行任务只处理已在官方服务开通并完成领养的国内版个人账号，不再自动同意协议或领养。
  - 手动运行完整任务前需要明确确认，单次运行不会开启定时计划。已停用的分组不执行计划。校园活动脚本请改用启用中的账号文件，已停用单独传入 `--token` 的方式。
  - **关闭国际版时保留原始归属**。国际账号显示「版本不可用」，暂停接单、探测、续期和活动。恢复后沿用原有的手动停用与冷却记录。请通过服务配置指定请求地址，账号 `domain` 只填写域名。
  - Linux 面板新建的账号文件默认权限调整为 `0640`，不再允许其他用户读取。请确认共享目录支持文件锁，面板和上游最好使用同一服务用户。已有账号文件保留原权限。

## 2.13.2-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.13.2](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.13.2](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.13.2).
- Upstream changelog summary:
  - **请同步更新上游**。Docker 用户请同时更新管理端和 workbuddy2api，使用全套 Compose 时拉取两份镜像并重建容器。若旧版保存的线路仍未生效，请确认上游挂载了正确的配置文件，再重启一次上游容器。
  - **自管上游与 OpenRC**。从旧版升级时仍会先运行旧更新脚本。自行维护上游的用户请在旧更新器的环境中设置 `WB_SYNC_UPSTREAM=0`，选择「仅更新管理端」，再按原部署方式更新上游。若日志确认新版文件已就位，仅最后一步提示 `systemctl 返回 127`，请在宿主机执行 `rc-service workbuddy-manager...
  - **手机上的线路设置**。重新排版了添加和编辑线路的弹窗。权重可直接输入或用加减按钮调整，停用时会提示对已绑定账号的影响。窄屏上可以直接看到线路操作和每个模型的完整价目。
  - **代理密码**。编辑和批量导入线路时，换成无需认证的地址会清除原来的凭据。仅在地址中明确保留 `***` 时沿用已保存的密码。输入地址后移开焦点，面板会遮住密码。
  - **代理线路**。修复 Docker 单独挂载 `config.json` 时，保存线路后上游仍读旧配置、绑定账号持续报 503 的问题。检测到单文件挂载且具备权限时，面板会合并连续改动并重启上游。挂载整个配置目录时继续自动热加载。无法自动处理时，面板会提示如何操作。
  - **线路开关与分配**。新建线路时设置的权重和启用状态现在会保留。停用的线路不参与自动选择，明确绑定到它的请求会失败。自动分配只选择当前分组中未停用、未绑定的账号，保留已有绑定和直连选择。独立签到和余额查询工具也能读取带权重的线路。

## 2.12.13-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.13](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.13](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.13).
- Upstream changelog summary:
  - **字符串 `stop` 参数兼容与不可重试参数错误快速返回（#577）**：OpenAI 兼容客户端把 `stop` 传成单个字符串时，网关会自动转成数组发给上游，空字符串会被忽略；上游明确返回 `retry_policy.retry=false` 的参数错误时，直接返回 400 并保留上游原文，不再轮转整个账号池后报 503。
  - **官方下载源：** 本项目只在 `ithtelab/workbuddy-manager` 发布。其他来源的 fork / 镜像未获授权、没有本项目签名，无法按官方校验链确认完整性；不要为安装第三方包关闭签名或摘要校验。

## 2.12.12-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.12](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.12](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.12).
- Upstream changelog summary:
  - **媒体生成 token 用量重复计算**：上游只返回 `input_tokens` 与 `total_tokens` 时，输出 token 按 `total - input` 计算，不再把输入 token 重复计入密钥总额度和每日额度。
  - **视频任务后台对账轮转**：每轮按上次对账时间轮流取未结算任务与占槽，长期处于排队中的任务不再占住每轮名额，后续已完成的任务能够及时结算。
  - **工具搜索接口错误码兼容**：`/v1/tools/search` 对非法 JSON 与非对象 JSON 仍返回 `error.code = "invalid_body"`，保持原有客户端兼容性。
  - **官方下载源：** 本项目只在 `ithtelab/workbuddy-manager` 发布。其他来源的 fork / 镜像未获授权、没有本项目签名，无法按官方校验链确认完整性；不要为安装第三方包关闭签名或摘要校验。

## 2.12.10-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.10](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.10](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.10).
- Upstream changelog summary:
  - **国际版每日签到**：国际版（workbuddy.ai）账号现在和国内版一样支持单账号签到、全部签到、添加账号后自动签到，以及面板 / 上游的每日定时签到。签到接口为 `POST /v2/billing/meter/daily-checkin`，每次成功可获得 25 积分；国际版仍不支持猫猫旅行、开学季、夜猫与活动补偿。
  - **国际版账号自动初始化与 14017 冷却自愈**：新导入或登录的国际版账号会自动完成地区检测、注册激活与一次性 trial 领取；后台定期巡检因 14017（试用未激活）冷却的国际版账号并自动重试，成功后清理冷却。设置 `WB_GLOBAL_AUTO_INIT=0` 可关闭自动检测与后台巡检，手动初始化入口仍然可用。
  - **WorkBuddy 桌面端账号切换**：账号管理页新增桌面端切换按钮，可把账号池中的账号写入本机 WorkBuddy 桌面端登录态并尝试自动重载，也支持切回切换前的原账号。默认关闭；Docker 部署需按 `.env.example` 配置...
  - **国际版签到的设备指纹一致性**：国际版签到统一使用与抓包成套的 `5.12.5` 客户端版本、Chrome 与 Electron 运行时段，不再出现旧版本号搭配新内核的混搭。账号未配置真实 `X-Device-Token` 时，签到会自动携带与聊天、查积分相同的稳定设备标识，不再出现「聊天有设备、签到没设备」的割裂状态。
  - **批量签到改为逐号错峰**：手动与定时的「全部签到」不再一次并发多个账号，默认相邻两个真实请求随机间隔 `5–15` 秒，可用 `WB_CHECKIN_DELAY_MIN_SECONDS` / `WB_CHECKIN_DELAY_MAX_SECONDS` 调整（仅测试建议设为 `0`）。批量请求的前端等待上限同步延长到 30 分钟。
  - **批量签到跳过已禁用或失效的账号**：系统禁用、手动停用、登录态失效或令牌过期的账号不再发送签到请求，也不会计入成功/失败分母；单账号签到同样会明确提示原因。批量结果会单独统计跳过的不可用账号。

## 2.12.9-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.9](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.9](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.9).
- Upstream changelog summary:
  - **批量管理账号（#553）**：账号管理页新增勾选功能，管理员可以勾选多个账号后一键批量停用、批量启用或批量删除；批量操作逐个账号执行，部分失败时会列出失败项，不会因为一个账号出错而中断整批。
  - **「需重登」更容易误报、恢复后不消失（#546）**：积分查询返回 401 时，若账号令牌在本地已经过有效期，不再把这种尚未续期导致的预期失败算成「登录态被上游作废」（此时列表会如实显示「已过期」）。「刷新...
  - **Docker 编排下请求日志的账号列一直为空（#548）**：`docker-compose.full.yml` 默认不挂 `docker.sock`，账号回填读不到上游日志，诊断提示还建议改 `WB2API_MODE=native` / `systemd`（容器部署里做不到）。现在 `docker-compose.full.yml` 与...
  - **更新失败后界面不再误报「上游已更新」（#526）**：从源码更新上游时，若容器重建失败、被跳过或没能换成新容器，界面会继续提示「随包上游与本机不一致」，而不是显示已同步；按提示的原因处理完重试即可，重试时会重新构建容器。
  - **低配机的更新提示更准（#526）**：构建前除了看可用内存与磁盘余量，还会看当前磁盘的 IO 等待占比。内存不紧张、磁盘却已经被读写占满的机器（1.7G 内存 / 普通云盘上的常见情形）现在也会收到提醒，建议改到低峰期执行或改用镜像模式更新。
  - **升级后浏览器仍命中 304 旧 HTML、旧 chunk 404 白屏（#554）**：HTML 的 ETag 之前按 `mtime+size` 生成，发布包 mtime 归零且每次升级 HTML 字节数相同，新旧 ETag 完全一样；现在改用内容哈希，并去掉不可信的 1970 `Last-Modified`，内容变化必定拿到新页面。

## 2.12.8-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.8](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.8](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.8).
- Upstream changelog summary:
  - **调用日志的账号列一直为空（#542，PR #543）**：用仅限国内版的密钥调用不带前缀的模型时，账号现在可以正常回填。国内版和国际版有同名模型时，优先匹配明确标注版本的请求。重复读取同一条「未选出账号」日志也不会再把相邻请求误标为无账号。
  - **工具调用后续分片的空 id 覆盖有效 call_id（#547）**：流式工具调用首片已有有效 id/name 时，后续空 id 分片不会再把 call_id 清空；首片缺失或空白 id 会补成 `call_wb_…`，缺失 type 补 `function`，首片无 name 时允许后续分片补上工具名。面板 Responses...
  - **双容器部署的数据库报错提示（#538）**：使用 `docker-compose.full.yml` 时，两个容器需要共享宿主机目录，不能改用命名卷。若仍报 `disk I/O error`，启动提示会说明如何检查挂载、备份数据并迁移到本地盘。
  - **官方下载源：** 本项目只在 `ithtelab/workbuddy-manager` 发布。其他来源的 fork / 镜像未获授权、没有本项目签名，无法按官方校验链确认完整性；不要为安装第三方包关闭签名或摘要校验。

## 2.12.7-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.7](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.7](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.7).
- Upstream changelog summary:
  - **裸模型名跨域负载均衡（PR #536）**：新增「设置 → 上游 → 并发与熔断 → 跨域负载均衡」，支持 `off`（默认，裸模型名只走国内版）/ `merge`（国内与国际同名模型合池按权重均衡）/ `cn_first`（国内优先，国内全忙或冷却时溢出国际版）。显式 `cn:` / `global:` 前缀或 API...
  - **国际版积分只显示 100（#535）**：上一版过滤资源点包时只认复数 `credits`，但国际版 Bonus Pack 的单位是单数 `credit`，导致 27 个奖励包被全部丢弃。现在面板与上游同时接受 `credit` / `credits`，仍排除 `point` 资源点包。
  - **systemd 模式账号回填恒为空（#539）**：`journalctl -o short-iso-precise` 实际输出带主机名字段，旧正则匹配不上；现在兼容带/不带主机名两种格式。若 unit 把 stdout/stderr 重定向到文件，systemd 模式也会优先读取该文件，不再只依赖 journal。诊断提示里的环境变量改为...
  - **权限正确仍报数据库 disk I/O error（#538）**：部分文件系统（SMB/NFS、部分虚拟化盘）不支持 SQLite WAL，`PRAGMA journal_mode=WAL` 会直接失败。现在自动降级为 DELETE journal 模式继续启动，并在错误说明里提示改用本地盘或命名卷。
  - **官方下载源：** 本项目只在 `ithtelab/workbuddy-manager` 发布。其他来源的 fork / 镜像未获授权、没有本项目签名，无法按官方校验链确认完整性；不要为安装第三方包关闭签名或摘要校验。

## 2.12.6-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.6](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.6](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.6).
- Upstream changelog summary:
  - **按 key 查询用量明细（#531）**：新增 `GET /api/keys/{id}/usage`，直接返回单把密钥的额度、已用与剩余（`remaining_credit` / `remaining_tokens` / `daily_remaining_tokens`），不必再拉全量密钥列表；`GET /api/logs` 支持 `from` /...
  - **资源点包被算进积分余额（#534）**：账单里的「Buddy AI体验版资源点包」（`CapacityUnit=point`，15000）被当作对话积分累加，面板余额比实际多 15000。现在只统计 `CapacityUnit=credits` 的套餐（字段缺失按 credits 兼容），到期列表也同步过滤。
  - **`socks5://` 被当成 `socks5h://` 远端解析 DNS（#503）**：线路上填 `socks5://` 时，网关之前把域名交给 SOCKS5 代理解析，代理远端 DNS 不可用时 curl 能通、网关却失败。现在 `socks5://` 在本机解析目标 IP 后再交给代理，`socks5h://` 才远端解析；TLS 的...
  - **可关闭稳定设备头做 A/B（#516）**：上游配置新增 `upstream.device_headers`（默认 `hub`；设为 `off` 时不再注入 `X-Machine-ID` / `X-Session-ID`，也可用 `WB2A_DEVICE_HEADERS=off`），用于排查设备头是否与上游批量作废相关。
  - **官方下载源：** 本项目只在 `ithtelab/workbuddy-manager` 发布。其他来源的 fork / 镜像未获授权、没有本项目签名，无法按官方校验链确认完整性；不要为安装第三方包关闭签名或摘要校验。

## 2.12.5-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.5](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.5](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.5).
- Upstream changelog summary:
  - **账号备注显示到仪表盘、用量与日志（#528）**：仪表盘卡片、按账号 / 账号+模型用量表、调用日志的账号列与筛选下拉，都会在昵称后显示账号备注；没有备注时显式显示「无备注」，不再需要回账号页对照。
  - **不支持的内容类型不再轮完整池（#530）**：客户端发来 `input_audio` 等上游不支持的内容 part 时，11101 错误此前会被当成可换号重试，整池轮完后对外返回 503「没有可用账号」。现在首遇即返回 400 并透传上游原文，不换号、不罚号。
  - **Anthropic / Responses 协议补齐（#527）**：`tool_result.is_error` 会带 `[tool error]` 标记；interleaved thinking 的 content block 不再重叠、signature 不再累积；`content_filter` 映射为 `refusal` /...
  - **长期未活动账号的弱提示（#523）**：账号超过 7 天没有成功对话时，在账号行显示「长期未活动」提示，并引导用「刷新积分」验证登录态；只做提示，不自动禁用、不额外发请求。
  - **低配机器更新的资源提示（#526）**：更新器在内存或磁盘余量偏低时明确警告源码构建可能打满磁盘 IO，并建议低峰执行或改用镜像模式；README 补充「部署 1C1G、源码更新建议 2C2G + SSD」。
  - **官方下载源：** 本项目只在 `ithtelab/workbuddy-manager` 发布。其他来源的 fork / 镜像未获授权、没有本项目签名，无法按官方校验链确认完整性；不要为安装第三方包关闭签名或摘要校验。

## 2.12.4-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.4](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.4](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.4).
- Upstream changelog summary:
  - **请求日志账号回填在并发下配错、无可用账号的行永远显示「未回填」（#521）**：多条请求前后脚结束时，旧逻辑只按模型与耗时就近匹配，可能把 A 的账号填给 B，被挤掉的那行则一直空着；现在优先按 completion tokens 对号。池里没有可用账号、请求根本没发出去的 503，日志行账号列是 `-`，这类行不再计入「超过 60...
  - **HTML 页面的条件请求未完全按 304 处理（#520 补充）**：`If-None-Match: *` 这种通配写法此前仍会返回 200 正文，现在与普通 ETag 一样返回 304，浏览器/代理缓存命中更省流量。
  - **计费请求的设备标识与对话请求不一致（#514）**：账单上报此前没有带上账号固定的 `X-Machine-ID` / `X-Session-ID`，与对话请求用的不是同一套设备指纹；现在两者一致，减少上游把同一账号的请求判成异常设备。
  - **同账号并发刷新导致整条登录失效（#515）**：refreshToken 是一次性轮换的，同一账号多个刷新来源同时打上游时，后到的必然撞 `12153 invalid_grant: refresh token revoked`，整条链作废只能重新登录。现在同一账号的刷新串行合并，并支持双进程部署下从磁盘采纳已被另一端换新的...
  - **systemd 独立 journal namespace 下读不到上游日志（#516）**：unit 的 drop-in 配了 `LogNamespace=` 时，日志不在默认 namespace，旧的 `journalctl -u` 查询永远为空，账号回填与任务日志静默失效。现在会先用 `systemctl show -p...
  - **混元等模型反复声明「有提示词注入」（#522）**：上游服务端注入的身份指令被模型复述进 assistant 回复或思维链后，会随历史回流出站，下一轮又被当成用户要求，形成反复掐架。现在出站时清洗 assistant 正文与思维链里的注入身份句及 `<model_identity>` 标签，换成中性表述；system / user...

## 2.12.3-1

- Sync upstream image [ghcr.io/ithtelab/workbuddy-manager:2.12.3](https://github.com/ithtelab/workbuddy-manager/pkgs/container/workbuddy-manager).
- Upstream project: [ithtelab/workbuddy-manager](https://github.com/ithtelab/workbuddy-manager).
- Upstream release: [v2.12.3](https://github.com/ithtelab/workbuddy-manager/releases/tag/v2.12.3).
- Upstream changelog summary:
  - **每日任务面板按版本显示（#511）**：切到国际版时，只显示国际版适用的「活跃上报」与「自动保活」，不再把签到 / 猫猫旅行 / 开学季 / 夜猫这些国内版任务摆出来；国内版视图保持原样。两个版本共用上游的活跃上报与保活排程，具体账号由上游按版本过滤。
  - **分组密钥可能路由到组外账号（#510）**：给账号分组单独配置本地账号目录、但复用默认上游地址时，绑定该分组的密钥之前会落到默认池账号上，分组隔离失效。现在这类分组由面板按自己的账号目录选号，组内无可用账号时直接报错，绝不回退组外账号；模型列表、积分与在线状态也按本组统计。这类分组走面板直连腾讯的路径，上游的自定义提示词、指纹脱敏与 gzip...
  - **非 Docker 部署的后台巡检不再反复探测 docker（#509）**：native / systemd 模式下不再定时拉起 `docker info`，Windows 上可避免每 30 秒加载约 43 MB 的 docker.exe；Docker 部署行为不变。
  - **「只保留面板」不再关闭上游活跃上报（#513）**：此前这个按钮会把上游签到和活跃上报一起关掉，但面板没有等价的活跃上报任务——国际版每天约 30 积分、国内版连登兑换 / 抽奖 / 礼包会静默中断。现在只关闭上游签到；如果活跃上报已被旧版本关闭，面板顶部会给出醒目提示，建议在下方重新开启。
  - **官方下载源：** 本项目只在 `ithtelab/workbuddy-manager` 发布。其他来源的 fork / 镜像未获授权、没有本项目签名，无法按官方校验链确认完整性；不要为安装第三方包关闭签名或摘要校验。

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
