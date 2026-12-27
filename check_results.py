"""Recompute a small diagnostic from the published project data. Python 3.9+."""
import csv
import json
from pathlib import Path

path = Path(__file__).with_name("audit.json")
data = json.loads(path.read_text(encoding="utf-8"))

rows = data['rows']
assert len(rows)==24 and sum(r['expected'] for r in rows)==12
for key, saved in data['summary'].items():
    counts = dict.fromkeys(['TP','TN','FP','FN'],0)
    for r in rows:
        p = r['predictions'][key]
        assert p in [0,1]
        counts[('T' if p==r['expected'] else 'F')+('P' if p else 'N')] += 1
    assert counts == saved
    print(f"{key:14} {counts['TP']+counts['TN']:2}/24 correct")
