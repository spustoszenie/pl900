"""Check review/004/answers.jsonl: valid JSON lines, the right fields, one answer for every question.

Usage: python review/004/check_answers.py review/004/answers.jsonl
"""
import json
import sys
from pathlib import Path

IDS = ["B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10", "B11", "B12", "B13", "B14", "B15", "B16", "B17", "B18", "B19", "B20", "B21", "B22", "B23", "B24", "B25", "B26", "B27", "B28", "B29", "B30", "B31", "B32", "B33", "B34", "B35", "B36", "B37", "B38", "B39", "B40", "B41", "B42", "B43", "B44", "B45", "B46", "B47", "B48", "B49", "B50", "B51", "B52", "B53", "B54", "B55", "B56", "B57", "B58", "B59", "B60", "B61", "B62", "B63", "B64", "B65", "B66", "B67", "B68", "B69", "B70", "B71", "B72", "B73", "B74", "B75"]
FIELDS = {"id", "answer", "basis", "where", "confidence", "note"}
errors, seen = [], set()
for n, line in enumerate(Path(sys.argv[1]).read_text(encoding="utf-8").splitlines(), 1):
    if not line.strip():
        continue
    try:
        x = json.loads(line)
    except json.JSONDecodeError as e:
        errors.append(f"line {n}: not valid JSON ({e.msg})")
        continue
    if set(x) != FIELDS:
        errors.append(f"line {n}: fields must be exactly {sorted(FIELDS)}")
        continue
    if x["id"] not in IDS:
        errors.append(f"line {n}: unknown id {x['id']}")
    if x["id"] in seen:
        errors.append(f"line {n}: {x['id']} answered twice")
    seen.add(x["id"])
    if x["basis"] not in ("module", "own_knowledge", "guess"):
        errors.append(f"line {n}: basis must be module, own_knowledge or guess")
    if x["confidence"] not in ("high", "medium", "low"):
        errors.append(f"line {n}: confidence must be high, medium or low")
    if not str(x["answer"]).strip():
        errors.append(f"line {n}: empty answer")
missing = [i for i in IDS if i not in seen]
if missing:
    errors.append(f"{len(missing)} questions without an answer, first: {missing[:5]}")
for e in errors:
    print("[hard]", e)
print(f"{len(seen)} answer(s), {len(errors)} error(s)")
sys.exit(1 if errors else 0)
