"""Check review/005/answers.jsonl: valid JSON lines, the right fields, one answer for every question.

Usage: python review/005/check_answers.py review/005/answers.jsonl
"""
import json
import sys
from pathlib import Path

IDS = ["B76", "B77", "B78", "B79", "B80", "B81", "B82", "B83", "B84", "B85", "B86", "B87", "B88", "B89", "B90", "B91", "B92", "B93", "B94", "B95", "B96", "B97", "B98", "B99", "B100", "B101", "B102", "B103", "B104", "B105", "B106", "B107", "B108", "B109", "B110", "B111", "B112", "B113", "B114", "B115", "B116", "B117", "B118", "B119", "B120", "B121", "B122", "B123", "B124", "B125", "B126", "B127", "B128", "B129", "B130", "B131", "B132", "B133", "B134", "B135", "B136", "B137", "B138", "B139", "B140", "B141", "B142", "B143", "B144", "B145", "B146", "B147", "B148", "B149", "B150", "B151", "B152", "B153", "B154", "B155", "B156", "B157", "B158", "B159", "B160", "B161", "B162", "B163", "B164", "B165", "B166", "B167", "B168", "B169", "B170", "B171", "B172", "B173", "B174", "B175", "B176", "B177", "B178", "B179", "B180", "B181", "B182", "B183", "B184", "B185"]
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
