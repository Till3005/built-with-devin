# 指南 12 — Devin CLI 与可扩展性

**目标：** 终端里的本地 Devin——在你机器上跑 agent、把活交给 Devin Cloud，并用 skills、rules、plugins、hooks、subagents 扩展它。
**级别：** 中级
**来源：** [Devin CLI docs](https://docs.devin.ai/cli/index.md) — [introducing](https://docs.devin.ai/cli/introducing-devin-cli.md)、[essential commands](https://docs.devin.ai/cli/essential-commands.md)、[extensibility](https://docs.devin.ai/cli/extensibility/index.md)

## 它是什么

Devin CLI 是住在你终端里、连着 Devin Cloud 的编码 agent。两种工作模式，威力在两者之间移动：

- **本地** —— 直接编辑你机器上已检出的 repo
- **云端** —— `devin --cloud` 可创建、引导和恢复云端会话。在本地会话中运行 `/handoff`，可将任务交给 Devin Cloud；在 CLI 里的云端会话中运行同一命令，则会拉取该会话的 PR 分支、切换到该分支，并在其上启动本地会话（`/open` 会在网页端或 Devin Desktop 中打开会话）。这样启动的云会话还可以通过 [Local Hands](https://docs.devin.ai/work-with-devin/local-hands) 在你的机器上执行经批准的命令/文件操作；因为连接由 CLI 持有，会话请求访问时它会自动接入。

```text
local repo ──/handoff──► Devin Cloud session ──/handoff──► local repo
     ▲                        │
     └──── devin ssh / forward (inspect its VM) ────┘
```

## 关键组件

| 面 | 作用 |
| --- | --- |
| `devin ssh` / `devin forward` | SSH 进云会话的 VM、转发端口、`scp` 文件 |
| Subagents | 委派给独立 agent（前台/后台），各自带配置和权限 |
| Models | 自适应路由按任务挑模型；Fusion 是前沿主力 + 廉价副手。SWE-2.1 已在 CLI/Desktop/Cloud 提供；Cognition 称 Desktop/CLI 到 2026-12-08 免费，折扣价到 2027-01-30 |
| ACP | 通过 Agent Client Protocol 跑在 JetBrains、Zed、Xcode 里 |
| Daemon | v3000.13.4 起本地会话跑在后台进程——关掉应用不停会话，任何客户端可接回（`devin daemon`、`devin ls` 会话监视器） |

daemon 还重写了多客户端语义：在别的终端或编辑器里打开的会话不再被锁——第二个客户端是*加入*它，每个客户端都能看到输出和提问。`devin daemon start|stop|status` 管理进程（最后一个会话和客户端退出约 10 分钟后自动退出）；`--process-model daemon|in-process` 每次启动可选，`config.json` 或 `/config` 里的 `process_model` 设默认。一个实测例外：我们在 Desktop v3.14.30825 的录制中，第二个 Desktop 窗口仍看到锁定横幅 + *Force open*——join 语义在 CLI 侧成立（见第 17 篇第 9 帧）。

## 可扩展性栈

团队在这里把 CLI 变成*自己的*——和第 9 篇同样的分层，应用在本地：

| 层 | 文件/机制 | 用途 |
| --- | --- | --- |
| Rules | `AGENTS.md` / rules 文件 | 每个会话都会读的常驻指令 |
| Skills | `SKILL.md` | 可复用流程——斜杠调用或 agent 自选，可带独立权限/`allowed-tools` |
| Plugins | plugin manifest | 打包 skills + rules + hooks + MCP servers；经**团队 marketplace**分发 |
| Hooks | 生命周期 hooks | 在 `PreToolUse`、`PostToolUse`、`SessionStart`、`SessionEnd`… 上跑 shell/LLM 逻辑——拦截或改写工具调用、注入上下文 |
| MCP | MCP 配置 | 外部工具服务器（stdio / HTTP / SSE） |

**导入路径：** `read_config_from` 可从 Cursor、Windsurf、Claude Code、Copilot、Codex、Kiro、OpenCode、Zed 导入配置——迁移是一个开关，不是重写。

## 三个值得抄的工作流

**1. 本地 → 云端扇出。** 先在本地开始任务，需要云端资源时运行 `/handoff`，让任务在 Devin 的机器上继续。云端会话有了 PR 后，在 CLI 中打开或恢复该会话，再在里面运行 `/handoff`，回到本机的 PR 分支继续工作。

**2. Skills 当记忆。** 把任何重复流程（第 11 篇的迁移 skill、hotfix runbook、发版切割）写成 `SKILL.md`——CLI docs 建议把*成功会话的记录*回灌进 skill 来补缺。plugins 把它们打包分发给全团队。

**3. Hooks 当护栏。** 一个 `PreToolUse` hook 拦截 `rm -rf` 模式或对迁移强制评审——执行发生在 hook 里，而不是指望模型自觉。

## 高级扩展演练 —— 把控制点逐项证明出来

先在 scratch repo 里做，不要直接靠近生产仓库。产出六个 artifact，每个都要有明确验收。

| Artifact | 具体动作 | 验收标准 |
| --- | --- | --- |
| Custom subagent | 创建 `.devin/agents/test-runner.md`，写窄职责 system prompt，并限制 `allowed-tools: [read, grep, glob, exec]`；要求 CLI 通过这个 subagent 跑相关测试 | subagent panel 显示自定义 profile；父 agent 总结里写明命令、pass/fail 数和失败输出。没有书面理由，不允许它继续嵌套 subagent |
| Sandbox 反向控制 | 用 `--sandbox` 启动一次 session；各尝试一次 workspace 外写入和被 policy 禁止的读取 | 两者都在 sandbox 层失败。Linux 需要 `bubblewrap` 和 `socat`；Windows 会 fail-closed，而不是静默变成未沙箱运行。永远不要靠绕过 sandbox 来“修复”失败 |
| Blocking hook | 添加 `.devin/hooks.v1.json`，用 `PreToolUse` 匹配 `exec`；command hook 对 `rm -rf` 和 force-push 模式返回 `decision: block` 与原因 | 普通命令仍可执行；危险命令在执行前被拦截；hook 日志/导出里有可用于关联的 `session_id` 和 `prompt_id` |
| Least-privilege MCP | 在已 gitignore 的 `.devin/mcp_config.local.json` 配置 server；只允许所需 read tools，并显式 deny `mcp__<server>__delete_*` 等破坏性写/删工具 | 一个 read action 成功，一个被拒绝的 write 可见失败；token 或个人凭据不进入仓库 |
| 本地 plugin 包 | 用 `.devin-plugin/plugin.json` 和一个 skill 打小插件；运行 `devin plugins install --local ./my-plugin`；再用 `devin plugins list` 和 `devin plugins info <name>` 检查 | skill 出现在 plugin namespace 下；只有声明过的 skills/hooks/rules 被加载；移除 plugin 后能力确实消失 |
| Rollback 证明 | 移除 plugin、停用 MCP server、重命名/停用 hook 文件；启动干净的 CLI session | plugin namespace、MCP tools 和 hook 行为都不存在；第二个操作者可以照 rollback note 执行 |

这些边界也是规则的一部分：custom subagents 仍是 experimental；sandbox network filtering 不稳定，需要显式稳定性决策；hooks 是策略执行层，不能替代最小权限凭据；不用 `--local` 安装的 plugins 可能跟随登录用户跨机器和 cloud sessions 生效。


## 实录 —— 录制于 Devin CLI v3000.14

真实跑出来的，不是示意图：Linux 上的 Devin CLI `3000.14.30821`，Pro 套餐，一个临时 `demo-repo`（只有 `app.py`）。模型：改代码用 `swe-2-flash-high`，跑 skill 用 `swe-2-high`（`devin models` 里两个 SWE-2 档位都标着 **Free**）。

**视频（67 秒，无声）：**下面整段会话，从登录一直到 handoff 报错。

[![2. 提示词：加一个 subtract 函数并写测试。Devin 先给出 diff 再请求权限——Allow / Accept edits mode / Bypass mode / Deny](https://till3005.github.io/built-with-devin/assets/guides/devin-cli/walkthrough-poster.webp)](https://till3005.github.io/built-with-devin/assets/guides/devin-cli/walkthrough.mp4)

![1. devin --model swe-2-flash-high —— 登录确认后弹出“是否信任该目录”](https://till3005.github.io/built-with-devin/assets/guides/devin-cli/step1-login-trust.webp)
*1. devin --model swe-2-flash-high —— 登录确认后弹出“是否信任该目录”*

![2. 提示词：加一个 subtract 函数并写测试。Devin 先给出 diff 再请求权限——Allow / Accept edits mode / Bypass mode / Deny](https://till3005.github.io/built-with-devin/assets/guides/devin-cli/step3-permission-prompt.webp)
*2. 提示词：加一个 subtract 函数并写测试。Devin 先给出 diff 再请求权限——Allow / Accept edits mode / Bypass mode / Deny*

![3. 结果：改了 app.py、写了 test_app.py；环境里没有 pytest，Devin 改用 python -c 跑测试并如实说明](https://till3005.github.io/built-with-devin/assets/guides/devin-cli/step4-task-done.webp)
*3. 结果：改了 app.py、写了 test_app.py；环境里没有 pytest，Devin 改用 python -c 跑测试并如实说明*

![4. /model —— Adaptive、Fusion（主模型 + 副手）和各模型家族；SWE-2 Flash 标 FREE，不耗额度](https://till3005.github.io/built-with-devin/assets/guides/devin-cli/step5-model-picker.webp)
*4. /model —— Adaptive、Fusion（主模型 + 副手）和各模型家族；SWE-2 Flash 标 FREE，不耗额度*

![5. /exit 会打印 devin -r <slug> 恢复命令；devin ls 是本地会话监视器](https://till3005.github.io/built-with-devin/assets/guides/devin-cli/step6-devin-ls.webp)
*5. /exit 会打印 devin -r <slug> 恢复命令；devin ls 是本地会话监视器*

![6. devin --cloud 后输入 /list-sessions —— 列出账号下的云会话，最新在前](https://till3005.github.io/built-with-devin/assets/guides/devin-cli/step8-cloud-sessions.webp)
*6. devin --cloud 后输入 /list-sessions —— 列出账号下的云会话，最新在前*

![7. .devin/skills/review/SKILL.md 变成 /review 斜杠命令，用 swe-2-high 审查未提交的改动](https://till3005.github.io/built-with-devin/assets/guides/devin-cli/step10-skill-result.webp)
*7. .devin/skills/review/SKILL.md 变成 /review 斜杠命令，用 swe-2-high 审查未提交的改动*

![8. 坑：仓库没配 git remote 时 /handoff 直接失败——“Handoff only works from git repos with a remote configured”](https://till3005.github.io/built-with-devin/assets/guides/devin-cli/step11-handoff-no-remote.webp)
*8. 坑：仓库没配 git remote 时 /handoff 直接失败——“Handoff only works from git repos with a remote configured”*

第 7 步用到的 skill 原文：

```markdown
---
name: review
description: Review recent changes in this repo and report issues
---

Review the working tree's uncommitted changes. List each changed file,
summarize what it does, and flag anything that looks wrong or risky.
Keep it under 10 lines.
```

## Verify it

- [ ] `devin` 能跑本地会话；`devin --cloud` 能列出/创建云会话
- [ ] 用 `/handoff` 交给云端的任务生成了 PR；在该云端会话里运行 `/handoff` 后，本机切换到了 PR 分支并启动了本地会话
- [ ] 斜杠命令调用 `SKILL.md` 跑通了你的流程
- [ ] （企业版）团队 marketplace 能把你的 plugin 发给另一个成员

## 坑

- **并行活用云端。** CLI 是终端里的单个 agent——并行切片请用云会话或 Bot；CLI 是*亲手干*的那一面。
- **Rules 蔓延。** `AGENTS.md` + 项目 rules + 全局 rules 按优先级相互作用——每条规则只放一层，否则会打架。
- **`/handoff` 需要 remote。** 仓库没配 git remote 会直接失败——先把仓库推到 Devin Cloud 能 clone 的地方。

## 自检

1. 什么时候用 `/handoff` 上云而不是本地跑完？*（工作需要云端并行、组织工具，或跑得比你笔记本开着的时间还长。）*
2. skill、rule、plugin 三者的区别？*（skill 是任务规程，rule 是常驻上下文，plugin 是打包两者的容器外加 hooks。）*
3. 为什么 hooks + subagents 对团队采用重要？*（hooks 在每个 CLI 会话强制执行组织策略；subagents 让一个操作员开一队 agent——两个方向同时扩。）*

## Sources

- [Devin CLI docs](https://docs.devin.ai/cli/index.md) — quickstart、命令、云集成、可扩展性、ACP、模型
- [Local Hands 文档](https://docs.devin.ai/work-with-devin/local-hands)——云会话通过 CLI/Desktop 使用你的机器
- [Introducing SWE-2.1](https://cognition.ai/blog/swe-2-1)——可用性与厂商自报模型声明
- 相关：[第 9 篇 — Playbooks 与知识层](playbooks-and-knowledge.md)（同一套约定层，组织级）
