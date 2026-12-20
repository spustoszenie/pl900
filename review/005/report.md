# Review 005 Report (Question Bank Pack B: B76-B185, Modules 4-7)

## How I Worked

1. **Branch setup:** Fast-forwarded local `main` to `origin/main` (`d6e8d14`) and created branch `ag/005-review`.
2. **Part 1 (blind, modules only):** Read `review/005/TASK.md`, `review/005/check_answers.py`, `review/005/objectives.md`, all four modules in `review/005/modules/` (`PL-900_Day4` through `Day7`), and `review/005/questions.md` (`B76`-`B185`). Answered every question strictly from `review/005/modules/` with no web searches and no use of cached Microsoft Learn docs or earlier review notes. Validated `review/005/answers.jsonl` with `python review/005/check_answers.py review/005/answers.jsonl` (`110 answer(s), 0 error(s)`), verified every `where` anchor and option string against `questions.md`, and committed `review/005/answers.jsonl` alone (`b138cb8`) before starting Part 2.
3. **Part 2 (primary-source audit):** Audited all 110 questions against `learn.microsoft.com` primary sources (reusing cached HTTP 200 pages and fetching additional pages such as `expression-functions-reference`, `copilot-overview`, `app-from-sharepoint`, `credit-management`, `triggers-introduction`, `fix-flow-failures`, and `model-driven-app-components`). Ran Python scripts to check structural/style patterns across all question types and 8-gram overlap against 244 cached Microsoft Learn documents.

No source files (`questions.md`, `modules/`, or `objectives.md`) were modified.

## Part 1 Summary

- **Total questions:** 110 (`B76`-`B185`): 50 `single_choice`, 22 `yes_no_grid`, 16 `dropdown`, 11 `multi_choice`, 11 `drag_drop`.
- **Basis:** 109 `module`, 1 `own_knowledge` (`B166`), 0 `guess`.
- **Confidence:** 110 `high`, 0 `medium`, 0 `low`.
- **Format check:** `110 answer(s), 0 error(s)`, zero em dashes.

## Findings Summary

Validated with `python tools/check_findings.py review/005/findings.jsonl`: **15 finding(s), 0 error(s)** (2 `critical`, 1 `major`, 12 `minor`).

| Severity | Type | Count | Where |
|---|---|---|---|
| `critical` | `exam_version` | 2 | `B111` (6 Vibe items), `B167` (6 cloud flow Copilot items) |
| `major` | `scope_gap` | 1 | `B166` (`Workflow Definition Language` absent from Day 7) |
| `minor` | `exam_version` | 2 | `B107` (`B107`/`B122` 3-screen assumption), `B148` (Nov 1, 2026 AI Builder credit change) |
| `minor` | `clarity` | 2 | `B123` (paraphrased Vibe UI labels), `B172` (HTTP trigger Premium tier note) |
| `minor` | `style` | 8 | `B90` (yes/no grid), `B103` (drag/drop), `B96` (dropdown), `B166`, `B170`, `B114`, `B87`, `B141` |

## Hardest and Most Noteworthy Questions

- **B166 (unanswerable from modules + extreme length giveaway):** Asks for the language of cloud flow expressions such as `utcNow()`. Day 7 (`#Anatomy of a Cloud Flow`) says only `"written in the expression language of cloud flows, not in Power Fx"` and never names `Workflow Definition Language`. It was the only question marked `own_knowledge` in Part 1. On top of that, `Workflow Definition Language` (28 chars) is 6.46x longer than the distractor average (`Power Fx`, `C#`, `SQL`, 4.3 chars). Factually it is correct per `expression-functions-reference`.
- **B111, B112, B119, B121, B123, B129 (Power Apps Vibe retirement):** All six questions are straightforward from Day 5, yet Power Apps Vibe is retiring (`https://learn.microsoft.com/en-us/power-apps/vibe/overview`): editing ended November 30, 2026; December 1-31, 2026 is migrate/download only; and Vibe apps become inaccessible after December 31, 2026. Because the PL-900 study guide (updated December 8, 2026, effective December 18, 2026) and `review/005/objectives.md` section 3.2 still list the vibe experience, these questions need explicit retirement context rather than silent removal.
- **B167, B168, B173, B179, B181, B183 (Power Automate cloud flow Copilot retirements):** All six questions are straightforward from Day 7, yet Microsoft Learn (`important-changes-coming` and `copilot-overview`) confirms both `Copilot in the designer for cloud flows and agent flows` and `Describe it to design it in Power Automate` retired on November 30, 2026. The replacement is the Power Automate plugin for supported AI assistants (GitHub Copilot CLI and Claude Code). Again, `objectives.md` section 4.2 still reads `"Describe how to use AI to create and modify cloud flows"`, so these items should be reframed around the replacement plugin or labeled clearly as legacy pre-retirement behavior.
- **B107 and B122 (generated canvas screen layout):** Both assume an auto-generated canvas app gives `"browse, detail and edit screens"`. Current Microsoft Learn (`app-from-sharepoint`) documents a responsive single-screen template and an updated modern-controls template (records screen with grid/list views plus separate create/edit screens) depending on the environment.
- **B148 (AI Builder credits):** Statement 3 (`"included in every standard Power Automate license without credits"`) is accurately `No`. However, `credit-management` confirms that seeded AI Builder credits in premium user licenses (including Power Automate Premium) ended November 1, 2026, and new customers must purchase Copilot Credits rather than the AI Builder capacity add-on.
- **B172 (HTTP trigger tier):** Statement 2 is factually true, though Day 7 (`#Connector Triggers`) still does not flag that `When an HTTP request is received` (and the HTTP action) requires Premium licensing.

## Pattern Audit

- **`single_choice` (50):** Answer key distribution (from blind answers) is balanced: `A: 13, B: 13, C: 12, D: 12`.
- **`single_choice` option lengths:** Correct option was longer than distractor average in **31/50** items. Outliers `>=1.5x` longer: `B166` (6.46x), `B170` (2.84x), `B114` (2.22x), `B108` (1.64x), `B162` (1.62x), `B141` (1.61x), `B167` (1.56x), `B112` (1.55x), `B116` (1.52x), `B79` (1.50x). Shorter outliers `<=0.65x`: `B81` (0.36x), `B159` (0.36x), `B131` (0.49x), `B168` (0.52x), `B136` (0.53x), `B158` (0.58x), `B80` (0.59x), `B132` (0.65x).
- **`multi_choice` (11):** Pairs: `A,B` (1), `A,C` (1), `A,D` (1), `A,E` (2), `B,C` (2), `B,E` (2), `C,E` (1), `D,E` (1). Letter totals: `A: 5, B: 5, C: 4, D: 2, E: 6`.
- **`yes_no_grid` (22):** **22/22 (100%)** follow the exact pattern `Yes,Yes,No`.
- **`drag_drop` (11):** **11/11 (100%)** list items in exact target order (`[0,1,2,3]` or `[0,1,2]`), and all six ordering items (`B104, B128, B129, B156, B183, B184`) place the distractor last (index 4).
- **`dropdown` (16):** **16/16 (100%)** place slot 1's answer at index `0`, and **15/16** follow strictly ascending option indices (`[0,1,2,3]`, `[0,1,2]`, `[0,1]`, or `[0,0]`); only `B176` skips index 1 (`[0,2,3]`).
  *(Caveat: if `questions.md` shows author source order prior to runtime shuffling, the `drag_drop` and `dropdown` ordering patterns would not appear to live test-takers, though shuffling the source bank removes the risk.)*
- **Absolute-word distractors (`>=2` distractors using `only/never/always/must/all/every/none/cannot/no`, `0` correct):** Flagged `B87`, `B101`, `B111`, `B115`, `B126`, `B135`, and `B137`. Most glaring are `B87` (all three distractors use `only`) and `B137` (all three distractors start with `Only in `).

## Copied-Text Check

Checked 8-gram overlap between `review/005/questions.md` and 244 cached Microsoft Learn documents (excluding standard exam boilerplate such as `"Each correct answer presents a complete solution"` and `"For each statement, select Yes if it is true"`). Only **3 benign hits** were found:
- `B79`: `"requirements a data model and a technology proposal"` (matches the PL-900 Plans module summary, generic feature list).
- `B97`: `"a canvas app a model driven app and"` (standard product names in `create-plan`).
- `B145`: `"the start and wait for an approval action"` (exact action name in `get-started-approvals`).

No copied prose or exam-dump passages were found.

## Comparison of `review/005/modules/` Against Review 002

Checking the updated modules shipped in `review/005/modules/` against the 17 findings from Review 002 (`origin/ag/002-review:review/002/findings.jsonl`):

- **Fixed in `review/005/modules/`:**
  - Day 4: Code apps licensing now lists `pay-as-you-go`, `App Pass`, and qualifying Dynamics 365 licenses alongside Power Apps Premium.
  - Day 5: Removed the deprecated canvas `Copilot control (preview)` and deprecated `Copilot chat` in model-driven apps, and removed the developer-environment practice suggestion.
  - Day 6: Added the requirement that an `environment admin` must run the first approval flow outside the default environment; added that Microsoft Forms is Standard in Power Automate and `not available in Power Apps`; added `"with the same layout"` for the 5 AI Builder sample documents and renamed the action to `Process documents`.
  - Day 7: Clarified expressions are `"not in Power Fx"`, and added the `United States` regional restriction for natural-language desktop flow creation.
- **Still open in `review/005/modules/`:**
  - Day 4: Plans section omits Environment Maker redirection to a developer environment and the November 30, 2026 deprecation of copresence in plans.
  - Day 5: Power Apps Vibe retirement is still missing (critical), along with the `"not in default environment"` and region list (`US, Australia, Asia, India`); generative pages authoring paths and regional limits (`US, GB, Australia, Singapore`) are not noted.
  - Day 6: Flow families still omit `Generative actions (preview)`.
  - Day 7: Cloud flow Copilot retirements (`November 30, 2026`) and the replacement Power Automate plugin are still missing (critical); `When an HTTP request is received` and `HTTP` are still not flagged as Premium; `Workflow Definition Language` is not named; the 500-character prompt limit for desktop flow Copilot is not mentioned.

## What Could Not Be Checked

- **Answer key:** Intentionally unseen (blind review). Discrepancies between `answers.jsonl` and the author key will show up during scoring.
- **Runtime shuffling:** Cannot verify from `questions.md` alone whether the delivery platform shuffles `yes_no_grid`, `dropdown`, and `drag_drop` items at render time.
- **Unavailable Microsoft Learn URLs (HTTP 404):** `power-apps/maker/model-driven-apps/create-model-driven-app-using-copilot` (so the exact save-step UI for choosing a model-driven app after Copilot table creation could not be re-verified directly), `power-apps/maker/canvas-apps/edit-app-copilot`, `build-apps-through-conversation`, `create-apps-through-conversation`, `use-copilot-edit-canvas-app`, `power-automate/desktop-flows/copilot-desktop-flows`, `polling-and-webhook-triggers`, `flow-checker`, `troubleshoot-flow`, `run-desktop-flows`, and `triggers-reference`. Core claims for those topics were cross-checked via live HTTP 200 equivalents (`ai-conversations-create-app`, `copilot-in-power-automate-for-desktop`, `faqs-copilot-in-pad`, `create-polling-trigger`, `create-webhook-trigger`, `triggers-introduction`, `actions-introduction`, `fix-flow-failures`, and `copilot-overview`).
