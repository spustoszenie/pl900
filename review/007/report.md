# Review 007 Report (Flashcards and 12-Day Study Plan)

## What I Checked

1. **Branch setup:** Fast-forwarded local `main` to `origin/main` (`c198f84`) and created branch `ag/007-review`.
2. **All 90 flashcards (`review/007/cards.md`, `C1`-`C90`):** Verified factual accuracy, currency, module support (against `review/007/modules/PL-900_Day1` through `Day9`), front-to-back answerability, and all 18 `Exam trap:` cards (`C9, C10, C19, C20, C29, C30, C39, C40, C49, C50, C59, C60, C69, C70, C79, C80, C89, C90`).
3. **12-day study plan (`review/007/study_plan.md`):** Checked every `material` topic list against the corresponding module headings in `review/007/modules/`, every `memorize` block for accuracy and currency, every `ms_learn` link via live HTTP GET (status code, redirect, title, updated date, and content), and `Day 10`-`Day 12` mock/voucher instructions.
4. **Copied-text scan:** Ran 8-gram overlap checks for `cards.md` and `study_plan.md` against cached Microsoft Learn pages.

No source files (`cards.md`, `study_plan.md`, `modules/`, or `objectives.md`) were modified.

## Findings Summary

Validated with `python tools/check_findings.py review/007/findings.jsonl`: **12 finding(s), 0 error(s)** (`critical`: 4, `major`: 0, `minor`: 8).

| Severity | Type | Count | Where |
|---|---|---|---|
| `critical` | `exam_version` | 4 | `cards.md#C45` (`C45`/`C46`), `study_plan.md#Day 5 / memorize`, `cards.md#C67`, `study_plan.md#Day 7 / memorize` |
| `minor` | `exam_version` | 3 | `cards.md#C18` (low-code plug-ins / Functions), `cards.md#C22` (unmanaged developer envs), `cards.md#C57` (AI Builder credits) |
| `minor` | `clarity` | 5 | `cards.md#C84`, `cards.md#C86`, `study_plan.md#Day 9 / memorize`, `study_plan.md#Day 4 / ms_learn` (Days 4-9 links), `study_plan.md#Day 10 / mock` |

## Microsoft Learn Link Check (`study_plan.md`)

All 9 links returned **HTTP 200** with no redirects and updated date `2026-11-11`:

| Day | Scope in `Text` | Linked Page Title | Assessment |
|---|---|---|---|
| Day 1 | Full module | Describe the Business Value of Microsoft Power Platform | Exact match (module landing page) |
| Day 2 | Full module | Describe Microsoft Dataverse | Exact match (module landing page) |
| Day 3 | Full module | Describe Power Platform Governance and Administration | Exact match (module landing page) |
| Day 4 | "app type units" | Describe use cases and capabilities of canvas apps | First unit only (minor clarity note) |
| Day 5 | "create apps through conversations" | Create a canvas app through conversations | Canvas unit only; omits model-driven/vibe |
| Day 6 | "use case units" | Describe use cases for cloud and desktop flows | Single unit only (minor clarity note) |
| Day 7 | "triggers, actions and Copilot units" | Describe triggers for cloud flows | Triggers unit only (minor clarity note) |
| Day 8 | "use cases, data, knowledge and tools" | Describe use cases for agents | Use cases unit only (minor clarity note) |
| Day 9 | "monitoring and development process" | Describe how to monitor Copilot Studio agent usage and adoption | Monitoring unit only (minor clarity note) |

## Copied-Text Check

- **`cards.md`:** 3 benign 8-gram matches (`C68`: `"what can copilot in power automate for desktop do"`, `C82`: `"a session ends after 30 minutes of inactivity"`). No copied prose.
- **`study_plan.md` (excluding URL lines):** 1 benign 8-gram match (`Day 1`: the official module title `"Describe the business value of Microsoft Power Platform"`). No copied prose.

## Module Updates Observed in `review/007/modules/`

Compared with earlier packages, `review/007/modules/` already includes several key fixes: Day 5 removed the unconditional `"detail"` screen claim; Day 7 now names `Workflow Definition Language`; Day 9 now specifies `"single-response evaluation"` for the 100-case limit (which `C86` and `Day 9 / memorize` have not yet synced). The two critical retirements (Power Apps Vibe and cloud flow Copilot) remain open in Day 5, Day 7, `cards.md`, and `study_plan.md`.

## Verdict

- **Flashcards (`cards.md`):** Strong pedagogical design, clean front/back mapping, and all 18 exam-trap cards clearly name and resolve their confusion. Fix the two critical retirement gaps (`C45`/`C46` for Power Apps Vibe and `C67` for cloud flow Copilot), plus the five minor currency/clarity notes (`C18`, `C22`, `C57`, `C84`, `C86`).
- **Study plan (`study_plan.md`):** Well-structured 12-day pacing and accurate `material` topic lists for every module. All 9 Microsoft Learn links are live HTTP 200 URLs. Add the two critical retirement notices on Day 5 and Day 7, clarify that Days 4-9 link to starting units rather than the full module, sync `"single-response"` on Day 9, and distinguish the 45-question mock format and 800 voucher bar from official PL-900 exam rules on Day 10.

## What Could Not Be Checked

- **Live unit follow-on links / authentication:** Days 4-9 unit pages are HTTP 200 and clearly titled, though this review did not verify every subsequent unit URL inside those modules because only the linked unit URLs appear in `study_plan.md`.
- **Default authentication wording (`C77` / `Day 8 / memorize`):** `configuration-end-user-authentication` explicitly states Classic chatbots default to `No authentication`, without printing `"by default"` for `Authenticate with Microsoft` on Standard-harness agents in the cached excerpt.
- **Official fixed question count:** Microsoft Learn publishes the 45-minute exam duration (65-minute seat time) and 700 passing score, not a fixed question count.
- **App UI / Leitner / Dashboard behavior:** References to Leitner scheduling, Stats, Readiness badges, and the voucher button are internal product copy outside Microsoft Learn scope and were not verified against app code.
