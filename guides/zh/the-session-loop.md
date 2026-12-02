# 指南 19 — 会话全环：研究、委托、审查，以及成本

**目标：** 跑通 Devin 全环——写简报前先用索引理解代码库，委托一个有边界的会话，让独立审查过一遍 PR，再读 Session Insights 让下一环更便宜。
**级别：** 入门（与[指南 18](talking-to-devin.md) 配套）
**来源：** [Devin University — Cloud 101/103](https://learndevin.com) · [DeepWiki 文档](https://docs.devin.ai/work-with-devin/deepwiki) · [Ask Devin 文档](https://docs.devin.ai/work-with-devin/ask-devin) · [Devin Review 文档](https://docs.devin.ai/work-with-devin/devin-review) · [Session Insights 文档](https://docs.devin.ai/product-guides/session-insights)

## 大多数人只做了一半的环

指南 18 教你写一条 Devin 不会误读的简报。Devin University 的 Cloud 系列把这条简报放进了产生它、消费它的完整环路：

```
理解 ──► 委托 ──► 审查 ──► 复盘
 DeepWiki    简报+会话      Devin Review    Session Insights
 Ask Devin                  在 PR 上        → 更好的下一条简报
```

多数失败的会话死在两端而不是中间：写简报时对代码库一无所知，或者凭感觉合并了 PR。本指南讲这两端，以及贯穿全程的那台计费器。

## 理解：在烧第一个 ACU 之前用 DeepWiki 和 Ask Devin

**DeepWiki** 会自动索引你连通的仓库，为每个仓库生成 wiki——架构图、摘要、源码链接，可用 `.devin/wiki.json` 配置。它回答那些否则要花会话时间才发现的问题：这个模块在哪、谁在调它、既有模式是什么。

- 力度档位按组织设置（可按仓库覆盖）：**Low 免费**且是默认；Medium 每个 wiki 约 5–10 ACU，High 约 20–40。大多数仓库 Low 就够支撑写简报。
- 入门引导会自动索引你配置的仓库；其余在 **Settings → DeepWiki** 下补加。
- 公开仓库有免费版 [deepwiki.com](https://deepwiki.com)——索引任何公开 GitHub 仓库，拿到同样的架构图和问答，不需要账号。另有 DeepWiki MCP 可供你的其他 agent 使用。

**Ask Devin** 是索引之上的对话层——在 [app.devin.ai/search](https://app.devin.ai/search)：

- **Ask 模式**：就代码提问，答案带代码引用、基于索引——"billing poller 的重试逻辑怎么跑"会返回文件、调用点和模式。
- **Plan 模式**：描述改动，Devin 和你一起圈定范围——然后生成一条上下文充足的提示词，直接交给会话。这是满足指南 18 规则最便宜的方式：从哪里下手、参照什么模式，都从索引里来，而不是凭你的记忆。
- 在对话里直接开会话，状态也留在对话里——不用切窗口。

这里的回报是双份的：基于索引事实写出的简报既更精确*又*更短。

## 委托——你已经会的那一步

把 Ask Devin 生成的提示词（或你按[指南 18](talking-to-devin.md) 写的简报）作为一个有边界的会话交出去。变化只在于简报已经知道一切：文件、模式、验收检查、边界。

## 选择委托入口

- **一个有界任务：**默认开普通 scoped session。
- **周期性或事件触发的工作：**做成 automation，然后右键它的列表行，先用一次 **Run now**，再信任触发器。如果某个 org secret 给 Preflight check 供能，删除它之前 Secrets 页面会显示哪些 automation 依赖它——先重新绑定，再轮换删除。
- **一个大改动：**让 Devin 做 **stacked PR series**，不要塞成一个巨 PR。stack 自下而上排序；每层只显示自己的 diff，合并某一层会原子地落掉它下面所有 open PR。stack 只支持 GitHub.com，包含 2–100 个 PR，且不能用 GitHub 常规 merge 流程。适合 schema → service → UI 这种刻意分层，不适合“碰巧一个分支叠在另一个分支上”。

## 审查：每个 PR 上的第二个 agent

**Devin Review** 是独立审查者，不是会话自评的重播：

- 按 PR 触发：在 GitHub PR 或 GitLab MR 上评论 `/devin review`，或在 [Devin Review](https://app.devin.ai/review) 里打开 PR。它把相关改动分组、贴着 diff 解释，并指出 bug 和安全发现——可以引用进聊天，包括让 Devin 就地修复。
- 组织级：有自动审查、审查指令和成本控制，可以在每个 PR 上跑。Review 2.0（2026 年 11 月）把单 PR 审查成本砍了 **82%**——常开在经济上才成立。
- Devin 自己的 PR 也用。写的人和审的人是不同 agent，这正是要点——和指南 18 分派给你的不对称是同一个。

## 复盘：Session Insights 和 ACU 计费器

每个完成的会话都有一份 **Session Insights**（菜单 **⋯ → Session insights**，免费）：

- **会话规模标签**——根据会话消耗的用量划分为 XS–XL，与你发送的消息数量无关。L/XL 会话会自动生成完整分析，规模较小的会话可按需生成。
- **ACU 用量**（按量计划显示美元）——横向对比同类任务，找出把算力烧在重试和死胡同上的会话。
- **用户消息数**——这是独立指标。消息较多可能意味着你频繁纠偏，可以借此回顾哪些背景信息应该一开始就交代清楚。
- 分析会给出具体改进建议——更紧的提示词、缺的 knowledge、错误的范围。Cloud 103 的那句话是对的：*让每个会话都比上一个便宜。*

每份实战报告里都会出现的成本纪律：会话范围收窄、空闲会话杀掉（思考和等待都计费）、开舰队前查额度——100 Days 那位操盘手在 Bot 搭建两天里烧掉了**每周额度的 33%**（[实战报告](community-field-reports.md)）。社区实测的一条 Bots 专属提醒：给 Bot 的子会话接上*自己的*模型 key **并不能**阻止套餐周额度消耗——Bot 本体推理加云端算力仍然记在你的套餐上（[linux.do 实测](https://linux.do/t/topic/3225152)）。

## 让下一个 session 更便宜——官方最佳实践闭环

Session Insights 不只是事后分析器；官方最佳实践的重点是让它持续复利：

1. 重要或复杂的 session 即使成功也要复盘——可复用的高质量 brief 往往藏在成功样本里。
2. 把系统建议的改进 prompt 当作草稿。某个模式重复出现时，把它沉淀成 Skill，而不是下次重新输入。
3. 定期审查 Knowledge Usage；发现误导性或过期 knowledge 就立刻删除或改写，因为一条坏 knowledge 会拖低整个团队的 session 质量。
4. 如果同一类环境或配置建议反复出现，就修 machine setup / blueprint，不要靠 prompt 每次绕过去。
5. 把有价值的 insights 写成团队 Skills，让组织一起学习，而不是只让 session 发起人受益。
6. 如果 session 经常被评为 L/XL，先拆成更小、更聚焦的 session，再谈其他调优。

社区实战报告从 fleet 侧给出了同一组约束。Ryan Carson 的一人 fleet 靠命名 playbook 和纸质 P0 列表扩展，因为瓶颈是*人的注意力*，不是 agent 吞吐量。100 Days 运营者则学到了成本侧教训：Bot 初始搭建两天就烧掉每周配额三分之一。合并成一条规则：放大 agent 规模前，先决定决策在哪里汇总、成本在哪里复盘、哪条重复经验应该升级成 Skill。


## 效率控制——模型选择与并行化

模型选择是成本控制决策，不是偏好菜单：

| 模式 | 什么时候用 | 边界 |
| --- | --- | --- |
| Adaptive | 混合型日常任务，希望自动路由到更省的高效模型 | CLI/Desktop 里可能需要企业管理员启用；需要固定模型做对比或合规时不要使用 |
| Fusion | 复杂任务：需要 frontier 级规划，但大量执行工作较机械 | 付费 CLI/Desktop 功能；lead 和 sidekick 按各自费率计费；legacy/credit 计划不可用 |
| 固定模型 | benchmark、受监管流程，或复现此前结果 | 成本/质量取舍完全由你显式承担 |

并行化同样是设计决策。只有工作能干净拆分时才用并行 session：模块、job、文件或服务彼此独立，并且每条 lane 有自己的验证。启动前先写一张 lane 表——输入、负责 session、输出 artifact、验证命令、合并顺序。如果两条 lane 会改同一个文件，或者迁移顺序有依赖，就串行执行，或指定一个 integrator lane。官方迁移示例把并行 session 和 Skills 配合使用，确保每条 lane 应用同一套转换规则。


## 实操演练——一个任务，四个产物

在委托更大的工作前先跑这个演练。选一个真实但边界清晰、应该能放进 XS/S session 的任务。

| 产物 | 具体动作 | 验收标准 |
| --- | --- | --- |
| 理解 | 用 DeepWiki/Ask Devin 问清行为在哪里、应该沿用哪个已有模式 | brief 里贴入一个带来源的文件/路径 |
| 委托 | 用 Guide 18 的八道质量门启动一个 session | session 完成，没有发生本可避免的澄清 |
| 审查 | 对产出的 PR 跑 CI + Devin Review | 合并前每个 finding 都被修复、带理由驳回或升级给人判断 |
| 复盘 | 打开 Session Insights，记录 size、ACU、用户消息数和一条改进建议 | 把一条可复用改进落成 Skill、knowledge 修正、blueprint 修正或下一版 brief 修改 |

只有四个产物都存在，演练才算通过。如果 size 是 L/XL，下次先拆任务再调 prompt。如果用户消息很多但 ACU 低，优先怀疑上下文缺失或人类反馈慢。如果 ACU 高但消息少，检查重试、死路和 machine setup。同一个失败出现第二次时，修环境或 knowledge 层，不要原样重跑同一个 brief。


## 验收清单

- [ ] 不开会话，你就能从 DeepWiki/Ask Devin 答出"X 在哪、谁调它"。
- [ ] 你的下一条简报里至少有一个来自索引而非记忆的事实。
- [ ] 你碰的上一个 PR 跑过 Devin Review——你的或 Devin 的。
- [ ] 你能读出上个会话的尺寸、ACU、消息数，并说出一项分析标记。

## 常见坑

- **盲写简报。** 凭几个月没碰的代码库记忆写提示词——索引现在比你懂。Ask Devin 两分钟好过会话中途纠偏。
- **CI 绿了就跳过审查。** CI 检查的是你想起来要查的东西；Review 读的是 diff 本身。两张网不同。
- **只在失败时看 Insights。** 最贵的模式是那个你每周重复的平庸会话。成功的也要复盘——可复用的简报就藏在那里。
- **力度档位超支。** 对每季度才碰一次的仓库开 High 级 wiki；按仓库覆盖就是为此存在。

## 自测

1. *为什么从 Ask Devin 开会话而不是从 Devin 侧栏？* 因为 Plan 模式把提示词扎进索引过的代码——从哪里下手、既有模式、可验收的覆盖面都来自仓库本身，会话一开始就带着你否则要手打或中途才发现的上下文。
2. *会话自己的报告说做完且测过了，为什么还要跑 Devin Review？* 独立性。会话给自己的作业打了分；Review 是另一个 agent 用全新上下文读 diff——和队友的 PR 不能自我批准是同一个道理。
3. *一个会话被评为 XL，先查什么？* 先看会话用量，再在 Session Insights 的 Issue Timeline 中检查是否发生了反复报错或重试。用户消息多可能说明简报需要补充背景，但不会影响会话规模分级。

## 来源

- [Devin University](https://learndevin.com)——Cloud 101（本环）和 Cloud 103（效率）课程；课程免费，考试需 Enterprise 席位
- [DeepWiki](https://docs.devin.ai/work-with-devin/deepwiki) + [Ask Devin](https://docs.devin.ai/work-with-devin/ask-devin)——索引、力度档位、Plan 模式，公开仓库用 [deepwiki.com](https://deepwiki.com)
- [Devin Review](https://docs.devin.ai/work-with-devin/devin-review)——`/devin review`、自动审查、[Review 2.0 降价](https://devin.ai/blog/devin-review-2)
- [Session Insights](https://docs.devin.ai/product-guides/session-insights)——XS–XL 分档、ACU/消息指标、API
- 下一条：[指南 18 — 和 Devin 说话](talking-to-devin.md) 如果还没读 · [指南 9 — Playbooks](playbooks-and-knowledge.md) 把改好的简报固化下来
- [Stacked PRs docs](https://docs.devin.ai/work-with-devin/stacked-prs) — GitHub 自下而上的有序 stack、原子合并、限制
- [Release notes — 2026-11-23](https://docs.devin.ai/release-notes/overview) — automation `Run now` 与 Preflight secret 依赖警告
- [Adaptive](https://docs.devin.ai/cli/adaptive.md) + [Fusion](https://docs.devin.ai/cli/fusion.md) + [并行 session 的 Java 升级示例](https://docs.devin.ai/use-cases/examples/java-upgrades.md)——模型路由、lead/sidekick 成本结构和 lane 设计
