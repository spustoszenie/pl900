# Review 003 Report: Modules 8-9

Reviewed on 2026-12-20 against live Microsoft Learn documentation and the official PL-900 study guide (updated 2026-12-08, effective 2026-12-18).

Findings file: [findings.jsonl](file:///c:/pl900/review/003/findings.jsonl) (9 findings: 0 critical, 1 major, 8 minor; zero copied-text issues).

## Cross-module checks

- **Copied text check:** Ran 7-gram overlap checks comparing both modules against all fetched Microsoft Learn documentation pages (including the PL-900 study guide). Matches were limited to official exam objective titles and two short generic phrases (`agent to an mcp server in copilot studio` and `for up to 360 days session details and`). No copied text found.
- **Exam scope (`objectives.md`):** Objectives 5.1 and 5.2 match the December 18, 2026 PL-900 study guide ([pl-900](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/pl-900)). Both modules teach every objective bullet listed under their "Microsoft PL-900 Skills Measured Covered" section; there are no `scope_gap` findings.
- **Overall quality:** This is the cleanest, most current package of Reviews 001-003. Numbers, limits, retention periods, roles, authentication modes, and trial rules matched live Microsoft Learn pages almost word for word.

---

## Module 8: Building Agents in Copilot Studio

File: [PL-900_Day8_Study_Material_Solution.md](file:///c:/pl900/review/003/modules/PL-900_Day8_Study_Material_Solution.md)

### Verdict

**Facts accurate and current, explanations very clear with strong real-life examples; only four minor precision/clarity refinements.** Ready for study with minor polish.

### What was checked

- **Agent anatomy, creation, and orchestration** (`What an Agent Is`, `Use Cases for Agents`): Checked [Copilot Studio overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio) (updated 2026-11-12) and [Create and delete agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-first-bot) (updated 2026-12-11). Conversational vs autonomous agent categories and test-pane workflow match. Logged two minor notes: distinguishing GA standard-harness creation from a description vs preview unified natural-language builder, and mentioning generative orchestration is on by default plus the three harnesses context.
- **Knowledge sources** (`Knowledge Sources`): Checked [Knowledge sources summary](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-copilot-studio) (updated 2026-12-04). All five source types, Microsoft Entra ID permission scoping, Bing search for public websites, and generative orchestration limits (25 public websites, 25 SharePoint URLs) match verbatim.
- **Tools and MCP servers** (`Tools, Including MCP Servers`, `MCP servers`): Checked [Add tools to custom agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent) (updated 2026-12-02), [Extend your agent with Model Context Protocol](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agent-extend-action-mcp) (updated 2026-11-20), and [Connect your agent to an existing MCP server](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent) (updated 2026-11-20). All seven tool types, confirm-before-running setting, end-user vs maker-provided credentials, MCP tools and resources support (not prompts), generative orchestration requirement, onboarding wizard, dynamic updates, and trust responsibility match. Exam Trap (knowledge answers, tools act; MCP adds tools/resources) is accurate. Logged minor clarity note on Streamable transport (SSE deprecated after August 2025) and alternative connection methods.
- **Topics** (`Topics as Conversation Paths`): Checked [Create and edit topics](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-create-edit-topics) (updated 2026-11-18). Nodes, system vs custom topics, description vs trigger phrases match.
- **Publishing and authentication** (`Publishing Agents to Channels`): Checked [Publish and deploy your agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-fundamentals-publish-channels) (updated 2026-10-16) and [Configure user authentication](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configuration-end-user-authentication) (updated 2026-10-22). All channel types (including Azure Bot Service channels Slack, Telegram, Email) and all three authentication modes (Microsoft default, none with no user credentials, manual) match. Logged minor clarity note on persistent-channel update behavior (`start over`, ~1 hour) and including SharePoint under `Authenticate with Microsoft`.
- **Hands-On Practice**: Checked [Get access to Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing-subscriptions) (updated 2026-10-27) and Learn Catalog API for [understand-features-copilot-studio-agents](https://learn.microsoft.com/en-us/training/modules/understand-features-copilot-studio-agents/) (last modified 2026-11-11, includes `"Describe the agent development process and build an agent"`). Free trial details (work/school account, personal email rejected, test only / cannot publish, extendable by 30 days) match verbatim in meaning.

### Minor notes not logged as findings

- On `Topics as Conversation Paths`, note that `authoring-create-edit-topics` groups "greeting", "ending a conversation", and "restarting conversation" as **predefined custom topics** under the web app, while listing "request to speak to a person or end the conversation" under **system topics**. That minor overlap in Microsoft's own docs means the module's examples are fine to keep as-is.
- On `Knowledge Sources`, uploaded documents do not count toward the 25-source filtering threshold under generative orchestration (`knowledge-copilot-studio`).
- On `Hands-On Practice`, Microsoft Learn also notes that after trial expiry, agents continue working for up to 90 days so learners do not have to extend at the exact expiry moment.

### What could not be checked and why

- Dynamic unit text inside `understand-features-copilot-studio-agents` was verified via Catalog API titles/metadata rather than interactive rendering.

---

## Module 9: Managing Agents: Monitoring and Evaluation

File: [PL-900_Day9_Study_Material_Solution.md](file:///c:/pl900/review/003/modules/PL-900_Day9_Study_Material_Solution.md)

### Verdict

**Strong, clear, and remarkably accurate on numbers and mechanics, with one major factual error (`Answer quality` abstention wording) and four minor currency/clarity refinements.** Fixing the `Answer quality` description and updating `Copilot Agent Kit` brings this module fully up to date.

### What was checked

- **Monitor page and analytics** (`The Monitor page`, `Reading the numbers`): Checked [Monitor agent performance](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-overview) (updated 2026-11-17) and [Monitor conversational agent effectiveness](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-improve-agent-effectiveness) (updated 2026-11-04). Confirmed: 360-day monitoring retention, 28-day session/transcript retention, 30-minute inactivity timeout, DAU/MAU requiring authentication, test pane excluded, refresh rates (up to 2 hours general; daily for quality/sentiment/theme classification/custom metrics; weekly for theme generation), and `Analytics Viewer` / `Bot Transcript Viewer` roles. Logged minor `exam_version` note on `Custom metrics (preview)` (limit of 3), individuals-only `Analytics Viewer` sharing, and `Unengaged` outcome state.
- **Conversation transcripts** (`Conversation transcripts`): Checked [Understand downloaded session data](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-transcripts-studio) (updated 2026-08-28) and [Understand downloaded transcripts from Power Apps](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-transcripts-powerapps) (updated 2026-10-22). Logged minor clarity note on admin-only granting of `Bot Transcript Viewer`, 512-character CSV reply truncation, and `REDACTED` SharePoint-grounded replies.
- **Kit and agent inventory** (`Adoption across many agents`): Checked [Copilot Agent Kit overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/kit-overview) (updated 2026-12-16). Logged minor `exam_version` note on the rename from `Copilot Studio Kit` to `Copilot Agent Kit`.
- **Agent evaluation** (`Agent Evaluation`): Checked [About agent evaluation](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-intro) (updated 2026-12-10), [Create a single response test set](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-create) (updated 2026-12-10), [Choose evaluation methods](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-overview) (updated 2026-12-11), and [Run evaluations and view results](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-results) (updated 2026-12-16). Confirmed: 100 test cases (single-response test sets), all 8 test method names, Pass/Fail/Invalid/Error statuses, side-by-side run comparison, CSV export, 89-day retention, signed-in maker identity, and API/connector/Power Automate automation. Logged **major** `factual_error` on `Answer quality`'s abstention criterion (evaluates whether the agent attempted to answer, and can flag expected refusals for improvement) and minor clarity note on single-maker result visibility, one-run-at-a-time limit, and single-response scope of the 100-case cap. Exam Trap (test pane vs evaluation vs monitoring) is accurate.
- **Hands-On Practice**: Verified via Microsoft Learn Catalog API that [understand-features-copilot-studio-agents](https://learn.microsoft.com/en-us/training/modules/understand-features-copilot-studio-agents/) (last modified 2026-11-11) includes `"Describe how to monitor Copilot Studio agent usage and adoption"`.

### Minor notes not logged as findings

- In `Test methods`, consider noting which methods apply only to single-response test sets (`Meaning match`, `Text match`, `Exact match`, `Tool use`) versus both single-response and conversation test sets (`Answer quality`, `Content safety`, `Keyword match`, `Custom`).
- In `Test methods`, `Content safety` thresholds run from level 0 (strictest) to level 7 (most permissive).
- In `The Monitor page`, `Customer satisfaction` and `Themes` sit inside the `Effectiveness` section on Microsoft Learn (and there is also a `Savings` section); keeping them as rows in the simplified table is fine pedagogically.

### What could not be checked and why

- The standalone `analytics-use-azure-application-insights` slug returned 404 (not re-resolved because Module 9 only gives a one-sentence overview of Application Insights, consistent with general Azure/Power Platform documentation).
- Dynamic unit text inside `understand-features-copilot-studio-agents` was verified via Catalog API titles/metadata rather than interactive rendering.
