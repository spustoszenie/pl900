# Review 002 Report: Modules 4-7

Reviewed on 2026-12-20 against live Microsoft Learn documentation and the official PL-900 study guide (updated 2026-12-08, effective 2026-12-18).

Findings file: [findings.jsonl](file:///c:/pl900/review/002/findings.jsonl) (17 findings: 2 critical, 4 major, 11 minor; zero copied-text issues).

## Cross-module checks

- **Copied text check:** Ran 7-gram overlap checks comparing all four modules against all fetched Microsoft Learn documentation pages (including the PL-900 study guide and the linked Microsoft Learn training modules). Matches were limited to official exam objective titles, SharePoint trigger/action names, the approval option label, and one short example prompt (`how do i run a powershell script`). No copied text found.
- **Exam scope (`objectives.md`):** Objectives 3.1, 3.2, 4.1, and 4.2 match the December 18, 2026 PL-900 study guide ([pl-900](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/pl-900)). All four modules cover every bullet listed under their "Microsoft PL-900 Skills Measured Covered" section; there are no `scope_gap` findings.
- **Currency alert (major pattern):** Two recent retirements heavily impact this package relative to its `2026-12-20` date:
  1. **Power Apps Vibe** editing ended on November 30, 2026; December 1-31, 2026 is migrate/download only; access ends after December 31, 2026 (Module 5).
  2. **Power Automate `Describe it to design it` and Copilot in the cloud/agent flow designer** retired on November 30, 2026 (Module 7).
  3. **Additional 2026 changes:** Canvas `Copilot control (preview)` blocked for new apps since February 2, 2026 (Module 5); `Copilot chat in model-driven apps` (non-Dynamics 365 environments) deprecated starting January 2026 (Module 5); unmanaged developer environments deprecated starting November 15, 2026 (Modules 4 and 5).

---

## Module 4: Power Apps: App Types and Use Cases

File: [PL-900_Day4_Study_Material_Solution.md](file:///c:/pl900/review/002/modules/PL-900_Day4_Study_Material_Solution.md)

### Verdict

**Facts accurate and current, with only two minor licensing/availability nuances; explanations and examples are excellent.** Every app type (canvas, model-driven, code apps, plans/plan agents) has a clear plain-language explanation, decision criteria, and a realistic example.

### What was checked

- **Canvas apps** (`Canvas Apps`): Checked [Complete guide to building canvas applications](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/getting-started) and [ModelDrivenFormIntegration control](https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/embedded-canvas-app-properties-actions) (confirming canvas apps can be embedded in model-driven apps, Teams, SharePoint, and Power BI). Screen-size design responsibility, Power Fx, connectors, device features, and three-screen start from data match.
- **Model-driven apps** (`Model-Driven Apps`): Checked [Overview of building a model-driven app](https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/model-driven-app-overview) (updated 2026-01-09). "Data model driven" wording, Dataverse-only requirement, components, accessibility/responsiveness defaults, and Dynamics 365 examples match. Exam Trap is accurate and aligns with objective 3.1.
- **Code apps** (`Code Apps`): Checked [Power Apps code apps overview](https://learn.microsoft.com/en-us/power-apps/developer/code-apps/overview) (updated 2026-12-09). VS Code, React/Vue/Angular, Git, CLI, Entra auth, governance, and admin toggle match. Logged minor precision finding on end-user licensing options beyond Power Apps Premium.
- **Plans and plan agents** (`Plans and Plan Agents`): Checked [Overview of plans](https://learn.microsoft.com/en-us/power-apps/maker/plan-designer/plan-designer) (updated 2026-11-18) and [Create a plan](https://learn.microsoft.com/en-us/power-apps/maker/plan-designer/create-plan) (updated 2026-10-13). All three agent names (Requirement Agent, Data Agent, Solution Agent) and proposed technologies match. Logged minor finding noting Plans is GA/enabled by default and mentioning Environment Maker redirect behavior with developer environments.
- **Hands-On Practice**: Verified via Microsoft Learn Catalog API and page fetch that `"Turn business ideas into Power Platform solutions with Plans"` exists at [turn-business-ideas-power-platform-solutions-plans](https://learn.microsoft.com/en-us/training/modules/turn-business-ideas-power-platform-solutions-plans/) (8 units, free, updated 2026-12-08, Dataverse database prerequisite).

### Minor notes not logged as findings

- Note for authors: `Important changes coming` lists deprecation of **copresence in Power Apps plans** after November 30, 2026. Module 4 does not mention copresence, so no finding was logged.
- `What to keep in mind` in `Model-Driven Apps` ("Dataverse only") is accurate for the app foundation; if revised later, a parenthetical note that virtual tables and generative pages (preview) can integrate external sources keeps it completely airtight.

### What could not be checked and why

- The standalone `canvas-apps-overview` slug returned 404; checked `getting-started` and `model-driven-app-overview` instead, which are the live Learn equivalents.
- Dynamic unit contents inside `turn-business-ideas-power-platform-solutions-plans` were verified via Catalog API metadata/titles and module landing page rather than interactive unit rendering.

---

## Module 5: Building Apps with AI in Power Apps

File: [PL-900_Day5_Study_Material_Solution.md](file:///c:/pl900/review/002/modules/PL-900_Day5_Study_Material_Solution.md)

### Verdict

**Explanations and structure are very clear, but facts are significantly outdated for December 20, 2026.** One critical issue (Power Apps Vibe retirement) and three major issues (canvas Copilot control restriction, model-driven Copilot chat deprecation, and unmanaged developer environment practice warning) must be fixed before exam use.

### What was checked

- **AI to create a canvas app** (`Using AI to Create a Canvas App`): Checked [Build apps through conversation with Copilot](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/ai-conversations-create-app) (updated 2026-12-01) and [Important changes coming](https://learn.microsoft.com/en-us/power-platform/important-changes-coming). The conversational Dataverse-table-first flow, `"Save and open app"`, sample rows, and System Customizer/Dataverse requirements match. No deprecation notice covers the canvas Copilot pane itself in `important-changes-coming` (only formula generation/Ideas and proactive control rename retired December 11, 2026).
- **AI to create a model-driven app** (`Using AI to Create a Model-Driven App`): Checked [Add Copilot chat for app users in model-driven apps](https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/add-ai-copilot) (updated 2026-10-02), [Add a Copilot control to a canvas app (preview)](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/add-ai-copilot), [Generate a page using natural language](https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/generative-pages) (updated 2026-12-11), and [Important changes coming](https://learn.microsoft.com/en-us/power-platform/important-changes-coming). Found two `major` `exam_version` issues (both cells of the `AI for end users` comparison row are outdated) plus one `minor` `exam_version` issue on generative pages' authoring paths and regional limits. Exam Trap ("data model first") remains correct.
- **Vibe experience** (`Creating AI-Powered Apps with the New Vibe Experience`): Checked [Overview of the new Power Apps vibe experience](https://learn.microsoft.com/en-us/power-apps/vibe/overview) (updated 2026-12-03), [Create apps, data, and plans together using vibe](https://learn.microsoft.com/en-us/power-apps/vibe/create-app-data-plan) (updated 2026-12-03), and [Migrate apps created from Power Apps Vibe](https://learn.microsoft.com/en-us/power-apps/vibe/migrate-apps) (updated 2026-12-03). Logged **critical** `exam_version` finding on Vibe's retirement timeline (editing ended November 30, 2026; inaccessible after December 31, 2026; migrate to Apps in Copilot Studio or Copilot Cowork) and `minor` `factual_error` on missing default-environment restriction and named regions. Plan mode, Enhance prompt, and dictation features accurately reflect Vibe's design.
- **Hands-On Practice**: Verified via Microsoft Learn Catalog API that [identify-basic-microsoft-power-apps-capabilities](https://learn.microsoft.com/en-us/training/modules/identify-basic-microsoft-power-apps-capabilities/) (8 units, last modified 2026-11-11) includes both `"Create a canvas app through conversations"` and `"Create a model-driven app through conversations"`. Logged `major` `exam_version` finding on the Cost Warning advising use of a developer environment after the November 15, 2026 deprecation.

### Minor notes not logged as findings

- In `Using AI to Create a Model-Driven App`, the line stating users need a `"Microsoft 365 Copilot license"` reflects the move toward Microsoft 365 Copilot as the unified chat experience; Microsoft Learn's `add-ai-copilot` page covers preview Copilot chat for Dynamics 365/Power Apps environments without detailing every Microsoft 365 Copilot SKU requirement on that page.
- In `Using AI to Create a Canvas App`, consider adding a brief note that **formula generation / Power Apps Ideas** and **Rename controls with Copilot** were deprecated after December 11, 2026, so learners do not expect those inside Power Apps Studio.

### What could not be checked and why

- The standalone `create-model-driven-app-using-copilot` / `create-model-driven-app-copilot` doc slugs returned 404; verified the walkthrough existence through the Learn Catalog API module `identify-basic-microsoft-power-apps-capabilities` (unit `"Create a model-driven app through conversations"`).

---

## Module 6: Power Automate: Flow Types and Use Cases

File: [PL-900_Day6_Study_Material_Solution.md](file:///c:/pl900/review/002/modules/PL-900_Day6_Study_Material_Solution.md)

### Verdict

**Facts are current and accurate overall, with only four minor precision/clarity items; explanations and real-life examples are strong.** Every required objective 4.1 scenario (cloud/desktop flows, approvals, Teams, Outlook, SharePoint, Forms, document automation) is clearly taught with realistic examples.

### What was checked

- **Cloud and desktop flows** (`Cloud Flows and Desktop Flows`): Checked [What is Power Automate?](https://learn.microsoft.com/en-us/power-automate/flow-types) (updated 2026-10-31), [Overview of cloud flows](https://learn.microsoft.com/en-us/power-automate/overview-cloud) (updated 2026-12-02), and [Introduction to desktop flows](https://learn.microsoft.com/en-us/power-automate/desktop-flows/introduction). Automated, instant, scheduled, attended, and unattended match. Notice Module 6 properly avoided referencing the deprecated Power Automate mobile app for instant flows (good!). Logged minor `exam_version` note on `Generative actions (preview)`. Exam Trap is accurate.
- **Approvals** (`Approvals`): Checked [Get started with Power Automate approvals](https://learn.microsoft.com/en-us/power-automate/get-started-approvals) (updated 2026-10-29) and [Manage sequential approvals](https://learn.microsoft.com/en-us/power-automate/sequential-modern-approvals) (updated 2026-11-25). All five approval types (`Everyone must approve`, `First to respond`, `Custom Responses - Wait for all`, `Custom Responses - Wait for one`, `Sequential approval`) match the table on `get-started-approvals` (note: that Learn page itself has a prose typo saying "four approval types" above a 5-row table). Logged minor `factual_error` on the non-default environment administrator requirement for automatic Dataverse provisioning on first approval run.
- **Teams, Outlook, SharePoint, Forms** (`Common Use Cases`): Checked [Microsoft Teams connector](https://learn.microsoft.com/en-us/connectors/teams/) (Standard), [Send a message in Teams](https://learn.microsoft.com/en-us/power-automate/teams/send-a-message-in-teams), [Office 365 Outlook connector](https://learn.microsoft.com/en-us/connectors/office365/) (Standard; verified `When a new email arrives (V3)` and `Send an email (V2)`), [SharePoint connector](https://learn.microsoft.com/en-us/connectors/sharepointonline/) (Standard; verified all listed triggers and actions), and [Microsoft Forms connector](https://learn.microsoft.com/en-us/connectors/microsoftforms/) (Standard in Power Automate, not available in Power Apps; verified `When a new response is submitted` and `Get response details`). Logged minor clarity note on Forms connector availability.
- **Document automation** (`Document automation`): Checked [Create a document processing custom model](https://learn.microsoft.com/en-us/ai-builder/create-form-processing-model) (updated 2026-01-15), [Use the document processing model in Power Automate](https://learn.microsoft.com/en-us/ai-builder/form-processing-model-in-flow) (confirms `Extract information from documents` was renamed to **`Process documents`** in May 2025!), and [Types of Power Automate licenses](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/types). Logged minor clarity note on `"same layout"` for the five sample documents and AI Builder credits being included with Power Automate Premium.
- **Hands-On Practice**: Verified via Microsoft Learn Catalog API that [identify-microsoft-power-automate-components](https://learn.microsoft.com/en-us/training/modules/identify-microsoft-power-automate-components/) (10 units, last modified 2026-11-11) contains both `"Describe use cases for cloud and desktop flows"` and `"Describe Power Automate use cases"`. `"Get started with approvals"` matches [get-started-approvals](https://learn.microsoft.com/en-us/power-automate/get-started-approvals).

### Minor notes not logged as findings

- In `Document automation`, a quick parenthetical note that `Process documents` was previously named `Extract information from documents` (renamed May 2025) can help learners reading older study guides.

### What could not be checked and why

- Dynamic unit bodies inside `identify-microsoft-power-automate-components` were verified via Catalog API titles/metadata rather than interactive rendering.

---

## Module 7: Building Flows: Connectors, Triggers, Actions and AI

File: [PL-900_Day7_Study_Material_Solution.md](file:///c:/pl900/review/002/modules/PL-900_Day7_Study_Material_Solution.md)

### Verdict

**Triggers, actions, testing, and examples are clear and solid, but the AI-for-cloud-flows section is critically outdated after the November 30, 2026 retirement, and AI-for-desktop-flows omits a major regional restriction.** Fixing those two items plus the minor HTTP licensing and expression clarity points will make this module ready for December 2026.

### What was checked

- **Anatomy, triggers, actions, and testing** (`Anatomy of a Cloud Flow`, `Connector Triggers`, `Connector Actions`): Checked [Triggers in Power Automate](https://learn.microsoft.com/en-us/power-automate/triggers-introduction) (updated 2026-12-01), [Actions in Power Automate](https://learn.microsoft.com/en-us/power-automate/actions-introduction), [Overview of cloud flows](https://learn.microsoft.com/en-us/power-automate/overview-cloud) (updated 2026-12-02), and [Released version 20191007](https://learn.microsoft.com/en-us/power-platform/released-versions/flow-portal/20191007) (confirming `When an HTTP request is received` is on the premium HTTP request/response connector). Exam Trap (`one trigger and many actions`) is accurate. Logged minor clarity findings on HTTP premium tier and showing one real expression example.
- **AI for cloud flows** (`Using AI to Create and Modify Cloud Flows`): Checked [Important changes coming](https://learn.microsoft.com/en-us/power-platform/important-changes-coming), [Copilot in Power Automate](https://learn.microsoft.com/en-us/power-automate/copilot-overview) (updated 2026-12-02), and [Power Automate plugin for GitHub Copilot CLI and Claude Code](https://learn.microsoft.com/en-us/power-automate/power-automate-plugin-external-tools). Logged **critical** `exam_version` finding covering the November 30, 2026 retirement of both `Describe it to design it` and `Copilot in the designer for cloud flows and agent flows` (including the outdated cloud-flow column in the desktop comparison table).
- **AI for desktop flows** (`Using AI to Create and Modify Desktop Flows`): Checked [Get started with Copilot in Power Automate for desktop](https://learn.microsoft.com/en-us/power-automate/desktop-flows/copilot-in-power-automate-for-desktop) (updated 2026-08-24) and [FAQ for Copilot in Power Automate for desktop](https://learn.microsoft.com/en-us/power-automate/faqs-copilot-in-pad) (updated 2026-01-17). `"Add a step that"`, recording placeholders (design-time error until recorded/removed/disabled), supported action categories, English optimization, and work-or-school account requirement match. Logged `major` `exam_version` finding on the missing **US-only** environment restriction for flow creation and the **500-character** prompt limit.
- **Hands-On Practice**: Verified via Microsoft Learn Catalog API that [identify-microsoft-power-automate-components](https://learn.microsoft.com/en-us/training/modules/identify-microsoft-power-automate-components/) (last modified 2026-11-11) exists and includes `"Create cloud flows with Copilot"` and `"Create desktop flows with Copilot"`; verified Microsoft Teams connector is Standard ([teams](https://learn.microsoft.com/en-us/connectors/teams/)). Logged minor `exam_version` caution because the Learn cloud-flow Copilot unit predates the November 30, 2026 retirement.

### Minor notes not logged as findings

- In `Using AI to Create and Modify Desktop Flows`, note that `faqs-copilot-in-pad` (2026-01-17) lists 15 regions for generative answers, whereas `copilot-in-power-automate-for-desktop` (2026-08-24) lists 19 regions (adding Brazil, Europe, South Korea, and Sweden). Both agree that **flow creation with natural language** is **United States only**.
- In `Connector Actions`, the new designer groups actions under four sections: Favorites, AI capabilities, Built-in tools, and By connector (`actions-introduction`); mentioning that briefly helps orient learners opening the designer for the first time.

### What could not be checked and why

- The standalone `connectors/request/` reference URL returned 404, so the premium tier of `When an HTTP request is received` was confirmed via Microsoft's official release notes (`released-versions/flow-portal/20191007`) rather than a live connector reference page.
- Dynamic unit contents inside `identify-microsoft-power-automate-components` were verified via Catalog API metadata/titles rather than interactive rendering.
