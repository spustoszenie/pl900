# Review 008: German modules 1-9

You review the German version of study modules for the Microsoft PL-900 (Microsoft Power Platform Fundamentals) exam on your own. The English modules in `source_en/`
were already reviewed; the German modules in `modules/` are their translation for German-speaking students. Two
questions matter most: does the German text say exactly what the English says, in correct, natural German, and does it
use the German terms and interface labels that Microsoft uses on Microsoft Learn (de-de)? The authors' sources and notes
are left out on purpose: find and check the primary source yourself.

## Files

- `objectives.md`: the exam scope for these modules in Microsoft's German wording (objectives 1.1, 2.1, 2.2, 3.1, 3.2, 4.1, 4.2, 5.1, 5.2).
- `modules/`: the German modules to review. Do not edit them.
- `source_en/`: the English modules they were translated from, for comparison. Do not review the English text itself.

## Check

1. Translation: meaning, numbers, limits, dates and conditions match the English module; nothing added or left out.
   A changed meaning is a `factual_error`, a missing or added point a `scope_gap` or `structure`.
2. Terminology: product, role and feature names, interface labels (buttons, pages, triggers, actions, test methods,
   access levels and so on) as Microsoft shows them on learn.microsoft.com/de-de. Where Microsoft keeps an English label
   in German, English is correct. Report a wrong or invented German label as `wrong_mapping`, with the de-de URL.
3. Language: correct, natural German; formal "Sie" throughout; consistent terms across modules. Report awkward,
   ungrammatical or machine-like text as `style`, a hard-to-follow explanation as `clarity`.
4. Facts: if you see a fact that is wrong or outdated in both languages, report it as `factual_error` or `exam_version`
   with the primary source.
5. Exam scope: the closing section "Abgedeckte Prüfungsinhalte" must match Microsoft's German wording in
   `objectives.md`.
6. Text that looks copied from Microsoft Learn de-de or other sources (`copied_text`).
7. Write your verdict on each module (translation faithful? German natural? labels right?) even when you find nothing,
   in `report.md`.

## Rules

- Primary sources only as evidence (Microsoft Learn de-de and en-us). Blogs, course sites, search summaries and machine
  translation are not evidence.
- Write findings only. Do not change anything in `modules/`, `source_en/` or `objectives.md`.
- Findings and report in English; quote the German text you mean. No em dashes.

## Output, in this folder

- `findings.jsonl`: one finding per line, exactly these fields:
  `{"where": "review/008/modules/<file>#<section>", "severity": "critical|major|minor", "type": "factual_error|exam_version|clarity|scope_gap|out_of_scope|wrong_mapping|copied_text|structure|style|unclear", "claim": "...", "evidence": "https://...", "suggested_fix": "...", "confidence": "high|medium|low"}`
  critical = a wrong fact or meaning a student would learn, or copied text; major = a wrong interface label or term, a
  missing point; minor = everything else.
- `report.md`: per module what you checked, what you could not check and why, and your verdict.
- Done when `python tools/check_findings.py review/008/findings.jsonl` passes and both files are committed on branch
  `ag/008-review`.

## Kickoff prompt

```text
Read README.md, then review/008/TASK.md, and carry out review 008 in this repository.
Start with: git switch -c ag/008-review
Write findings only. Check every German term and label on Microsoft Learn de-de and give a URL for each finding.
```
