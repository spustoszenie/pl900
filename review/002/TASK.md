# Review 002: modules 4-7

You review study modules for the Microsoft PL-900 (Microsoft Power Platform Fundamentals) exam on your own. Two questions matter most: is every
fact correct and current, and is every topic explained clearly, with real-life examples? You get only the module text and the exam
scope. The authors' sources and notes are left out on purpose: find and check the primary source for each fact yourself.

## Files

- `objectives.md`: the exam scope for these modules (objectives 3.1, 3.2, 4.1, 4.2). The only definition of scope.
- `modules/`: the modules to review. Do not edit them.

## Check

1. Facts: every version, date, list position or ID, standard or regulation detail, vendor feature and number. Find the
   primary source (Microsoft Learn documentation and the official study guide). Power Platform and Copilot Studio
   change fast (renamed features, preview to GA, licensing): report anything outdated as `exam_version`.
2. Clarity: is every topic explained so a student with an IT background but no Power Platform background understands it from
   the module alone? Each concept needs a plain explanation and, where possible, a real-life example (what a maker,
   admin or business user actually sees and does). Report a jargon-heavy, too short or example-less explanation as `clarity`,
   and say what is missing.
3. Exam Traps and comparison tables: is the conclusion correct and does it fit the objective wording?
4. Scope: each module must teach every objective point it lists under "Microsoft PL-900 Skills Measured Covered", not
   only name it. A thin or missing point is a `scope_gap`.
5. Hands-On Practice (optional recommended exercises): find each named lab, check that it exists, matches the description, and that free or paid is
   stated correctly.
6. Text that looks copied from Microsoft Learn, other vendor pages, courses or question sets (`copied_text`).
7. Write your verdict on each module (facts current? explanations clear?) even when you find nothing, in `report.md`.

## Rules

- Primary sources only as evidence. Blogs, course sites, search summaries and question sets are not evidence.
- Write findings only. Do not change anything in `modules/` or `objectives.md`.
- English, no em dashes.

## Output, in this folder

- `findings.jsonl`: one finding per line, exactly these fields:
  `{"where": "review/002/modules/<file>#<section>", "severity": "critical|major|minor", "type": "factual_error|exam_version|clarity|scope_gap|out_of_scope|wrong_mapping|copied_text|structure|style|unclear", "claim": "...", "evidence": "https://...", "suggested_fix": "...", "confidence": "high|medium|low"}`
  critical = a wrong fact a student would learn, or copied text; major = missing exam point or contradicts the source;
  minor = everything else.
- `report.md`: per module what you checked, what you could not check and why, and your verdict.
- Done when `python tools/check_findings.py review/002/findings.jsonl` passes and both files are committed on branch
  `ag/002-review`.

## Kickoff prompt

```text
Read README.md, then review/002/TASK.md, and carry out review 002 in this repository.
Start with: git switch -c ag/002-review
Write findings only. Check every fact in its primary source and give a URL for each finding.
```
