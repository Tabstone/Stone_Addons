# Changelog

## 0.2.35-1

- Sync upstream image [weishaw/sub2api:0.2.35](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.35](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.35).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 渠道状态页新增 24 小时可用率展示与排序记忆，修正批量生图按张计费与 Gemini 3.6–3.8 Flash 标准定价，并修复多协议转换、账号分组校验及后台导出等问题。
  - 渠道状态监控：支持展示 24 小时滚动可用率，并记忆卡片排序偏好
  - 同步 Gemini 3.6 / 3.7 / 3.8 Flash 官方标准定价（含 Priority 1.8× 倍率与显式缓存存储单价）
  - 优化后台用户列表按最近使用时间排序的查询性能，避免扫描全量用量日志
  - 修复批量生图误按 Token 单价计费、未执行分组与渠道模型限制，以及截断多字节消息破坏 UTF-8 导致任务卡死的问题

## 0.2.34-1

- Sync upstream image [weishaw/sub2api:0.2.34](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.34](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.34).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 优化网关无可用账号错误分类、OpenAI WebSocket 调度切号与风控 `invalid_prompt` 留证策略，并修复多协议兼容转换、Gemini 生图计费去重及运维告警静默等问题。
  - OpenAI 账号连通性测试保留 API Key 已映射生图模型、修复透传模式下模型改写，并支持搜索与自定义输入测试模型
  - 运维告警邮件级别与事件列表补充展示优先级说明，降低常规审计放行与请求取消等运行日志噪音
  - 修复渠道模型限制误报 503 及非限流模型冷却（如模型不存在、套餐受限、临时不可调度）被误判为 429 的问题
  - 修复 OpenAI WebSocket 传统调度未按传输协议过滤、协议不匹配误清 HTTP 粘性绑定、首轮拨号失败未切号及空闲连接持有请求上下文的问题

## 0.2.33-1

- Sync upstream image [weishaw/sub2api:0.2.33](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.33](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.33).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 统一非生图上游安全拒绝的自动封号策略并补齐模型层拒答识别，新增 Gemini 原生联网搜索按次计费、多域名密码重置白名单与 Chat `reasoning_details` 透传 Claude 签名思考块，并修复流式断流切号、多协议转换与计费等多项问题。
  - 上游安全拒绝统一封号策略：非生图 OpenAI 安全拒绝统一纳入自动封号计次（生图安全拒绝保持仅留证），补齐 OpenAI 模型层 `refusal` 与 Claude / Bedrock 护栏分类识别
  - Gemini 联网搜索按次计费：支持按分组配置 Gemini 3+ 原生文本请求的 Google Search（`webSearchQueries`）查询单价并叠加计费
  - 多域名密码重置白名单：新增 `frontend_url_allowlist` 配置与系统设置，按校验后的请求来源域名生成密码重置邮件链接
  - Chat 透传 Claude 签名思考块：`/v1/chat/completions` 转发至 Anthropic 时通过 `reasoning_details` 往返携带签名 `thinking` / `redacted_thinking` 块，签名失效自动剥离重试

## 0.2.32-1

- Sync upstream image [weishaw/sub2api:0.2.32](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.32](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.32).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 Claude Opus 5.6 / Sonnet 5.6 模型与定价支持（含 Bedrock 全球推理配置），支持组合分组无可用账号时自定义错误响应，并补齐 Kimi、智谱与 MiniMax 模型目录及兜底计费。
  - Claude 5.6 模型支持：新增 Claude Opus 5.6 与 Sonnet 5.6 模型、定价（含 1M 上下文、adaptive thinking、`output_config.effort` 与 Opus Fast 2× 倍率）、Bedrock 全球推理配置及前端模型预设
  - 组合分组选号失败自定义错误：支持在错误透传规则中通过关键词 `composite_no_available_accounts`，按平台改写组合分组无可用账号时的 503 状态码与提示文案
  - 补齐 Kimi（K3.1 Pro / K3 / K2.7 Code 等）、智谱（GLM-4.5V / 4.6V / 5.3-FlashX / 5.4 等）与 MiniMax（M4 / M4-Highspeed）模型列表与兜底定价
  - 适配 MiniMax 国内站（`api.minimax.cn`）新版 M Plan 额度查询与已用百分比解析，默认上游白名单补充 `api.minimax.cn`

## 0.2.31-1

- Sync upstream image [weishaw/sub2api:0.2.31](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.31](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.31).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增进程级零依赖蓝绿热升级与无损重载，支持 Gemini Nano Banana 3（含 8K 定价与 Interactions API），并补齐 OpenAI / Claude Safeguard 同口径风控审计与 OpenAI API Key `video_read` 中继。
  - 进程级蓝绿热升级与无损重载：Unix 平台内置 Supervisor + Socket FD 继承，零外部代理依赖支持热更新/热重启与 `SIGUSR2` / `systemd reload` 平滑排空长连接，新增优雅停机与热重载超时等配置项
  - Gemini Nano Banana 3 与 Interactions API：新增 `POST /v1beta/interactions` 代理；内置 `gemini-nano-banana-3` 默认定价与 SVG/多层图片产出计数；分组图片定价新增 8K 档位
  - 上游风控审计与 Claude Safeguard 治理：统一识别 OpenAI 安全拒绝与 Claude / Bedrock Safeguard 并留存脱敏 Prompt 与上游拦截详情，支持同口径会话屏蔽与风控页筛选
  - OpenAI API Key `video_read` 中继与动态预检：API Key 账号支持账号级显式开启 `video_read` 中继；OAuth 账号新增能力动态预检，混合号池遇不支持账号自动无损切号

## 0.2.30-1

- Sync upstream image [weishaw/sub2api:0.2.30](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.30](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.30).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 `/v1/files` 端点以适配 OpenAI OAuth `video_read` 工具桥接能力，优化 GPT-6.2/6.3 Codex 提示词缓存与模型目录支持，并修复了 Anthropic 非流式断连计费、WebSocket 稳定性及多平台限流等一批问题。
  - `/v1/files` 端点与 `video_read` 工具桥接：为直连 OpenAI OAuth 账号新增内存 MP4 暂存接口（`POST /v1/files`、`DELETE /v1/files/:file_id`，不落盘/不写 Redis）与非流式 `/v1/responses` 服务端 `video_read`...
  - OpenAI OAuth `/v1/models` 目录增强：固定与发现的 OpenAI 模型列表为 OAuth 账号补充本地支持的图片生成模型（含已配置映射别名），并透传 `context_window` 与 `max_context_window` 字段
  - 组合分组 API Key 导入 CC Switch 支持选择客户端：组合分组（Composite）Key 一键导入 CC Switch 时可选择 Claude Code、Codex（HTTP）或 Gemini CLI 配置
  - GPT-6.2/6.3 经 Codex OAuth 转发时，将 `input` 中的 `system` 消息原地转为 `developer` 角色，并在缺失 `instructions` 时把合成默认提示词注入为可缓存的 `developer` 前缀（同时保持靠前的 `additional_tools` 与 `configuration_update`...

## 0.2.29-1

- Sync upstream image [weishaw/sub2api:0.2.29](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.29](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.29).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 GPT-6.3 Astra 全链路支持与官方定价，支持 OpenAI API Key 自定义中转按出站 Fast / Ultrafast 档位计费，以及 OpenAI OAuth 自动使用重置卡按 5h / 7d 窗口独立选择触发条件。
  - GPT-6.3 Astra 模型支持：完整接入 `gpt-6.3-astra`（含日期快照与推理强度后缀），同步 Codex v0.177.3 官方元数据与基础提示词，支持文本/图片/音频输入（订阅与官方 API 启用音频输入）、自动清理不兼容采样参数并拒绝 `none`/`minimal` 推理强度；内置定价（输入 $8/M、输出...
  - OpenAI API Key 自定义中转档位计费开关：支持在创建、编辑、批量编辑及 CRS 同步中配置「忽略上游 default 档位降级」（默认关闭，仅对自定义中转地址生效）；当 Codex 中转上游回显 `service_tier=default` 时保留出站 Fast / Ultrafast 档位计费（仍接受显式 `flex`...
  - OpenAI OAuth 自动用卡分窗口触发：自动使用重置卡支持独立勾选「5h 触发」与「7d 触发」窗口（默认双开兼容历史账号，开启时至少保留一项），未勾选窗口到达自动停调阈值时直接走普通停调流程
  - 分组推理强度上限（`max_reasoning_effort`）覆盖 GPT-6.3 持久推理模式（Codex CLI `disabled` 与公开 Responses API `reasoning.experimental.persistent`）以及会话中途的 `configuration_update` 更新项，在...

## 0.2.28-1

- Sync upstream image [weishaw/sub2api:0.2.28](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.28](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.28).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增跨平台账号池调度并将 Ollama Cloud 升级为正式独立平台；支持 Codex 请求 zstd 压缩、上游 JSON 请求体 gzip 压缩与 Chat Completions 转 Anthropic 自动提示词缓存，并集中优化大请求体零拷贝处理、WebSocket 续链与并发排队体验。
  - 跨平台账号池（Composite）：组合分组解除协议族限制，支持将不同协议族的兼容平台账号合入同一候选池按粘性会话与负载均衡跨平台调度，多协议账号优先零转换直连同协议上游，其余自动协议互转
  - Ollama Cloud 独立平台：新增正式 `ollama_cloud` 平台，支持 Legacy（5h/7d 滚动窗口）与 Credits（月度信用池）双模式、月度信用额度、默认模型列表、自动停调阈值、渠道监控与用量展示，内置专属云端模型定价、`:tag` 模型名二级查价与未配价模型拦截
  - Codex 请求 zstd 压缩：OpenAI OAuth / Setup Token 账号新增「压缩 Codex 请求（zstd）」开关（默认关闭），开启后对发往 ChatGPT Codex Responses 端点的 HTTP 请求体做 zstd 压缩，降低长对话上行流量
  - 上游请求体 gzip 压缩：新增 `gateway.upstream_gzip_request_hosts`（环境变量 `GATEWAY_UPSTREAM_GZIP_REQUEST_HOSTS`，默认关闭），支持对指定主机白名单（支持 `*.example.com` 通配）的可重放 JSON 请求体自动做 gzip 压缩

## 0.2.27-1

- Sync upstream image [weishaw/sub2api:0.2.27](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.27](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.27).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 内容审计新增"排除账户"豁免机制并优化同步前置拦截性能；网关在限流/号池冷却时返回 Retry-After，并对 OpenAI 上游出字前的连接重置自动重试一次。
  - 风控：内容审计支持配置排除账户，命中排除账户的请求豁免内容审计，同时优化同步前置拦截性能
  - 分组：Codex 模型清单新增"保留上游隐藏的自动模式"开关（默认关闭），开启后 codex-auto-review 等上游隐藏模式原样下发
  - OpenAI：API Key 账号可通过 openai_chat_session_id 在 Chat Completions 上游发送按 API Key 隔离的 X-Session-ID，便于 vllm-router 等自建路由保持会话粘性
  - 账号：所有支持账号级自动停调阈值的平台（Kimi / 智谱 GLM / MiniMax / OpenCode Go / Command Code 等）均可在创建与编辑弹窗中配置该阈值


## 0.2.26-1

- Sync upstream image [weishaw/sub2api:0.2.26](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.26](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.26).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 集中修复 Chat / Responses / Anthropic 协议互转中的工具调用、截断收尾与用量统计问题；新增渠道显示实际响应模型、Codex 账号声明图片输入模型等能力。
  - Codex：同步 v0.172.0 内置基础提示词，补齐 GPT-5.6 / 6.0 模板
  - Codex 账号：支持声明哪些模型可接收图片输入
  - Kimi：支持 K3.1 Pro 路由、Codex 推理强度，并内置参考定价
  - 渠道：新增「向用户显示实际响应模型」开关（默认关闭），开启后用户使用记录展示最终响应模型


## 0.2.25-1

- Sync upstream image [weishaw/sub2api:0.2.25](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.25](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.25).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - API Key 账号的请求头覆写支持身份上报变量，可把本次请求的用户、密钥、分组等网关身份带给上游；账号名称与备注支持从上游分组一键或自动同步。
  - 请求头覆写身份上报变量：API Key 账号的覆写值可使用 {{user_id}} / {{api_key_id}} / {{group_id}} / {{request_id}}，转发时替换为本次请求的网关身份；编辑器新增变量面板、发送示例预览与行内错误提示
  - 错误详情新增「身份上报请求头」区块，展示该次请求实际上报给上游的身份头
  - 上游分组名称与备注同步：创建/编辑账号及账号列表可一键把上游分组名称、描述同步为账号名称与备注
  - 自动同步上游分组名称与备注：每个 API Key 账号可单独开启（默认关闭），随上游倍率探测一并更新


## 0.2.24-1

- Sync upstream image [weishaw/sub2api:0.2.24](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.24](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.24).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 安全修复：网关拒绝含重复字段的请求，修复利用重复字段使计费模型与实际调用模型不一致的问题；同时修复 Codex 文献检索返回 403 时 OpenAI OAuth 账号被批量停调的问题。
  - 网页搜索模拟新增 Exa 搜索服务商，web_search 结果块返回搜索来源
  - Claude Code 上下文压缩请求按 5 分钟缓存 TTL 写入
  - Claude OAuth / Setup Token 账号显示窗口费用估算
  - 模型广场支持一键复制模型 ID


## 0.2.23-1

- Sync upstream image [weishaw/sub2api:0.2.23](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.23](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.23).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 接入 GPT-6.2 Sol 和 Astra，支持 Ultra Fast 档位；修正多条协议转换链路上的缓存写入用量和计费。
  - 支持 GPT-6.2 Sol / Astra 模型：价格与官方一致；上下文超过 272K 时按长上下文计费；Fast 档 2 倍价；Ultra Fast 档在 2027-03-01 00:00（太平洋时间）前是 3 倍促销价，之后自动切为 6 倍
  - GPT-6.2 Ultra Fast 按订阅套餐放行：Pro 200 只开放 Sol，Pro 500 开放 Sol 和 Astra
  - 渠道定价新增「Ultra Fast 倍率」，可按渠道覆盖。不填时沿用模型自带倍率，只影响 Ultra Fast 档
  - OpenAI 流式请求在首次输出前空闲超时，现在会切换账号重试，不再直接报错给客户端。最多切换 1 次，避免一个卡住的请求把超时惩罚扩散到整个账号池


## 0.2.22-1

- Sync upstream image [weishaw/sub2api:0.2.22](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.22](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.22).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 分组新增强制 OpenAI Ultra Fast 档位，Vertex 账号支持 us/eu 多区域端点；同时大幅优化单用户高并发扣费、调度快照与请求体解析性能。
  - 分组强制 Ultra Fast：OpenAI / Composite 分组可强制 service_tier=ultrafast，仅对支持的模型（GPT-6 Astra、GPT-6.1 Sol）生效，可与强制 Fast 并存（优先级 Ultra Fast > Fast > 客户端）
  - Vertex 多区域：Gemini 账号支持 us/eu 多区域端点，不支持的模型自动走 global；发往多区域的请求在默认定价下按 1.1 倍计费（分组/渠道自定义价格不受影响）
  - 新增 Gemini 4 Carbon 模型支持，补齐 Gemini 4 Hydrogen 计费
  - OpenAI 透传账号可选按模型白名单过滤调度


## 0.2.21-1

- Sync upstream image [weishaw/sub2api:0.2.21](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.21](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.21).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 Claude Fable 5.2 与 Mythos 5.2 支持；OpenAI 用量与计费区分 30m/12h 缓存写入 TTL，并根据实例内存上限自动设定请求体内存预算，减少高并发下误报 503 的情况。
  - 支持 Claude Fable 5.2 与 Mythos 5.2：包括模型目录、Anthropic 预设、Bedrock 映射、OpenCode 配置和兜底定价（$8/$40 每百万 token，Fast 模式 2 倍）
  - OpenAI 缓存写入计费按 TTL 拆分：渠道、分组、账号统计价卡新增独立的 12h 缓存写入价（GPT-5.6 / GPT-6 系列未配置时默认按输入价 2.5 倍；已配置通用写入价的价卡不受影响），管理员用量详情按实际 TTL 展示
  - Antigravity 账号用量单元格新增「查询」按钮，可跳过缓存强制刷新用量
  - EasyPay 支付实例可单独配置退款成功码（默认 1，可选 0），兼容退款以 code=0 表示成功的易支付网关


## 0.2.20-1

- Sync upstream image [weishaw/sub2api:0.2.20](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.20](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.20).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增基于 OAuth 授权的管理 MCP 接口，并完善管理员密钥的细粒度权限；同时全面治理网关请求体内存与读写超时，提升高并发下的稳定性。
  - 管理 MCP：新增 OAuth 认证的管理 MCP 接口及前端授权确认/连接管理页面，需显式配置 MCP_PUBLIC_URL 才会启用（默认关闭）
  - 管理员密钥：补全权限项（统计、OpenAI OAuth、邀请等）与中英文权限展示，新增需输入确认文字才能开启的「全权兼容模式」
  - 注册邮箱精确黑名单：支持批量粘贴（上限 20000 条），按收件箱身份匹配 Gmail 点号/+后缀变体，保存时可批量禁用命中的已注册用户
  - OpenAI 生图账号支持按 1K/2K/4K 尺寸档位分流，未指定尺寸时按档位偏好逐层选号


## 0.2.19-1

- Sync upstream image [weishaw/sub2api:0.2.19](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.19](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.19).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增按操作与资源范围授权的管理员 API Key；OpenAI / Composite 分组支持按实际出图张数计费，并新增 GPT-6.1 Terra 模型支持。
  - 管理员 API Key：可按操作和资源范围授权，支持过期时间和 IP 白名单；只保存不可逆摘要，撤销记录保留用于审计
  - 按张计费：OpenAI 和 Composite 分组新增「按张计费」开关（默认关闭），一次生成多张图时按上游实际返回的张数计费，只对专用图片端点生效
  - OpenAI：支持 GPT-6.1 Terra 模型
  - Gemini：同账号重试次数可通过 gateway.max_same_account_retries_gemini 配置（默认 4，范围 0–10）


## 0.2.18-1

- Sync upstream image [weishaw/sub2api:0.2.18](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.18](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.18).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 修复多条流式链路在客户端断开或上游异常中断时的计费与收尾问题；Vertex 账号支持配额上限。
  - Vertex 账号支持配额上限：可设置总额/日/周上限，用满停止调度并发送额度通知，用量列显示配额进度条
  - 分组「允许当前分组生图」开关对 Gemini / Antigravity / 混合分组生效，关闭时 Gemini 系生图请求返回 400
  - 账号管理页的平台与状态筛选条件刷新后保留
  - 调度快照解码结果常驻进程内存，降低大分组选号时的 Redis 流量与 CPU 开销


## 0.2.17-1

- Sync upstream image [weishaw/sub2api:0.2.17](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.17](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.17).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - Antigravity / Gemini 支持 Gemini 4 Argon（含计费与上游模型目录同步），Gemini 兼容入口支持思考档位与流式思考摘要；同时集中修复支付退款、易支付查单等多处资金链路问题。
  - Gemini 4 Argon：Antigravity、Gemini API、Gemini CLI 支持 gemini-4-argon（low/medium/high），并补齐计费价格
  - Antigravity 模型目录：同步上游模型目录时按账号实际端点拉取，并保存上下文窗口、图像输入、思考等能力信息
  - Gemini 兼容入口思考档位：chat/messages 兼容入口转发 reasoning_effort / thinking 为 Gemini 思考配置，流式返回思考摘要
  - 最小输出 token 可配置：新增 gateway.min_output_tokens（默认 128，最低 16），作用于各协议转换路径


## 0.2.16-1

- Sync upstream image [weishaw/sub2api:0.2.16](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.16](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.16).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - Gemini 支持显式上下文缓存（AI Studio / Vertex / 自建网关上游），并新增 Claude Haiku 5.5 模型适配。
  - Claude Haiku 5.5：全链路适配模型注册、推理强度、定价与计费，并接入 Responses 桥接
  - Gemini 显式上下文缓存：支持创建、续期、删除缓存，内置官方存储价并按 Pro / Flash 系列兜底，存储费按 API Key 额度与订阅额度预留校验
  - Gemini Vertex（Agent Platform）：支持 API Key 认证，服务账号支持同步上游模型列表，模型列表与详情接口支持 Vertex 账号
  - Gemini AI Studio：适配新的 AQ. 格式 Key


## 0.2.15-1

- Sync upstream image [weishaw/sub2api:0.2.15](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.15](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.15).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 Cline 与 Command Code 两个上游平台；平台列表、多协议转发与账号表单统一改由平台清单驱动，同时集中修复一批协议转换、计费与前端竞态问题。
  - 新增 Cline 平台：支持 ClinePass 订阅（5 小时 / 7 天 / 30 天额度）与积分计费，ClinePass 账号连接测试优先使用订阅模型
  - 新增 Command Code 平台：按模型自动分流到 Anthropic / Responses / Chat Completions，并按上游模型目录对支持的协议直通
  - 用量页默认展示单请求输出 TPS，运维监控新增输出 TPS 分位数
  - 账号管理页搜索与筛选栏改为紧凑布局


## 0.2.14-1

- Sync upstream image [weishaw/sub2api:0.2.14](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.14](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.14).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 修复两处安全问题：全新安装不再使用可猜测的默认管理员账号，并封堵 EasyPay 支付回调伪造漏洞。
  - 修复全新安装默认管理员邮箱固定为 admin@sub2api.local 且不校验密码强度、易被暴力破解的问题：未设置 ADMIN_EMAIL 时自动生成随机登录邮箱（admin-<随机串>@sub2api.local，启动日志中输出），自动安装时校验 ADMIN_PASSWORD 长度（8-72 字节）与 ADMIN_EMAIL 格式（#7850）
  - 修复 EasyPay 下单签名可被重放为支付成功回调、无需商户密钥即可伪造到账的安全漏洞：return_url 不再保留客户端查询参数，回调验签拒绝非标准通知参数（#7881）
  - 修复使用远程 Codex 模型目录时，「使用密钥」生成的 Codex 配置缺少 api_key_model_discovery 导致无法通过 API Key 发现模型的问题
  - 全新自动安装（AUTO_SETUP）时，若显式设置的 ADMIN_PASSWORD 少于 8 字节或超过 72 字节、或 ADMIN_EMAIL 不是可登录的合法邮箱，安装将直接失败；已有管理员或已有用户的部署不受影响，不会因此阻断启动


## 0.2.13-1

- Sync upstream image [weishaw/sub2api:0.2.13](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.13](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.13).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 修复创建 TypeSafe API Key 账号时，因默认开启上游计费自动探测而返回 400 无法创建的问题
  - 修复特定情况下请求用量未能正常结算的问题
  - **Docker:**
  - ```bash
  - docker pull weishaw/sub2api:0.2.13


## 0.2.12-1

- Sync upstream image [weishaw/sub2api:0.2.12](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.12](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.12).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 TypeSafe Jev System One 原生平台支持；充值页新增优惠阶梯，支持「赠金」与「折扣」两种模式。
  - TypeSafe 平台：原生支持 Jev System One（/v1/systemone），含账号创建与测试、分组/渠道/配额/Composite 路由、计费、内容审核与提示词审计覆盖
  - 充值优惠阶梯：后台可配置「满 X 送 Y%」赠金或「满 X 打折」折扣模式及 Markdown 活动文案，充值页快捷金额显示促销价签，订单与支付结果展示赠送额度
  - 账号列表优先级快捷调整：悬停显示 -/+ 按钮、点击可直接输入，连续点击自动合并为一次保存
  - API 密钥列表支持按分组名称排序


## 0.2.11-1

- Sync upstream image [weishaw/sub2api:0.2.11](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.11](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.11).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 GPT-6.1 Sol 模型支持和 Claude 原生限额重置兑换；余额模式新增在途额度预占，防止并发请求导致透支。
  - 支持 GPT-6.1 Sol 模型（含定价、模型目录与各兼容入口转换）
  - Claude 账号支持兑换原生限额重置：查询到可兑换额度后，可在账号列表中经二次确认一键重置
  - 使用密钥弹窗的 Codex 配置支持远程模型目录（Codex 0.156.0+），旧版客户端仍可选择本地文件模式
  - 识别 ChatGPT 最新订阅套餐类型，账号套餐标签显示更准确


## 0.2.10-1

- Sync upstream image [weishaw/sub2api:0.2.10](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.10](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.10).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增支持 Claude Sonnet 5.5 模型，并为账号管理增加原生重置额度状态查询与风控用户白名单等能力。
  - 支持 Claude Sonnet 5.5 模型
  - Claude 账号原生重置额度查询：在账号页按需查看重置额度次数、可用状态与到期时间
  - 风控用户白名单：支持配置豁免内容审计/风控策略的用户名单
  - 仪表盘近期用量支持在 Token 用量与消费金额之间切换展示


## 0.2.9-1

- Sync upstream image [weishaw/sub2api:0.2.9](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.9](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.9).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 本版本以稳定性与计费准确性修复为主，覆盖 Anthropic、OpenAI/Codex、Antigravity 等多个上游的兼容性问题；模型分组白名单新增通配符位置匹配。
  - 模型分组白名单支持通配符位置匹配（glob）
  - OpenAI 透传账号可补充模型发现，不再隐藏已映射的模型
  - 自动重置额度：跳过已确认无额度的账号，并在查询失败后自动退避
  - 安装向导移除过时的限流默认配置


## 0.2.8-1

- Sync upstream image [weishaw/sub2api:0.2.8](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.8](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.8).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 本版本新增 GPT-6 Sol/Luna、Claude Opus 5.5、Grok 4.7 等模型支持，并接入 OpenCode Go 官方用量窗口查询与自动刷新。
  - 新增模型支持：GPT-6 Sol、GPT-6 Luna、Claude Opus 5.5、Grok 4.7
  - OpenCode Go 用量窗口：支持官方用量查询、自动刷新、同 Key 组共享与主动查询，账号列表/单元格展示余额（7d/1m 徽章）
  - 计费：支持按推理力度（reasoning effort）配置计费倍率
  - 自动同步 Claude Code 客户端版本号


## 0.2.7-1

- Sync upstream image [weishaw/sub2api:0.2.7](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.7](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.7).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增火山方舟 Seedance 原生视频任务 API，并为本地插件系统引入通用宿主服务与只读状态通道。
  - Seedance (Ark) 原生视频 API：支持火山方舟异步视频任务协议（创建/查询/删除），按上游 usage 计费，响应保持原生格式
  - 插件宿主服务：为本地插件提供按插件命名空间的 KV 存储、账号目录（受插件已声明能力范围限制）等通用能力
  - 插件只读状态通道：新增 /admin/plugins/:id/status 与 plugin.status UI 通道，可无需二次验证轮询插件实时状态
  - 手机竖屏顶栏保留模型广场图标入口


## 0.2.5-1

- Sync upstream image [weishaw/sub2api:0.2.5](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.5](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.5).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 OpenCode 平台接入（Zen / GO 双账号类型）与「站点类型」三态开关，可按需关闭订阅或充值入口；OpenAI WebSocket 连接池在容量、抢占与作用域隔离上做了系统性修正。
  - OpenCode 平台：支持 Zen、GO 两种账号类型，按模型在 Chat Completions / Responses / Anthropic Messages 三种上游协议间路由，并派生 X-OpenCode-Session 以命中提示词缓存
  - 站点类型开关：后台功能开关页新增「充值 & 订阅 / 仅充值 / 仅订阅」三态选择，关闭订阅后用户端自动收起所有订阅入口、页签与文案
  - Antigravity 新增 Gemini 3.7 Flash、3.8 Flash 模型支持
  - 订阅管理支持批量操作


## 0.2.4-1

- Sync upstream image [weishaw/sub2api:0.2.4](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.4](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.4).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 MiniMax 平台接入，并为长时间生成的流式请求加入 HTTP/2 PING 保活，改善长任务断流问题。
  - MiniMax 平台支持：新增账号类型、分组调度、渠道监控与额度监控完整接线
  - OpenAI 生图支持 Image 2.5 模型
  - Grok 媒体能力资格控制：可在账号维度配置媒体调用资格
  - 长流保活：为长时间生成的上游流式请求启用 HTTP/2 PING 保活


## 0.2.3-1

- Sync upstream image [weishaw/sub2api:0.2.3](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.3](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.3).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 修复升级后 groups.model_allowlist 列缺失导致密钥/订阅页面 500 的问题，并补齐 Ollama Cloud 下 DeepSeek 模型在 Messages / Responses 协议的输出上限与鉴权处理。
  - 修复数据库回滚旧结构后升级不自愈，导致「API 密钥」「我的订阅」「管理端订阅列表」等页面加载失败的问题（新增可重放收敛迁移 236）
  - 修复挂载在 Ollama Cloud 下的 DeepSeek 模型请求在 Anthropic Messages 与原生 /v1/responses 路径未压制输出上限，被上游以 400 拒绝的问题
  - 修复 Ollama Cloud base URL 带尾部斜杠时输出上限压制失效的问题
  - 修复 Anthropic 兼容入口指向 Ollama Cloud 时未自动使用 Bearer 鉴权导致认证失败的问题


## 0.2.1-1

- Sync upstream image [weishaw/sub2api:0.2.1](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.1](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.1).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 GPT-6 Astra、Codex Ultrafast 服务层级及多项网关能力，提升 OpenAI、Claude、Gemini 和图片生成场景的兼容性与稳定性。
  - OpenAI：支持 GPT-6 Astra 模型及能力同步、消息提示缓存
  - Codex：支持 Ultrafast 服务层级和固定账号模型清单
  - Claude：支持配置对外展示的 CLI 版本
  - 图片生成：支持将上游图片 URL 下载并回填为 `b64_json`


## 0.2.0-1

- Sync upstream image [weishaw/sub2api:0.2.0](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.2.0](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.2.0).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 OpenAI Fast 分组策略、按模型配置 reasoning effort，以及 Kimi 原生 Responses API 转发支持。
  - 分组支持配置 OpenAI Fast，并支持将免费 Fast 请求按 Standard 价格计费
  - 支持按模型设置 OpenAI reasoning effort 映射，并可配置超限时拒绝或降级
  - 支持转发 Kimi 原生 OpenAI Responses API
  - 支持 Claude Fable 5.1


## 0.1.185-1

- Sync upstream image [weishaw/sub2api:0.1.185](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.185](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.185).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 升级价格目录与长上下文计费体系，并增强 Codex/OpenAI 网关兼容性和连接稳定性。
  - 价格目录支持通过 `pricing.override_file` 使用 JSON 补丁覆盖官方价格数据。
  - 长上下文阶梯计价改为由价格目录驱动，支持不同模型和渠道的动态定价策略。
  - Codex 快速模型支持展示 priority service tier。
  - 优化账号统计成本计算，统一应用模型定价策略及 DeepSeek 峰谷价格。


## 0.1.184-1

- Sync upstream image [weishaw/sub2api:0.1.184](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.184](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.184).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 完善 Codex 路由模型目录与能力同步，新增多项账号、用量统计及网关稳定性改进。
  - Codex 路由模型目录：支持按实际路由展示模型及能力，并支持精确账号模型别名。
  - 用量记录：新增原生 compaction 请求统计，并展示映射前的推理强度。
  - 公共分组访问控制：管理员可限制用户可访问的公共分组。
  - 新增智谱团队 GLM Coding Plan 用量查询。


## 0.1.183-1

- Sync upstream image [weishaw/sub2api:0.1.183](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.183](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.183).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 本版本集中修复 OpenAI、Kimi、Antigravity、邮箱绑定及频道监控等场景的调度、会话与兼容性问题，提升请求成功率和账号状态判断准确性。
  - OpenAI OAuth：识别 5 小时/7 天配额耗尽的 429，并按重置时间暂停账号；普通瞬时 429 继续重试。
  - Kimi：并发限制 403 改为临时冷却并保留故障转移，避免误将账号永久禁用。
  - OpenAI：支持 Codex `session-id` 请求头，保持重连请求的粘性会话；容量溢出时不迁移持久绑定。
  - OpenAI Responses：修正 custom tool/tool search 调用恢复后的项目 ID 前缀，避免后续请求因 ID 校验失败。


## 0.1.181-1

- Sync upstream image [weishaw/sub2api:0.1.181](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.181](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.181).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 提升 Gemini、Grok 和 OpenAI 接口兼容性，修复工具调用及长对话请求中的上游参数错误。
  - Gemini：清理工具 Schema 中上游不支持的字段
  - Grok：使用官方 CLI User-Agent 发起上游请求
  - OpenAI Responses Lite：保留 additional_tools 请求所需的 parallel_tool_calls 参数
  - OpenAI Responses：批量清理同类型输入项中不受支持的 status 字段，避免长对话重试失败


## 0.1.179-1

- Sync upstream image [weishaw/sub2api:0.1.179](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.179](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.179).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 国产供应商账号新增自适应 API 协议，同一账号可同时承接 Chat/Anthropic/Responses 三种协议；渠道定价新增服务层级与上下文区间倍率，并修复配置渠道价后 Fast 溢价被抹平的问题。
  - 账号自适应 API 协议：Kimi/智谱 GLM/DeepSeek API Key 账号可选 adaptive，同一账号同时承接 Chat Completions、Anthropic Messages 与 OpenAI Responses，优先走供应商原生端点，支持分别配置三种协议的 Base URL
  - 渠道定价服务层级倍率：fast_multiplier / flex_multiplier 可覆盖内置的 2.0 / 0.5 倍率
  - 渠道上下文区间倍率：区间可只配倍率不配绝对价，按渠道基础价换算，长上下文阶梯不再依赖内置价卡
  - 原生 Anthropic 转发识别 Fast mode（speed: "fast"）并按 Fast 价计费、写入用量日志


## 0.1.178-1

- Sync upstream image [weishaw/sub2api:0.1.178](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.178](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.178).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增支持 Kimi/智谱/DeepSeek 供应商，渠道监控新增配额模式，渠道模型支持谷峰定价。
  - 新增 Kimi/智谱/DeepSeek 供应商支持：多协议接入，含分组创建入口、渠道定价与配额/余额监控
  - 渠道监控配额模式：监控检查可切换为配额快照模式，覆盖 8 个平台，新增公开开关（默认关闭）
  - 渠道模型谷峰定价：token 计费渠道可按时段配置价格倍率
  - OpenAI Team 账号联动熔断


## 0.1.177-1

- Sync upstream image [weishaw/sub2api:0.1.177](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.177](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.177).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 分组用量统计引入按日汇总，大数据量下更快更准；Codex 全面适配上游 remote compaction v2，压缩探测与路由不再依赖已下线的旧接口。
  - 分组用量统计按日汇总：新增日汇总表与自动汇聚，分组页与仪表盘的用量统计性能大幅提升
  - Codex 请求补齐会话级 beta 功能头（remote_compaction_v2），与官方客户端行为对齐
  - Codex 回合状态头 x-codex-turn-state 现会回传给客户端，并拦截跨账号回显，保障回合链路一致
  - 账号"压缩测试"改用原生 remote compaction v2 探测，上游旧接口下线后不再误报失败


## 0.1.176-1

- Sync upstream image [weishaw/sub2api:0.1.176](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.176](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.176).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 Grok 4.6 模型支持与 JWT 订阅档位识别；分组支持逐模型定价与长上下文阶梯开关；新增原生 x_search 搜索端点。
  - Grok 4.6：新增 grok-4.6 / grok-4.6-latest 目录、官方定价（含缓存读取价与 200k 长上下文倍率）与请求路径支持
  - JWT 订阅档位识别：从 Grok Build access token 解码 tier claim，自动识别 free/SuperGrok/Heavy/Lite 等档位，刷新后覆盖失效订阅
  - 分组逐模型定价：分组新增 model_pricing 与 long_context_pricing_enabled 字段，解析链改为 Group → Channel → 内置，关闭长上下文时 token 模型只取最低档
  - x_search 端点：新增独立 POST /x_search（仅 Grok 分组），复用 web_search 的审计、failover 与按次计费


## 0.1.173-1

- Sync upstream image [weishaw/sub2api:0.1.173](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.173](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.173).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 完善 Grok/xAI 平台集成（授权、模型映射、媒体/Voice/搜索计费与调度门禁），并新增基于真实网关流量的被动式渠道监控 V2。
  - Grok 授权补齐：支持 SSO 登录与 refresh_token 重新授权，OAuth 会话跨实例共享，多副本部署可用
  - Grok 网关能力扩展：新增图片/视频媒体路由、Voice TTS/STT/Realtime、custom voices 全量管理与 /v1/web_search
  - Grok 计费维度扩展：视频支持按模型族 × 分辨率定价，搜索按每千次调用计价
  - Grok 模型映射设置：可配置默认文本模型与跨客户端映射开关，运行时修改即时生效


## 0.1.172-1

- Sync upstream image [weishaw/sub2api:0.1.172](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.172](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.172).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 修复一个高危账号接管漏洞：攻击者仅凭受害者邮箱，即可通过 OAuth 登录补全流程把自己的第三方身份绑定到他人账号并直接登录，建议尽快升级。同时新增上游响应模型审计，可识别上游偷偷替换/降级模型的行为。
  - 上游响应模型审计：用量日志新增记录上游响应声明的模型，并标记与实际发往上游的模型是否一致（区分本站映射与上游侧替换）；管理端用量页支持展示该字段并可筛选「仅看不一致」
  - Antigravity 支持 Gemini 3.6 Flash 系列模型（补入模型目录与默认映射，此前请求会返回 503）
  - Codex OAuth 默认出站身份跟随官方迁移切换为 codex-tui，自定义 UA 首尾两处版本号统一同步
  - Responses 工具 Schema 净化改为单次拼接，消除大请求体下的重复全量拷贝


## 0.1.171-1

- Sync upstream image [weishaw/sub2api:0.1.171](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.171](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.171).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 人机验证新增腾讯天御与阿里云验证码 2.0，后台合并为单张人机验证卡片按服务商单选；修复 Codex 请求因客户端身份落入上游降载分桶、返回过载错误后被误判为账号故障并冷却，对外表现为「Codex 账号频繁不可用」的问题，出站身份统一收口并跟随官方发布自动同步版本号。
  - 人机验证新增腾讯天御验证码：与 Cloudflare Turnstile 并列的独立服务商，除注册 / 登录 / 找回密码等既有保护面外，OAuth 登录启动与 passkey 登录同样纳入拦截
  - 人机验证新增阿里云验证码 2.0：同时支持阿里云中国站与国际站，由「服务地域」决定线路（中国内地 / 新加坡），保存设置时真实探测 AccessKey 有效性，校验异常按 fail-closed 拦截
  - 后台「安全与认证」合并为单张人机验证卡片：总开关 + 服务商单选（Turnstile / 腾讯天御 / 阿里云），三者互斥，选中即启用该家并关闭其它
  - Codex 客户端版本号自动同步官方最新稳定版（每 6 小时，面板可关闭），无需为跟随上游版本而发版；出站 User-Agent 与 version 头由同一版本来源派生


## 0.1.170-1

- Sync upstream image [weishaw/sub2api:0.1.170](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.170](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.170).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增分组级利润控制，可按账号成本倍率过滤调度候选，避免请求被分给成本高于分组定价的账号；上游计费倍率探测扩展到全部 API Key 平台账号并支持自动写回账号倍率；修复 Anthropic 流式响应中断时部分用量丢失导致漏计费的问题。
  - 分组级利润控制（默认关闭）：为 OpenAI / Anthropic / Gemini / Grok / Antigravity 分组开启后，按「最低利润率 + 安全缓冲」过滤调度候选，成本倍率过高的账号不参与调度；排序、评分、粘性会话与熔断在合格账号之间行为不变
  - 利润控制：槽位获取后二次复核账号倍率，超阈值账号释放槽位并重新选号；粘性会话仅在终检通过后绑定，超阈值的粘性账号跳过而非解绑，倍率恢复后自动回归
  - 利润控制：请求级定价时刻，同一请求在等待、重试、切换账号过程中不会因跨越高峰窗口而改变判定基准
  - 利润控制范围：组合分组不支持直接开启；图片、视频、模型列表、用量、count_tokens 等非 Token 计费路径不纳入门控


## 0.1.169-1

- Sync upstream image [weishaw/sub2api:0.1.169](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.169](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.169).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 修复网关上游 URL 路径片段校验缺陷（GHSA-vrxq-qm4h-6hgg），v0.1.135 ~ v0.1.168 用户建议尽快升级；同时修复 release 产物缺少定价兜底资源、以及代理断流熔断可能导致「无可用账号」的问题。
  - 收紧上游 URL 路径片段校验：`/responses` 子路径、Gemini 模型名等客户端可控片段在参与上游请求路径拼接前统一走闭集允许清单校验，不合规请求在入口即被拒绝（GHSA-vrxq-qm4h-6hgg，影响 v0.1.135 ~ v0.1.168，由 @KKBK-233 报告）
  - 容器部署默认启用 no-new-privileges，阻止应用进程提权
  - 安全审计：兼容 Qwen3Guard 输出中的辅助字段
  - 更新 GPT-5.6 Luna 与 Terra 的计费费率


## 0.1.168-1

- Sync upstream image [weishaw/sub2api:0.1.168](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.168](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.168).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 Passkey（通行密钥）免密登录与模型广场页面；修复升级后安全审计配置丢失死锁、Claude OAuth 缓存断点丢失等多项问题。
  - Passkey 认证：个人资料页可注册/管理通行密钥并用于免密登录，管理员可在系统设置中控制登录开关，注册与撤销需验证账号密码
  - 模型广场：新增公开模型广场页面，按分组展示各平台模型定价，管理员可配置展示范围
  - Kimi K3 模型支持：新增计费与思考协议适配，并正确识别 1M 上下文后缀
  - 账号模型白名单选择器支持一键复制模型 ID


## 0.1.166-1

- Sync upstream image [weishaw/sub2api:0.1.166](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.166](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.166).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增面板 API 限流保护，防止高频请求冲击数据库；修复 WebSocket 多轮会话计费、模型映射统计口径等多项计费与统计准确性问题。
  - 面板 API 限流：管理后台可配置面板接口限流策略，认证接口按用户、公开接口按真实 IP 限流，保护数据库免受高频请求冲击
  - Antigravity OpenAI 兼容转发全面加固，并拒绝仅含 usage 的非流式空响应
  - Codex Responses 与 Anthropic 协议互转兼容性完善（工具调用配对等场景）
  - 伪装的 Claude Code CLI 版本号升级到 2.1.220


## 0.1.165-1

- Sync upstream image [weishaw/sub2api:0.1.165](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.165](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.165).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 ChatGPT Live（Frameless 实时会话）网关支持，并完整适配 Anthropic 新模型 claude-opus-5。
  - ChatGPT Live 网关：新增 `/v1/live` 与 Codex `/backend-api/codex/realtime/calls` 实时会话转发，支持组级 Live 开关、并发租约控制与用量记录，用量筛选/导出新增 Live 请求类型
  - 适配 Anthropic claude-opus-5：模型清单、Bedrock 默认映射、定价（$5/$25 per MTok、1M 上下文、128K 输出）、前端预设映射与限流 scope 全部登记
  - Ollama Cloud 用量改为请求驱动刷新：空闲账号不再轮询，新增「请求安静等待」参数（默认 1 分钟），原刷新周期改为持续请求下的最长等待时间
  - 用量记录持久化客户端会话标识 session_id，可用于跨请求关联同一会话


## 0.1.164-1

- Sync upstream image [weishaw/sub2api:0.1.164](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.164](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.164).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增聚合分组能力，一个分组可按模型路由规则将请求分发到不同平台的子分组；Ollama 账号支持 Cloud 官方用量自动刷新。
  - 聚合分组：新增 composite 平台类型分组，可配置模型路由规则，将不同模型的请求分发到已关联的各平台子分组，支持模型别名与路由预览，计费按实际转发的具体模型结算
  - Ollama Cloud 用量同步：Ollama 账号支持自动刷新 Cloud 官方用量
  - 支付宝移动端支付：预下单支持深链拉起支付宝客户端完成支付
  - OpenAI 账号测试默认使用具体模型 gpt-5.6-sol，不再优先别名 gpt-5.6


## 0.1.163-1

- Sync upstream image [weishaw/sub2api:0.1.163](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.163](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.163).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 分组新增 OpenAI 推理策略控制，可按分组约束推理力度；修复优雅关停超时导致缓冲用量/计费记录丢失的问题，并集中修复多处移动端布局适配。
  - 分组级 OpenAI 推理策略：支持设置推理力度上限与精确映射，HTTP 与 WebSocket 转发统一强制执行
  - Grok 兼容 /responses/compact 端点：compact 请求可调度 Grok 账号，并支持链式中继的受保护视频下载
  - Redis 连接支持 ACL 用户名配置
  - 调度器快照发布减少临时分配，降低发布路径开销


## 0.1.161-1

- Sync upstream image [weishaw/sub2api:0.1.161](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.161](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.161).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 安全防护全面开关化：敏感操作 step-up 2FA 与会话 IP/UA 绑定均改为默认关闭、按需开启，避免升级后误锁定；同时修复 Grok 受保护视频内容访问及一系列媒体链路问题。
  - 敏感操作 step-up 2FA 总开关（默认关闭）：开启后，账号/代理导出、备份创建/下载/恢复、S3 配置修改、提升管理员等操作需在 15 分钟内完成过 TOTP 验证
  - 会话 IP/UA 绑定默认改为关闭（功能保留，可在设置页开启），避免 IP 变动导致登录掉线
  - 安全开关保存字段改为可空：旧客户端全量保存设置不再静默重置安全开关
  - 入口拒绝日志降噪，并强化网关鉴权边界


## 0.1.160-1

- Sync upstream image [weishaw/sub2api:0.1.160](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.160](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.160).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增独立的提示词安全审计引擎：通过 OpenAI 兼容审计节点对用户提示词进行风险扫描，配套完整的管理端审计控制台；修复 Grok 媒体生成的多个可用性问题。
  - 提示词安全审计引擎（默认关闭）：支持配置多个 OpenAI 兼容审计节点（优先级排序、连通性探测、API Key 加密存储），对用户最新提示词异步扫描并记录审计事件；与现有内容审核引擎完全独立，互不影响
  - 审计控制台：管理端新增运行态总览、审计节点池管理、策略配置与事件复查界面，支持保留完整提示词快照、事件筛选与一键删除筛选器
  - 修复 Grok 媒体生成多个问题：参考图 payload 归一化处理；无媒体权限的账号自动隔离并在调度时跳过；修复调度器缓存丢失媒体资格标记导致隔离失效的问题
  - 修复被动携带 image_gen namespace 的请求误触发 403 的问题：仅显式图像生成意图才要求 Responses capability，权限检查与并发槽位判定同步修正


## 0.1.159-1

- Sync upstream image [weishaw/sub2api:0.1.159](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.159](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.159).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 修复 v0.1.157 起纯 APIKey 分组无法使用 OpenAI 独立搜索的回归；反向代理部署下审计日志与会话 IP 绑定现在能正确记录真实客户端 IP。
  - 管理端账号列表：支持从 API Key 账号名称直接跳转到上游站点
  - Grok Free 账号：/v1/responses 及 WS 桥接携带函数工具时同样启用免费提示词缓存路由，并处理与内置 web_search 工具重名的冲突
  - 前端 Stripe 支付依赖改为按需加载，未使用支付功能时不再加载相关脚本
  - 修复 v0.1.157 起纯 APIKey 分组调用 OpenAI 独立搜索时无可用账号的问题；混合分组中不支持该端点的 APIKey 账号遇 404/405 自动切换账号，不再误写账号错误状态


## 0.1.156-1

- Sync upstream image [weishaw/sub2api:0.1.156](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.156](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.156).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - OpenAI 账号支持 Codex Agent Identity 认证，前端标明认证模式
  - 账号管理新增安全的一键复制功能
  - /keys 与 /admin/groups 列表新增可选 ID 列
  - Server-Timing 指标扩展至已认证用户 Web API
  - OpenAI WebSocket 首消息超时支持配置


## 0.1.155-1

- Sync upstream image [weishaw/sub2api:0.1.155](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.155](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.155).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - Grok 渠道健康监控：监控中心支持 Grok 平台健康检查，新导入的 OAuth 账号自动探活，账号列表显示 Free 计划徽标
  - Grok Web SSO 批量导入：批量粘贴 SSO key 自动转换为 Build OAuth 账号，失败自动跳过并汇总结果（原账号类型页的 SSO 卡片入口已移除）
  - 系统日志支持按主机名过滤
  - 管理后台新增可选开启的服务端耗时指标采集（server timing）
  - Grok 免费账号配额改用滚动 24 小时估算，并改进免费配额探测与用量展示


## 0.1.153-1

- Sync upstream image [weishaw/sub2api:0.1.153](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.153](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.153).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - Grok 视频编辑与延长：网关新增视频 edit/extension 端点支持
  - Apple 容器部署：新增 apple-container.sh 部署脚本及配套文档
  - 账号编辑弹窗支持手动覆盖 OpenAI 订阅档位 plan_type（仅 OAuth 账号）
  - API Key 列表最近使用 IP 查询性能优化，并新增数据库索引
  - 内嵌静态资源设置长效 Cache-Control，直接部署时浏览器不再重复下载控制台资源


## 0.1.152-1

- Sync upstream image [weishaw/sub2api:0.1.152](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.152](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.152).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - Grok 平台能力大幅增强：新增 xAI API Key 账号支持与免费 OAuth 提示词缓存；Codex alpha/search 网页搜索接入转发并支持按次计费。
  - Grok 支持 xAI API Key 账号：可在管理后台创建/编辑，支持 Responses 转发与连接测试
  - Grok 免费 OAuth 账号启用提示词缓存，可缓存对话请求自动经 Responses 链路转发
  - Codex alpha/search 网页搜索端点转发与按次计费：默认 $0.01/次，分组可设覆盖价（0 为免费），实际扣费叠加分组倍率，前端表单实时预览单次价格
  - Chat 兼容桥支持 tool_search 服务端工具与 custom 工具，Codex exec 与 MCP 工具在 chat-only 上游可正常使用


## 0.1.151-1

- Sync upstream image [weishaw/sub2api:0.1.151](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.151](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.151).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - OpenAI Fast/Flex 策略支持用户级规则：规则可指定生效用户，用户专属规则优先于全局规则，便于为特定用户配置例外
  - 修复 Codex 上游 originator 与 User-Agent 错配导致请求 404 的问题，覆盖普通转发、透传、WebSocket、用量探针与账号测试等路径
  - 修复 GPT-5.6 计费与用量统计问题：补齐价格识别与模型别名匹配，完善用量统计口径
  - 修复 Grok Responses 接口丢失 reasoning effort 参数的问题，兼容的参数将被保留
  - 修复 Codex 图像生成时 image_gen 命名空间声明未正确剥离的问题


## 0.1.150-1

- Sync upstream image [weishaw/sub2api:0.1.150](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.150](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.150).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - GPT-5.6 缓存写入计费：支持 cache write token 独立计价与用量统计
  - parallel_tool_calls 兼容映射：Chat Completions 与 Responses API 互转时保留该字段（含显式 false）
  - GPT-5.6 计费与官方定价对齐，显式配置的缓存写入价格优先生效
  - 升级 Codex 客户端版本至 0.144.1，修复 gpt-5.6-luna 模型请求 404
  - 加固计费并发与支付恢复流程，防止并发场景下的余额与订阅状态异常


## 0.1.146-1

- Sync upstream image [weishaw/sub2api:0.1.146](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.146](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.146).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - API Key 并发统计：密钥列表实时展示并发使用情况
  - 账号请求头覆写：API Key 类型账号支持自定义 Anthropic/OpenAI 请求头（含敏感头禁止覆写防护）
  - 账号数据导入：支持拖拽上传和批量导入账号数据
  - 适配 OpenAI 新模型 gpt-5.6-sol/terra/luna，开放 Grok 图像生成计价配置
  - 订阅套餐编辑器支持预览人民币扣费金额


## 0.1.144-1

- Sync upstream image [weishaw/sub2api:0.1.144](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.144](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.144).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 修复高并发下用量日志静默丢失导致的对账缺口问题；新增 Anthropic Fable 专属 7d_oi 窗口的模型级限流支持，触发限流不再误伤整个账号。
  - Anthropic 账号支持 Fable 专属 7d_oi 限流窗口：仅该窗口触发 429 时按模型级限流处理（其他模型正常调度），账号列表新增 "7d F" 用量进度条
  - 错误请求列表全面对齐用量明细：支持排序、筛选、列设置，新增分类过滤（管理端与用户端）
  - Codex 图像工具策略：账号级四态控制（跟随渠道/强制注入/不注入/全部拦截），支持剥离图像生成工具
  - 数据库迁移超时时间支持配置


## 0.1.143-1

- Sync upstream image [weishaw/sub2api:0.1.143](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.143](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.143).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 订阅分组新增高峰时段倍率能力；OpenAI WebSocket 新增 http_bridge ingress 模式。
  - 订阅分组高峰时段倍率：支持为分组配置高峰时段与倍率，倍率信息全链路透传至可用渠道、支付计划与结算信息
  - OpenAI WebSocket 新增 http_bridge ingress 模式及账号级 WS 选择器
  - 支持恢复已撤销的订阅
  - 用量记录新增 IP 地理位置查询与展示


## 0.1.142-1

- Sync upstream image [weishaw/sub2api:0.1.142](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.142](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.142).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - OpenAI Spark 影子账号：链接型影子账号（parent_account_id）复用母账号凭据/代理，独立走 spark 配额维度与用量窗口，一母一影强约束、母账号 429 与影子互不连坐
  - 适配 Claude Sonnet 5：模型白名单与 dateline 归一化路径打通
  - 抹除 Anthropic OAuth 请求中客户端 dateline 隐写指纹：对 /v1/messages 的 OAuth/setup-token 账号请求做 dateline 归一化，抹除撇号 / 日期分隔符隐写位；默认开启，可在系统设置切换
  - Grok 媒体（图像）路由：识别官方 grok 媒体模型 ID、路由 grok media 端点，并支持图像编辑上传转换
  - 用户使用记录列表默认显示“推理强度”列


## 0.1.141-1

- Sync upstream image [weishaw/sub2api:0.1.141](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.141](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.141).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 用户用量分析对齐管理员：用户端 UsageView 重构为与管理员视角一致的统计指标、分组维度（端点/分组/模型分布）和图表展示
  - 修复订阅支付金额显示错误
  - **Docker:**
  - ```bash
  - docker pull weishaw/sub2api:0.1.141


## 0.1.140-1

- Sync upstream image [weishaw/sub2api:0.1.140](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.140](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.140).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 Grok CLI 兼容路由、API 密钥列表列设置与 OpenAI quota headroom 调度权重，
  - 并修复退款 pending、订阅金额显示、OpenAI 计费等多处问题。
  - Grok CLI 兼容：新增 Grok CLI 路由及 messages 兼容性支持
  - OAuth 邮箱补全：完善 OAuth 注册时的邮箱补全流程
  - API 密钥列表列设置：支持自定义显示列


## 0.1.139-1

- Sync upstream image [weishaw/sub2api:0.1.139](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.139](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.139).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 Grok 订阅、Codex 个人访问令牌（PAT）认证、GPT-5.5 Codex 指令支持，并加固 codex_cli_only 引擎指纹检测；同时修复多项支付、计费与网关稳定性问题。
  - Grok 订阅支持：完整的 OAuth、调度、配额探测与公开路由能力
  - Codex 个人访问令牌（PAT）上游认证
  - codex_cli_only 检测加固：统一引擎指纹信号列表，支持账号级 app-server
  - GPT-5.5 Codex 指令支持，作为最新版本回退


## 0.1.138-1

- Sync upstream image [weishaw/sub2api:0.1.138](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.138](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.138).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增订阅推广返利与"优先最快重置账号"调度策略；适配新版 Claude Code CLI，并修复多家上游（Vertex / Gemini / OpenAI / GLM / 图像生成）的兼容性问题。
  - 订阅支付应用推广返利（affiliate rebate）
  - 账号调度支持「优先最快重置」可选策略
  - 更新 CC Switch 的 OpenAI 默认模型
  - 用量页显示缓存 Token 明细


## 0.1.137-1

- Sync upstream image [weishaw/sub2api:0.1.137](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.137](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.137).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - 新增 OpenAI 账号重置次数查询/触发重置、cyber_policy 硬阻断全链路透传。
  - OpenAI 账号重置次数：admin 端查询剩余重置次数、触发 rate-limit credit 消费
  - OpenAI cyber_policy：硬阻断响应全链路原样透传，异步审计/计费/会话拦截
  - Claude OAuth：可配置 system prompt blocks 注入
  - 国产 LLM 兜底定价：GLM 13 款、Kimi K 系列 4 款、MiniMax M 系列 6 款、DeepSeek V4 Pro/Flash


## 0.1.136-1

- Sync upstream image [weishaw/sub2api:0.1.136](https://hub.docker.com/r/weishaw/sub2api).
- Upstream project: [Wei-Shaw/sub2api](https://github.com/Wei-Shaw/sub2api).
- Upstream release: [Sub2API 0.1.136](https://github.com/Wei-Shaw/sub2api/releases/tag/v0.1.136).
- Upstream changelog summary:
  - > AI API Gateway Platform - 将 AI 订阅配额分发和管理
  - Admin compliance acknowledgement: administrators must read and confirm the compliance statement before using admin features
  - Support for the claude-fable-5 model (including Bedrock and Antigravity platform adaptation, and frontend model selection)
  - Admin user list now supports filtering by API Key group (dedicated / public / subscription / disabled groups)
  - Optimized account group scheduling indexes for better scheduling performance
  - Reduced scheduler debug logging loop overhead


## 0.1.135-1

- Sync upstream image to 0.1.135.


## 0.1.134-1

- Sync upstream image to 0.1.134.


## 0.1.133-1

- Sync upstream image to 0.1.133.


## 0.1.132-1

- Sync upstream image to 0.1.132.


## 0.1.131-1

- Sync upstream image to 0.1.131.


## 0.1.130-1

- Sync upstream image to 0.1.130.


## 0.1.129-1

- Sync upstream image to 0.1.129.


## 0.1.127-1

- Sync upstream image to 0.1.127.


## 0.1.126-1

- Sync upstream image to 0.1.126.


## 0.1.125-1

- Sync upstream image to 0.1.125.


## 0.1.124-1

- Sync upstream image to 0.1.124.


## 0.1.123-1

- Sync upstream image to 0.1.123.


## 0.1.122-1

- Sync upstream image to 0.1.122.


## 0.1.121-1

- Sync upstream image to 0.1.121.


## 0.1.119-1

- Sync upstream image to 0.1.119.


## 0.1.117-1

- Sync upstream image to 0.1.117.


## 0.1.115-1

- Sync upstream image to 0.1.115.


## 0.1.114-1

- Sync upstream image to 0.1.114.


## 0.1.113-1

- Sync upstream image to 0.1.113.


## 0.1.112-1

- Sync upstream image to 0.1.112.


## 0.1.111-1

- Sync upstream image to 0.1.111.


## 0.1.110-1

- Sync upstream image to 0.1.110.


## 0.1.109-3

- Fix `jq` quoting in `env_vars` export generation so the add-on can start correctly.

## 0.1.109-2

- Switch upstream image source to `weishaw/sub2api:0.1.109`.

## 0.1.109-1

- Initial release wrapping `ghcr.io/tabstone/sub2api:0.1.109`.
