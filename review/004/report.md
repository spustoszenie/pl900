# Review 004 Report: Question Bank Pack A (B1-B75, Blind)

Reviewed on 2026-12-20 on branch `ag/004-review`.

## How I worked

1. **Part 1 (blind, no web search):** Answered all 75 questions (`B1`-`B75`) using only `review/004/modules/` (the updated copies of Modules 1-3 provided in this package), validated with `python review/004/check_answers.py review/004/answers.jsonl` (`75 answer(s), 0 error(s)`), and committed [answers.jsonl](file:///c:/pl900/review/004/answers.jsonl) (`47a6c6b`) **before** starting Part 2.
2. **Part 2 (primary sources):** Audited all 75 questions for factual errors, outdated items, ambiguity, scope alignment against [objectives.md](file:///c:/pl900/review/004/objectives.md), test-design giveaways (answer distributions, `yes_no_grid` patterns, `drag_drop` and `dropdown` ordering, option lengths, absolute wording), and copied text (8-gram overlap against fetched Microsoft Learn documentation). Outputs: [findings.jsonl](file:///c:/pl900/review/004/findings.jsonl) (10 findings: 0 critical, 3 major, 7 minor).

## Part 1 summary

- Total answered: **75/75** (`basis`: 75 `module`, 0 `own_knowledge`, 0 `guess`; `confidence`: 75 `high`).
- Single-choice distribution across `B1`-`B75` (34 items): `A`: 9, `B`: 9, `C`: 8, `D`: 8 (well balanced).
- Multi-choice distribution (8 items): `A,B`: 1, `A,C`: 3, `B,C`: 1, `B,D`: 1, `B,E`: 2.
- Option-length check on single-choice items: the chosen answer is strictly longest on 12/34 items (35.3%), and **0 items** have a correct option 1.35x or longer than the next-longest option.

## Hardest or most noteworthy questions

- **B58 (`single_choice`):** Module 3 explicitly states that in an environment with Dataverse, an environment-level data policy is created by a **System Administrator** (not an Environment Admin). The stem says `"An environment admin ... in one environment that has a Dataverse database"`, creating a contradiction with both Module 3 and Microsoft Learn. Answered `B` (the clearly intended option from Module 3) and logged as `major` `factual_error`.
- **B17 (`multi_choice`):** Stem says `"describe an app in plain language"` while option C is `"Copilot in Copilot Studio when building an agent"`. Answered `A,C` because options B, D, and E are clearly non-AI, and logged `minor` `unclear`.
- **B10 (statement 3):** `"AI Builder is a separate product that must be bought outside Power Platform"` is clearly `No` based on Module 1's shared-capabilities table, though `"bought"` slightly blurs product membership vs add-on credits. Logged `minor` `clarity`.
- **B53 (`single_choice`):** Option D omits `"or the organization"` compared with Module 3 and Microsoft Learn (`User` access level). Answered `D` (clearly the best option) and logged `minor` `factual_error`.
- **B20 (`drag_drop`):** Reaching an on-premises SQL Server also requires a premium license and Salesforce also uses a prebuilt connector, though the four items form a clean 1-to-1 bijection (`Outlook -> Prebuilt connector`, `own REST API -> Custom connector`, `internal SQL Server -> On-premises data gateway`, `Salesforce -> Premium license`).

## Part 2 quality and pattern checks

- **Systemic giveaway in `yes_no_grid` (major):** All **15 of 15** `yes_no_grid` questions (`B10, B11, B12, B13, B34, B35, B36, B37, B38, B61, B62, B63, B64, B65, B66`) have the exact answer pattern `Yes,Yes,No`.
- **Systemic giveaway in `drag_drop` (major):** All **6 of 6** `drag_drop` questions (`B20, B46, B47, B48, B74, B75`) list `Items` in exact target order (`0, 1, 2, 3`, or `0, 1, 2, 3, 4` for `B75`), and both sequence items with distractors (`B46`, `B74`) put the distractor last.
- **Note on `dropdown` ordering:** Four dropdowns (`B15`, `B40`, `B69`, `B70`) also match natural option order (`0, 1, 2` or `0, 1`). Those are acceptable if the delivery UI shuffles or keeps natural category order (`standard / premium / custom`, `unmanaged / managed`), so they were not logged as separate findings.
- **Copied-text check (8-gram overlap vs Microsoft Learn docs):** Only one generic phrase matched (`in an environment that has a dataverse database` in `B52`, matching `database-security`). No copied text found.
- **Scope check:** Every question aligns with objectives 1.1, 2.1, or 2.2 in [objectives.md](file:///c:/pl900/review/004/objectives.md). No `scope_gap` or `out_of_scope` questions.

## Quick note on the updated modules in `review/004/modules/`

The updated copies of Modules 1-3 fixed nearly every issue from Review 001 (OpenAPI/Postman glosses, Connectors real-life example, `metadata` definition, `"Open cases by priority"`, `None` access level, `Append`/`Append To`/`Assign`/`Share`, `Environment Admin` vs `System Administrator`, Trust Center / Service Trust Portal, `WCAG 2.2 AA`, `AcceptsFocus`, `Security score (preview)`, pipeline target Managed Environments, delegated deployments, and Dataverse Hands-On Practice warning). Two items from Review 001 remain in `review/004/modules/`:

1. `PL-900_Day1_Study_Material_Solution.md#Copilot and Generative AI in Power Platform`: still lists Power Automate as `"Create and change flows by describing the process"` without noting the November 30, 2026 retirement of Copilot in the designer and `Describe it to design it` ([important-changes-coming](https://learn.microsoft.com/en-us/power-platform/important-changes-coming)).
2. `PL-900_Day3_Study_Material_Solution.md#Environments`: still lists Developer as `"Created by a user with the Developer Plan license; one per user"` without noting the November 15, 2026 deprecation of unmanaged developer environments ([environments-overview](https://learn.microsoft.com/en-us/power-platform/admin/environments-overview)). Note that `B67` itself remains accurate for managed developer environments.

## What could not be checked and why

- The authors' answer key is intentionally withheld (blind review), so Part 1 answers have not been scored against it yet.
- Whether the target exam-delivery platform automatically shuffles `yes_no_grid` rows, `drag_drop` items, and `dropdown` options could not be verified from the repository alone; the two systemic `style` findings assume fixed order matters if items are rendered as authored.
- No external commercial question banks or course sites were queried (rules permit primary sources only).
