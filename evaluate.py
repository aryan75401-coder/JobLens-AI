"""Score optional raw model responses and export a row-by-row audit."""
import json
import re
from build import BASE, CASES, PROMPTS, payment, metrics

def evaluate():
    data = [text for text, _ in CASES]
    predictions = {
        "Keyword": [int(bool(re.search(r"\b(?:fees?|pay|deposit)\b", s, re.I))) for s in data],
        "Context rules": [payment(s) for s in data]
    }
    for key, prompt in zip("AB", PROMPTS):
        (BASE / f"prompt-{key}.txt").write_text(prompt + "\n" + json.dumps(data, ensure_ascii=False), encoding="utf8")
        file = BASE / f"response-{key}.json"
        if file.exists():
            values = json.loads(file.read_text(encoding="utf8"))
            if not isinstance(values,list) or len(values)!=len(data) or any(type(x)!=int or x not in (0,1) for x in values):
                raise ValueError(f"Expected {len(data)} binary integers in {file.name}")
            predictions["Prompt "+key] = values
    summary = {name:metrics(v) for name,v in predictions.items()}
    rows = [dict(message=s, expected=y, predictions={k:v[i] for k,v in predictions.items()}) for i,(s,y) in enumerate(CASES)]
    (BASE / "audit.json").write_text(json.dumps(dict(summary=summary, rows=rows),indent=2,ensure_ascii=False),encoding="utf8")
    print(summary)
    return summary

if __name__ == "__main__":
    evaluate()
