# Changelog

## 2.0.5-1

- Sync upstream image [seakee/cpa-manager-plus:2.0.5](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v2.0.5](https://github.com/cpamp-hq/cpamp/releases/tag/v2.0.5).
- Upstream changelog summary:
  - > **语言**：[English ->](https://github.com/cpamp-hq/cpamp/blob/v2.0.5/docs/release-notes/v2.0.5-en.md) · [日本語 ->](https://github.com/cpamp-hq/cpamp/blob/v2.0.5/docs/release-...
  - > **反馈与交流**：[GitHub Issues](https://github.com/cpamp-hq/cpamp/issues) · [Telegram 群](https://t.me/cpa_mp) · [QQ 群](https://qm.qq.com/q/p75iBd47Xc)
  - **Codex 生图限流不再误停整个凭据**：当 Codex 凭据仅触发图像生成配额限流（429）时，不再自动禁用该凭据，也不会延长已有的文本配额冷却时间，同凭据的文本请求可继续正常使用。
  - **通用插件配额更稳定、隔离更干净**：通用插件刷新仅返回套餐信息、部分数据或临时失败时，会保留已有配额窗口与原始观测时间；异常越界比例会被直接忽略，不再误显示为 `0%` 或 `100%`；切换插件绑定、配额来源或插件实例后自动清理旧来源残留配额。
  - **前后端费用口径统一与不完整计价清晰标注**：仪表盘、实时监控、用量分析、年度回顾和账号配额窗口统一采用一致的计价规则，清晰区分明确配置的 `$0.00`、部分计价 `≈$X.XX` 与暂不可用 `—`；模型定价页将明确设置的 `$0.0000/1M` 与未配置 `--` 区分展示并拦截负数基础单价。
  - **缺价不再隐藏配额窗口用量**：账号精简列表与详情抽屉在缺少或仅有部分费用数据时，仍正常展示真实 Token 用量与 Token / 请求预估。

## 2.0.4-1

- Sync upstream image [seakee/cpa-manager-plus:2.0.4](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v2.0.4](https://github.com/cpamp-hq/cpamp/releases/tag/v2.0.4).
- Upstream changelog summary:
  - > **语言**：[English ->](https://github.com/cpamp-hq/cpamp/blob/v2.0.4/docs/release-notes/v2.0.4-en.md) · [日本語 ->](https://github.com/cpamp-hq/cpamp/blob/v2.0.4/docs/release-...
  - > **反馈与交流**：[GitHub Issues](https://github.com/cpamp-hq/cpamp/issues) · [Telegram 群](https://t.me/cpa_mp) · [QQ 群](https://qm.qq.com/q/p75iBd47Xc)
  - 修复接入 CPA 8.2.0 后仪表盘、请求监控和用量分析刷新时的 404 错误。
  - 未配置渠道时可正常刷新。渠道读取失败时会单独提示，并保留已有统计。
  - 多密钥渠道的监控数据可正确对应到各个密钥。
  - 账号列表和详情页可再次下载原始凭证文件，批量下载会分别统计成功和失败的数量。

## 2.0.2-1

- Sync upstream image [seakee/cpa-manager-plus:2.0.2](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v2.0.2](https://github.com/cpamp-hq/cpamp/releases/tag/v2.0.2).
- Upstream changelog summary:
  - > 29 commits since v2.0.1 · 138 files changed
  - > **语言**：[English ->](https://github.com/cpamp-hq/cpamp/blob/v2.0.2/docs/release-notes/v2.0.2-en.md) · [日本語 ->](https://github.com/cpamp-hq/cpamp/blob/v2.0.2/docs/release-...
  - > **反馈与交流**：[GitHub Issues](https://github.com/cpamp-hq/cpamp/issues) · [Telegram 群](https://t.me/cpa_mp) · [QQ 群](https://qm.qq.com/q/p75iBd47Xc)
  - **实时监控与用量分析支持多选客户端 API Key（#1626、#1207）**：
  - 将客户端 API Key 筛选升级为多选下拉器，支持一次勾选多个 Key 合并查看汇总、图表与明细，并支持 URL 参数分享、本地状态保留与分析洞察跨页钻取。
  - 同步优化多选切换过渡体验，勾选或切换 Key 时保持当前数据与列表稳定展示，消除整页骨架屏闪烁、列表闪空与下拉宽度跳动（#1639）。

## 2.0.1-1

- Sync upstream image [seakee/cpa-manager-plus:2.0.1](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v2.0.1](https://github.com/cpamp-hq/cpamp/releases/tag/v2.0.1).
- Upstream changelog summary:
  - > 47 commits since v2.0.0 · 82 files changed
  - > **语言**：[English ->](https://github.com/cpamp-hq/cpamp/blob/v2.0.1/docs/release-notes/v2.0.1-en.md) · [日本語 ->](https://github.com/cpamp-hq/cpamp/blob/v2.0.1/docs/release-...
  - > **反馈与交流**：[GitHub Issues](https://github.com/cpamp-hq/cpamp/issues) · [Telegram 群](https://t.me/cpa_mp) · [QQ 群](https://qm.qq.com/q/p75iBd47Xc)
  - **大库额度查询与后台维护性能优化**：为长期账号的额度候选快照查询补齐专用索引并收窄扫描范围（#1592），显著缩短大库下额度详情打开耗时；同时降低空闲清理、血缘历史查询、失败历史回填重试及已取消网关等待请求的无效磁盘 I/O 与锁争用。
  - **1.x 到 v2 迁移体验与状态可见性全面改善（#1611）**：
  - 迁移命令行在预检、备份复制、恢复与对账阶段通过标准错误流持续输出阶段提示、字节/行数进度与每 10 秒心跳，不再长时间静默；同步修复 Linux 原生迁移脚本在标准错误有输出时丢失预检阻断摘要的问题。

## 1.14.14-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.14](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.14](https://github.com/cpamp-hq/cpamp/releases/tag/v1.14.14).
- Upstream changelog summary:
  - > 11 commits · 23 files changed · +9144 / -163
  - > **语言**：[English →](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.14/docs/release-notes/v1.14.14-en.md)
  - >
  - > **反馈与交流**：[GitHub Issues](https://github.com/cpamp-hq/cpamp/issues) · [Telegram 交流群](https://t.me/cpa_mp) · [QQ 交流群](https://qm.qq.com/q/p75iBd47Xc)
  - v1.14.14 是 1.x 稳定维护版本，重点规范管理代理、凭据变更与配置保存接口的请求校验和请求体大小上限，并为管理面板默认增加防搜索引擎抓取配置。本版本不包含 v2 架构变更。
  - **规范化代理请求路径与方法校验**：统一在管理代理、模型列表与插件代理入口校验规范请求路径与允许的 HTTP 方法，收敛协议头、信息态响应与尾部头转发处理，并对连续失败的调用方鉴权请求进行频次控制。

## 1.14.13-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.13](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.13](https://github.com/cpamp-hq/cpamp/releases/tag/v1.14.13).
- Upstream changelog summary:
  - > **语言**：[English →](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.13/docs/release-notes/v1.14.13-en.md)
  - >
  - > **反馈与交流**：[GitHub Issues](https://github.com/cpamp-hq/cpamp/issues) · [Telegram 交流群](https://t.me/cpa_mp) · [QQ 交流群](https://qm.qq.com/q/p75iBd47Xc) ·...
  - v1.14.13 是 1.x 稳定维护版本，重点修复大体积用量库下的价格保存与采集可靠性问题，提升 Codex 巡检和 Antigravity 模型统计准确性，并加固发布基础设施。本版本不包含 v2 架构变更。
  - **修复大库模型价格保存及同步超时（#1352 / #1353）**：为完整历史场景下的历史用量证明及汇总版本更新设置明确工作量上限。无法在预算内证明可安全原地更新时，提交价格并交由现有后台重建流程处理，避免在写事务内进行无界扫描。保留已归档历史的原有安全限制。
  - **增强 Collector 写入可靠性（#1332 A / #1337）**：SQLite 写入竞争、可恢复持久化失败或采集任务切换时，保留待处理批次并优先完成持久化后再继续拉取；补充待处理批次、重试与异常提交诊断及有界退出处理。此机制为进程内保护，不承诺进程崩溃后恢复内存中的数据，也不包含 #1332 的长期 Projection / FTS...

## 1.14.12-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.12](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.12](https://github.com/cpamp-hq/cpamp/releases/tag/v1.14.12).
- Upstream changelog summary:
  - > 31 commits · 135 files changed · +16811 / -866
  - > **语言**：[English →](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.12/docs/release-notes/v1.14.12-en.md)
  - >
  - > **反馈与交流**：[GitHub Issues](https://github.com/cpamp-hq/cpamp/issues) · [Telegram 交流群](https://t.me/cpa_mp) · [QQ 交流群](https://qm.qq.com/q/p75iBd47Xc) ·...
  - v1.14.12 是 1.x 稳定维护版本，重点解决大体积用量数据库在监控查询、历史归档清理、模型价格维护和用量归因中的高频稳定性与性能问题，同时加固远程管理密钥编辑体验并刷新全套品牌视觉素材。本版本不包含 v2 架构改造。
  - **24 小时监控摘要与活跃天数显著提速（#1312）**：将监控摘要的分桶统计与按时区活跃天数计算直接下沉到数据库执行，明显降低大体积用量库查询超时与内存峰值。

## 1.14.11-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.11](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.11](https://github.com/cpamp-hq/cpamp/releases/tag/v1.14.11).
- Upstream changelog summary:
  - > [English →](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.11/docs/release-notes/v1.14.11-en.md)
  - v1.14.11 是 1.x 稳定维护版本，重点修复凭证、Codex 配额与计费、上游连通性和用量统计问题，并补齐安全依赖更新。不包含 v2 架构改造。
  - **Codex 重置卡（#1258）**：消费前要求明确指定重置卡 ID，避免未指定时由上游随机选择；增加跨标签页并发保护及消费后的状态核对。
  - **Codex 冷却状态（#1253）**：修复手动刷新配额时残留的冷却状态，完善冷却恢复、身份校验与状态同步，避免将过期状态误用于其他凭证。
  - **凭证后台刷新（#1261）**：在被动刷新时重新校验凭证状态，减少状态不一致。
  - **行内编辑（#1262）**：修复凭证行内编辑过程中输入焦点丢失的问题。

## 1.14.10-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.10](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.10](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.14.10).
- Upstream changelog summary:
  - > 35 commits (including merges) · 37 files changed · +1323 / -108
  - > [English →](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.10/docs/release-notes/v1.14.10-en.md)
  - v1.14.10 是 v1.14.9 之后的 1.x 功能完善与问题修复版本。新增常用凭证置顶，并修复模型排除优先级、历史价格读取、插件配置默认值及同页面 URL 状态同步问题。Manager Server 还补充了范围受限的 CPA v8 API Key 分组只读转发。不包含 v2 架构改造。
  - **凭证置顶（#1098、#1102）**：可在表格或卡片视图置顶关注的凭证；符合当前筛选条件的置顶项按置顶先后排在列表前列，其他项仍按原排序。图钉改为账号名称旁的轻量按钮，避免遮挡提供商标识。置顶状态仅保存在当前浏览器，选择模式下不提供置顶操作。
  - **模型排除的实际生效规则（#1080）**：按 CPA 版本区分 OAuth 排除优先级。CPA v6.10.8–v8.0.32 合并全局和凭证规则；v8.0.33+ 的非空凭证列表覆盖全局规则，空列表继承全局规则。模型数量、徽标、操作状态和编辑提示按实际生效规则展示；新增凭证排除时避免意外重新放开全局已排除模型。无法识别版本时采取保守的编辑限制。
  - **同页面 URL 状态（#1099）**：修复仅变更查询参数或锚点时页面未收到新地址的问题。凭证管理的筛选、搜索、排序、布局和详情状态能与 URL 保持一致，刷新、前进后退及分享链接可还原当前视图；修复快速输入时旧地址回写覆盖新搜索条件的问题。


## 1.14.9-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.9](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.9](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.14.9).
- Upstream changelog summary:
  - > 2 commits · 16 files changed · +990 / -1463
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.9/docs/release-notes/v1.14.9-en.md)
  - v1.14.9 是 v1.14.8 之后的 1.x 安全维护版本，包含已合并的依赖安全更新与持续检查改进（#1049）。本次重点是更新构建工具链及依赖项、减少已知安全告警，并阻止后续存在未通过依赖扫描的改动直接通过既有 CI 门禁。
  - **本次没有新增用户功能。** 不包含 v2 架构改造，也不修改 CPA 管理 API、身份认证逻辑、数据库 Schema、凭证格式、配置格式或历史用量数据。
  - **Go 与 Manager Server（#1049）**：将 Go 源码构建工具链更新到 **1.26.10**，升级 `golang.org/x/sys` 至 **v0.44.0**；CI 依据 `go.mod` 选取工具链，Docker 构建阶段固定相应版本。SQLite 依赖仍为 **v1.46.1**。
  - **Node.js 与前端依赖（#1049）**：Docker 前端构建固定使用 Node.js **22.23.4**，CI 使用 **24.22.1**；同时更新 axios、React Router、Vite、Vitest 等依赖及其锁定版本。


## 1.14.8-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.8](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.8](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.14.8).
- Upstream changelog summary:
  - > 44 commits · 38 files changed · +2459 / -114
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.8/docs/release-notes/v1.14.8-en.md)
  - v1.14.8 是 v1.14.7 之后的 1.x 维护版本，整合四项已经合并的前端修复：后台刷新数据连续性（#1001）、实时监控来源识别（#1014）、配额窗口显示（#1020），以及 xAI OAuth 订阅计划与可观察配额识别（#1006）。
  - 本次不包含 v2 架构改造，不修改 Manager Server、CPA 管理 API、数据库 Schema、凭证格式或配置格式。没有新增用户配置项或迁移步骤。
  - **后台刷新连续性（#1001）**：凭证历史、配额使用量、Usage Analytics 和模型价格表在相同连接及数据作用域内刷新时保留已加载的数据，避免请求进行中或暂时失败时闪烁、清空或错误显示空态。
  - 对于替换的凭证，历史及配额使用量以当前凭证身份隔离；未变更的其他凭证仍保留其有效快照。滚动时间范围跨日及筛选条件变化时，旧数据按作用域正常失效。


## 1.14.7-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.7](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.7](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.14.7).
- Upstream changelog summary:
  - > 29 commits · 68 files changed · +6743 / -386
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.7/docs/release-notes/v1.14.7-en.md)
  - v1.14.7 是 v1.14.6 之后的 1.x 维护版本，收录五项已经合并并通过 CI 的修复与性能改进：长窗口延迟分析的 SQLite 覆盖索引（#960）、Quota Snapshot 写入热路径去除历史候选读取（#981）、Antigravity Hub 客户端身份兼容修复（#986）、v1 页面后台刷新体验统一修复（#987），以及...
  - 本版本不新增 1.x 功能，不改变 CPA 管理 API、凭证权限、SQLite Schema 或配置格式，也不增加新的后台轮询或定时器。
  - **后台刷新体验（#987）**：凭证、配置、OAuth 规则、Dashboard、日志、插件、System、Provider 模型发现、Usage Analytics 与候选列表等已加载区域，在同一数据作用域内刷新时继续保留当前成功快照，不再退回整块 Loading、空白或误判空态。
  - 后台重验证失败时保留最后一次成功内容并显示轻量错误反馈；成功返回空结果会被识别为已加载的空快照。连接、Provider、凭证或能力作用域发生变化时，旧数据、迟到请求和旧危险操作会失效，避免跨作用域回写。


## 1.14.6-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.6](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.6](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.14.6).
- Upstream changelog summary:
  - > 15 commits · 37 files changed · +3031 / -132
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.6/docs/release-notes/v1.14.6-en.md)
  - v1.14.6 是 v1.14.5 之后的 1.x 维护补丁版本，仅收录三个已合并并通过 CI 的问题修复：Codex 工作区预算限制的识别与展示（#935 / #938）、归档清理前的历史监控投影完整性保护（#939 / #945），以及未知提供商在严格 CPA v2 计量证据下的缓存 Token 重复计算（#941 / #946）。
  - 本版本不增加新功能、后台轮询或定时器，也不改变 CPA 管理 API、凭证权限或数据库 Schema。
  - **Codex 工作区消费预算（#935 / #938）**：正确识别结构化 `spend_control.individual_limit`，同时兼容旧版标量数据与浏览器中已持久化的额度缓存。保留预算总额、已用、剩余额度、单位、周期及重置证据；已触发的消费限制仍显示为受限，不再被普通 5 小时或周额度余额掩盖。
  - 对 `0 / 0` 等零预算场景显示具体的 workspace budget 原因，不以“已用 100%”代替解释。仅在消费限制证据完整且没有其他冲突限制时，建议检查工作区预算；同时存在其他限制时保留额度刷新建议。没有新增后台额度探测或轮询。


## 1.14.5-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.5](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.5](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.14.5).
- Upstream changelog summary:
  - > 17 commits · 45 files changed · +2332 / -318
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.5/docs/release-notes/v1.14.5-en.md)
  - v1.14.5 是 v1.14.4 之后的维护补丁版本，继续遵守 1.x 功能冻结边界，集中修复两个已确认问题：Codex 已知的重置次数可能在额度刷新后被低置信度的零值覆盖、消费重置后由 CPAMP 自动禁用的凭证可能无法及时恢复，以及 OpenAI-compatible 上游即使本身不需要 API Key，也会被 CPAMP...
  - Codex 重置状态现在按证据可信度合并：已有正向证据时，只有专用重置详情明确返回空库存才能清除已知次数；详情请求失败或超时时保留已知状态并标记为陈旧。消费重置后，Manager 可在一次性额度验证成功后尝试恢复精确匹配的 CPAMP 自有冷却状态，并继续保护手动禁用或预先禁用的凭证。整个修复不引入周期轮询、后台重置队列或新的定时器。
  - OpenAI-compatible 提供商现在可以真正以无密钥方式保存、重新打开、测试、发现模型并执行健康检查。CPAMP 不再构造空的 Bearer 鉴权，也不会为匿名请求生成虚假 Token；当 CPA 无法为无密钥流量提供按 Key 用量统计时，界面会明确显示统计不可用或部分可用，而不是伪造零请求。
  - 修复 Codex 重置次数在额度刷新后消失或长期停留在错误值的问题：已有正向重置证据时，count-only / usage summary 的零值不再具有清除权限；只有专用详情明确返回空库存才会清除已知重置。（Web / Codex quota）


## 1.14.4-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.4](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.4](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.14.4).
- Upstream changelog summary:
  - > 12 commits · 24 files changed · +984 / -183
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.4/docs/release-notes/v1.14.4-en.md)
  - v1.14.4 是 v1.14.3 之后的维护补丁版本，继续遵守 1.x 功能冻结边界，集中修复三个已确认问题：xAI/Grok 健康巡检因过期 Grok CLI 客户端标识触发 HTTP 426、Claude 自定义 Base URL...
  - xAI 请求现在统一使用与当前 CPA 兼容的 Grok 客户端版本标识；Claude 探测鉴权与 CPA v7.3.4+ 运行时规则保持一致，Anthropic 官方 API Key 继续使用 `x-api-key`，自定义兼容端点可按实际配置使用 `Authorization: Bearer`；用量分析则在仅有历史对比区间无法证明定价覆盖时降级省略...
  - 更新 xAI/Grok 健康巡检使用的 Grok CLI 客户端版本标识，并统一 billing / inference 请求的 User-Agent，避免因旧版 `0.2.101` 低于上游最低版本要求而触发 HTTP 426。（Web / xAI compatibility）
  - 修复 Claude 模型发现与连通性测试的鉴权构造，使其与 CPA v7.3.4+ 运行时规则一致；Anthropic 官方端点继续使用 `x-api-key`，自定义 Base URL 可正确使用 Bearer 鉴权，且自定义 Header 覆盖规则保持生效。（Web / Claude compatibility）


## 1.14.3-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.3](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.3](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.14.3).
- Upstream changelog summary:
  - > 61 commits · 41 files changed · +2529 / -281
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.3/docs/release-notes/v1.14.3-en.md)
  - v1.14.3 是 v1.14.2 的稳定性补丁版本，继续遵守 1.x 功能冻结边界，集中处理三个已经确认的兼容性与稳定性问题：Usage Maintenance 归档清理在 SQLite 瞬时写争用下可能反复中断、CPA v8 配置布局变化导致可视化配置读取/写入不正确，以及 Safari / iOS 缺少兼容站点图标的问题。
  - 归档清理现在会区分瞬时 SQLite `BUSY` / `LOCKED` 与真实派生状态失败：已经提交且覆盖目标范围的安全状态不会再被瞬时争用错误污染，但重建、回填、真实失败或覆盖不足仍保持 fail-closed。可视化配置编辑器补齐 CPA v8 canonical path、历史别名、YAML merge / alias...
  - 修复 Usage Maintenance 归档清理在已经具备安全派生覆盖时，因瞬时 SQLite `BUSY` / `LOCKED` 把有效状态错误标记为失败、导致清理频繁中断的问题；真实失败、重建/回填状态和覆盖不足仍然阻止删除原始用量。（Manager Server）
  - 完善 CPA v8 可视化 YAML 配置兼容：按 CPA 的字段存在性与优先级读取 canonical path、历史 v8 alias 和 legacy path，并在真实 v8 布局中写回 canonical path；legacy-only 配置继续保持原路径行为。（Web / CPA compatibility）


## 1.14.2-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.2](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.2](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.14.2).
- Upstream changelog summary:
  - > 21 commits · 25 files changed · +1096 / -171
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.2/docs/release-notes/v1.14.2-en.md)
  - v1.14.2 是 v1.14.1 的稳定性补丁版本，集中修复 CPA v8 配置兼容和 Usage Maintenance 清理历史数据后暴露出的模型定价、账号历史查询问题。
  - CPA v8 将客户端 API Key 移到 `access.api-keys` 后，旧读取路径会让设置页在首次打开时显示空列表；本版本按 v8 有效字段读取，同时保留旧配置兼容。对于已经执行过受支持用量归档清理的数据库，模型价格结构变更现在可以在保留的 monitoring projection...
  - 修复 CPA v8 使用 `access.api-keys` 后，设置页首次打开或重新加载时客户端 API Key 列表为空的问题；显式存在的 v8 字段优先，旧配置继续使用兼容回退。（Web / CPA compatibility）
  - 修复执行受支持的 Usage Maintenance 归档清理后，模型价格结构同步可能被永久阻止的问题；当已删除历史可由保留的 monitoring projection 完整证明时，定价重建会复用保留历史，真正不完整的旧数据仍保持 fail-closed。（Manager Server）


## 1.14.1-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.1](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.1](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.14.1).
- Upstream changelog summary:
  - > 3 commits · 2 files changed · +3 / -6
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.1/docs/release-notes/v1.14.1-en.md)
  - v1.14.1 是 v1.14.0 的稳定性补丁版本，修复部分反向代理部署下 Usage Maintenance（用量维护）无法打开的问题。
  - Manager Server 原生的 `HEAD /v0/management/usage/maintenance` 返回 `204 No Content`，但部分反向代理链路会将该 HEAD 请求归一化为 `200 OK`。v1.14.0 前端把“必须精确返回 204”作为能力探测条件，因此会在实际接口可用时错误显示 `This Manager...
  - v1.14.1 允许能力探测接受 `200` 或 `204`，同时继续使用后续真实 GET 响应和现有 schema 校验确认功能支持，避免把旧版或不兼容的 Manager Server 误判为可用。
  - 修复 Docker / Nginx 等反向代理部署中，Usage Maintenance 的 HEAD 能力探测返回 `200` 时被错误判定为“不支持用量维护”的问题。（Web）


## 1.14.0-1

- Sync upstream image [seakee/cpa-manager-plus:v1.14.0](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.14.0](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.14.0).
- Upstream changelog summary:
  - > 92 commits · 165 files changed · +16,577 / -272
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.14.0/docs/release-notes/v1.14.0-en.md)
  - v1.14.0 是一次围绕历史用量生命周期管理的功能版本。新增的 **Usage Maintenance（用量维护）** 工作区把历史数据归档、完整性校验、在线明细清理、导入导出、任务恢复和存储诊断集中到一套明确的流程中，并为长期运行、SQLite 持续增长和历史数据迁移提供正式的维护边界。
  - 本版本同时补齐离线空间回收能力：新增 `compact-usage` 命令，在 Manager Server 停止后通过独占锁与完整性检查安全执行 SQLite 压缩。对于已经归档并清理在线 raw usage 的实例，查询、rollup、pricing coverage...
  - 此外，修复模型发现中的一个配置正确性问题：上游仅用于展示的 `display_name` / `displayName` 不再自动写入 CPA 路由别名，避免保存后意外改变对外模型 ID。
  - 新增独立的 **用量维护** 工作区，以“归档管理”和“导入/导出”为主要入口，并提供任务状态、筛选、详情抽屉和浏览器历史恢复。（Web / Manager Server）


## 1.13.2-1

- Sync upstream image [seakee/cpa-manager-plus:v1.13.2](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.13.2](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.13.2).
- Upstream changelog summary:
  - > 46 commits · 110 files changed · +10,370 / -380
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.13.2/docs/release-notes/v1.13.2-en.md)
  - v1.13.2 是一个围绕提供商兼容和额度/计费正确性的维护版本。核心变化是完成 Muse / Meta 在 CPA Manager Plus 中的端到端接入：从 OAuth Device Flow、凭证识别、额度窗口与历史快照，到 Meta API Key 提供商管理、模型发现、健康检查和监控来源解析，均纳入现有 CPAMP 工作流。
  - 本版本同时收口三类 correctness 问题：Codex Reset Credit 的数量证据与明细证据现在独立维护，避免旧快照或仅数量响应误刷新明细；xAI 在只有有效周周期元数据但缺少百分比时仍会保留 Weekly 窗口，同时不再把 0 月额度合成为不存在的 Monthly 窗口；Devin...
  - 新增 Muse / Meta 提供商识别，规范 ID 为 `meta`，同时兼容 `muse` 别名。（Web / Manager Server）
  - 接入 CPA 的 Meta OAuth Device Flow，可在 CPAMP 中获取授权地址、设备码并轮询登录状态。（Web / CPA）


## 1.13.1-1

- Sync upstream image [seakee/cpa-manager-plus:v1.13.1](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.13.1](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.13.1).
- Upstream changelog summary:
  - > 24 commits since v1.13.0
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.13.1/docs/release-notes/v1.13.1-en.md)
  - v1.13.1 是一个以凭证操作性能、请求诊断和升级兼容性为重点的维护版本。针对大规模凭证池，单凭证刷新、启停、字段修改和配置编辑保存现在尽量使用定向查询与局部对账，减少不必要的全量凭证列表读取，同时继续保留多凭证操作和初始列表加载所需的完整集合语义。
  - Request Monitoring 现在可以区分请求模型、CPA 路由模型和上游响应模型；当响应模型与路由模型不一致时，会以琥珀色提示实际响应模型，便于识别上游模型切换或降级。新版 CPA Usage queue 提供的 session、parent session、generate、stream...
  - 本版本还修复了历史 SQLite 数据中模型价格 configured 标记以 REAL 数值保存时导致价格加载失败的问题，以及 OAuth 排除模型接口显式返回 null wrapper 时被错误回退到其他字段的问题。
  - Request Monitoring 的模型列现在区分请求模型、路由模型和上游响应模型；当响应模型与路由模型不一致时，以琥珀色响应模型与“模型不一致”标记提示异常路由结果。（Web / Manager Server）


## 1.13.0-1

- Sync upstream image [seakee/cpa-manager-plus:v1.13.0](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.13.0](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.13.0).
- Upstream changelog summary:
  - > 30 commits since v1.12.14
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.13.0/docs/release-notes/v1.13.0-en.md)
  - v1.13.0 是一个以 Devin Provider 支持和升级可靠性为重点的功能版本。CPAMP 现在可以识别 Devin 凭证与模型，在 OAuth 页面完成 Devin 授权，并在账号详情中展示 Daily / Weekly 额度窗口、重置时间与订阅计划信息。Visual Config 同时加入 `devin.sensitive-words`...
  - Devin 的请求执行与认证能力继续由 CPA 提供，CPAMP 只负责管理、展示和调用现有 Management API。为保证完整的 Devin OAuth 回调流程，本版本要求 CPA v7.3.2 或更高版本。
  - 本版本还修复了浏览器版本或 User-Agent 变化后已记住的 CPAMP Admin Key 无法恢复的问题，并增强 Native 安装器对旧版 `<install_dir>/data` 数据布局和历史 `bash install-cpamp.sh update`...
  - 本版本不包含数据库 schema 迁移，不需要离线维护，也没有新增 CPAMP 必填配置项。


## 1.12.14-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.14](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.14](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.14).
- Upstream changelog summary:
  - > 35 commits since v1.12.13
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.14/docs/release-notes/v1.12.14-en.md)
  - v1.12.14 是一个以模型价格管理与监控可读性为重点的小型维护版本。Manager Server 现在可以在模型首次产生用量之前发现 CPA 当前暴露的运行时模型，并在价格同步时提前纳入；Web 会在 Dashboard、Request Monitoring 与 Usage Analytics 中提示尚未配置价格的新模型，并提供直达缺失价格筛选的入口。
  - 模型价格手动编辑器现在支持保留并编辑 context threshold 与 service tier 特殊价格规则，包括继承字段和显式零价格，不再因为修改基础价格而清空同步得到的高级规则。同时，本版本修复了监控中的 opaque hash / 未知 provider 来源展示和窄屏自动刷新控件布局，并为 Manager Server 增加 `-v`...
  - 本版本不包含数据库 schema 迁移，不需要离线维护，也没有新增必填配置项。
  - 新增 Manager Server `-v` / `--version`。查询版本时会直接输出并退出，不初始化配置、数据库或网络连接。（Manager Server）


## 1.12.13-1

- Sync upstream image [seakee/cpa-manager-plus:1.12.13](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.13](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.13).
- Upstream changelog summary:
  - > 35 commits · 76 files changed · +5614 / -381
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.13/docs/release-notes/v1.12.13-en.md)
  - v1.12.13 是一个以可靠性、正确性与数据安全为重点的维护版本。凭证列表修复了 xAI 实际周额度展示和带前缀模型禁用问题，并新增 Codex 套餐剩余时间排序；Manager Server 修复手动模型价格被同步覆盖的问题，同时在 UsageEvent 持久化边界增加凭证清理，并保持旧版本 JSONL 的导入兼容。
  - 本版本不包含数据库 schema 迁移，不会在启动或升级时扫描、重写历史 `usage_events`，也不要求执行离线维护。
  - 凭证列表新增「套餐剩余时间」排序。付费 Codex 账号可按到期时间排序，Free 与未知套餐保持在有效付费套餐之后；默认排序行为不变。（Web）
  - xAI 在上游未确认 `planType` 时，只要实际返回 weekly credit 或 product usage，仍会展示这些已观测额度；未确认套餐的 billing limit / PAYG 继续保持隐藏，且这些未确认额度不会影响账户健康状态或自动禁用判断。（Web）


## 1.12.12-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.12](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.12](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.12).
- Upstream changelog summary:
  - > 30 commits · 47 files changed · +10596 / -1528
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.12/docs/release-notes/v1.12.12-en.md)
  - v1.12.12 主要完善凭证列表的响应式展示和额度可读性。表格与卡片模式现在能更完整地呈现额度窗口、历史用量、订阅与账户信息，同时收紧 xAI 未确认额度的展示规则。本版本为前端展示与选择逻辑更新，不包含数据库 schema、凭证存储或 usage 原始数据迁移。
  - 重做凭证列表的响应式布局，在移动端、笔记本和桌面宽度下改善列表与卡片模式；提供更清晰的 Provider、套餐、订阅、重置额度、优先级、备注与额度信息，并保留现有账户操作。（Web）
  - 表格模式最多展示四个额度窗口，并按窗口数量自适应布局；单窗口充分利用额度列，三窗口使用独立第三行，四窗口采用 2×2 排列，同时为「可用状态」与「最近请求」保留更稳定的可读空间。（Web）
  - 卡片与表格恢复四项历史用量指标，并使用紧凑值展示与完整可访问值，减少信息缺失和窄屏溢出。（Web）


## 1.12.11-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.11](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.11](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.11).
- Upstream changelog summary:
  - > 18 commits · 61 files changed · +6346 / -199
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.11/docs/release-notes/v1.12.11-en.md)
  - v1.12.11 建立 CPAMP 自身的可信版本更新检查与发布通道体系，并修复 Codex reset credit 成功消费后 CPA 仍保留旧路由冷却的问题。本版本只提供更新发现、通知与升级指引，不会自动安装或替换现有部署。
  - 新增 Manager Server 版本更新检查，支持 `auto`、`stable`、`rc`、`beta` 通道；更新状态保存在现有 settings 中，并提供后台周期检查、手动检查和明确的缓存/失败状态。（Manager Server）
  - 新增「系统信息 → 软件更新」页面与 Dashboard 更新入口，可展示目标版本、版本摘要、检查状态、迁移/兼容性提示，并针对 Docker 与原生部署提供精确版本升级指引。（Web）
  - 每个 Manager 实例对同一精确版本最多主动提示一次更新；查看、关闭、刷新或重启不会重复弹出，同一版本仍可从版本卡片重新进入更新页。（Web / Manager Server）


## 1.12.10-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.10](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.10](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.10).
- Upstream changelog summary:
  - > 30 commits · 44 files changed · +3284 / -484
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.10/docs/release-notes/v1.12.10-en.md)
  - v1.12.10 聚焦凭证管理与配额展示的正确性和操作反馈，改善多凭证额度刷新体验，修正 xAI 周额度与月度账期边界，并优化大型 Codex 历史库的旧身份验证读取性能。
  - Credential Management 新增 `Enabled` 状态筛选，可单独查看配置上处于启用状态的凭证；`Enabled` 与同时要求健康和额度证据的 `Available` 保持明确区分。（Web）
  - 不同凭证的额度刷新现在可以并行执行，同一凭证的重复刷新仍会去重；Codex reset-credit 过期记录同时显示剩余天数。（Web）
  - 凭证详情中的操作通知现在始终显示在 Drawer / Modal 之上；单凭证额度刷新保留具体 Provider 错误，批量刷新提供清晰汇总，用户主动刷新模型时也会得到最终成功或警告结果。（Web）


## 1.12.9-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.9](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.9](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.9).
- Upstream changelog summary:
  - > 61 commits · 144 files changed · +21457 / -1691
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.9/docs/release-notes/v1.12.9-en.md)
  - v1.12.9 聚焦 Codex 多成员身份与配额历史的正确归属，修复 OAuth 重认证后的账户健康状态，并完善 Accounts 配额生命周期、预测和回退展示；同时为 OpenAI Compatible Provider 增加按模型配置 Thinking Levels 的能力。
  - OpenAI Compatible Provider 模型编辑器支持按模型配置 Thinking Levels，可保持未配置状态并保留未知或未来配置字段。（Web）
  - Codex 用量、成本、配额和凭证操作现在按 Workspace 与强成员证据隔离，同一成员重认证保持历史连续；成员证据缺失或冲突时不跨账户合并。（Manager Server / Web）
  - 确认完成 Codex OAuth 重认证后，重认证前的 401 证据不再继续将账户标记为需要重新登录；新的认证失败仍可被识别。（Web）


## 1.12.8-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.8](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.8](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.8).
- Upstream changelog summary:
  - > 22 commits · 30 files changed · +2292 / -575
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.8/docs/release-notes/v1.12.8-en.md)
  - v1.12.8 聚焦 Accounts 配额信息的可发现性与历史用量展示，并修复 API Key 分析筛选、OAuth 凭证同步和配额生命周期边界问题。用户可以从凭证列表直接进入完整额度详情，查看更紧凑且仍可追溯到精确值的历史数据；合成 API Key 分组不再污染按 Key 分析操作；接近重置时间或新增 OAuth 凭证时，现有配额和周期归属保持正确。
  - Accounts 凭证列表中的历史用量和配额区域现在可直接打开对应凭证的 Quota 详情页；列表保留标准时间窗口，模型级和其他额度项仍在详情中完整展示。
  - Accounts 历史用量使用统一的紧凑数字和美元格式，悬停与辅助技术仍可获取完整精确值，历史网格也可按内容伸缩。
  - Usage Analytics 保留合成 fallback API Key 分组在汇总中的完整贡献，同时将合成 ID 排除在客户端 Key 筛选、趋势、热力图和下钻操作之外。


## 1.12.7-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.7](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.7](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.7).
- Upstream changelog summary:
  - > 64 commits · 81 files changed · +7899 / -429
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.7/docs/release-notes/v1.12.7-en.md)
  - v1.12.7 聚焦配额生命周期证据的稳定性、API Key 管理的即时持久化、Claude 请求指纹配置，以及 Usage Analytics、Request Monitoring 和 Dashboard...
  - Request Monitoring 新增“昨天”快捷范围，按本地完整日计算上一日的监控数据。
  - Claude provider 编辑器新增 Request Fingerprint 配置，可选择 claude-code-cli 并核验 CPA 实际保存结果。
  - API Key 在弹窗确认后立即通过 CPA 管理接口创建、替换或删除，其他 Visual 配置草稿保持不变。


## 1.12.6-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.6](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.6](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.6).
- Upstream changelog summary:
  - > 45 commits · 113 files changed · +19022 / -1267
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.6/docs/release-notes/v1.12.6-en.md)
  - v1.12.6 聚焦 CPA 连接迁移与回滚安全、跨 Provider 的计划与配额展示、Codex 历史身份连续性，以及观测间隔后的配额窗口恢复。Manager Server 现在将 CPA Management Key 保持在服务端加密存储中，不再返回浏览器；安装升级保留可恢复状态；Accounts 与 Request Monitoring...
  - Manager Server 配置接口现在只返回 CPA Management Key 是否已配置；已保存的密钥留在服务端加密存储中，setup 与轮换均使用只写入输入。
  - Docker 与原生安装器会将旧 CPA URL/Key 输入导入加密 SQLite，并在健康检查、管理员鉴权和 CPA 管理接口验证通过后才移除旧运行配置；外部密钥文件不会被删除。
  - 迁移快照与恢复将 `usage.sqlite`、WAL/SHM/journal 伴随文件和 `data.key` 视为一个完整文件集；取消或失败时保留安全回滚路径。


## 1.12.5-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.5](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.5](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.5).
- Upstream changelog summary:
  - > 37 commits · 81 files changed · +5435 / -1020
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.5/docs/release-notes/v1.12.5-en.md)
  - v1.12.5 聚焦 Codex 账号身份连续性、OAuth 重新登录同步和 Request Monitoring 刷新一致性。Manager Server 现在只使用明确的 Codex account_id 证据作为稳定账号身份，历史 usage_events 保持不可变并从原始事件重建派生数据；Accounts...
  - Codex 账号历史现在将明确的 account_id 快照作为稳定身份，不再把通用 project_id 或显示字段当作身份；重新登录后历史保持连续，未带明确 ID 的历史事件继续使用精确的文件名/auth_index 兼容回退。 (`Codex identity / usage history`)
  - Accounts 中的 Codex OAuth 重新登录会在父级刷新和回调同步期间保持原会话，并对凭证可见性执行有界重试。 (`Accounts / OAuth`)
  - Request Monitoring 区分凭证变更的 requested 与 covered revision，并按连接作用域和请求代次保护元数据提交；刷新期间出现的新变更会触发后续刷新，避免显示过期状态。 (`Monitoring`)


## 1.12.4-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.4](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.4](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.4).
- Upstream changelog summary:
  - > 23 commits · 36 files changed · +1789 / -192
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.4/docs/release-notes/v1.12.4-en.md)
  - v1.12.4 聚焦 Request Monitoring 账号身份隔离、Codex OAuth 重新登录连续性和 Manager Server SQLite WAL 读事务恢复。相同账号在不同 Provider 下不再被合并，同一 Provider 的多个凭证仍保持聚合；Accounts 刷新不会让成功的 Codex 重新登录跳转到新的 OAuth...
  - Request Monitoring Account Overview 使用按 Provider 作用域划分的逻辑账号身份，相同显示账号在不同 Provider 下显示为独立行，同一 Provider 的多个凭证仍聚合为一个账号，并保留 Provider 作用域的筛选。
  - Request Monitoring 使用不透明的账号行标识隔离聚焦、展开、认证、状态和配额刷新状态，避免显示相同的账号共享 UI 状态。
  - Codex OAuth 重新登录在 Accounts 父级刷新和回调成功后的同步过程中保持当前会话，避免再次获取登录地址并保留最终同步结果。


## 1.12.3-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.3](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.3](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.3).
- Upstream changelog summary:
  - > 13 commits · 13 files changed · +1206 / -126
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.3/docs/release-notes/v1.12.3-en.md)
  - `v1.12.3` 聚焦 Codex reset credit 操作可靠性、模型价格同步反馈准确性和内嵌管理面板的重复加载效率。Accounts 会先用当前展示证据开放重置入口，再以实时配额校验决定是否消耗 reset credit；Model Prices 的同步计数只保留尚未保存价格的模型；Full Docker 与原生 Manager...
  - Accounts 中显示有效 reset credit 的 Codex 凭证可以发起额度重置，包括仍可恢复的 disabled credential；runtime-only 凭证与缺少 `auth_index` 的不完整身份继续 fail closed。
  - Codex 重置在消耗前执行实时配额校验，并按凭证阻止重复点击、并发事务和旧请求覆盖；消耗成功但最新配额刷新失败时会报告 partial success，避免把已完成操作误报为失败。
  - Model Prices 同步结果会从 pending candidates 和 unmatched 中排除已保存价格的模型，使完成通知的计数与页面中实际可处理的条目一致，同时保留 matched、imported、skipped 和价格写入行为。


## 1.12.2-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.2](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.2](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.2).
- Upstream changelog summary:
  - > 34 commits · 117 files changed · +8870 / -485
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.2/docs/release-notes/v1.12.2-en.md)
  - `v1.12.2` 聚焦配额归属、重置时间和大型历史数据库的升级可运维性：Codex Spark 与主配额使用量不再混算，配额重置时间在浏览器本地时区正确显示，Manager Server 会把延后的数据库维护状态展示给用户，并让账户历史查询在索引可用时按凭证限制候选行。此版本保留 listener-first 启动边界，不改写...
  - Codex 配额按主产品、Spark 和其他 feature scope 分开归属，Spark 不再继承账户级或主配额使用量；无法完整解析的 scope 会 fail closed，不显示不可靠的 usage 或 forecast。
  - `GET /status` 新增脱敏的 `databaseMaintenance` 状态，并提供 `?scope=database-maintenance` 的 metadata-bounded 读取，报告维护要求、查询性能风险、deferred index 数量、offline job 数量和稳定 reason code。
  - Manager Server 面板、System Info 和 Request Monitoring 会显示数据库维护 Warning、待处理数量和长时间范围查询提示，并提供 Docker Compose 与原生 `cleanup-derived` 操作指引。


## 1.12.1-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.1](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.1](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.1).
- Upstream changelog summary:
  - > 7 commits · 103 files changed · +2616 / -613
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.1/docs/release-notes/v1.12.1-en.md)
  - `v1.12.1` 版本带来了同步的 CPAMP 品牌标识、无损 CPA 冷却策略覆盖以及更兼容的插件宿主样式。此版本仅更改前端行为和文档；不会更改管理服务器 API、数据库架构或存储的凭据格式。
  - 统一的 CPAMP 品牌资源覆盖 favicon、加载页、登录页、展开和收缩边栏以及 README，并提供明暗主题 SVG 与高密度 PNG。
  - Provider 与凭证配置提供“继承全局、启用冷却、禁用冷却”三态策略，用户可以明确表达局部冷却覆盖。
  - 冷却策略在 provider 与 auth-file 的读取、编辑、序列化和回滚过程中保留显式 true、false、null 与缺失值，并按 CPA 能力保护旧版和未验证构建。


## 1.12.0-1

- Sync upstream image [seakee/cpa-manager-plus:v1.12.0](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.12.0](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.12.0).
- Upstream changelog summary:
  - > 196 commits · 552 files changed · +119770 / -24846
  - >
  - > v1.12.0-rc.3 → v1.12.0: 0 product commits · 0 product files changed
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.12.0/docs/release-notes/v1.12.0-en.md)
  - `v1.12.0` 是经过完整 RC 验证的 1.x 稳定版。产品源码与 `v1.12.0-rc.3` 完全一致，本次仅增加正式版发布材料并以 `VERSION=v1.12.0` 重新构建，因此不会引入 RC.3 之后的运行行为变化。此版本将统一的 Accounts...
  - `/accounts` 成为统一凭证管理入口，集中提供额度、配置、模型、活动、巡检与重新登录工作流，并适配桌面和移动端。


## 1.11.12-1

- Sync upstream image [seakee/cpa-manager-plus:v1.11.12](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.11.12](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.11.12).
- Upstream changelog summary:
  - > 16 commits · 71 files changed · +9754 / -872
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.11.12/docs/release-notes/v1.11.12-en.md)
  - 本版本聚焦大规模用量监控的查询性能、SQLite/WAL 状态可观测性和受保护的发布流程。Manager Server 为长窗口监控增加可恢复的派生数据与后台补齐机制，SQLite 存储状态现集中在系统信息页并适配桌面、平板和移动端；发布流程要求完成 `dev` 集成、`main` 晋级和来源校验后才创建标签。
  - 系统信息页提供 SQLite 存储状态模块，展示数据库、WAL、SHM、总占用和检查点状态，并采用桌面、平板和移动端响应式布局（`web/system-info`）。
  - Dashboard 移除 SQLite 存储卡片并恢复原有四列数据布局（`web/dashboard`）。
  - 7 天和 30 天监控分析会在派生数据覆盖后使用可恢复的 SQLite 读取路径，减少对大型 `usage_events` 原始表的扫描（`manager-server/monitoring`）。


## 1.11.11-1

- Sync upstream image [seakee/cpa-manager-plus:v1.11.11](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.11.11](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.11.11).
- Upstream changelog summary:
  - > 2 commits · 2 files changed · +65 / -14
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.11.11/docs/release-notes/v1.11.11-en.md)
  - 本安全补丁修复了 Manager Server 插件资源代理中的认证权限提升路径。未通过 CPAMP Admin Key 验证的插件资源请求不再隐式借用服务器已保存的 CPA Management Key；调用方自身的 Authorization 会保留转发，未提供认证时则由上游 CPA 或插件的公开资源策略决定。
  - `/v0/resource/plugins/*` 仅在请求携带有效的 CPAMP Admin Key 后才使用保存的 CPA Management Key；无认证的 GET/HEAD 请求不会再以管理权限访问上游插件资源（`manager-server/plugin-resource-proxy`）。
  - 所有已支持的插件资源 HTTP 方法现在遵循相同的权限边界：插件调用方携带的 Authorization 会原样转发，而无认证请求仍受上游 CPA 或插件的公开资源策略约束（`manager-server/plugin-resource-proxy`）。
  - `v1.5.0` 至 `v1.11.10` 受影响。若 Manager Server 曾可被不可信客户端访问，请尽快升级。


## 1.11.10-1

- Sync upstream image [seakee/cpa-manager-plus:v1.11.10](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.11.10](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.11.10).
- Upstream changelog summary:
  - > 22 commits · 112 files changed · +30546 / -2253
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.11.10/docs/release-notes/v1.11.10-en.md)
  - 本次发布聚焦本地成本估算精度、认证文件操作安全性和实时监控可读性。模型价格同步会优先使用 models.dev 的第一方官方元数据，并把上下文阶梯与 Fast/Priority service tier 应用于 Dashboard、监控和账户历史；认证文件变更会按规范凭据身份校验，实时请求表则统一采用总延迟 TPS。
  - 模型价格同步优先读取 models.dev catalog 的规范模型元数据，并依次使用 LiteLLM、OpenRouter 回退；只有唯一强身份匹配会自动保存，全部来源失败时会保留最后有效价格（`manager-server/model-pricing`）。
  - 解析、校验并持久化 models.dev 上下文价格阶梯与显式 Fast/Priority 费率，通过持久化定价汇总将其应用到 Dashboard、监控、账户历史和前端用量成本（`manager-server/usage-pricing`、`web/usage`）。
  - 模型价格页可只读展示同步的上下文阶梯和 service tier 规则，并按来源保留歧义候选；保存手动基础价格前会提示其将清除同步的高级规则（`web/model-prices`）。


## 1.11.9-1

- Sync upstream image [seakee/cpa-manager-plus:v1.11.9](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.11.9](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.11.9).
- Upstream changelog summary:
  - > 3 commits · 17 files changed · +781 / -172
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.11.9/docs/release-notes/v1.11.9-en.md)
  - 本次发布提升用量数据处理的可靠性，并加强高风险删除操作的保护。账户历史汇总可在并发写入期间稳定追上进度，大规模监控筛选不再触发 SQLite 条件上限，AI Provider 与认证文件的手动删除则增加目标明确的第二次确认。
  - 账户历史汇总在用量事件并发写入时会等待 SQLite 写入槽位，避免 WAL 快照失效导致汇总进度长期滞后（`manager-server/sqlite`）。
  - 监控筛选通过单个 JSON 参数处理大量认证索引、Provider 和账户，避免大规模已保存筛选返回 SQLite 变量上限错误（`manager-server/monitoring`）。
  - AI Provider 与认证文件的手动删除需要针对掩码目标、删除范围或受影响文件数完成第二次确认，降低永久误删风险（`web/providers-auth-files`）。


## 1.11.8-1

- Sync upstream image [seakee/cpa-manager-plus:v1.11.8](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.11.8](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.11.8).
- Upstream changelog summary:
  - > 3 commits · 27 files changed · +6402 / -272
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.11.8/docs/release-notes/v1.11.8-en.md)
  - 本次发布强化 Manager Server 凭证健康巡检的执行生命周期：跨实例使用可恢复的 SQLite 租约避免重复巡检，运行中的任务可由用户取消，服务重启及短暂 SQLite 写锁不会遗留无终态运行记录。
  - 凭证健康巡检通过数据库租约在多个 Manager Server 实例间保持单实例执行，避免同一批凭证被重复巡检或并发处理（`manager-server/codexinspection`）。
  - 运行中的凭证健康巡检可在监控面板请求停止；页面会显示取消中、已取消和中断状态，并保留已完成的结果与日志（`web/monitoring`）。
  - 服务启动会恢复过期的巡检租约，关闭过程会等待进行中的巡检写入终态；短暂 SQLite 写锁不再阻塞整个巡检生命周期（`manager-server/codexinspection`）。


## 1.11.7-1

- Sync upstream image [seakee/cpa-manager-plus:v1.11.7](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.11.7](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.11.7).
- Upstream changelog summary:
  - > 18 commits · 82 files changed · +16432 / -1171
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.11.7/docs/release-notes/v1.11.7-en.md)
  - 本次发布为用量数据引入可续传导入与持久化小时汇总，在保留原始事件和兼容回退路径的前提下，让大规模历史数据导入和监控分析更可靠。同时，凭证巡检会呈现更准确的执行结果与日志，已验证的付费 xAI OAuth 凭证将使用官方 API 完成真实推理检查，并修复编辑抽屉在拖选文本时意外关闭的问题。
  - 用量历史支持基于会话的分块上传、续传、取消与进度展示，可处理超过旧版单请求限制的大文件（`manager-server/usage`、`web/monitoring`）。
  - Dashboard 和用量分析可从持久化 UTC 小时汇总与最新原始数据共同读取；不支持的筛选条件和时区边界会安全回退到原始事件查询（`manager-server/usageaggregate`）。
  - 监控中心按当前标签加载分析数据，并将账户和 API Key 选择器与指标请求分离，减少无关标签的查询工作（`web/monitoring`）。


## 1.11.6-1

- Sync upstream image [seakee/cpa-manager-plus:v1.11.6](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.11.6](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.11.6).
- Upstream changelog summary:
  - > 11 commits · 61 files changed · +6692 / -1975
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.11.6/docs/release-notes/v1.11.6-en.md)
  - 本次发布将凭证健康巡检扩展到 Codex 与 xAI，并统一轻量 CPA Panel 的浏览器本地巡检和 Manager Server 的服务端巡检体验。xAI 默认采用计费优先检查，用户可按需启用最小化真实推理；结果页会区分计费、配额、认证、模型和推理故障，并提供响应式配置、脱敏失败详情与更清晰的运维入口。
  - 凭证健康巡检支持 Codex 与 xAI Provider，可在浏览器本地和 Manager Server 工作流中使用一致的配置、筛选、配额窗口与结果展示（`web/monitoring`、`manager-server/codexinspection`）。
  - xAI 巡检默认执行计费状态检查，并可显式启用基于待检凭据的最小化非流式 Responses 推理；模型、提示词与失败分类均按 Provider 处理（`web/monitoring`、`manager-server/codexinspection`）。
  - 巡检结果可区分计费、配额、认证、模型与推理故障，保留脱敏 HTTP 证据和可展开的完整失败详情，同时不在结果列表暴露 `auth_index`（`web/monitoring`）。


## 1.11.3-1

- Sync upstream image [seakee/cpa-manager-plus:v1.11.3](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.11.3](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.11.3).
- Upstream changelog summary:
  - > 26 commits · 154 files changed · +10034 / -2403
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.11.3/docs/release-notes/v1.11.3-en.md)
  - 本次发布补齐 xAI API Key Provider 管理与 Claude 模型级周额度展示，并修复付费 xAI OAuth 配额探测、安装器旧卷管理员密钥错配、客户端 API Key 复制和 Dashboard Token 构成等问题。中英文文档也围绕 Lightweight Panel 与 Full Mode 的实际任务完成重组。
  - 新增完整的 xAI API Key Provider 管理，支持新增、编辑、测试、启停、删除、优先级和运行时开关，并在 Dashboard、Monitoring 与 Usage Analytics 中正确识别 xAI 来源（`web/providers`、`web/monitoring`）。
  - Claude 配额卡片支持从现有 usage payload 展示模型级周额度，并在顶层账号额度缺失时安全恢复五小时与全模型周额度；重复、部分和异常记录会被稳定隔离和去重（`web/quota`）。
  - 付费 xAI OAuth 凭证无法访问 Grok CLI 账单接口时，可通过只读官方身份接口展示健康状态；该回退不会虚构额度、调用模型或自动恢复账号，并提供更明确的本地化诊断（`web/quota`、`manager-server/inspection`）。


## 1.11.2-1

- Sync upstream image [seakee/cpa-manager-plus:v1.11.2](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.11.2](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.11.2).
- Upstream changelog summary:
  - > 24 commits · 115 files changed · +12881 / -1413
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.11.2/docs/release-notes/v1.11.2-en.md)
  - 本次发布新增 xAI/Grok 账单优先的账号健康巡检与 Sub2API 账号导入，系统性加固账号自动化、CPA 响应处理和缓存 Token 统计口径，并将大库历史迁移改为后台可恢复执行。长窗口 Monitoring 查询也获得显著性能提升。
  - 新增本地与定时 xAI 账号巡检，通过账单接口检查周/月额度和账号状态，无需调用推理模型；同时支持 xAI OAuth 重新授权和带身份校验的失效凭证删除（`web/inspection`、`manager-server/inspection`）。
  - 支持直接上传或粘贴官方 Sub2API 账号导出，浏览器会将多个 OpenAI OAuth 账号转换为独立的 CPA Codex 认证文件，并准确报告部分上传失败（`web/auth-files`）。
  - Auth Files 新增需要重新授权、人工复核、自动禁用和额度冷却状态提示，帮助定位账号自动化决策（`web/auth-files`、`manager-server/account-actions`）。


## 1.11.1-1

- Sync upstream image [seakee/cpa-manager-plus:v1.11.1](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.11.1](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.11.1).
- Upstream changelog summary:
  - > 12 commits · 30 files changed · +2035 / -144
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.11.1/docs/release-notes/v1.11.1-en.md)
  - 本次发布提升 Usage Analytics 和 Dashboard 在大规模数据下的查询效率，修复细粒度缓存 Token 在统计页面中的展示遗漏，并修复 Windows 环境下 SQLite 数据库路径兼容性。
  - Usage Analytics 的概览、趋势、模型/API Key/凭据统计改为使用紧凑汇总数据，降低浏览器传输与处理开销（`web/usage-analytics`、`manager-server/usage-analytics`）。
  - 凭据趋势数据按需加载，避免在未打开明细时执行额外查询（`web/usage-analytics`）。
  - 在 SQLite 中预聚合凭据时间线和延迟分位数读取，减少历史使用事件扫描（`manager-server/usage-analytics`）。


## 1.11.0-1

- Sync upstream image [seakee/cpa-manager-plus:v1.11.0](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.11.0](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.11.0).
- Upstream changelog summary:
  - > 51 commits · 194 files changed · +12966 / -1862
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.11.0/docs/release-notes/v1.11.0-en.md)
  - 本次发布集中提升 Manager Server、Dashboard、Usage Analytics 和 Request Monitoring 的性能与长期运行稳定性，并新增 GPT-5.6 定价、长上下文计费和 xAI 免费额度耗尽后的自动冷却支持。同时修复缓存命中率、模型成本、并发配置保存、插件配置和 OAuth 兼容性问题。
  - 新增 GPT-5.6 官方定价、长上下文倍率、cache read/write 和 cache creation 成本计算，并支持模型别名与 service tier（`manager-server/pricing`、`web/model-prices`）。
  - xAI `free-usage-exhausted` 事件可触发受控的 24 小时自动冷却，恢复后自动解除 CPAMP 管理的禁用状态，并在 Auth Files 与自动化配置中展示对应状态（`manager-server/quota-cooldown`、`web/auth-files`）。
  - 对齐上游 v1.18 auth-files OAuth 兼容行为，并加固插件信任、配置更新和 provider 并发保存（`web/auth-files`、`web/plugins`、`web/providers`）。


## 1.10.5-1

- Sync upstream image [seakee/cpa-manager-plus:v1.10.5](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.10.5](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.10.5).
- Upstream changelog summary:
  - > 6 commits · 18 files changed · +1512 / -97
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.10.5/docs/release-notes/v1.10.5-en.md)
  - 本次发布聚焦前端配额可视化与插件安装体验。Quota 视图和监控账号行新增 xAI/Grok 周额度摘要，插件商店支持按 GitHub Release 或手动 tag 安装版本，同时修复 provider 与 quota 状态条在紧凑布局下的重叠和换行问题。
  - xAI/Grok quota 请求现在会同时获取周额度与月度账单数据，并合并为统一的 quota summary；Quota 卡片和监控账号行会展示周限制与产品用量（`web/quota`）。
  - 插件商店新增安装版本模式，可在 latest、GitHub Release 列表和手动 tag 之间选择，并支持 prerelease 切换、release 元数据缓存和多语言文案（`web/plugins`）。
  - 紧凑 quota 状态条改为固定 grid 轨道布局，让 block strip 和 rate badge 在认证文件与 provider 卡片中保持稳定宽度，减少窄卡片中的换行和拥挤（`web/quota`）。


## 1.10.4-1

- Sync upstream image [seakee/cpa-manager-plus:v1.10.4](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.10.4](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.10.4).
- Upstream changelog summary:
  - > 11 commits · 30 files changed · +2743 / -177
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.10.4/docs/release-notes/v1.10.4-en.md)
  - 本次发布聚焦账号历史统计与 provider 优先级管理。Manager Server 新增基于 SQLite 侧边汇总的账号历史统计能力，为账号级摘要读取提供低延迟数据源；前端则把 provider 优先级调整收敛到表格内直接编辑，并继续打磨监控 quota 信息与中文筛选文案。
  - Manager Server 新增 `usage_rollup_checkpoints` 和 `usage_account_model_rollups` SQLite 侧边汇总表、repository 与 Store 接入，用 `usage_events` 作为权威来源累计账号/模型历史请求、token、成本与成功率统计（`manager-...
  - 新增 `/v0/management/monitoring/account-history` API，支持最多 200 个账号目标、可选 catch-up，并返回 checkpoint/pending 状态、总请求数、成功/失败次数、总 token、成本、成功率和首末次出现时间（`manager-server/monitoring`）。
  - 新增账号历史汇总后台 worker，在服务启动、使用事件进入和定时检查时推进汇总 checkpoint，避免账号摘要读取同步扫描原始事件（`manager-server/worker`）。


## 1.10.3-1

- Sync upstream image [seakee/cpa-manager-plus:v1.10.3](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.10.3](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.10.3).
- Upstream changelog summary:
  - > 7 commits · 14 files changed · +1067 / -898
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.10.3/docs/release-notes/v1.10.3-en.md)
  - 本次补丁发布聚焦 quota 可见性、管理面板静态文件响应稳定性和用户文案打磨。前端现在能拆分 xAI 月度赠送额度与 pay-as-you-go 用量，Manager Server 为 `/management.html` 补齐 `Content-Length` 和静态文件响应语义，中文 README 也新增 Telegram 社区入口。
  - xAI quota 摘要和监控账号行现在区分月度赠送额度与按量付费用量，并在配置 on-demand 上限时展示剩余额度；未配置上限时显示禁用状态（`web/quota`）。
  - Manager Server 的 embedded panel 和 `PANEL_PATH` 管理面板响应补齐 `Content-Length`，`PANEL_PATH` 路径改用 `http.ServeContent`，改善 nginx/反向代理代理大体积 single-file HTML 时的下载稳定性，并覆盖 HEAD、range 和...
  - 监控账号 quota 条目移除 Kimi amount labels，避免不同 provider 的额度展示混杂（`web/monitoring`）。


## 1.10.2-1

- Sync upstream image [seakee/cpa-manager-plus:v1.10.2](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.10.2](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.10.2).
- Upstream changelog summary:
  - > 8 commits · 15 files changed · +1579 / -104
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.10.2/docs/release-notes/v1.10.2-en.md)
  - 本次补丁发布聚焦 auth files 和管理面板可读性的稳定性修复。Manager Server 在 CPA auth-files 大响应场景下改为流式定位目标账号，避免读取被截断影响 quota 和账号操作；前端会在 Codex cooldown 恢复或过期 usage header 检测后主动刷新 quota，并补齐导航、日志、监控和 auth...
  - Manager Server 的 quota 与账号操作路径改为流式查找 CPA auth-files 目标账号，并在新版 CPA 状态更新中传递 `auth_index`，避免大体积 auth-files 响应被截断后误判账号状态（`manager-server/auth-files`）。
  - Codex auth file quota 会在 CPAMP cooldown 恢复或 usage header 过期后自动刷新，避免 quota badge 继续显示旧窗口数据，同时保持 `authIndex` 隔离（`web/auth-files`）。
  - 展开的侧边栏恢复显示完整导航标签，短标签仍保留给紧凑导航场景使用（`web/navigation`）。


## 1.10.1-1

- Sync upstream image [seakee/cpa-manager-plus:v1.10.1](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.10.1](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.10.1).
- Upstream changelog summary:
  - > 17 commits · 36 files changed · +3084 / -174
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.10.1/docs/release-notes/v1.10.1-en.md)
  - 本次发布聚焦 native package 的后台控制能力、配额提供商适配和计费聚合准确性。原生包新增并加固后台启动/停止脚本,Antigravity 与 Codex quota 展示覆盖更多边界场景,Manager Server 也会在模型别名场景下回退到请求模型价格,避免通道聚合成本显示为 0。
  - 新增 native package 后台控制脚本,为 Unix 和 Windows 原生部署提供启动、停止、状态检查和 PID 文件管理能力(`native`)。
  - Antigravity quota 优先读取 summary 数据,并在 quota 卡片中展示订阅套餐信息,缺失 summary 时仍可回退到可用模型数据(`web/quota`)。
  - 批量 provider quota 刷新改为有界并发队列,降低分页或全量刷新时对上游 provider 的瞬时请求压力(`web/quota`)。


## 1.10.0-1

- Sync upstream image [seakee/cpa-manager-plus:v1.10.0](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.10.0](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.10.0).
- Upstream changelog summary:
  - > 33 commits · 167 files changed · +22962 / -2971
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.10.0/docs/release-notes/v1.10.0-en.md)
  - 本次发布聚焦部署落地、公开文档和可试用体验:新增引导式 CPAMP 部署脚本、双语文档站和隔离 demo runtime,同时补齐插件商店认证能力、Codex quota reset credit 展示以及 quota/监控 header 时序修复。
  - 新增引导式 CPAMP 部署脚本,覆盖 Docker full-stack、CPAMP-only Docker 和 native package 部署,并包含生成密钥、dry-run、重复执行、写入预检和启动健康检查(`installer`)。
  - 新增前端 mock demo runtime,复用真实页面和本地 fixture 数据,并将 demo build 限定在 `/demo` 路由下运行(`web/demo`)。
  - 插件商店支持版本选择、认证状态、平台 metadata 和 `plugins.store-auth` 可视化配置,安装指定旧版本时会等待用户显式选择(`web/plugins`)。


## 1.9.2-1

- Sync upstream image [seakee/cpa-manager-plus:v1.9.2](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.9.2](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.9.2).
- Upstream changelog summary:
  - > 15 commits · 52 files changed · +1925 / -524
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.9.2/docs/release-notes/v1.9.2-en.md)
  - 本次发布聚焦 AI Providers 配置体验与 Codex quota 可观测性:新增 reset credits 展示、Codex 连通性测试和跨 provider 的 disableCooling 配置开关,同时优化模型发现去重、插件 OAuth provider 识别和监控过滤器结构。
  - 在 Codex quota 状态中展示可用的 rate limit reset credits,并在专用接口不可用时保留 usage payload 计数回退(`web/quota`)。
  - 为 Claude、Codex、Gemini 和 OpenAI provider 增加 disableCooling 编辑字段与详情页快捷开关,支持乐观更新和失败回滚(`web/ai-providers`)。
  - 在 Codex provider 编辑抽屉中新增连通性测试,可选择测试模型并通过 `/v1/responses` 验证当前配置(`web/ai-providers`)。


## 1.9.1-1

- Sync upstream image [seakee/cpa-manager-plus:v1.9.1](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.9.1](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.9.1).
- Upstream changelog summary:
  - > 2 commits · 21 files changed · +1567 / -140
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.9.1/docs/release-notes/v1.9.1-en.md)
  - 本次补丁发布修复 Codex quota 在手动刷新、页面重载和多 auth file 场景下的状态持久化与隔离问题。前端现在会保留成功的手动 quota 刷新结果,并避免旧的 usage header 或检查结果覆盖更新、更准确的 quota 状态。
  - 持久化成功的手动 Codex quota 刷新结果,页面完整刷新后仍可复用最近一次有效结果(`web/quota`)。
  - 按 auth file identity 与 auth index 隔离 Codex quota 状态,避免同名文件或不同账号复用过期、错配的 quota 结果(`web/auth-files`)。
  - 当存在更新的 quota 或 header 数据时,抑制较旧的 Codex inspection 与 usage-header quota 信号,减少过期限额状态误报(`web/auth-files`, `web/quota`)。


## 1.8.1-1

- Sync upstream image [seakee/cpa-manager-plus:v1.8.1](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.8.1](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.8.1).
- Upstream changelog summary:
  - > 12 commits · 38 files changed · +1651 / -336
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.8.1/docs/release-notes/v1.8.1-en.md)
  - 本次发布改善 quota、实时监控与认证文件体验:新增 quota 账号与通知遮罩,让敏感账号信息更适合截图和共享;实时监控补充 reasoning token 展示并修复失败提示溢出;OpenAI provider、Antigravity 订阅和 reauth 检查结果也获得了更稳定的状态处理。
  - 新增 quota 账号遮罩,并在 quota 页面提供遮罩状态控制,降低截图或展示时暴露账号信息的风险(`web/quota`)。
  - 新增 quota 通知遮罩,让 quota 区块中的通知信息也能按当前隐私设置隐藏(`web/quota`)。
  - 为 reauth 检查结果增加显式删除入口,便于清理不再需要的检查记录(`web/monitoring`)。


## 1.7.0-1

- Sync upstream image [seakee/cpa-manager-plus:v1.7.0](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.7.0](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.7.0).
- Upstream changelog summary:
  - > 72 commits · 103 files changed · +23372 / -1083
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.7.0/docs/release-notes/v1.7.0-en.md)
  - 本次发布围绕监控与用量分析展开:新增完整的 Usage Analytics 工作区,将模型、API Key、凭证、热力图与异常明细统一到可钻取的分析视图中;后端同步扩展监控聚合、筛选、时区与执行上下文能力。Codex 检查、账号处理策略与仪表盘统计也获得了多项可用性和准确性修复。
  - 新增用量分析工作区,支持概览、趋势、模型、API Key、凭证与热力图钻取(`web/usage-analytics`)。
  - 用量分析筛选器、当前 tab 与 drilldown 状态可持久化,跨刷新保留分析上下文(`web/usage-analytics`)。
  - 引入共享 ECharts 渲染层,为监控与用量分析提供更丰富的图表呈现(`web/charts`)。


## 1.6.0-1

- Sync upstream image [seakee/cpa-manager-plus:v1.6.0](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.6.0](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.6.0).
- Upstream changelog summary:
  - > 18 commits · 98 files changed · +2310 / -2233
  - > [English ->](https://github.com/seakee/CPA-Manager-Plus/blob/v1.6.0/docs/release-notes/v1.6.0-en.md)
  - 本次发布聚焦 CPA Manager Plus 的 API 表面收敛与插件生态安全加固:后端清理了无效的短路径回退与多余的 worker helper,前端将第三方插件安装改为强制确认,同时新增 Codex 提供商联通性测试与 Claude 模型发现恢复,统一了出站 HTTP 超时。配套移除了 ampcode 提供商集成,文档同步更新。
  - 日志增量拉取支持 cursor 分页(`web/logs`)。
  - Codex 提供商联通性测试(编辑页)(`web/codex`)。
  - 第三方插件安装需输入 repo slug / plugin id 强制确认(`web/plugins`)。


## 1.4.2-1

- Sync upstream image [seakee/cpa-manager-plus:v1.4.2](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.4.2](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.4.2).
- Upstream changelog summary:
  - > 6 commits · 35 files changed · +2598 / -755
  - > [English ->](./v1.4.2-en.md)
  - 本次发布聚焦 Codex 配额体验与 provider 配置兼容性。管理端现在能识别 Codex Team 的月度配额窗口，避免短窗口耗尽时误判为账号不可用；前端补齐 reset-credit 消耗入口，并在 provider 编辑流程中保留 v1.16 新增字段，减少保存后配置丢失风险。
  - Codex 配额卡片支持 reset-credit 消耗操作，包含确认流程、状态刷新、reset 可用性与订阅元数据展示，以及本地化文案和测试覆盖。(`quota`, `web`)
  - Manager Server 将 Codex `plan_type` 纳入配额窗口分类，Team secondary window 缺少 duration 时会按月度配额处理，避免短窗口耗尽但月度配额仍可用时误停账号。(`manager-server`, `codexinspection`)
  - Provider 编辑 drawer、完整编辑页、API transformer 与 model entry helper 现在会保留 CPA v1.16 的 disable-cooling、Claude CCH signing、cloak cache-user-id、图片/思考模型元数据，并把未知原始字段合并回保存 payload。(`ai-...


## 1.4.1-1

- Sync upstream image [seakee/cpa-manager-plus:v1.4.1](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.4.1](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.4.1).
- Upstream changelog summary:
  - > 9 commits · 23 files changed · +3691 / -603
  - > [English ->](./v1.4.1-en.md)
  - 本次发布在 v1.4.0 的基础上收尾账号动作自动停用的诊断与可观测细节，统一 auth file 解析路径，并补齐 quota cooldown 的配置文档。AI Providers 的新增/编辑交互顺势合并到 drawer 与 tab 联动的流程中，进一步减少冗余入口切换；worker 与 collector...
  - AI Providers 新增/编辑配置改为 drawer 形式，并在已选中 provider tab 时支持直接新增，减少冗余入口切换。(`ai-providers`)
  - 账号动作 opt-in 自动停用补齐诊断日志，覆盖命中/跳过/成功/失败路径，便于复盘。(`account-actions`)
  - 监控账号状态停止跨 provider 串扰 auth file 元数据，provider 切换时身份信息保持一致。(`monitoring`)


## 1.3.0-1

- Sync upstream image [seakee/cpa-manager-plus:v1.3.0](https://hub.docker.com/r/seakee/cpa-manager-plus).
- Upstream project: [seakee/CPA-Manager-Plus](https://github.com/seakee/CPA-Manager-Plus).
- Upstream release: [v1.3.0](https://github.com/seakee/CPA-Manager-Plus/releases/tag/v1.3.0).
- Upstream changelog summary:
  - > 7 commits · 28 files changed · +1819 / -296
  - > [English ->](./v1.3.0-en.md)
  - 本次发布继续增强 Auth Files 管理体验，新增账号级批量控制、账号补丁基础能力和更可读的默认认证文件名，减少批量导入、编辑和识别认证文件时的重复操作。同时，Codex 巡检会正确处理已停用 workspace，配置与巡检页面复用新的 segmented tabs 组件，提升多模式切换的一致性。
  - Auth Files 新增账号级批量控制，可在账号维度批量处理认证文件相关操作。(`auth-files`)
  - Auth Files 增加账号级 patch primitives，为更细粒度的认证账号更新提供基础能力。(`auth-files`)
  - Auth Files 生成更可读的默认认证文件名，降低导入后识别账号和来源的成本。(`auth-files`)


## 1.2.1-1

- Sync upstream image to v1.2.1.


## 1.1.1-1

- Sync upstream image to v1.1.1.


## 1.1.0-1

- Sync upstream image to v1.1.0.


## 1.0.1-1

- Add CPA Manager Plus CPA panel mode helper as a Home Assistant add-on.
