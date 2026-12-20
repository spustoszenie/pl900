"""Check review/006/answers.jsonl: valid JSON lines, the right fields, one answer for every question.

Usage: python review/006/check_answers.py review/006/answers.jsonl
"""
import json
import sys
from pathlib import Path

IDS = ["B186", "B187", "B188", "B189", "B190", "B191", "B192", "B193", "B194", "B195", "B196", "B197", "B198", "B199", "B200", "B201", "B202", "B203", "B204", "B205", "B206", "B207", "B208", "B209", "B210", "B211", "B212", "B213", "B214", "B215", "B216", "B217", "B218", "B219", "B220", "B221", "B222", "B223", "B224", "B225", "B226", "B227", "B228", "B229", "B230", "B231", "B232", "B233", "B234", "B235", "B236", "B237", "B238", "B239", "B240"]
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
