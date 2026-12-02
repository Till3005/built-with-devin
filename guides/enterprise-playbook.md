# Guide 7 — Enterprise rollout patterns

**Goal:** deploy Devin at org scale using the shapes that already produced published numbers — not experimentation, the proven motions.
**Level:** intermediate (written for eng leads)
**Source:** published customer cases, [devin.ai/customers](https://devin.ai/customers)

Six deployment shapes, distilled from the companies that published results. Most successful rollouts use two or three of these, not all six.

## Shape 1 — The legacy-migration engine (Nubank, Comarch)

| | |
| --- | --- |
| Deployment | Nubank: multi-million-line, 8-year-old ETL monolith → sub-modules. Comarch: 20-year, 10M-line ERP rebuild. Odyssey Logistics (Cognizant): Access/VBA TMS → cloud-native, **37% net cost saving** |
| Result | 8–12× faster migration, 20× cost savings (Nubank) |
| Mechanism | Fine-tune Devin on *your* codebase (Nubank cut ~40 min/task to ~10), then point it at the migration as a continuous program — tracked small PRs, not a rewrite |

**How to copy:** pick one bounded legacy system; fine-tune or teach via playbook; run Migration Engineer-style loop — one big migration as small tracked PRs with a progress surface. The win compounds: each migrated module makes the next session smarter.

## Shape 2 — The primary-author repo (EBANX, Gumroad, Finch)

| | |
| --- | --- |
| Deployment | EBANX: **92% of merged PRs Devin-authored**. Gumroad: Devin is the **#1 contributor in 5 of the 7 most active repos** (1,583 PRs). Finch: 3,000 PRs, ~20 engineer-months saved. Gamma: ~10-agent fleet + 3 engineers rebuilt PowerPoint import — **3,500+ merges** on a job sized at 5–10 engineers × a year |
| Mechanism | Devin isn't an assistant on these repos — it's the default author. Humans review and direct |

**How to copy:** pick one high-velocity repo; route tickets to Devin sessions by default; humans review. The metric to watch is authored-PR share — above ~50%, you're in this shape; below it, you're still in pilot mode.

## Shape 3 — The always-on first responder (Modal, Reducto, AngelList)

| | |
| --- | --- |
| Deployment | Modal: **80% of incidents investigated before an engineer opens the thread**. Reducto: Devin Oncall is first responder; engineers rarely paged. AngelList: Devin root-causes 70% of incidents pre-engineer |
| Mechanism | PagerDuty/Slack trigger → session investigates with logs/repo access → report lands before the human wakes |

**How to copy:** [Devin Oncall](https://docs.devin.ai) or a PagerDuty-triggered automation (Guide 6, recipe: incident → investigate). Measure % of incidents pre-investigated — every point of it is human sleep recovered.

## Shape 4 — The maintenance fleet (Airbyte, Melius)

| | |
| --- | --- |
| Deployment | Airbyte: keeps **700+ connectors** running. Melius: ~100 PRs/day |
| Mechanism | The long tail nobody wants — connector rot, dependency drift, stale flags — routed to Bots/automations that churn through it continuously |

**How to copy:** enumerate your maintenance backlog (the work engineers avoid); wrap it in Code Health Engineer / Code Reaper-style Bots (official templates) with weekly cadence.

## Shape 5 — The org-wide seat (Wayfair, The Access Group, Citi)

| | |
| --- | --- |
| Deployment | Wayfair: 1,600+ engineers all-in. Access Group: Devin across 250 products, 2,000+ engineers → 5× output. Citi: 40,000-developer rollout, 30% tech-vendor spend cut |
| Mechanism | Not more agents — the *seat*: every engineer has Devin access, shared playbooks, org-level knowledge |

**How to copy:** the rollout order in the published cases is consistent — pilot team → measured results → playbook/knowledge standardization → seat expansion. Skipping the knowledge step is why seat rollouts stall: see [playbooks guide](playbooks-and-knowledge.md).

## Shape 6 — The process gate (Hamming, Litera, Eight Sleep)

| | |
| --- | --- |
| Deployment | Hamming: Devin writes 25% of code volume. Litera: regression cycles 93% faster. Eight Sleep: 8× more shipped. Zeb: NetSuite→Databricks delivery **4 weeks → 2.5 weeks**; separate unnamed Fortune 500 energy migration: **142 objects in 8 days** |
| Mechanism | Devin owns a stage of the pipeline — regression testing, QA — not the whole product |

**How to copy:** find the pipeline stage with the worst human cost (regression cycles, QA); assign it to a Bot or automation; measure the stage's cycle time before/after.

**Self-hosted execution note.** [Devin Outposts](https://docs.devin.ai/cloud/outposts/overview) is the separate surface for running sessions on your own infrastructure. Treat it as an infrastructure decision, not a seventh rollout shape: your orchestrator must enforce the session network policy outside Devin-managed VMs.

**Incident tooling update.** Since Nov 25, [Incident.io](https://docs.devin.ai/release-notes/2026) can trigger automations and Devin Oncall responders from alerts/incidents, and can start Oncall incidents from Incident.io's Slack channels, including routing across organizations. Treat the integration as plumbing — the rollout shape is still "first responder with a measured pre-investigation rate."

**Snapshot hygiene.** Since Nov 25, repository-level blueprints accept [`clone.filter`](https://docs.devin.ai/onboard-devin/environment/blueprint-reference) such as `blob:none` or `tree:0`, plus clone controls for `depth`, tags, submodules, and LFS. At enterprise scale, use partial clones to reduce snapshot-build cost on very large repos — then verify any test, codegen, migration, or release step that expects full history, tags, submodule contents, or LFS objects.

## Anti-patterns the cases imply

- **Tool, not colleague.** The high-number deployments give Devin ownership (repos, surfaces, stages), not assignments — same lesson as Guides 1–5.
- **Pilot forever.** Published results all share one trait: a measured pilot that *graduated*. Set the graduation criterion upfront (PR share, incidents covered, hours saved).
- **No knowledge layer.** Every big deployment encodes conventions somewhere — fine-tunes, playbooks, Bot instructions. Without it, quality varies by session.

## Admin operating cadence — the rollout control plane

Enterprise rollout needs an operating rhythm, not a one-time enablement. Assign one admin owner and produce this cadence table before expanding seats:

| Cadence | Exact action | Artifact / acceptance check |
| --- | --- | --- |
| Daily during pilot | Read failed sessions, blocked permissions, and unanswered Needs-you items | One friction list; every item has owner or is intentionally accepted |
| Weekly | Review ACU usage by team/session size, user limits, and repeated environment failures | One cost action: split task, adjust limit, fix blueprint, or document exception |
| Weekly | Review blueprint drift and secret posture for active repos | No stale initialize step, missing required secret, or undocumented broad secret |
| Monthly | Review rollout analytics: active users, PR share, review coverage, graduation metric | One scale/stop/fix decision per pilot surface |
| Monthly | Audit playbooks, knowledge, templates, and shared Bots | Misleading knowledge removed; reusable prompt improvements converted to Skills/templates |
| Quarterly | Review enterprise security floors, mandatory profiles, admin roles, and incident exceptions | Every exception has owner, expiry, and rollback path |

**User provisioning control.** Choose the provisioning model explicitly. Login-based provisioning creates users only at first login and deprovisions manually; SCIM creates users/groups before first login, keeps group membership synchronized in real time, and removes enterprise membership immediately when the IdP deprovisions a user. If you enable SCIM, turn off login-based JIT provisioning so login-time group sync does not conflict with SCIM. Acceptance test: provision one test user and one test group, map the group to the intended org/role, confirm the user exists before first login, then deprovision and confirm access is removed without waiting for another login.


The rollout is not admin-controlled until the owner can answer four questions without manual querying: what usage is increasing, which surface is graduating, which security exception exists, and which recurring failure is being fixed in setup rather than in prompts.


## Verify it

- [ ] Your rollout doc names one pipeline stage, one metric, and a graduation criterion — before the first session
- [ ] Week-2 checkpoint: can you state Devin's merged-PR share on that stage without querying anyone?

## Pitfalls

- **Scaling the pilot that never graduated.** Every big number here came after a measured pilot with an exit criterion.
- **License-first thinking.** Buying seats before naming the owned stage produces shelfware — the pattern is stage → pilot → metric → then seats.

## Knowledge check

1. Why do all six deployment shapes share 'an owned stage' as their atom? *(Every published number came from a bounded, measurable surface — orgs that deployed 'everywhere' published nothing.)*
2. What's the graduation criterion and why set it before the pilot? *(A metric + threshold that flips pilot → production; without it, pilots drift forever or get killed by vibes.)*
3. Why does the knowledge layer appear in every large deployment? *(Consistency at scale requires shared context — the alternative is N different-quality sessions.)*

## Sources

- [devin.ai/customers](https://devin.ai/customers) — all cases and numbers cited
- [Devin for Databricks Migrations](https://devin.ai/blog/devin-for-databricks-migrations) — Zeb timing and the separate 142-object energy-company migration
- [built-with-devin — enterprise index](https://github.com/Till3005/built-with-devin#enterprise-deployments) — the registry's verified case table
- [Devin for Admins](https://learndevin.com/course/devin-for-admins) — the official 11-lesson admin course: blueprint hierarchy, secrets posture, ACU governance, rollout analytics (free lessons; exam needs Enterprise)
- [SSO onboarding](https://docs.devin.ai/enterprise/security-access/sso/guide.md) + [SCIM setup](https://docs.devin.ai/enterprise/security-access/scim.md) — login-based vs SCIM provisioning and IdP group synchronization
