# Review 006: question bank, blind (questions 186-240)

You answer 55 exam-style questions for the Microsoft PL-900 (Microsoft Power Platform Fundamentals) exam without seeing the answer key, using only the study
modules. Then you check the questions themselves. The authors score your answers against their key afterwards: a wrong
answer, or a right one that needed knowledge from outside the modules, points to an error in the key, in the question
or in a module.

## Files

- `questions.md`: the questions, numbered B186 to B240. No answers.
- `modules/`: the current study modules 8-9 (they replace earlier copies). Do not edit them.
- `objectives.md`: the exam scope for these questions.
- `check_answers.py`: format check for your answers file.

## Part 1: answer (do this first, before any web search)

For every question write one line in `answers.jsonl`:

`{"id": "B12", "answer": "B", "basis": "module", "where": "review/006/modules/<file>#<section>", "confidence": "high", "note": ""}`

- `answer`: single choice "B"; "Choose two" questions "B,E"; yes/no grid "Yes,No,Yes" in the order of the statements;
  dropdown and drag and drop: the chosen values joined with " | ", one per slot or target, in the order shown.
- `basis`: "module" (a module gives the answer, name it in `where`), "own_knowledge" (modules silent or unclear),
  "guess". Be honest: "own_knowledge" is useful information, not a failure.
- `note`: optional, for example "two options look correct" or "the module says X, the question assumes Y".

## Part 2: check the questions (after Part 1 is committed)

Now you may use primary sources (Microsoft Learn). Report in `findings.jsonl`:

1. Questions with more than one defensible answer, or none (`unclear`, or `factual_error` when the fact is wrong).
2. Facts in stems or options that are wrong or outdated, checked in the primary source (`factual_error`,
   `exam_version`).
3. Questions that test something no module teaches (`scope_gap` if the exam scope covers it, `out_of_scope` if not).
4. Giveaways: the correct option is obvious from length, wording or grammar alone (`style`).
5. Text that looks copied from Microsoft Learn, courses or other question banks (`copied_text`).

Do not guess the key in findings; describe the problem. Findings use exactly these fields:
`{"where": "review/006/questions.md#B12", "severity": "critical|major|minor", "type": "factual_error|exam_version|clarity|scope_gap|out_of_scope|wrong_mapping|copied_text|structure|style|unclear", "claim": "...", "evidence": "https://... or review/006/modules/<file>#<section>", "suggested_fix": "...", "confidence": "high|medium|low"}`
critical = a question that teaches a wrong fact or has copied text; major = ambiguous or unanswerable from the
modules; minor = everything else.

## Rules

- Primary sources only as evidence (Microsoft Learn documentation and the official study guide). Blogs, course sites,
  search summaries and question sets are not evidence.
- Write answers and findings only. Do not change `questions.md`, `modules/` or `objectives.md`.
- English, no em dashes.

## Output, in this folder

- `answers.jsonl` (Part 1, committed before Part 2 starts), `findings.jsonl`, and `report.md` (how you worked, which
  questions were hardest and why, anything you could not check).
- Done when `python review/006/check_answers.py review/006/answers.jsonl` and
  `python tools/check_findings.py review/006/findings.jsonl` pass and all three files are committed on branch
  `ag/006-review`.

## Kickoff prompt

```text
Read README.md, then review/006/TASK.md, and carry out review 006 in this repository.
Start with: git switch -c ag/006-review
Part 1 first: answer every question from the modules only and commit answers.jsonl. Then Part 2 with primary sources.
```
