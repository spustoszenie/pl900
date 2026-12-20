# Review 006 Report (Question Bank Pack C: B186-B240, Modules 8-9)

## How I Worked

1. **Branch setup:** Fast-forwarded local `main` to `origin/main` (`eb1dbab`) and created branch `ag/006-review`.
2. **Part 1 (blind, modules only):** Read `review/006/TASK.md`, `review/006/check_answers.py`, `review/006/objectives.md`, both modules in `review/006/modules/` (`PL-900_Day8` and `Day9`), and `review/006/questions.md` (`B186`-`B240`). Answered all 55 questions strictly from `review/006/modules/` with no web search, no cache lookup, and no Review 003 notes. Validated with `python review/006/check_answers.py review/006/answers.jsonl` (`55 answer(s), 0 error(s)`), verified every `where` anchor and option string (using multiset matching for `B215`), and committed `review/006/answers.jsonl` alone (`d6f9275`) before starting Part 2.
3. **Part 2 (primary-source audit):** Verified facts against live HTTP 200 Microsoft Learn pages cached from `learn.microsoft.com` (including `add-tools-custom-agent`, `analytics-overview`, `analytics-transcripts-powerapps`, `analytics-agent-evaluation-create`, `analytics-agent-evaluation-overview`, `analytics-agent-evaluation-results`, `agent-extend-action-mcp`, `mcp-add-existing-server-to-agent`, `configuration-end-user-authentication`, `guidance/kit-overview`, `knowledge-copilot-studio`, and `publication-fundamentals-publish-channels`). Ran Python checks for answer/option patterns and 8-gram copied-text overlap against 244 cached Learn documents.

No source files (`questions.md`, `modules/`, or `objectives.md`) were modified.

## Part 1 Summary

- **Total questions:** 55 (`B186`-`B240`): 25 `single_choice`, 11 `yes_no_grid`, 8 `dropdown`, 6 `multi_choice`, 5 `drag_drop`.
- **Basis:** 55 `module`, 0 `own_knowledge`, 0 `guess`.
- **Confidence:** 55 `high`, 0 `medium`, 0 `low`.
- **Format check:** `55 answer(s), 0 error(s)`, zero em dashes.

## Findings Summary

Validated with `python tools/check_findings.py review/006/findings.jsonl`: **8 finding(s), 0 error(s)** (0 `critical`, 0 `major`, 8 `minor`).

Pack C is notably cleaner factually than Packs A and B: no retired features are taught as active, no questions are unanswerable from the modules, and there are zero 8-gram copied-text matches.

| Severity | Type | Count | Where |
|---|---|---|---|
| `minor` | `factual_error` | 1 | `B201` (blocked connectors appear unavailable, not hidden) |
| `minor` | `clarity` | 1 | `B234` (`Bot Transcript Viewer` is needed in addition to Monitor access, admin-granted) |
| `minor` | `scope_gap` | 1 | `B226` (Day 9 omits `"single-response evaluations"` for the 100-case limit) |
| `minor` | `structure` | 1 | `B215` (duplicate drag/drop item labels) |
| `minor` | `style` | 4 | `B206` (dropdown order), `B200` (all 11 yes/no grids are 2 Yes / 1 No), `B193` (length/compound giveaway), `B189` (absolute-word distractors) |

## Hardest and Most Noteworthy Questions

- **B201 (statement 2 wording):** Day 8 says `"a blocked connector cannot be added as a tool"`, while statement 2 says `"Data policies can hide blocked connectors from the list of tools."` Microsoft Learn (`add-tools-custom-agent`) specifies that a blocked tool **appears unavailable** in the Add a tool pane with an info icon showing which policy blocks it, rather than being hidden.
- **B234 (role pairing nuance):** On the Monitor page, reading conversation transcripts requires `Bot Transcript Viewer` **in addition to** `Analytics Viewer` (or editor/owner access), and only admins can grant `Bot Transcript Viewer` (`analytics-overview`, `analytics-transcripts-powerapps`). Framing the two roles as standalone alternatives slightly blurs that requirement.
- **B226 (`single-response evaluation`):** Accurate per `analytics-agent-evaluation-create` (`"for single response evaluations consists of a group of up to 100 test cases"`), though Day 9 omits the `"single-response"` qualifier.
- **B215 (`drag_drop` duplicate tokens):** `Items` lists `Autonomous agent` twice and `Conversational agent` twice. Converting this item to a dropdown avoids duplicate-label ambiguity.

## Pattern Audit

- **`single_choice` (25):** Balanced blind-answer distribution: `A: 6, B: 7, C: 6, D: 6`.
- **`single_choice` option lengths:** Correct option was longer than distractor average in **17/25** items. Outliers `>=1.5x` longer: `B193` (1.71x, compound option), `B188` (1.64x, single word `Instructions` vs shorter words), `B216` (1.59x), `B225` (1.54x). Zero shorter outliers `<=0.65x`.
- **`multi_choice` (6):** Pairs: `A,B` (1), `A,C` (1), `B,C` (2), `C,D` (1), `D,E` (1). Letter totals: `A: 2, B: 3, C: 4, D: 2, E: 1`.
- **`yes_no_grid` (11):** Much better shuffled than Packs A and B (`Yes,Yes,No`: 5, `No,Yes,Yes`: 4, `Yes,No,Yes`: 2), but all 11/11 still have exactly two `Yes` and one `No` statement.
- **`drag_drop` (5):** Shuffled (`B213`: `[2,1,3,0]`, `B214`: `[1,0,3,2]`, `B215`: `[1,0,2,3]`, `B239`: `[3,1,0,2,4]`, `B240`: `[0,2,1]`).
- **`dropdown` (8):** **Not shuffled**: **8/8 (100%)** place slot 1's answer at option index `0`, and **6/8** follow strictly ascending option indices (`[0,1,2,3]`, `[0,1,2]`, or `[0,1]`); only `B233` (`[0,2,3]`) and `B235` (`[0,2]`) skip an index.
  *(Caveat: if the delivery platform shuffles dropdown options per slot at runtime, live test-takers will not see this pattern.)*
- **Absolute-word distractors (`>=2` distractors using `only/never/always/must/all/every/none/cannot/no`, `0` correct):** `B189`, `B192`, `B195`, `B197`, `B198`, `B212`, and `B217`.

## Copied-Text Check

Checked 8-gram overlap between `review/006/questions.md` and 244 cached Microsoft Learn documents (excluding standard exam boilerplate). Result: **0 hits**.

## Comparison of `review/006/modules/` Against Review 003

Checking the updated modules shipped in `review/006/modules/` against the 9 findings from Review 003 (`origin/ag/003-review:review/003/findings.jsonl`):

- **Fixed in `review/006/modules/`:**
  - Day 8: Removed the preview tag on creating an agent from a plain-language description and added the `1,024`-character limit; stated generative orchestration is `on by default`; added Teams persistent-conversation behavior (`"start over"` / up to an hour).
  - Day 9: Marked custom metrics as preview with the limit of `up to three`; renamed the toolkit to `Copilot Agent Kit` (noting PL-900 training calls it Copilot Studio Kit); fixed `Answer quality` to describe `abstention` accurately and added the `Testing refusals` note recommending a custom test method; added `"Only one test set runs at a time"` and `"only the maker who started a run sees the agent's full answers"`.
- **Still open in `review/006/modules/`:**
  - Day 8: MCP section still omits that Copilot Studio uses the Streamable transport (SSE transport is deprecated and no longer supported after August 2025).
  - Day 9: Conversation transcripts section still omits that only admins can grant `Bot Transcript Viewer` (and Environment Maker does not include transcript access).

## What Could Not Be Checked

- **Answer key:** Intentionally unseen (blind review); any disagreement with the author key will appear during scoring.
- **Runtime shuffling:** Cannot tell from `questions.md` whether dropdown options are shuffled per slot by the delivery platform.
- **Default authentication wording on Learn:** `configuration-end-user-authentication` explicitly notes Classic chatbots default to `No authentication`, but did not explicitly state `"by default"` for `Authenticate with Microsoft` on Standard-harness agents in the cached excerpt (`B203` statement 3 matches Day 8).
- **Unavailable slug:** `analytics-download-transcripts` and `analytics-agent-evaluation-run` / `analytics-agent-evaluation-methods` / `analytics-agent-evaluation-test-methods` / `analytics-agent-evaluation-view-results` had empty/redirected bodies in earlier cache fetches; core facts were verified in the live HTTP 200 equivalents `analytics-overview`, `analytics-transcripts-powerapps`, `analytics-agent-evaluation-create`, `analytics-agent-evaluation-overview`, and `analytics-agent-evaluation-results`.
