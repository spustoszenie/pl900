# PL-900 review

Independent review of study material for the Microsoft PL-900 (Power Platform Fundamentals) exam. The material is
written elsewhere; this repo only holds what the reviewer needs.

Each review is a folder `review/NNN/` with `TASK.md`. Start there.

## Rules for the reviewer

- Two questions in every review: are the facts correct and current, and is each topic explained clearly with real-life
  examples?
- Work on your own. You get the module text and the exam scope, nothing else. Sources and author notes are left out on
  purpose: check every fact in its primary source yourself. For PL-900 the primary source is Microsoft Learn
  (`learn.microsoft.com`), including the PL-900 study guide.
- Question reviews are blind: you get the questions without answers and answer them from the modules.
- Write findings only, never change the material.
- One branch per review: `ag/NNN-review`. Never commit to `main`, never force-push. Push only your `ag/*` branch.
- No secrets in files, commits or chat.
- English, no em dashes. Check findings with `python tools/check_findings.py review/NNN/findings.jsonl`.
