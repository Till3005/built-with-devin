---
layout: default
lang: zh-CN
title: Devin 的经济账 — Built with Devin
---

# Devin 的经济账

一份持续更新的台账：*已发表、可审计*的成本/回报数字——每次评估最终都会问的那个问题。只收录出现在具名客户案例或公开报告里的数字；不做任何外推。

## 单位经济

| 数字 | 部署 | 背景 |
| --- | --- | --- |
| **约 $17/小时** 的工程产出 | [Compiled Health](https://devin.ai/customers/compiledhealth) | Devin 两周交付约 430 个可计量工程师小时——4 人团队上的「≈ +4 工程师」；2 名研究员用 2 个月把更大的 benchmark 推进到接近完成 |
| **20× 成本节省** | [Nubank](https://devin.ai/customers/nubank) | 迁移工程对比同样工作的常规人力配置；迁移交付提速 8–12× |
| 遗留应用刷新时间 **下降 85%** | [The Citation Group](https://devin.ai/customers/thecitationgroup) | 按 ROI 计量的落地；前 3 个月 271 个合并 PR，合并率 80% |
| **50% 工程效率提升** | The Citation Group | 同一研究 |
| 对比常规重建 **净成本节省 37%** | [Odyssey Logistics](https://news.cognizant.com/2026-09-23-Cognizant-and-Cognition-put-autonomous-AI-engineering-into-production-at-Odyssey-Logistics,-with-a-37-percent-net-cost-saving) | Cognizant 交付的 Access/VBA → 云原生 TMS；固定预算、加速 timeline、交付吞吐提升约 ⅓ |
| 按 **5–10 名工程师 × 一年**估算的工作，由 3 名工程师 + Devin fixer 舰队数周完成 | [Gamma](https://research.gamma.app/2026/11/pptx-import) | PowerPoint 导入经 3,500+ 次合并重建；峰值 10 个 fixer 并行。另一个独立模板工厂中，人工干预从每套 10–15 次降到 10 月全自动 |

## 人均吞吐

| 数字 | 部署 |
| --- | --- |
| 小团队约 100 PR/天 | [Melius](https://devin.ai/customers/melius) |
| 8 人团队 6 周 1,800+ PR | [Tavrn](https://devin.ai/customers/tavrn)（HIPAA 受限舰队） |
| 后端周 PR 四周内 50 → 170 | [Común](https://devin.ai/customers/comun)（13 人金融科技） |
| 每周 80 个合并 PR，每月节省 10,000+ 工程师小时 | [Ramp](https://devin.ai/customers/ramp) |
| 92% 合并 PR 由 Devin 署名 | [EBANX](https://devin.ai/customers/ebanx) |
| 比单用 Claude Code 每工程师多 30% PR | [Latent Health](https://devin.ai/customers/latent) |
| 三个月用户故事产出约 2× | [GE Aerospace](https://devin.ai/customers/geaerospace) |
| 工程吞吐 2×；自动化铺开快 4× | [Rohlik Group](https://devin.ai/customers/rohlikgroup) |
| 月活用户 1,000+，四个月增长 4.3×；PR 合并率 78% | [Endava](https://devin.ai/customers/endava)（2,000+ 员工已配置） |
| **93% 合并代码由 Devin 产出**；告警→调查 35 秒 | [Tavrn](https://devin.ai/customers/tavrn) |
| 每天 20–40 个 bug/告警约 5 分钟完成首轮；Sentry 噪声 −50% | [Crosby](https://devin.ai/customers/crosby) |
| 总代码量 25%——并列第一贡献者 | [Hamming](https://devin.ai/customers/hamming) |
| **2.7× 人员实现 40× 合并 PR 吞吐**（>10×/工程师） | [Cognition internal](https://aietalks.com/talks/40x-more-merged-prs-with-2-7x-the-engineers) |
| Zeb 将 4 周客户迁移 2.5 周交付；另有一家能源公司 142 对象平台 8 天迁移 | [Devin for Databricks Migrations](https://devin.ai/blog/devin-for-databricks-migrations) |

## 诚实台账原则

Cognition 自己的 [18 个月表现复盘](https://cognition.com/blog/devin-annual-performance-review-2025)给出了最罕见的数字——供应商主动公布自己的标尺：PR 合并率 34%→67%，漏洞修复比人类快 20×（每个 30 分钟→1.5 分钟），ETL 迁移 10×，典型覆盖率 50–60%→80–90%，自己 webapp 约 ⅓ commit 由 Devin 写。供应商发布，但异常可证伪。

最有用的经济学报告也是最不美化的那篇：**Leverages（日本）**公布的落地包含一份字面意义上的 ACU-花费-vs-工资对照，横跨 14 个团队和 177 个合并 PR——其结论包括回报取决于任务结构，而不是把「agent 小时」当作可互换单位（[报告](https://zenn.dev/levtech/articles/9c869303820844)）。

经得起检验的数字背后的共性：

- 收益集中在工作**量大且可检查**的地方——迁移、连接器维护、卫生循环、测试覆盖——而不是含糊的工作。
- 报告的倍数都来自搭好了周边机制的组织（playbook、评审门、参照基准）。没有任何公开案例报告过临时使用带来高 ROI。
- 首值时间普遍很短：[AHEAD](https://devin.ai/customers/ahead) 测得 2 个工作日达全产能；[Courtyard](https://courtyard.io/blog/post/from-a-slack-link-to-production-in-under-48-hours-cloning-shopifys-quick-with-devin) 约 21 小时上生产。

## 来源

以上每个数字都链接到 [devin.ai/customers](https://devin.ai/customers) 的具名客户案例或所引公开报告。若某个数字日后被其来源修订，本表跟随来源更新。
