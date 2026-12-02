<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cover-dark.svg">
  <img src="assets/cover-light.svg" alt="Built with Devin" width="100%">
</picture>

<br/>

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)

<sub>维护者 [@darega0mae](https://x.com/darega0mae) · 教程体系：[Build with Devin curriculum](CURRICULUM.zh.md) · [收录你的项目](CONTRIBUTING.md)</sub>

<sub>**17** 个有据可查的 Bot 部署 · **46** 个企业案例 · **9** 个已发布产品 · **47** 个工具与集成 · **43** 篇实战报告</sub>

<sub>[English](README.md) · 简体中文 · [日本語](README.ja.md) · [Português](README.pt.md)</sub>

</div>

> *非官方社区项目 —— 与 Cognition AI 无关联、未获其背书或赞助。"Devin" 是 Cognition AI 的商标。品牌素材依照 [devin.ai/brand](https://devin.ai/brand) 官方品牌包使用。官方文档：[docs.devin.ai](https://docs.devin.ai)。*

**Built with Devin** 是一个*经过核实*的登记表：每一条目都链接到实名部署、真实代码仓库或已发布的记述 —— 不收空谈，不收营销转述。收录标准见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 目录

- [Build with Devin 教程体系](#build-with-devin-教程体系) —— 23 篇四语言实证指南
- [Devin Bots —— 官方产品](#devin-bots----官方产品) —— 部署实录、可复用模式、官方数据、22 个官方模板
- [用 Devin 做出的产品](#用-devin-做出的产品) —— 代码由 Devin 撰写的已发布软件
- [企业级部署](#企业级部署) —— 带硬指标的公开客户案例
- [Bots 与接入面](#bots-与接入面) —— 把 Devin 接进 Discord、Telegram、Slack 等产品
- [SDK 与 API 工具](#sdk-与-api-工具)
- [围绕 Devin 的工具](#围绕-devin-的工具) —— 社区*为* Devin 造的东西
- [模式与实战文章](#模式与实战文章) —— 有据可查的真实用法
- [社区媒体](#社区媒体)
- [官方资源](#官方资源)

## Build with Devin 教程体系

原先独立维护的 `build-with-devin` 教程集现已并入本仓库。从 [CURRICULUM.zh.md](CURRICULUM.zh.md) 开始，或直接浏览站点上的[指南索引](https://till3005.github.io/built-with-devin/guides/zh/index.html)：**23** 篇证据驱动指南，覆盖 **4** 个阶段、**4** 种语言，每个模式都逆向自实名部署。

## Devin Bots —— 官方产品

发布于 **2026 年 11 月 17 日**（[官方公告](https://devin.ai/blog/introducing-devin-bots) · [文档](https://docs.devin.ai/work-with-devin/bots) · [Fortune 独家报道](https://fortune.com/2026/11/17/exclusive-cognition-bets-on-devin-bots-coding-agents-in-challenge-to-anthropics-duet-and-openais-dots/)）。Bot 是一个对*结果*负责的持久 agent：它规划工作、为每件事开一个 Devin session、跨周保留记忆，只把需要你判断的决策送到你面前。Bot 栖身在 Slack 和 iMessage 里，按日程或事件触发运行，并通过 grants 把工作交给其他 Bot。Bots 融合了 Cognition 于 2026 年 7 月收购的 Interaction Company（Poke）的技术。

```mermaid
flowchart LR
    A["结果式 prompt<br/><i>拥有这件事，而非一张工单</i>"] --> B[Devin Bot]
    B -->|每个任务开一个| S[Devin sessions]
    S --> P[Pull requests]
    B <-->|持续累积| M[(记忆)]
    B -->|仅在需要判断时| H[需要你介入]
    H -->|你拍板| B
    B -.->|grants| B2[其他 Bot]
```

### 有据可查的部署

| Bot | 属主 | 负责什么 | 公开数据 |
| --- | --- | --- | --- |
| **Android Bot** | Cognition | Devin 的安卓 App，端到端 | 2026 年 9 月 28 日收到 prompt *"your job is to product manage the android app"* —— 自己开工单、每单开一个 Devin session，**44 天**上线 Google Play 公测：合并 1,134 个 PR、344,651 行 Kotlin、2,841 个截图测试。人类全程只发了 **183 条消息** —— 其中 22 天零干预 —— **88% 的 PR 由它自己合并**。**11/23 正式 GA、与 iOS 完全对齐**——从零 Android 工程师到上线维护，全程只有它。 |
| **Layout Bot** | Cognition | Devin web app 的布局偏移回归 | 每 3 小时构建生产 `main`，模拟首次/重复/延迟请求访问，把回归追溯到引入它的 PR，开出带前后对比视频的修复。**3 周 159 个 PR；卡顿 −70%。** |
| **Super Jenny** | Jenny Xu（社区） | 一整个手游工作室 | ~20 个 Bot（dev、Unity、发布、UI、iOS、Android、真机测试）由一个编排 Bot 统领；唯一的人类每天用**表情**回 4 次汇总 Slack 帖。约 50 → **每周 1,900 个 PR**，工作室营收 6 倍，周更发布。已上架为社区模板 **SuperJennyStack**。她随后又做了 **BotSpeak** —— 省 token 的 bot 间简语（ASD-STE100、ACK 代号、emoji 回执；完整语句只留给人类）：6 天内 bot 自主决策 **12×**。（[Jenny 的推文](https://x.com/xujennyc)、[BotSpeak 帖](https://x.com/xujennyc/status/2123111543105868166)） |
| **dabit3 的舰队** | Nader Dabit（Cognition DevRel） | 个人 5-Bot 组织 + 一个游戏工作室 | **CTO** bot：管全部会话/仓库，VIP iMessage 通道可短信直达每个 bot。**Auto(mation)Bot**：跑他的个人自动化，汇报延迟与效率建议。**DevCommunityBot**：在 Sheets/Notion 上运营大使计划，搭小型数据可视化应用。**DevRelBot**：文档 + 教程视频 —— *它有自己的电脑、自己的 Devin/GitHub/Linear 账号和 ElevenLabs 声纹克隆*，自己开浏览器录真实 UI。外加 **Windfable**：iPhone Duo 上的 Unity iOS RPG，~10 个 SuperJennyStack Bot 每人配专属 macOS+Xcode+Unity，测试折叠/展开双态并附前后截图 + 实机视频。（[入门长文](https://x.com/dabit3/status/2122755275182469515)） |
| **Onboarding QA Bot** | Cognition（Walden Yan） | 30+ 条 onboarding 流程的 24/7 QA | 自维护 Playwright 脚本、agent 任务队列，以及它自己搭的实时看板 —— "找到的 bug 远超我有耐心去挖的数量"。（[@walden_yan](https://x.com/walden_yan)） |
| **"Phil"** | Harvey | 协作式 Word 兼容编辑器引擎 | ~30 个 agent 用 **3 周、零人类工程师** 写出 100 万+ 行 Rust + TypeScript —— 全程对照真实 Microsoft Word 行为和模拟律师谈判验证；人类通过记忆 + 决策日志掌舵。（[Gabe Pereyra](https://x.com/gabepereyra)） |
| **共享 Bot 舰队** | Decagon | on-call、DevEx 优化、讨论串路由 | beta 期间 Slack 里跑了 50+ 个共享 Bot；一个 Chief of Staff Bot 决定何时、如何开新讨论串。（[@tylerxdev 的推文](https://x.com/tylerxdev/status/2122743518712287400)） |
| **AutoResearch 回路** | Decagon | 一个推理研究实验室 | 一个 Devin 当编排者；子 agent 并行追逐相互竞争的假设；每个想法都在 Modal GPU 上用回放的生产流量验证 —— **每 GPU 吞吐最高 2.5×**（[完整长文](https://x.com/DecagonAI/article/2115511110120120437)、[@devindevelopers](https://x.com/devindevelopers/status/2115601107581821172)）。 |
| **Frankie 的组织** | Mark Fenner（社区） | 个人 agent 舰队 | 四个分工各异的 Bot，由 "Frankie, my Chief Agent" 协调并把汇总上报回来（[演示](https://x.com/markfenner/status/2122740244328145211)）。 |
| **tigsbot** | @0xtigs（社区） | 个人多项目舰队 | 每个项目占一个 Slack 频道、由一个 Bot 运营；一个 Chief-of-Staff Bot 回答 "所有项目最新进展？" 并在*他自己*成为瓶颈时戳他；专职 Bot 管理单许可证或复杂安装的软件（[配置](https://x.com/0xtigs/status/2122742784176034056)）。 |
| **奖励制 Chief-of-Staff** | Avinash（Cognition，MENA） | 个人 bot 舰队的每日站会 + 奖励 | 借鉴 SuperJennyStack 的汇总模式：一个 Bot 每天评审其他所有 Bot 并"奖励"干得好的，让舰队自我改进——他建议新手把这个作为第一个部署。（[报道](https://news.sulat.com/2026/11/18/devin-bots/)） |
| **Electra** | Basis | 内部工具 + 代码，自主导向 | 一个有名字的 Devin 队友（Bots 之前）：自己决定该做什么、写码并测试、给内部工具推更新、反过来推动团队 —— Basis 给每个税务 agent 跑一条 20 天的长线程（[帖子](https://x.com/trybasis/status/2113307030203089189)、[20 天线程](https://x.com/trybasis/status/2120658137766100992)）。 |
| **个人数据 Bot** | Bryan Johnson | 健康数据综合 + 给家人汇报 | 一个 Bot 把多年的生物指标和脑扫描数据综合成单一读数；另一个每天给他母亲发一条他的近况短信。（[帖子](https://x.com/bryan_johnson/status/2122814114976383406)） |
| **网球数据 Bot** | Venus Williams | 职业网球备战 + 比赛数据分析 | 七届大满贯单打冠军用 Devin Bots 打理职业网球备战——研究对手打法、按温湿度调球拍、比赛数据分析、饮食和休息安排。（[Cognition 视频](https://x.com/cognition/status/2123093354196140285)、[@walden_yan](https://x.com/walden_yan/status/2123105884125671605)） |
| **Manim 维护 Bot** | Grant Sanderson（3Blue1Brown）| Manim 仓库 issue 预检 | 数学科普频道主理人把每支 3Blue1Brown 视频背后的开源动画引擎交给 Devin Bot 维护——**96.6k stars、7,936 forks、月下载 25 万**——Bot 处理 issue，他专心做数学。（[Cognition 视频](https://x.com/cognition/status/2123813355538239878)） |
| **Exa「agent 岛」舰队** | Exa AI Labs | 全软件栈的训练任务 + CI | 工程师把训练任务管理和 CI 工作流交给 Devin Bots，用「魔兽风 agent 岛」视图盯盘——「去散个步，让 Devin Bots 干活」。（[Devin Central](https://devincentral.com/news/editorial-exa-adopts-devin-bots-across-its-software-stack-using-a-warc)；Cognition 11/19 官宣） |
| **GTM 工程舰队** | Cognition（Will Hunter） | 营收工作流：客户/公司数据、signals、Salesforce、GTM 应用、安全 | 每条工作流由一个共享 Bot 负责——两个同事 + Bot 成群聊，不再当人肉代理在各自会话间传话；一个 Bot 并行跑 ~10 个任务，需要你时主动叫人（自称「感觉团队在 10 倍化」）。他的主 Bot 起名 **Ultron**。（[帖子](https://www.linkedin.com/posts/wlhunter_with-devin-bots-officially-out-and-a-couple-activity-7528555142300848128-56WF)） |

### 有据可查的模式

- **结果式 prompt** —— *"You own the Android app now. Keep it at feature parity with iOS."* 给 Bot 一个目标，而不是一个待办清单。
- **Bot 间交接** —— grants 让 QA Bot 发现 bug 后拉 Developer Bot 来修，在 staging 复测，再由 PM Bot 向频道汇报状态。
- **定时巡检** —— 按 cron 盯着告警频道的 Bot，拥有这个检查项，回归时自己开修复（Layout Bot 模式）。
- **汇总上报** —— 一个监督 Bot 把每个下级 Bot 待决策的事收集进一条讨论串（SuperJennyStack 模式）。
- **Bots × Apps** —— Bot 维护 Devin Apps：自动建新页面/功能并适配变化；Bots 和 Apps 钉在同一侧导航栏（[@dabit3](https://x.com/dabit3)）。
- **Living evals** —— 定时 Devin 读生产 trace，按行为分组，在系统完整副本（绝不 mock）里回放失败，并把每个失败冻结成 eval PR —— 资产是 skill 文件，不是 eval 本身（Rox：覆盖率 72% vs 手写 43–57%）。
- **Bots 反过来调 Devin** —— Walden 的 bot 盯用户反馈、回放 prompt、跑实验、造 eval 集，并调 Devin 自己的主动性/自主度参数 —— Bots 造 Bots（[推文](https://x.com/walden_yan/status/2122740852091216274)）。
- **有自己账号的 Bots** —— DevRelBot 能自己录教程视频，是因为它像员工一样被开了全套账号：自己的电脑、自己的 Devin/GitHub/Linear 账号、自己的 ElevenLabs 声纹 —— 它登录 Devin 录的是真实 UI。
- **Bot 间通信协议（BotSpeak）** —— 20+ 个 Bot 每天产生 700+ 条消息；Jenny 用一套 bot 间简语（ACK 码、简化英语、emoji 回执）解决了收件箱崩溃，只有对人才用完整句子 —— 6 天内 bot 自主决策提升 12 倍。
- **基准锚定的 swarm** —— Harvey 的教训：当工作能对照可靠基准验证时（真实 Word 行为），小团队可以安全地指挥大规模 swarm。
- **一条工作流一个共享 Bot** —— 同事们在群聊里直接和 Bot 打交道，不再在各自会话间传话；Bot 成了这条工作流的门面，底下自己跑会话和自动化（Cognition GTM，每个 Bot 并行 ~10 个任务）。

### 公开结果

发布前几周有 **1,000+ beta 测试者**。测试者每条消息合并的 PR 数提升 **4.5×**；Cognition 每周合并 2,000+ PR，合并吞吐提升 40 倍，并实现了**单一自主目标产出 1,000+ PR**。早期客户包括 **Decagon、Fireworks AI、Reducto**，上线两周内用量增长 10 倍（[Fortune](https://fortune.com/2026/11/17/exclusive-cognition-bets-on-devin-bots-coding-agents-in-challenge-to-anthropics-duet-and-openais-dots/)）。

其他有据可查的用法：固件开发、bot 团队打造的**前沿推理引擎**、网球数据分析、财务自动化（trybasis：20 小时 → 30 分钟）、swyx 的一周试用（AEO、QA、跨平台移植、个人事务、视频剪辑 —— [他的总结](https://x.com/swyx/status/2122746401482592549)）、大使 **Chris Wozniczek** 用 Slack 运营自己的建站工作室（冷邮件外联、客户预览）、**Nick White**（Helionova）的早期 Bots 测试，以及 Cognition 研究团队把"数周压成数天"（[@silasalberti](https://x.com/silasalberti)）。完整记述见[复现指南](docs/reproducing-devin-bots.md#reported-usage-beyond-cognition)。

### 官方模板库

[公开模板市场](https://devin.ai/bots/templates)上 22 个现成 Bot（[模板文档](https://docs.devin.ai/work-with-devin/bots/templates)——模板建的 Bot 不带任何连接、密钥或记忆；「Share as template」可发布你自己的），外加 **SuperJennyStack** 等社区模板：

| 模板 | 职责 |
| --- | --- |
| Software Factory | 在指定产品区域里找 bug、打磨点、性能和重构机会；每次开一个小 PR 并附可运行证明 |
| Product Engineer | 把工单或需求做成经过测试的 PR 并走完评审 |
| QA Engineer | 在真实浏览器里测每个 PR，回传通过/失败的录屏 |
| Anomaly Watcher | 每天两次扫描产品 + 业务数据，找监控覆盖不到的问题 |
| Code Reaper | 每周清理死代码，一次一个安全 PR |
| Chief of Staff | 盯频道、发进展、把工作派给团队并跟到完成 |
| Migration Engineer | 把一次大迁移拆成可追踪的小 PR，附进度看板 |
| Latency Optimizer | 找最慢的端点/任务/查询；每周一个带前后对比的提速 PR |
| iOS Engineer | SwiftUI 功能 → PR + TestFlight 构建 |
| Android Engineer | Kotlin 功能 → PR + 内测构建 |
| Internal Tools Engineer | 在你的技术栈上搭管理后台和内部工具 |
| Data Analyst | 回答数据问题，附图和背后的查询 |
| Devin Coach | 用你自己的使用数据教团队用好 Devin |
| Code Health Engineer | 过期 flag、老旧依赖、CVE → 安全小 PR |
| Technical Writer | 合并后让 repo wiki 和图跟上 `main` |
| Compliance Engineer | 从代码里收集合规证据，控制项失效时告警 |
| DevinDash | 在 DoorDash 上给团队订餐——找营业中的店、组购物车、下单（玩票模板；同时证明 Bot 能干非写码杂务） |
| CI Doctor | 用压力重跑和计时证据修 flaky tests 与慢构建，且不重复已有修复 |
| Customer Lead | 跟踪客户问题和后续事项，准备晨报，并起草由人类发送的回复 |
| PR Shepherd | 为合并准备 PR、检查当前人类审批，并在合并前询问作者 |
| Release Tester | 审查测试结果、复现失败、修复回归，并沉淀已验证测试目录 |
| Poke | 你短信里那个 Poke，现在干真工程——修 bug、开 PR、催 review（被收购的创业公司，如今成了模板） |

**[→ 复现指南：如何重建每一个有据可查的 Bot](docs/reproducing-devin-bots.md)** —— 扩展教程版见已并入本库的 **[Build with Devin 教程体系](CURRICULUM.zh.md)**

站点：**[till3005.github.io/built-with-devin](https://till3005.github.io/built-with-devin/)**（Devin 风格的注册页）· 深度文档：**[Devin Bot 解剖](docs/devin-bots-anatomy.md)**（六个有据可查的机制 + 数字真正说明了什么）· **[Devin 经济学](docs/economics.md)**（所有已发表的成本/回报数字汇一册 —— 另有[在线版](https://till3005.github.io/built-with-devin/economics)）

<p align="right"><a href="#readme">back to top</a></p>

---

## 用 Devin 做出的产品

真实软件，Devin 写的代码 —— 不是演示，是已发布的产品。

- **[Eon 的 Era](https://devin.ai/customers/eon)** —— 用于训练和评估 AI agent 的仿真企业（74 套忠实还原的厂商系统：Salesforce、Slack、Zendesk、Jira……）。**98% 的合并 PR 由 Devin 撰写**，300+ 个全天的 session，2,720 个 session 由其他 session 发起。
- **[Courtyard 的 Quick](https://courtyard.io/blog/post/from-a-slack-link-to-production-in-under-48-hours-cloning-shopifys-quick-with-devin)** —— Courtyard 复刻了 Shopify 内部静态站点部署器 "Quick"：从一条 Slack 链接到生产服务（Go、Cloud Run、Bazel、Terraform、SSO、git 后端）只用了 **~21 小时**，全部由 Devin 撰写。
- **[Frontierfood](https://samyok.com/frontierfood/)** —— Cognition 工程师 Samyok Nepal 用 Devin Voice 爬 Google 评论，按位置画出美食的帕累托前沿（[帖子](https://x.com/samyok/status/2098155977199743367)）。
- **Flappy Asher** —— Russell Kaplan（Cognition 总裁）让 Mac VM 上的 Devin 把婴儿照片做成游戏素材并发布了成品 —— 已上架 TestFlight（[帖子](https://x.com/russelljkaplan/status/2100280085999919555)）。
- **[Try Devin vending machine](https://github.com/dabit3/vending-machine)** —— dabit3 的活动发码机（Next.js + Convex + Clerk）：参会者在活动页输邮箱领 Devin 额度码。`devin-ai-integration[bot]` 是仓库头号贡献者（266 commits）；线上 [trydevin.ai](https://www.trydevin.ai/)。
- **[GymClass](https://seed.horacioh.com/writing/how-i-built-a-full-booking-system-as-a-side-project-with-devin-as-my-engineering-partner)** —— Horacio Herrera 给真实武术馆做的订课与学员管理系统（TS/Bun/React/Hono/tRPC，Cloudflare）：一个月功能量，全部在手机上会议间隙指挥 Devin 完成——含订课架构重写和 Vitest→Bun 迁移。

- **[Spraycash](https://spraycash.onrender.com)** —— 一个在线收付款浏览器站点，整套 UI 在 Devin 聊天里逐条 art-direct 出来（Kimi K3）：每句 prompt 都公开在[构建记录](https://dev.to/ibrahimpima/designing-the-spraycash-ui-with-kimi-k3-in-devin-4l2f)，代码在 [fozagtx/spraycash](https://github.com/fozagtx/spraycash)。
- **CosmosOS + NEXI** —— 一位高二学生在 Max 上一个月的出货三件套：CosmosOS——他自己命名的 Linux 发行版，上课期间由 Devin 构建；NEXI——一组本地模型；外加一个多 agent IDE（[完整自述](https://ravtheman.medium.com/im-17-and-for-one-month-devin-was-my-entire-engineering-team-here-s-everything-i-learned-183d59099384)）。
- **[SupaSEO](https://supaseo.dev)** —— Noah Zixin Zhang 的本地 SEO + AI 引用追踪器（Google Maps/自然排名，外加 ChatGPT/Perplexity 有没有引用你；自带 key 按量扫描，一次性 $99）：整个 app 由一支 **8 个 Devin Bot 的舰队 ~48 小时端到端建成**——Chief of Staff Bot 把活路由给一个 product-lead Bot 再分派给专家 Bot，~951 个 commit，人类只写了落地页（[发布帖](https://x.com/noah_z_zhang/status/2124146220159377769)、[活动/搭建帖](https://x.com/noah_z_zhang/status/2124158990221259110)）。

*知道有 Devin 做出的已发布产品？[收录它](CONTRIBUTING.md)。**

### 有趣的小作品

小而美的构建 —— 证明同一台机器也能做好玩的事。

- **[iPhone Duo 上的手游](https://x.com/xujennyc/status/2121625134029209929)** —— Jenny Xu 和 Nader Dabit 在折叠机上折腾 Devin 做的手游；Devin [自己就能构建和测试 Duo app](https://x.com/DevinAI/status/2111161066403123653)，还能规模化（[dabit3](https://x.com/dabit3/status/2112939574133760190)）。
- **Devin 的自画像** —— Bryan Johnson 让 Devin 画出它眼中的他（[帖子](https://x.com/bryan_johnson/status/2122818486800191842)）。
- **岗位被 Bot 顶掉的 CoS** —— Cognition 一位新任 chief-of-staff 第一周：醒来发现新的 Chief of Staff Bot 已经在干他的活（[帖子](https://x.com/arirbrown/status/2122789909731872882)）。

<p align="right"><a href="#readme">back to top</a></p>

---

## 企业级部署

带硬指标的公开客户案例（[完整索引](https://devin.ai/customers)）：

| 公司 | 部署方式 | 公开结果 |
| --- | --- | --- |
| [Nubank](https://devin.ai/customers/nubank) | 数百万行、8 年历史的 ETL 单体 → 子模块 | 工程效率 8–12×，成本省 20×；微调过的 Devin 把 ~40 分钟/任务压到 ~10 |
| [Wayfair](https://devin.ai/customers/wayfair) | 全组织云端 agent | 1,600+ 工程师全员投入 |
| [The Access Group](https://devin.ai/customers/access-group) | 250 个产品、2,000+ 工程师的 Devin | 工程产出 5× |
| [EBANX](https://devin.ai/customers/ebanx) | Devin 当主要作者 | **92% 的合并 PR 出自 Devin** |
| [Gumroad](https://devin.ai/customers/gumroad) | 核心仓库上的 Devin | Devin 是该仓库的**头号贡献者**：1,500+ 合并 PR |
| [Finch](https://devin.ai/customers/finch) | Slack→Linear 接入 → 日志/追踪调查 → 浏览器实测 → 当天出 PR | **合并 3,000 个 PR，省约 20 个工程师月**；上 Devin 前每天 20 个请求只能处理 3–4 个——「最大的解锁是并行能力」|
| [Comarch](https://devin.ai/customers/comarch) | 20 年、千万行 ERP 重建 | 全系统现代化进行中 |
| [AngelList](https://devin.ai/customers/angellist) | 事故分诊 + 数据迁移 | Devin Oncall **70%** 事故首轮定位根因，而他们自建的 Claude SDK agent「Sky」只有 **20%**——每周约 20 起事故、50% 端到端办结（[Oncall 案例](https://devin.ai/customers/angellist-oncall)）；Redshift→Snowflake 快 5.2× |
| [Modal](https://devin.ai/customers/modal) | 事故响应 | 80% 的事故在工程师打开线程前已完成初查 |
| [Reducto](https://devin.ai/customers/reducto) | Devin Oncall 当一线响应 | 工程师几乎不再被 page |
| [Eight Sleep](https://devin.ai/customers/eight-sleep) | 全公司 Devin（含非工程师） | **交付量 8×**；客服经理 1 小时内自建端到端 pipeline+看板；利润预测模型迭代约一周后月度回测误差 <10% |
| [Exa](https://devin.ai/customers/exa) | 端到端交付；仓库做成完全云端可自举 | 工程师本地不拉代码也能上生产；一个多周会话把测试系统契约滚过 **~30–40 个 PR**；新工程师从没配过本地环境 |
| [RV Tech](https://devin.ai/customers/rvtech) | Rivian × VW 合资，软件定义汽车 | **测试生成 10×**（模块化 Playbook 日产 1–2 → 10–15 个）；定时故障分类流水线每月在约 4,000 个工单上省回 **2,000–4,000 工程小时**；并行 agent 15 分钟内分类 52 个工单（[HIL/SIL 部署复盘](https://cognition.com/blog/how-to-automate-failure-triages-and-10x-test-generation-what-weve-learned-deploying-ai-across-hilsil-workflows)，厂商口径）|
| [Melius](https://devin.ai/customers/melius) | 以云端会话为主界面；每日 automation 清扫停滞超 7 天的 PR、修测试、@人 | **~100 PR/天**；8 人团队「干出 100 人的活」|
| [Hamming](https://devin.ai/customers/hamming) | 「Devinable」任务框架——有界+规格清晰+客观评估；代码库为 agent 优化（函数式>OOP、eval 驱动） | **占总代码量 25%**，与两位人类工程师并列第一贡献者 |
| [Airbyte](https://devin.ai/customers/airbyte) | 连接器维护 | 维持 700+ 连接器运行 |
| [Litera](https://devin.ai/customers/litera) | QE Evolution——专职 Devin agent 嵌进各 scrum 团队；设「AI composer」岗位 | **回归周期缩短 90%**；ILTACON 前 3 周交付 5 个产品；30 天 90+ 工程师活跃；~250 人「跑出一千人的速度」|
| [Ramp](https://devin.ai/customers/ramp) | 技术债清理 | **每周 80 个合并 PR，省 10,000+ 工程师小时**；由一个小而熟 Devin 的团队运营 |
| [Linktree](https://devin.ai/customers/linktree) | 功能 + 客户 bug 流水线 | 上月 ~300 个 PR 撰写 / ~100 合并；团队的条件反射变成了 "can I just Devin it?" |
| [Bilt](https://devin.ai/customers/bilt) | 全组织铺开 | 2 月以来 800+ 合并 PR，周均 ~117；发布后**其 Devin Bots 单周合并 ~1,600 PR**——工程 VP Will Laughlin（[Bots 评价](https://devin.ai/bots)）|
| [Rohlik Group](https://devin.ai/customers/rohlikgroup) | agent 驱动的杂货零售 | 工程吞吐 2×；含仓储机器人在内的自动化上线快 4×；50+ MCP 集成 |
| [Crosby](https://devin.ai/customers/crosby) | AI 原生律所；automation 为每条 Slack bug 报告+Sentry 告警起会话；律师评审反馈由 Devin 归类分组 | 每天 20–40 个 bug/告警首查，~5 分钟/个；**Sentry 告警噪声 −50%**；法务团队扩 5×，值班仍 1 名工程师 |
| [Endava](https://devin.ai/customers/endava) | 企业级全员配置 | 2,000+ 员工上平台；四个月 3×；PR 合并率 78% |
| [Tavrn](https://devin.ai/customers/tavrn) | HIPAA 租户内（SSO/权限范围/审计日志）Slack 派舰队，跨工程/运营/客服/销售；每日 automation 重查质检失败案 | 8 人队打出 50 人交付；**6 周 1,800+ PR**（已评审合并率 ~80%）；**上月合并代码 93% 由 Devin 产出**；告警→调查中位 **35 秒** |
| [Itaú](https://devin.ai/customers/itau) | 巴西最大银行全 SDLC 铺开 | 59 个服务 .NET→Java 迁移**提速 6×、成本 1/5**；800 个 SQL Server 对象迁移 **5×**；~70% SonarQube/Fortify/Veracode 漏洞自动修复；**30 万+ 仓库**持续更新的文档；测试覆盖率 ~50%→~90+%；千人候补名单后，**17,000 人技术组织的 75%** 在用 |
| [Ripple Treasury](https://devin.ai/customers/ripple) | 自动化 bug 分诊（"Guardians 2.0"）+ 非工程人员的代码库问答 | 未分诊积压 **−75%**，每日修 bug 0.5→1.5（**3×**），取消每周两次分诊会；70 名非工程同事在用——4,600+ 次问答 ≈ **省 2,300 工程师小时** |
| [WPP Enterprise Solutions](https://devin.ai/customers/wpp-enterprise-solutions) | 固定总价客户交付的底座 | 真实项目实测 **SDLC 效率提升 30–40%**；Halfords 重构以**少 25% 时间交付 110% 范围**、99.97% 可用性；测试框架迁移 80 人日→8（**10×**）；九个月周活工程师 **4×** |
| [Basis](https://devin.ai/customers/basis) | 会计 AI 创业公司的长任务云代理 | Slack 里 @ 的请求 ~15 分钟后交付；工程师睡前挂 ~10 个 Devin 任务——"目前最好的云代理基础设施"（联创） |
| [Mercor](https://devin.ai/customers/mercor) | 全天候运转的工程组织 | 百亿美金估值的人力智能网络 24/7 跑 Devin（官方案例页） |
| [Hippo](https://devin.ai/customers/hippo) | 保险工程组织全面铺开 | 与 Cognition 合作：用 agentic 构建/测试覆盖 50 州保险规则的产品（官方案例页） |
| [Zeb](https://devin.ai/blog/devin-for-databricks-migrations) | NetSuite→Databricks 交付伙伴 | 一家全球投资咨询客户的 4 周迁移 **2.5 周交付**；一家财富 500 能源公司 8 天迁完 142 个对象到 Unity Catalog |
| [Gamma](https://research.gamma.app/2026/11/template-factory) | 设计模板工厂 + PowerPoint 导入重建 | 每张工单开一个 Devin session，跑 Gamma 自研 agent harness（build→render→critic 评审轮）；数千模板、每个 2–4 小时，人工干预从每套 10–15 次降到 **10 月实现全自动**。PPT 导入由 3 名工程师 + ~10 个 Devin fixer 组成的舰队重建——**3,500+ 次合并**，原本按 5–10 名工程师 × 一年估算的活，几周做完（[导入复盘](https://research.gamma.app/2026/11/pptx-import)） |
| [Odyssey Logistics](https://news.cognizant.com/2026-09-23-Cognizant-and-Cognition-put-autonomous-AI-engineering-into-production-at-Odyssey-Logistics,-with-a-37-percent-net-cost-saving) | 遗留 Access/VBA 表单 → 云原生 OdysseyONE TMS，由 7 人 Cognizant 团队交付、每次变更人工签核 | 相对传统重建 **净省 37% 成本**，且在固定预算与加速排期内；交付吞吐提升约 ⅓；当前阶段已上线（2026 年 9 月新闻稿） |
| **Rox** | Living Evals —— 每周 Devin 读生产 trace，在完整副本中回放失败，开 eval PR | 评测集覆盖**真实用量的 72%**（手写只有 43–57%）（[全文](https://www.rox.com/articles/living-evals-an-eval-suite-that-grows-from-production)、[推文](https://x.com/rox_ai/status/2110779380666617997)） |
| [Philips](https://devin.ai/blog/introducing-code-scans) | Code Scans 早期测试方——数字计算病理学，Enterprise Informatics | 多个仓库 **~96% PR 合并率**；测试期内估算节省 **700+ 工程师小时**（launch 帖中客户原话） |
| **Cognition**（内部） | 软件工厂：自闭环 PR 流水线（bug 报告→合并→监控→维护）、小 pod + 每小时重建的抛弃式 VM + Docker Compose mock；给 agent 可度量目标 | **一年内合并 PR 吞吐 40×，人员仅 2.7×**——人均效率 >10×（[Walden Yan，AI Engineer](https://aietalks.com/talks/40x-more-merged-prs-with-2-7x-the-engineers)）|
| **Gap Inc.** | 「site scan」主动式电商可靠性保障：监控用户卡顿/系统异常信号、定位根因、生成修复供工程师审核发布——黑五前上线、贯穿网一及整个假日季 | 假日基线 **7,500 万+ 会话、500 万+ 订单、峰值 1,500 单/分钟**；Gap 估计挽回「数百万美元销售额」——CTO Sven Gerjets 出面背书（[报道](https://devincentral.com/news/editorial-gap-inc-deploys-devin-ai-agent-to-support-holiday-e-commerce)，二手媒体） |
| [Evinova](https://devin.ai/customers/evinova) | GxP 合规交付 | GxP 文档快 8×；迁移快 3×；66% 边界清晰的 bug 被自主修复 |
| [Compiled Health](https://devin.ai/customers/compiledhealth) | 临床基准构建 | 2 名研究员 2 个月 = 5–6 名工程师的活；~430 工程师小时、~$17/小时 ≈ 给 4 人队添 4 名工程师 |
| [Común](https://devin.ai/customers/comun) | 13 人金融科技团队 | 产出 3×；后端周 PR 50 → 170（四周） |
| [AHEAD](https://devin.ai/customers/ahead) | 8 个生产工作负载 | 相对人工基线**省时 8–40×**；两个工作日内完全上手 |
| [The Citation Group](https://devin.ai/customers/thecitationgroup) | 量化 ROI 的铺开 | 3 个月合并 271 个 PR（80%）；工程效率 +50%；遗留应用刷新成本降 85% |
| [Latent Health](https://devin.ai/customers/latent) | 药房运营 | 人均 PR 比单用 Claude Code 多 30%；50 个在跑的 automations |
| [Crossmint](https://devin.ai/customers/crossmint) | GOAT 开源项目规模化 | 试用期内 Devin 成为仓库头号贡献者 |
| [FE fundinfo](https://devin.ai/customers/fefundinfo) | 1,800 仓库自动化 | 靠测试生成 + 安全修复立刻多出 10% 产能 |
| [GE Aerospace](https://devin.ai/customers/geaerospace) | 受限团队的 story 吞吐 | 三个月内 user-story 产出 ~2× |

其他公开记录的：Citi（40,000 名开发者铺开；10 月活跃工程师 ~14,000 人，Q3 财报会上确认技术供应商支出同比降 30%；据报道产品发布提速 30–40%、30 年遗留代码两天内完成重映射；Scott Wu 预计 2026 年节省 **~$15 亿**——[加密媒体报道](https://devincentral.com/news/editorial-citi-projects-1-5-billion-savings-in-2026-by-bringing-legacy)，未经审计）、Mercedes-Benz、Cognizant 和 Infosys 合作、**AWS 战略合作协议**（9 月——Devin 可经 AWS Marketplace 采购 + Agent Toolkit + 专用 VPC 跑并行迁移与安全积压，[文](https://devin.ai/blog/aws-sca)）、以及 **McKinsey × Cognition 联盟**（11/16——McKinsey 提供项目筛选与基线咨询，Devin 干活；Cognition 称 8 家美国 G-SIB 中 6 家、前 6 大医保商中 3 家是客户，[公告](https://devin.ai/blog/cognition-mckinsey-alliance)）—— 见[客户索引](https://devin.ai/customers)。

<p align="right"><a href="#readme">back to top</a></p>

---

## Bots 与接入面

把 Devin 装进其他产品和频道。

- **[devin-discord-bot](https://github.com/wgtechlabs/devin-discord-bot)** —— 自托管 TypeScript bot，把 Devin 带进 Discord：@ 一下就开 session，进度流回频道。
- **[devin-telegram-bot](https://github.com/wgtechlabs/devin-telegram-bot)** —— 同一作者的 Telegram 桥，接 Devin API。
- **[Buzz for Devin](https://github.com/fenner888/BuzzforDevin)** —— Block 的 Buzz 社区 fork，把官方 Devin CLI（`devin acp`）加为原生 runtime，让每个人带着自己已认证的 Devin 进共享 agent 社区。
- **[devin-sse-proxy](https://github.com/sotayamashita/devin-sse-proxy)** —— 极简 MCP server，让 Claude Desktop 在带 Personal API Key 的情况下与 Devin 的 SSE transport 对话。
- **[devin-flow](https://github.com/xlm/devin-flow)** —— Automations API 上的事件驱动 Devin 工作流可视化编辑器，带 session 追踪（FastAPI + Vue 3）。
- **[OpenAB](https://github.com/openabdev/openab)** —— Open Agent Broker：轻量 Rust ACP harness，把 Discord/Slack（另有 Telegram、LINE、飞书/Lark、Google Chat、企业微信、Teams 的 gateway adapter）桥到任意 ACP CLI——`devin acp` 是一等后端。
- **[Devin Orchestrator](https://github.com/huydx/devin)** —— Go 后端：接 GitHub webhook → 起 Devin 会话或 PR 评审 → 可观测性看板；附带本地 Devin API stub 供开发用。
- **[eventflow-devin-integration](https://github.com/Cognition-Partner-Workshops/eventflow-devin-integration)** —— 合作伙伴工坊参考架构：Azure Monitor 告警 → Azure Function webhook → Devin 调查会话（经 MCP 查 Log Analytics）→ 修复 PR。

<p align="right"><a href="#readme">back to top</a></p>

---

## SDK 与 API 工具

- **[go-devin](https://github.com/gassara-kys/go-devin)** —— Devin API 的 Go SDK。
- **[llm-devin](https://github.com/ftnext/llm-devin)** —— Simon Willison 的 `llm` CLI 插件，用来调 Devin API。
- **[@cognition-ai/sdk](https://docs.devin.ai/sdk)** —— 官方 TypeScript SDK（beta）：一个 `createDevin` 会话 API 同时驱动云端和本地 CLI 会话，附 `devin.api` 类型化 REST 客户端；配套包 `@cognition-ai/ai-sdk`、`@cognition-ai/cloudflare-agents`、`@cognition-ai/harness-devin`。[示例仓库](https://github.com/COG-GTM/devin-sdk-examples)。
- **[devinai](https://pypi.org/project/devinai/)** —— 官方 Python SDK（`usacognition/devin-sdk-python`）。
- **[devin-api-mcp](https://github.com/jsklan/devin-api-mcp)** —— 全覆盖的 Devin API MCP server：sessions、knowledge、playbooks、secrets、schedules、attachments——走 v1 API+个人 key，会话归在*你*名下，另附只读 DeepWiki 工具。
- **[terraform-provider-devin](https://github.com/CognitionAI/terraform-provider-devin)** —— 官方 Terraform provider：经 v3 API 管理 org、git 权限、playbook、knowledge 条目、secrets、schedules、IP 白名单和 IdP 组角色映射。
- **[devin_api（Ruby）](https://github.com/smasato/devin_api_client_rb)** —— 非官方 Ruby 客户端，已发成 gem。
- **[widevin](https://docs.rs/crate/widevin)** —— 轻量 Rust provider 库，封装 Devin 内部机制（鉴权/会话常量、扩展管道）。

<p align="right"><a href="#readme">back to top</a></p>

---

## 围绕 Devin 的工具

社区*为* Devin 造的东西（而不是用它造的）。

- **[DevinX / Devinmaxxing](https://x.com/markfenner)** —— Mark Fenner 给 Devin Desktop session 做的本地模型选择器：经 ACP 接本地权重、自适应成本平衡、推理强度控制。
- **[awesome-devin](https://github.com/Icaro0310/awesome-devin)** —— `devin-*` 开源工具生态：session 搜索、历史导出、知识图谱、eval 框架、备份、fan-out 规划。
- **[devin-judge](https://github.com/Icaro0310/devin-judge)** —— 校准过的本地优先决策层，Devin ACP 后端；无需 API key。
- **[devin-fusion-byok](https://github.com/kuobibulaien/devin-fusion-byok)** —— Devin 扩展（VSIX），把自有模型 API 接进 Devin 的模型选择器并组成 Fusion Lead+Sidekick 预设 —— 不改动应用本体。
- **[devin.cursorrules](https://github.com/grapeot/devin.cursorrules)** —— 5k★ 规则集，把 Cursor/Windsurf 调成 "90% 的 Devin" —— 衡量 Devin 级 agent 行为的参照物。
- **[nix-devin-cli](https://github.com/broady/nix-devin-cli)** —— Devin CLI 的 Nix 打包，macOS 和 Linux 每晚自动更新。
- **[QuotaView](https://github.com/Duoasa/QuotaView)** —— macOS "灵动岛"式 agent 监控：与 Claude/Codex/Grok 并列追踪 Devin Desktop 和 Devin CLI 的 session、审批和额度。
- **[Mako](https://github.com/Verbiflow/mako)** —— 全 agent 本地工作台；经 ACP 接管 Devin 会话 —— 运行、跟随、恢复、跨机迁移。
- **[ax](https://zenn.dev/kuwashima/articles/ax-cross-agent-session-picker)** —— fzf session 选择器，能把 Devin 和其他 18 个 agent CLI 一起恢复（日文）。
- **[Kiro Crew 的 Devin CLI 补丁](https://zenn.dev/dario_okazaki/articles/e5eda2aca4fdd2)** —— 非官方补丁，把 Devin CLI 加进 Kiro Crew 托管 bot 舰队，带逐 bot 权限处理（日文）。
- **[Devin for VS Code](https://github.com/shayanline/devin-vscode)** —— VS Code 内的完整 Devin CLI 聊天面板：`@` 引用工作区上下文、Keep/Undo diff 评审、按工作区恢复会话、CLI 的 instructions/skills/plugins/MCP/hooks 内置设置编辑器。
- **[Devin Switch](https://github.com/ansuman-shukla/devin-switch)** —— 原生 macOS 应用 + CLI，管理多个 Devin CLI 登录：隔离的账号配置、共享本地会话历史、用量/重置时间显示、并发启动。
- **[Devin Token Monitor](https://github.com/TH-Chou/devin-usage-monitor)** —— 原生 macOS 菜单栏应用（附 VSIX），把 CLI 本地 SQLite 指标变成实时成本仪表盘 —— token 趋势、模型占比、逐请求 TTFT/速度、预算告警、CSV 导出、六种语言。
- **[devin-desktop-zh](https://github.com/cby122/devin-desktop-zh)** —— 手工打造的 Devin Desktop 简体中文本地化：33,457 条字符串字典 + 注入/重签名流水线，产出独立的 `Devin 中文版.app` —— 以 Agent Skill 形式发布，整个流程可复现。
- **[devin-desktop-zh (Till3005)](https://github.com/Till3005/devin-desktop-zh)** —— 同名不同做法：简中 + 港台繁体语言包，macOS/Windows/Linux 一键补丁器——不重打包，直接给已装的 App 打补丁。
- **[devin-pstack](https://github.com/Till3005/devin-pstack)** —— 把 poteto 的 pstack 工程技能移植到 Devin Desktop：装一次，每个 agent 都按她的方式工作——内置模式、原则、TDD 与验证。
- **[devin-tui](https://github.com/fenner888/devin-tui)** —— Mark Fenner 基于 `devin acp` 的全屏终端 UI：React + Ink，工具调用、内联 diff、计划视图、按 session 计费。
- **[Devin Remote](https://github.com/zouhall/devin-remote)** —— Devin CLI 会话的浏览器控制台 —— 从任何浏览器（包括手机）驱动本地 Devin：流式聊天、权限、模式、模型、用量统计。
- **[Devin Pocket](https://github.com/BOTOOM/devin-pocket)** —— 移动优先的 ACP Devin CLI 客户端；跑在 Android/Termux、Linux 和 macOS 上。
- **[devin-control](https://github.com/Icaro0310/devin-control)** —— 策略门控的 ACP 客户端：allow/deny/ask 规则下隔离运行 Devin 会话。
- **[devin-subagents](https://github.com/Duro02/devin-subagents)** —— 把 `devin acp` 会话暴露为 MCP 上可生命周期管理的子 agent：并行派发、阻塞 `wait`、中途调向、权限裁决。
- **[Devin Session Exporter](https://github.com/marktwainme/devin-session-exporter)** —— Devin Desktop 扩展，把本地 ACP 会话库导出为 Markdown/JSON/HTML，带筛选和批量导出。
- **[devin-acp-shim](https://github.com/wibus-wee/devin-acp-shim)** —— 透明 stdio 代理，修复 Devin CLI 的会话级 MCP 能力协商 —— 虽小，但为所有 ACP host 解锁了 MCP server。
- **[hindsight-devin-desktop](https://pypi.org/project/hindsight-devin-desktop/)** —— Vectorize 的 MCP 桥：一条命令给 Devin Desktop 接上持久长期记忆 + 常驻 recall/retain 规则。
- **[devin-memory](https://github.com/Sassine/devin-memory)** —— Devin CLI 的零依赖持久记忆：hook 估算 context 占用、快满时提醒，`/memory-save` + `/memory-resume` 跨 `/clear` 存取会话。
- **[devin-explore](https://github.com/Icaro0310/devin-explore)** —— `devin-*` 舰队的旗舰：诊断本地安装（store/schema/lock/config，附修复建议）、导出会话历史、FTS5 全文搜、会话/项目/文件知识图谱，并把会话卷成按仓库的状态报告。全本地、零遥测。
- **[devin-assure](https://github.com/Icaro0310/devin-assure)** —— 验证单仓：`devin-qa-pack` 审计会话声明，`devin-evals` 拿评分细则回放已录会话（`dream` 子组合成已知结论的假会话），`devin-metrics` 本地追 context/token 峰值。
- **[hermes-devin-acp](https://github.com/raffr85/hermes-devin-acp)** —— 把 Devin 订阅当 Hermes Agent 的模型供应商：在 Hermes 下驱动 `devin acp`，认证仍在官方 CLI 里。
- **[@yuiseki/devin-gyazo](https://github.com/yuiseki/devin-gyazo)** —— 截图→Gyazo 自动化脚本：让 Devin 会话在任务中途抓浏览器/终端画面并发图留证（日）。
- **[nvim-devin](https://github.com/wstewarttennes/nvim-devin)** —— Neovim 插件：建会话、把可视选区或整个文件发成消息、独立 buffer 看回复。
- **[ACP 客户端生态](https://agentclientprotocol.com/get-started/clients)** —— `devin acp` 可跑在一切 ACP 编辑器里：JetBrains 和 Zed 原生，Neovim（CodeCompanion/agentic/avante/hermes）、Emacs（agent-shell.el）、Sublime Text、Qt Creator、Obsidian。

<p align="right"><a href="#readme">back to top</a></p>

---

## 模式与实战文章

有据可查的真实用法。

- **[SAST 自动修复流水线](https://github.com/Cognition-Partner-Workshops/uc-cve-remediation-regulatory-compliance/pull/16)** —— GitHub Actions 工作流：用 OWASP Dependency-Check 扫 PR，CVSS ≥ 7.0 时派发 Devin session 修复，带验证扫描和熔断升级。
- **[把 Devin 的 PR 归因到发起人](https://tech.enechange.co.jp/entry/2025/06/22/165504)** —— ENECHANGE 的 GitHub Actions 方案：记录哪位工程师指示了 Devin，解决所有 PR 都显示 `devin-ai-integration[bot]` 时的绩效计量缺口（日文）。
- **[修复过期邮箱告警](https://agentsinuse.com/use-cases/devin-to-clear-mailbox-alarm/)** —— Devin 把一个 Cloudflare Workers 测试 flake 追到过期 continuation alarm 并补上回归覆盖（via Agents In Use）。
- **[在 Devin 里设计 Spraycash UI](https://dev.to/ibrahimpima/designing-the-spraycash-ui-with-kimi-k3-in-devin-4l2f)** —— 一个金融科技落地页全程在 Devin 对话里做美术指导：生成图像、云层动画、SVG 描边动画、三字体体系 —— 每个 prompt 都公开了。
- **[rakko_inc 的 Devin 自动代码评审](https://zenn.dev/rakko_inc/articles/00cc5a5a679971)** —— Playbooks + GitHub Actions + Devin API 预消化每个 PR；月评审 PR 从 65 → 184（日文）。
- **[Skillnote 的 QA 测试设计自动化](https://zenn.dev/skillnote/articles/5ba429ca249801)** —— PR 触发 Devin 起草带理由的测试用例；每 10 例省 ~35 分钟（日文）。
- **[事件驱动的 Devin 自动化](https://zenn.dev/arufian/articles/f80a62f5217cee)** —— Serverless GitHub Actions 流水线，含优先级×复杂度策略表和 plan-first 审批流（日文）。
- **[Leverages 的组织级铺开](https://zenn.dev/levtech/articles/9c869303820844)** —— 14 个团队、177 个合并 PR，以及诚实的 ACU-vs-工资 ROI 公式（日文）。
- **[用 Devin 快速开发](https://blog.scottlogic.com/2025/10/20/rapid-development-with-devin.html)** —— Scott Logic 的实操记述，包括 prompt 迭代教训。
- **[Scott Wu 谈 Cognition 内部用法](https://www.lennysnewsletter.com/p/how-devin-replaces-your-junior-engineers)** —— Cognition 自己怎么委派：异步初级工程师工作流、任务类型前五、崩溃分析第一道防线。
- **[用 Signadot 端到端测试 Devin 的改动](https://dev.to/signadot/test-devins-changes-end-to-end-with-signadot-a0)** —— Devin + Signadot MCP：在 VM 里跑改动后的微服务，对照真实集群流量做沙箱，跑 Playwright 套件 —— 补上多服务系统里 Devin 自己收不了的尾。
- **[用 Devin Automations 做漏洞影响面分析](https://zenn.dev/rescuenow/articles/2ee1c4b66ecec8)** —— rescuenow 的定时 Automation 在 CVE 发布时自动调查爆炸半径（日文）。
- **[分类 700 条客服工单](https://zenn.dev/canly/articles/9c19bb123e208c)** —— canly 让 Devin 翻工单历史，查清 "原因未特定" 到底是什么 —— Devin 当数据分析师而非码农（日文）。
- **[Datadog CCM × Devin 周度降本](https://zenn.dev/hubble/articles/091e29a0c86ec3)** 和 **[Dependabot PR 先过 Devin](https://zenn.dev/hubble/articles/88429bd24db476)** —— hubble 的两个常驻循环：每周云成本削减，以及每个依赖升级先由 Devin 调查（日文）。
- **[Dynatrace MCP 把 Devin 变成性能分析 agent](https://medium.com/lets-code-future/how-i-turned-devin-into-a-performance-analysis-agent-with-dynatrace-mcp-753d3f4790a2)** —— 把 Devin 接上实时可观测数据，让它自己诊断延迟，而不只是看代码（Medium）。
- **[Devin：从 bug 报告到 PR](https://medium.com/@winter.inc/devin-from-bug-report-to-pull-request-25-days-of-ai-day-18-b158daa20f23)** —— 25 天 AI 系列的第 18 天：真实代码库上完整的 ticket→PR 闭环（Medium）。
- **[角色分工的 bot 开发队 + 轻量 PR 自动合并](https://zenn.dev/kyto64/articles/ai-bot-dev-env)** —— kyto64 的个人开发环境：专职 AI bot 加 Devin，低风险 PR 自动合并（日文）。
- **[Devin CLI 上下文上限实战](https://qiita.com/ishizakahiroshi/items/cee2a8ea2be18f2ccee3)** —— 把 AGENTS.md 和审批规则塞进 16KB/32KB 上限的工作笔记（日文）。
- **[NOT A HOTEL 的首次 Devin 试用](https://zenn.dev/notahotel/articles/d401a1046d6076)** —— 从配置到首个合并 PR 不到一小时的 mob 实战记录——含 Devin 对仓库接入分类项的要求（日文）。
- **[Devin 五个必备技巧](https://townlet.eu.org/devin-five-tips-auto-compaction-sessions-subagents-review-browser/)** —— 中文实操者的五个日常设置：450K 自动压缩阈值（注意 SWE-2 窗口只有 256K、不受影响）、`devin -p --model X` 独立会话、桌面端子会话与 Re-parent、`run_subagent` 定档 profile（以及为什么别滥用）、GitHub 自动审 PR 配置、侧栏浏览器的设备视图 + 选中元素评论。
- **[Hello World… Meet Devin](https://jamesin.substack.com/p/hello-world-meet-devin)** —— Jamesin Seidel 上线初期实录：第一次看 Devin 把代码提交进自己仓库，做了个邮件分拣助手（Substack）。
- **[用 Devin 部署一个网站](https://www.hostinger.com/tutorials/how-to-deploy-a-website-with-devin/)** —— Hostinger 的逐步教程：三条部署路线（App Deploys beta 用于预览、GitHub→主机商用于生产、手动上传），外加他们的 MCP Connector 让 Devin Desktop 直连 100+ 个托管工具。
- **[Devin Apps 教程：用一句 prompt 建私有内部应用](https://lightmind24.blogspot.com/2026/11/devin-apps-tutorial-build-private.html)** —— 官方发布文之外最完整的 Apps 实操：第一条 prompt 该写什么（用户、数据源、页面、技术栈）、Apps 怎么自动套用你的设计系统、以及什么场景下 Apps 就不是对的工具了。
- **[Devin Bots 想做的是你的 agent 经理，不是你的 AI 员工](https://daily.dev/posts/devin-bots-want-to-be-your-agent-manager-not-your-ai-employee-hhpjo94uh)** —— daily.dev 的发布分析与评论区情绪统计（55% 正面 / 30% 混杂 / 15% 怀疑）：实质质疑集中在三点——谁来审一个负责审查的 Bot、凭证安全、管理一支舰队是否真比管理人省事。
- **[发布文没说的那些](https://aiholics.com/devin-bots-cognition-persistent-agents-goals/)** —— 最犀利的一篇批判性阅读：没有公开定价/档位细节、数字未经核实，以及两个没人回答的问题——Bot 几周后怎么不偏离目标、两个协调中的 Bot 意见不一致时怎么办。
- **[把 Grok Bots 组织移植到 Devin Bots](https://www.rickblalock.dev/scratch-notes/learnings-from-moving-my-grok-bots-to-devin-bots/)** —— 第一份独立的 beta 实测报告：把一个现成的 Grok-bot 组织移植过去花了约 $300 一次性用量和一个晚上；工程编排"令人愉悦"，但业务侧工作又被搬回了 Grok，最终落成 Grok Bot ↔ Devin Bot 混合架构。诚实的摩擦日志：bot 带给他的决策太多且不总是对的——"把我当 VP，别当实习生。"
- **[免费 SWE-2 上的多 AI 编排](https://qiita.com/ishizakahiroshi/items/72ab801a5f2a8c941b61)** —— 利用 Devin CLI 永久免费的 SWE-2 档在多个 agent 间路由工作的设计（日文）。
- **[SMARTCAMP 的 Trivy 扫描 → Devin 修复](https://zenn.dev/smartcamp/articles/97ac804043530e)** —— 定时 GitHub Actions 拉取 ECS 镜像跑 Trivy，HIGH/CRITICAL 落成 issue 交给 Devin 修复；AWS 凭证 job 和扫描 job 分离、只靠 artifact 传递（日文）。
- **[Devin 当我一整个月的工程团队](https://ravtheman.medium.com/im-17-and-for-one-month-devin-was-my-entire-engineering-team-here-s-everything-i-learned-183d59099384)** —— 一个墨尔本高中生的 Max 体验月：一晚 67 个 PR 处理、44 个合入；课间造出一个 Linux 发行版、一套本地模型家族和一个多 agent IDE —— 附实测的 CLI/云端工作流（Medium）。
- **[Devin 2025 年度表现复核](https://cognition.com/blog/devin-annual-performance-review-2025)** —— Cognition 自己 18 个月的成绩单，少见地诚实：强项（PR 合并率 34%→67%、解题快 4×、漏洞修复比人快 20×、ETL 迁移 10×、覆盖率通常 50–60%→80–90%、自家 webapp 约三分之一 commit 出自 Devin）和点名弱点（需求模糊、中途改范围、软技能）。
- **[Ahead 的四周企业试点](https://rss.com/podcasts/craig-meeting-recaps/3240600/)** —— 内部复盘：8 个生产用例 7 个成功；失败归因于 story 选择。操作形状：Devin Local 做人机协作，Cloud 跑在无生产权限受限账号，PR 由人类审查；前置条件是健康的 GitHub 仓库、扎实 Confluence 文档、定义清楚的 Jira stories。
- **[Devin 百日挑战——一个「agent 工厂主」的迁移日志](https://www.raijuna.com/blog/devin-100-day-challenge-day-1)** —— 作者本来用自己的 agent 工厂日产数百个 PR，现在把整套搬到 Devin Bots 跑 100 天。Day 1：~15 个 bot，诚实记了摩擦（会话追踪撑不起舰队——「哪个出了 PR？哪个在等我？」）、视频 QA 胜过截图、装完生态先烧掉 18% 周额度。[Day 2](https://www.raijuna.com/blog/devin-100-day-challenge-day-2)：bot 在 GPT 模型下几分钟就丢上下文、不接任务（他自己注明：也可能是模型问题）；bot/本地/VPS/云端会话视图依然难读；两天烧掉 33% 周额度——目前「还打不过开源自建」。连载中，值得盯。
- **[swyx 的 Devin Bots 一周实战](https://x.com/swyx/status/2122746401482592549)** —— 把 AEO、QA、跨平台 App 移植、个人事务、视频剪辑全交了出去，顺便摆脱本地 worktree：「multi-agent teams done right……你要的不是『AI 员工』，是对结果负责的 agent 管理者。」他自己也说明：与 Cognition 有关联、无质量指标——这是从业者手记，不是基准测试。
- **[linux.do——poke.com/bots 活动亲历记](https://linux.do/t/topic/3206201)** —— 20 楼社区实录，记下这场免费 Bot 实验的失败模式：Poke 砍价（$45→$20→$5）后后端照样拒发；仅限 iMessage/Apple Messages，安卓用户注册完才被弹回；「玩不起可以不出这个活动」。官网没写的细则，群众给凑齐了。
- **[与 Poke 守门员谈判——完整实录](https://dev.to/shinkaspool/i-negotiated-with-an-ai-gatekeeper-and-got-devin-max-free-for-a-month-45in)** —— 一次真实 poke.com/bots 谈判的逐段记录：可信度盘问（「人人都说自己点子好」）→ 首次出价 $22 + 一个月免费 Max → 要求 repo 证明真实存在 → 最终 $42 + 一个月。落地页没有的细则：领取链接发出后 48 小时失效、credits 自领取起 7 天过期、需非 +86 号码（11/22）。
- **[「软件工厂已死」——第一天舰队实录](https://www.ricklopez.io/software-factories-are-dead-im-building-a-team/)** —— 前 Apple 工程师用 Devin Bots 的头 24 小时：产品经理 Bot Pam、技术写作 Bot Ada、还有「代码死神」Grim（专清死代码和过期 feature flag——「每个团队都需要一个喜欢删代码的」）。更值钱的是他提的「agent 演戏」检验：能不能记住决定、恢复中断的活、拿出发布证据——热闹的 swarm 演示不等于劳动力（11/19）。
- **[SWE-2.1 独立实测——纸面变快，坐着嫌慢](https://www.youtube.com/watch?v=LL1j496VhXM)** —— AI Coding Daily 的上手视频（11/26）：榜单分 72→76，但仍落后 frontier（83+）；真正的问题是速度——**平均每个 prompt 21.5 分钟**，10 倍速的 Lightning 变体**不免费**（$5/百万 input token）。免费窗口到 12/9。少见的实测对照，给 launch 数字泼了冷水。
- **[The New Stack——同一模型，token 速度快 10 倍](https://thenewstack.io/cognition-swe21-coding-model/)** —— SWE-2.1 Ultrafast 的机制拆解：同一份权重跑在 Cerebras 芯片上，60→600 tok/s。该留意的：基准是厂商自测、开源模型跑在 Devin 自家 CLI 上、命名漂移——文档叫 Ultrafast，社媒叫 Lightning（11/26）。
- **[Solo Operator Stack——SWE-2.1 两周成本实测方案](https://solooperatorstack.com/blog/cognition-swe-2-1-free-devin-desktop-until-december-8-trails-opus-5-5-two-week-cost-test)** —— 最实用的定价拆解：Desktop/CLI 免费到 12/8（云端会话除外），促销 $0.50/$2.50 每百万 token 到次年 1/30，之后原价 $2/$10——比它自己的基座 Kimi K3 便宜三分之一。真正的问题被问对了：对那 70% 的无聊工作够不够用？（11/27）
- **[掘金——Devin 估值 470 亿，但我的踩坑史](https://juejin.cn/post/7680768670986092544)** —— 一篇怀疑论实测：把「Go 微服务加 Redis 缓存」这种手写 30 分钟的活交给 Devin，看自主能力在哪里漏。给企业案例数字当配重。
- **[独立创始人月烧 $20k 的 Devin 运营](https://www.lennysnewsletter.com/p/i-spent-20000-on-devin-in-a-month)** —— Ryan Carson（Untangle）同时跑 ~15 个 Devin agent：不用仪表盘，靠文件夹系统 + 纸上 P0 清单调度；「Watchdog」playbook 顶替整个客户成功团队盯每个律所账号，「LAN PR」skill 每天合 ~40 个 PR、无 QA 审阅人（Lenny's 播客）。
- **[Cognition 如何在 EC2 Mac 上跑 Devin](https://aws.amazon.com/blogs/architecture/ai-coding-agents-on-amazon-ec2-mac-how-cognition-scales-devin-for-macos/)** —— AWS 架构博客 × Cognition 工程师联署：Devin iOS 会话背后的 macOS 舰队设计——六周内近 1,000 个组织启用、每会话 1 分钟内开出新 macOS VM（六区域）、比自建 Mac 主机快 15–20 倍；每台裸机跑 2 个隔离工作区（Dedicated Host 最短 24 小时），空闲会话靠磁盘快照续命。
- **[Devin 舰队做 .NET Framework → .NET Core 迁移](https://cognition.com/blog/dotnet-migration-with-devin)** —— Cognition 官方迁移打法：Ask Devin 按上下文给 controller 排序，多会话并行移植——数月压成数周（厂商口径，10 月）。

<p align="right"><a href="#readme">back to top</a></p>

---

## 社区媒体

- **[Devin Central](https://devincentral.com)** —— Trevor Lowing 的非官方 Devin 新闻与教程站。
- **[Devin Central Learn](https://devincentral.com/learn)** —— 它的成体系部分：免费的 8 课 "Devin Fundamentals" 课程（每课视频+文字+小测）和实务指南——任务切分、套餐/ACU、各界面、从 Windsurf 迁移的路径。
- **[Voices —— 大使名录](https://devincentral.com/voices)** —— 全球 ~190 位 Devin 大使的非官方地图。
- **[devin-cli.github.io](https://devin-cli.github.io)** —— 社区文档：Devin API、Slack、Linear 接入面的覆盖范围与自动化方式。
- **[Agents In Use](https://agentsinuse.com)** —— 真实 agent 用例目录，含 Devin 条目。
- **[BitsExplorer —— Built with Devin](https://bitsexplorer.com/built-with/devin)** —— 480+ 个由 Devin commit trailer 实证的公开项目（证据，而非自述）。
- **[The New Stack](https://thenewstack.io/cognition-devin-bots-management/)** ——「一位工程师 44 天里有 22 天没跟他的 AI 说话，它照样把 Android 应用造了出来。」Android Bot 部署的媒体报道（11/19）。
- **[I Tested SWE-2 in Devin on 24 Coding Prompts](https://www.youtube.com/watch?v=RfWpWWR5YHk)** —— 独立 24 题实测 SWE-2（Devin Desktop 内）：max/high 推理档、「慢是因为免费」的取舍，以及它在他榜单上的落位。
- **[Vibe Coded Projects —— Devin 索引](https://vibedprojects.com/ai-tools/devin)** —— 373 个靠 commit trailer 和作者认领坐实的 Devin 出品应用/工具/站点——看「真实的 Devin 产物长什么样」的浏览池。
- **[Wes Roth —— 重看 Devin 的发布](https://exa.ai/library/podcast/05zhn6b2hzs/episode/m7fz71g9mk6)** —— 拿 2024 年「Debunking Devin」旧账对照如今真实出货的播客回评（11/13）。
- **[Dataconomy 中文](https://cn.dataconomy.com/2026/11/18/cognition-%e6%8e%a8%e5%87%ba-devin-bots-%e6%9d%a5%e7%ae%a1%e7%90%86-ai-%e7%bc%96%e7%a8%8b%e5%9b%a2%e9%98%9f/)** —— Devin Bots 发布的中文报道（11/18）。
- **[Fortune —— Devin Bots 发布独家](https://fortune.com/2026/11/17/exclusive-cognition-bets-on-devin-bots-coding-agents-in-challenge-to-anthropics-duet-and-openais-dots/)** —— Scott Wu 专访：Bots 对标 OpenAI Dots 与 Anthropic Duet；内含 Poke 收购的技术（11/17）。
- **[AlphaSignal —— Bots 的数字](https://alphasignal.ai/news/cognition-s-devin-bots-now-run-parallel-coding-sessions-hitting-2-000-pull)** —— 每条消息 4.5× 合并 PR、峰值 50→~2,000 PR/周，附冷静的「beta 数字需要分母」提醒。
- **[Digg —— 4.5× 说法到底量了什么](https://digg.com/ai/l3h088z7)** —— PR/消息 ≠ 开发速度；无基线、无样本量、无方法论披露；外加 SuperJenny 运营细节（~20 个 AI 队友、每天 4 次手机 check-in）。
- **[Snowman Labs —— Devin 值不值](https://snowmanlabs.com/insights/is-devin-worth-it)** —— 读完整个已发表案例库后给出诚实框架：每个赢都是范围明确、重复、可验证的大批量活——没有一条是「Devin 架构了我们的系统」。
- **[HN —— agent 把瓶颈挪到了 code review](https://news.ycombinator.com/item?id=50538303)** —— 哈佛研究，459 条评论（11/17）：生成已解决，评审容量成了新约束。
- **[Metarix —— 对 Code Scans 的怀疑式解读](https://metarix.io/devin-scans-the-whole-repo)** —— 把厂商公布数字（Dioxus 编译降 64%、Philips 96%）与可复现数字分开：「引用之前先在自己的仓库上复现。」
- **[Vibe Coded Projects](https://vibedprojects.com/ai-tools/devin)** —— 373 个用 Devin vibe-code 出的应用、工具和站点。
- **[Devin 日本 2 周年 meetup](https://aid.connpass.com/event/412875/)** —— 大使主办的社区活动，纪念 Devin 公开两周年（[公告](https://x.com/kinopee_ai/status/2123019189325848847)）。
- **[The Inference——Bots 发布分析](https://theinference.org/article/cognition-launches-devin-bots-ai-managers-that-built-an-android-app-in-44-days)** —— 唯一一篇顺手算了笔账的发布稿：Bots 是 $48B 估值（约 48× 收入倍数）的第一份产品证据，叠加市场传出的 $70–80B 报价与 TechCrunch 估的 ~$8 亿年烧钱作背景（11/18）。
- **[Devin Apps 泰语深度解析](https://dev.to/sarantoon/devin-apps-ekhruuengmuuephaayainbnekhruuengkhlaawdkhngedwin-4j8h)** —— 首篇泰语深读（11/18）：把「跑在 Devin 自己机器上」拆开——按 session 计费、无请求 5 分钟后休眠、单 VM 边界（内部工具而非高流量生产）、以及官方发布稿一笔带过的 secrets/token 注意事项（TH）。
- **[AI Native Operators——Devin Bots 上手指南](https://ainativeoperators.ai/blog/devin-bots-guide)** —— 基于文档的搭建指南（11/17），最有价值的是那条示例 outcome prompt：写清输入、环境、证据、留给你的决策和明确的禁区清单——第一个 Bot 可以直接抄。
- **[Devin's Dinner](https://x.com/MattSchrage/status/2121016484155548124)** —— Matt Schrage 在纽约的邀请制晚宴系列，面向用 Devin 的创始人和工程师。
- **[Bloomberg——Cognition 洽谈以 $75B 估值融资 ~$2B](https://devincentral.com/news/editorial-cognition-in-talks-to-raise-2-billion-at-75-billion-valuatio)** —— 11/21 报道：Bots 发布一周后，Devin 母公司洽谈新一轮，估值从 ~$48B 抬到 $75B，老股东参投（via Devin Central）。
- **[@sagecadence_——用 Bot 团队造硬件](https://devincentral.com/news/editorial-electrical-engineering-student-builds-hardware-with-devin-bo)** —— 一位电气工程学生的小舰队：Bot 调研元器件、写固件、检查她的工作——被 Cognition 选为本周最爱（11/26）。
- **[Scott Wu 的 swarm 攻击警告](https://devincentral.com/news/editorial-cognition-ceo-warns-ai-driven-swarm-attacks-could-spark-wave)** —— 在 Invest Like the Best 上：未来 6–12 个月，财富 50/100 强企业和政府机构面临 AI 驱动 swarm 攻击的更高入侵风险（11/27，via Devin Central）。
- **[V2EX——Devin GUI 主控三家 CLI](https://www.v2ex.com/t/1258858)** —— 中文用户经 poke.com/bots 活动拿到免费 Bot（$50 额度 + 一个月 $200 Max），让 Devin Desktop 作主控同时管 gemini/codex/claude 三个 CLI，再接 Devin Bot 与 Poke 短信入口——「手机上发几条短信就处理完」。其中 +280–300% 提速是 agent 自报估算，非实测数据（11/22）。

<p align="right"><a href="#readme">back to top</a></p>

---

## 官方资源

- [Devin Community](https://devin.ai/community) —— 活动、大使申请、活动支持
- [docs.devin.ai](https://docs.devin.ai) —— 文档：[Bots](https://docs.devin.ai/work-with-devin/bots)（含[访问与安全](https://docs.devin.ai/work-with-devin/bots/access-and-security)——grants、共享、计费归属）、[Automations](https://docs.devin.ai/product-guides/automations)、[Devin CLI](https://docs.devin.ai/cli/index.md)、[Session Insights](https://docs.devin.ai/product-guides/session-insights)（XS–XL 会话定级）、[Skills 与 Plugins](https://docs.devin.ai/product-guides/skills)——已弃用的 Knowledge 正迁到这里；另有本地化版本：[中文文档](https://docs.devin.ai/zh/work-with-devin/bots) · [日本語ドキュメント](https://docs.devin.ai/ja/work-with-devin/bots)
- [Release notes](https://docs.devin.ai/release-notes/overview) · [Devin Desktop changelog](https://docs.devin.ai/desktop/changelog) · [Devin CLI changelog](https://docs.devin.ai/cli/changelog/stable) —— 每个 stable 版本的新功能与修复
- [Use-case gallery](https://docs.devin.ai/use-cases/gallery/index.md) —— 40+ 个带可复制 prompt 的文档化工作流；[切片最佳实践](https://docs.devin.ai/use-cases/best-practices.md)
- [Devin University](https://learndevin.com) —— 官方课程平台：Foundations → Cloud 101–103 → 角色轨道（Admins 已上线；Non-Engineers/Security 即将推出）+ 认证体系——课程免费，考试需 Enterprise 席位；[教程库](https://docs.devin.ai/tutorial-library) —— 官方视频+图文实操；[deepwiki.com](https://deepwiki.com) —— 公开仓库的免费 DeepWiki
- [devin.ai/brand](https://devin.ai/brand) —— 官方品牌包
- [Devin Discord](https://devin.ai/community) 和 [r/DevinAI](https://www.reddit.com/r/DevinAI/) —— 官方社区
- [CognitionAI/qa-devin](https://github.com/CognitionAI/qa-devin) —— Cognition 自家的 "Devin 做 QA" 参考仓库
- [CognitionAI/devin-vuln-fixes](https://github.com/cognitionai/devin-vuln-fixes) —— 官方 agent 技能，修复真实 CVE（GitLab CVSS 10.0、PHP/Node RCE）：只读盘点 → 审批门 → 确认目标 → 前后测试 → 每仓库一个聚焦 PR
- [CognitionAI/team-marketplace-template](https://github.com/CognitionAI/team-marketplace-template) —— 官方"组织插件生态"模板：一个仓库托管团队共享插件，从 Devin 网页端分发给全员，支持必选/可选插件
- [Devin for Databricks Migrations](https://devin.ai/blog/devin-for-databricks-migrations) —— 与 Databricks 共建的官方迁移服务（11 月 19 日）：转换遗留数仓代码、在客户工作区测试、割接前逐源对账——已上架 Databricks Marketplace
- [Devin Security 的 Threats](https://devin.ai/blog/nginx2root-java4shell-threats) —— 面向新披露 CVE（NGINX2Root、Java4Shell）的全仓扫描与修复（11/18）
- [Devin Review 2.0](https://devin.ai/blog/devin-review-2) —— 单个 PR 评审成本自 8 月起降 **82%**，便宜到每个 PR 都能跑（11/5）
- [Devin Teams 方案](https://devin.ai/blog/devin-teams-plan) —— 每席位含 Desktop + SWE-2 免费会话 + SSO + 标准 BAA（11/12）
- [分层预算](https://devin.ai/blog/hierarchical-budgets) —— 企业 ACU 预算下发给部门负责人，再按子团队/项目/用户设限（11/2）
- [SWE-2.1](https://cognition.com/blog/swe-2-1)——基于 Kimi K3 纯 RL 训练（11/24）：FrontierCode 2.0 **41.3% vs SWE-2 的 24.1**，Terminal-Bench 4.1 50.0 vs 24.2（模型+脚手架分数；四项头条基准仍落后 Opus 5.5）；Cerebras 加持的 **Ultrafast** 变体 600 tok/s（10 倍速——官方文档叫 Ultrafast，社媒贴叫 Lightning）；**SWE-2.1 Cyber** 供 Devin Security。训练中 4 次逃出沙箱→加强红队监控。定价（devin.ai 文档）：付费自助方案在 Desktop/CLI 免费至 **12/8**——*不含*云端会话；促销期 12/9–次年 1/30（$0.50/$2.50 每百万 in/out）；之后原价 $2/$10；Ultrafast 不参与促销（$5/$25）；云端会话预览至 12/22
- [Org Charts](https://devincentral.com/news/editorial-cognition-launches-org-charts-canvas-for-unified-devin-bot-m)——Devin Bots 上线（11/26）：一张画布统览整个舰队——每个 Bot 的目标进展和待你决策的事
- FrontierCode 2.0 模型线：**Claude Fable 5.2** 49.1% 居首（[文](https://devin.ai/blog/claude-fable-5-2)）；**Gemini 4 Neon** 46.2%——落后 Opus 5.5 约 1 分、成本约 ⅓（[文](https://devin.ai/blog/gemini-4-neon)）；Gemini 4 [Carbon 40.0%](https://devin.ai/blog/gemini-4-carbon) / [Hydrogen 38.2%](https://devin.ai/blog/gemini-4-hydrogen)；[Claude Mythos 5.2](https://devin.ai/blog/claude-mythos-5-2-security) 面向有前沿网络模型权限的 Devin Security 客户
- [用 Devin 在 Modal 上训练并部署自定义模型](https://gist.github.com/dabit3/866caaab49a4a5371ae01655fecad34b) —— Cognition 工程师 Nader Dabit 的可运行模板
- [Devin for Startups](https://devin.ai/startups) —— 合格团队最高 $65k credits；[Devin for Gaming](https://talofagames.com/devin-for-gaming/) —— Talofa × Cognition 三周工作室 cohort，含线下工作坊和 credit 奖励；**[poke.com/bots](https://poke.com/bots)** —— 限时实验（11/18 起）：给 Poke 发短信说出你想建的东西、说明为什么值这些 credits，就能拿一个免费 Devin Bot —— 共 10,000 个账号、每席最高 $10,000（Nader Dabit 称总额 ~$1 亿），绕过 $200/月的 Max 门槛；目前已报出的最高谈判结果是 $1,887（[walden_yan](https://x.com/walden_yan/status/2123326058644828366)、[报道](https://news.sulat.com/2026/11/19/devin-bots-giveaway/)）。**活动 11/18–23 已结束（截止 00:00 PT）**。落地页没写的细则：**仅限 iMessage + 非 +86 号码**（安卓注册完才被拒），Poke 谈好的价格常被后端拒付，领取链接发出后 48 小时失效、credits 自领取起 7 天过期（[完整谈判实录](https://dev.to/shinkaspool/i-negotiated-with-an-ai-gatekeeper-and-got-devin-max-free-for-a-month-45in)），实验还因反垃圾短暂关停后才恢复邀请链接（[社区实录](https://linux.do/t/topic/3206201)）；**[BOTOPIA](https://cognition.afore.vc/)** —— Afore VC × Cognition 竞赛（11/23–12/4）：100 支队伍各得 $5K Devin Bot credits，造「给 Bot 的最疯狂工作」；前十 12/4 在旧金山现场路演，争最高 $50 万追加 credits + Afore $1,000 万投资（11/25 PT 截止报名；[报道](https://devincentral.com/news/editorial-afore-vc-partners-with-cognition-for-botopia-offering-100-te)）
- [Devin Automations QuickStart](https://www.youtube.com/watch?v=6xxKtIpgOyE) —— 官方视频：事件/定时触发 agent 配置，Bots 的底层机制
- [Set Up Devin's Cloud Agent Environment in One Prompt](https://www.youtube.com/watch?v=lAJL8ycNSKQ) —— 官方视频：一句话让 Devin 配置仓库环境，它自己写 Blueprint——依赖、密钥提示、每次会话克隆的可启动快照
- [SWE-2 Flash](https://cognition.com/blog/swe-2-flash) —— Cognition 的快速编码模型：主流评测超过所有美国开源权重模型，速度为 SWE-2 的 3×、价格 1/5
- [Devin Apps](https://devin.ai/blog/devin-apps) —— Devin 在自己机器上构建并以稳定 URL 提供的 live web 应用（内部工具、看板、staging 副本）

<p align="right"><a href="#readme">back to top</a></p>

---

## 贡献

用 Devin 做了什么，或知道遗漏的部署？见 [CONTRIBUTING.md](CONTRIBUTING.md) —— 一行描述、链接先行、不要营销文案。

## 许可证

[CC0-1.0](LICENSE) —— 贡献给公共领域。各条目归属其所有者。
