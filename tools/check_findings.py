"""Check review findings files (JSON Lines) against the format in review/NNN/TASK.md.

Usage: python tools/check_findings.py review/001/findings.jsonl [more files]
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = {"where", "severity", "type", "claim", "evidence", "suggested_fix", "confidence"}
SEVERITY = {"critical", "major", "minor"}
TYPES = {"clarity", "factual_error", "scope_gap", "out_of_scope", "wrong_mapping", "copied_text", "exam_version",
         "structure", "style", "unclear", "meaning", "terminology", "language"}
CONFIDENCE = {"high", "medium", "low"}

errors, count = [], 0
for name in sys.argv[1:]:
    for n, line in enumerate(Path(name).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        count += 1
        try:
            f = json.loads(line)
        except json.JSONDecodeError as e:
            errors.append(f"{name}:{n}: not valid JSON ({e.msg})")
            continue
        if set(f) != FIELDS:
            errors.append(f"{name}:{n}: fields must be exactly {sorted(FIELDS)}")
            continue
        if f["severity"] not in SEVERITY:
            errors.append(f"{name}:{n}: severity '{f['severity']}' not in {sorted(SEVERITY)}")
        if f["type"] not in TYPES:
            errors.append(f"{name}:{n}: type '{f['type']}' not in {sorted(TYPES)}")
        if f["confidence"] not in CONFIDENCE:
            errors.append(f"{name}:{n}: confidence '{f['confidence']}' not in {sorted(CONFIDENCE)}")
        path = f["where"].split("#")[0]
        if not (ROOT / path).exists():
            errors.append(f"{name}:{n}: 'where' file not found: {path}")
        ev = f["evidence"]
        if not (ev.startswith("http") or (ROOT / ev.split("#")[0].split(" ")[0]).exists()):
            errors.append(f"{name}:{n}: evidence must be an existing repo file or an http(s) URL: {ev}")
        for k in ("claim", "suggested_fix"):
            if len(f[k].strip()) < 10:
                errors.append(f"{name}:{n}: '{k}' too short")
        if "\u2014" in line:
            errors.append(f"{name}:{n}: em dash")
for e in errors:
    print(f"[hard] {e}")
print(f"{count} finding(s), {len(errors)} error(s)")
sys.exit(1 if errors or not sys.argv[1:] else 0)
