# Review 007: flashcards and study plan

You check 90 flashcards and the 12-day study plan for the Microsoft PL-900 (Microsoft Power Platform Fundamentals) exam. The modules in `modules/` are
the current versions after the earlier reviews. Everything is in English.

## Files

- `cards.md`: every card with front and back, grouped by module.
- `study_plan.md`: every day of the plan; module days have a Microsoft Learn section with a link.
- `modules/` and `objectives.md`: the current study modules and the exam scope. Do not edit them.

## Check

1. Cards: is the back correct, current and supported by the module? Is the front answerable from the back? Report wrong
   or outdated facts (`factual_error`, `exam_version`), backs that do not answer the front (`unclear`), and facts no
   module teaches (`scope_gap` or `out_of_scope`). Exam trap cards (front starts with "Exam trap:") must name the
   confusion and resolve it.
2. Study plan: are the facts in the "memorize" texts correct and supported by the modules? Is the topic list of each
   "material" section accurate for that module? Does each Microsoft Learn link open the unit or module named in the text,
   and does that unit cover the day's topic?
3. Copied text from Microsoft Learn, courses or other sources (`copied_text`).

## Rules

- Primary sources only as evidence (Microsoft Learn); a module section is also valid evidence for "not supported by the
  module".
- Write findings only. Do not change `cards.md`, `study_plan.md`, `modules/` or `objectives.md`.
- English, no em dashes.

## Output, in this folder

- `findings.jsonl`, exactly these fields:
  `{"where": "review/007/cards.md#C12" or "review/007/study_plan.md#Day 3 / memorize", "severity": "critical|major|minor", "type": "factual_error|exam_version|clarity|scope_gap|out_of_scope|unclear|copied_text|style", "claim": "...", "evidence": "https://... or review/007/modules/<file>#<section>", "suggested_fix": "...", "confidence": "high|medium|low"}`
- `report.md`: what you checked, what you could not check and why, and your verdict on cards and plan.
- Done when `python tools/check_findings.py review/007/findings.jsonl` passes and both files are committed on branch
  `ag/007-review`.

## Kickoff prompt

```text
Read README.md, then review/007/TASK.md, and carry out review 007 in this repository.
Start with: git switch -c ag/007-review
Write findings only. Check every fact in its primary source or the module and give the evidence for each finding.
```
