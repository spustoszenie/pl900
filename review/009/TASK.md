# Review 009: German question bank, flashcards and study plan

German-speaking students will use the German side of the Microsoft PL-900 (Microsoft Power Platform Fundamentals) content: 240 questions, 90 flashcards
and a 12-day study plan. The English versions were reviewed earlier. Your job: check that the German side
says exactly what the English says, in correct, natural German, with the terms and interface labels Microsoft uses on
Microsoft Learn (de-de). The questions come first and blind: you answer them in German without the key, and the authors
score your answers. A wrong answer often means the translation changed the meaning.

## Files

- `questions.md`: the 240 German questions, B1 to B240. No answers.
- `modules/`: the German study modules (reviewed in review 008, since corrected). `source_en/`: the English modules.
- `objectives.md`: the exam scope in Microsoft's German wording.
- `cards.md`: every German flashcard with its English card. `study_plan.md`: every day of the German plan with the
  English text.
- `check_answers.py`: format check for your answers file.

## Part 1: answer the German questions (do this first, before any web search)

Use only `modules/` (German). For every question write one line in `answers.jsonl`:

`{"id": "B12", "answer": "B", "basis": "module", "where": "review/009/modules/<file>#<section>", "confidence": "high", "note": ""}`

- `answer`: single choice "B"; "Wählen Sie zwei aus" questions "B,E"; yes/no grid "Ja,Nein,Ja" in the order of the
  statements; dropdown and drag and drop: the chosen German values joined with " | ", one per slot or target, in the
  order shown, copied exactly from the sheet.
- `basis`: "module" (a German module gives the answer, name it in `where`), "own_knowledge", "guess". Be honest.
- `note`: optional, for example "the German stem can be read two ways".

## Part 2: check the German side (after Part 1 is committed)

Now use primary sources (Microsoft Learn de-de and en-us). For the English originals of the questions, ask nothing:
the questions are checked against the German modules and Microsoft Learn. Report in `findings.jsonl`:

1. Questions: a German stem, option or explanation whose meaning differs from what the modules teach, or that allows
   more than one answer (`factual_error`, `unclear`); a wrong or invented German label (`wrong_mapping`, with the
   de-de URL); a giveaway created by the translation, such as the correct option being the only grammatical fit or
   clearly the longest (`style`); unnatural or ungrammatical German, or "du" instead of "Sie" (`style`).
2. Flashcards: the German card says something different from the English card, or uses a wrong label
   (`factual_error`, `wrong_mapping`); awkward German (`style`).
3. Study plan: German text that differs from the English text, a wrong German Learn module title, or a Microsoft
   Learn link that does not open the German page it names (`factual_error`, `wrong_mapping`, `structure`).
4. Text that looks copied from Microsoft Learn de-de, courses or question banks (`copied_text`).

Findings use exactly these fields:
`{"where": "review/009/questions.md#B12", "severity": "critical|major|minor", "type": "factual_error|exam_version|clarity|scope_gap|out_of_scope|wrong_mapping|copied_text|structure|style|unclear", "claim": "...", "evidence": "https://... or review/009/modules/<file>#<section>", "suggested_fix": "...", "confidence": "high|medium|low"}`
(`where` for cards: `review/009/cards.md#C12`; for the plan: `review/009/study_plan.md#day-4`.)
critical = a wrong meaning a student would learn, or copied text; major = an ambiguous question, a wrong label or term;
minor = everything else.

## Rules

- Primary sources only as evidence. Blogs, course sites, search summaries and machine translation are not evidence.
- Write answers and findings only. Do not change anything in this folder except your three output files.
- Findings and report in English; quote the German text you mean. No em dashes.

## Output, in this folder

- `answers.jsonl` (Part 1, committed before Part 2 starts), `findings.jsonl`, and `report.md` (how you worked, which
  questions were hardest and why, your verdict on the German questions, cards and plan, anything you could not check).
- Done when `python review/009/check_answers.py review/009/answers.jsonl` and
  `python tools/check_findings.py review/009/findings.jsonl` pass and all three files are committed on branch
  `ag/009-review`.

## Kickoff prompt

```text
Read README.md, then review/009/TASK.md, and carry out review 009 in this repository.
Start with: git switch -c ag/009-review
Part 1 first: answer every German question from the German modules only and commit answers.jsonl. Then Part 2.
```
