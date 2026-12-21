# Review 009 Report (German Question Bank, Flashcards, and Study Plan)

## How I Worked

1. **Branch setup:** Fast-forwarded local `main` to `origin/main` (`5dddc4a`) and created branch `ag/009-review`.
2. **Part 1 (blind, German modules only):** Read `review/009/TASK.md`, `review/009/check_answers.py`, and all 240 German questions in `review/009/questions.md` (`B1`-`B240`). Answered every question strictly from `review/009/modules/` (no web search, no cache lookup, no earlier review files). Verified every `where` anchor and every exact German option string (catching the dative/accusative difference in `B70`: `einer nicht verwalteten Lösung` vs `eine verwaltete Lösung`). Validated with `python review/009/check_answers.py review/009/answers.jsonl` (`240 answer(s), 0 error(s)`), checked zero em dashes, and committed `review/009/answers.jsonl` alone (`d7db570`) before starting Part 2.
3. **Part 2 (primary-source `de-de` and parity audit):** Read `review/009/cards.md` (90 EN/DE card pairs) and `review/009/study_plan.md` (12 days, EN/DE). Checked all 9 `learn.microsoft.com/de-de/` study-plan links via live HTTP GET. Ran Python checks for question distribution, shuffling, length giveaways, `du` vs `Sie` formality, em dashes, `%` spacing, EN/DE numeric parity in cards, and 8-gram copied-text overlap against 43 cached `de-de` Microsoft Learn documents.

No source files (`questions.md`, `cards.md`, `study_plan.md`, `modules/`, `source_en/`, or `objectives.md`) were modified.

## Part 1 Summary

- **Total questions:** 240 (`B1`-`B240`): 109 `single_choice`, 48 `yes_no_grid`, 37 `dropdown`, 25 `multi_choice`, 21 `drag_drop`.
- **Basis:** 240 `module`, 0 `own_knowledge`, 0 `guess`.
- **Confidence:** 240 `high`, 0 `medium`, 0 `low`.
- **Format check:** `240 answer(s), 0 error(s)`, zero em dashes.

## Findings Summary

Validated with `python tools/check_findings.py review/009/findings.jsonl`: **16 finding(s), 0 error(s)** (`critical`: 6, `major`: 1, `minor`: 9).

| Severity | Type | Count | Where |
|---|---|---|---|
| `critical` | `exam_version` | 6 | Power Apps Vibe retirement (`questions.md#B111`, `cards.md#C45`, `study_plan.md#day-5`); cloud flow Copilot retirements (`questions.md#B167`, `cards.md#C67`, `study_plan.md#day-7`) |
| `major` | `wrong_mapping` | 1 | `questions.md#B68` (`Teilen` instead of `Freigeben` for Dataverse `Share` privilege) |
| `minor` | `wrong_mapping` | 1 | `questions.md#B72` (`System Customizer` untranslated alongside localized roles, also `B219`) |
| `minor` | `exam_version` | 3 | `cards.md#C18` (low-code plug-ins / Functions), `cards.md#C22` (unmanaged dev envs), `cards.md#C57` (AI Builder credits Nov 1, 2026) |
| `minor` | `clarity` | 2 | `cards.md#C23` (`Untergeordneter Konzernmandant` note), `cards.md#C25` (FLS UI label sync) |
| `minor` | `style` | 3 | `questions.md#B10` (48 English footer lines), `questions.md#B225` (length giveaways), `questions.md#B198` (missing `aber`) |

## Hardest Questions and Notable Improvements

- **`B70` (German inflection detail):** Slot 1 uses dative (`einer nicht verwalteten Lösung`) while slot 2 uses accusative (`eine verwaltete Lösung`). Fair and grammatically natural in German, and each slot's options match its own preposition/verb.
- **`B68` (`Teilen` vs `Freigeben`):** Unambiguous to answer from Day 3 (which still uses `Teilen`), yet Microsoft Learn `de-de` names the `Share` privilege `Freigeben`.
- **Huge quality jump from earlier reviews:** In `review/009`, almost every earlier issue is already fixed:
  - `B166`: Day 7 now names `Workflow Definition Language`, and distractors are balanced in length.
  - `B170`: Distractors expanded to parallel structure and length.
  - `B107` / `B122` / Day 4: Removed unconditional `"Details"` / `"drei Bildschirmen"` wording.
  - `B137` / `B141` / `B192` / `B197`: Removed obvious absolute-word and specificity giveaways.
  - `B201`: Now reads `"erscheint als nicht verfügbar und kann nicht hinzugefügt werden"`.
  - `B215`: Converted from duplicate-label `drag_drop` to a clean `dropdown`.
  - `B226` / `C86` / `Day 9`: Now includes `"für die Auswertung einzelner Antworten"` / `"für einzelne Antworten"`.
  - `B234` / `C84`: Now clarifies `"neben dem Monitor-Zugriff"` and `"die nur Administratoren vergeben"`.
  - `B233` / Day 9: Fixed `Satisfaction`/`Use` to `Zufriedenheit`/`Nutzung`.
  - `B154` / Day 6: Fixed `Beim Löschen eines Elements` -> `Wenn ein Element gelöscht wird`.
  - `B162` / Day 7: Fixed `Select` -> `Auswählen` and `Html-Tabelle erstellen` -> `HTML-Tabelle erstellen`.
  - `Day 10`: Explicitly distinguishes the official PL-900 passing score (700) and exam time (45 min) from the app's 45-question mock format and 800 voucher bar.
  - `Day 4`-`Day 9` `ms_learn` text: Now explicitly tells students which unit to start with and continue through.
  - Inverted `Ja`/`Nein` statements (`B90`, `B94`, `B95`, `B118`, `B143`, `B145`, `B147`, `B148`, `B172`, `B200`, `B203`, `B205`, `B229`) keep the blind test genuinely reading-based.

## Pattern, Formality, and Copied-Text Audit

- **`questions.md` (240):**
  - `single_choice` (109): `A: 28, B: 29, C: 26, D: 26` (balanced).
  - `single_choice` length: correct option longer than distractor avg in **67/109**. Largest non-trivial outliers: `B225` (1.99x), `B223` (1.90x), `B216` (1.85x), `B108` (1.85x), `B79` (1.72x), `B57` (1.71x), `B115` (1.69x), `B116` (1.69x), `B59` (1.66x).
  - `multi_choice` (25): varied pairs (`A,B`: 3, `A,C`: 5, `A,D`: 1, `A,E`: 2, `B,C`: 5, `B,E`: 4, `C,D`: 1, `C,E`: 1, `D,E`: 2).
  - `yes_no_grid` (48): 7 distinct patterns (`Ja,Nein,Ja`: 13, `Ja,Ja,Nein`: 10, `Ja,Ja,Ja`: 8, `Ja,Nein,Nein`: 7, `Nein,Ja,Ja`: 6, `Nein,Nein,Ja`: 3, `Nein,Ja,Nein`: 1).
  - `drag_drop` (21): 20/21 shuffled (only `B130` happens to be `[0,1,2]`).
  - `dropdown` (37): 35/37 shuffled (only 2-slot `B99` and `B152` are `[0,1]`; slot 1 at index `0` in 15/37).
  - Formality (`du`): **0 hits**. Em dashes: **0**. Missing space before `%`: **0**.
  - English boilerplate: **48** occurrences of `"Answer with Yes or No per statement."`.
- **`cards.md` (90):** 0 `du` hits, 0 em dashes, 100% numeric parity (only `C15`/`C19` spell out `"one-to-many"` vs `"1:N"`), 0 8-gram copied-text hits.
- **`study_plan.md` (12 days):** 0 `du` hits, 0 em dashes, faithful EN/DE alignment across all 12 days, only 1 benign 8-gram hit (official module title `"verwaltung und governance in microsoft power platform beschreiben"`).
- **`questions.md` 8-gram check (43 cached `de-de` Learn docs):** Only 3 benign hits (`B61` standard fact sentence `"eine umgebung kann keine oder eine dataverse datenbank haben"`, `B97` product names). No copied prose.

## Microsoft Learn `de-de` Link Check (`study_plan.md`)

All 9 links returned **HTTP 200** with zero redirects (`updated_at`: `2026-11-11` or `2026-11-12`):

| Day | Linked `de-de` Page Title | Verdict |
|---|---|---|
| Day 1 | Beschreiben des Geschäftswerts von Microsoft Power Platform | Exact match |
| Day 2 | Microsoft Dataverse beschreiben | Exact match |
| Day 3 | Verwaltung und Governance in Microsoft Power Platform beschreiben | Exact match |
| Day 4 | Anwendungsfälle von Canvas-Apps beschreiben | Valid starting unit; text instructs continuing through code apps |
| Day 5 | Create a canvas app through conversations *(untranslated title on Microsoft Learn `de-de`)* | Valid URL; Microsoft left the unit title in English |
| Day 6 | Anwendungsfälle für Cloud- und Desktop-Flows beschreiben | Valid starting unit; text instructs continuing with use cases |
| Day 7 | Trigger für Cloudflüsse beschreiben | Valid starting unit; text instructs continuing through building cloud flows |
| Day 8 | Anwendungsfälle für Agenten beschreiben | Valid starting unit; text instructs continuing through knowledge, tools, and MCP |
| Day 9 | Beschreiben, wie Copilot Studio Agent-Nutzung und -Einführung überwacht werden | Valid starting unit; text instructs continuing through agent development process |

## Verdict

- **German question bank (`questions.md`):** Very strong quality, natural formal German, well-shuffled across all question types, and almost every earlier review fix is already applied. Address the two critical retirement groups (Power Apps Vibe and cloud flow Copilot), change `Teilen` to `Freigeben` (`B68`), localize `System Customizer` (`B72`/`B219`), remove the 48 English footer lines, add `"aber"` in `B198`, and tighten the four longest `single_choice` giveaways (`B225`, `B223`, `B216`, `B108`).
- **German flashcards (`cards.md`):** Faithful, natural, and crisp; already synced with Day 9 updates (`C84`, `C86`). Add the two critical retirement notices (`C45`/`C46`, `C67`) plus the five minor currency/clarity notes (`C18`, `C22`, `C23`, `C25`, `C57`).
- **German study plan (`study_plan.md`):** Faithful, natural, well-paced, with all 9 `de-de` Learn links live (HTTP 200) and Day 4-10 clarity issues resolved. Add the two critical retirement notices on Day 5 and Day 7.

## What Could Not Be Checked

- **Answer key:** Intentionally unseen (blind review); any disagreement will appear when the authors score `answers.jsonl`.
- **Live German tenant UI:** Verified against `learn.microsoft.com/de-de/` documentation rather than a live German-locale Power Platform tenant.
- **Follow-on unit URLs:** Verified the 9 linked `de-de` URLs in `study_plan.md`, not the subsequent unit links navigated to from inside those modules.
