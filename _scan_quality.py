import json
from pathlib import Path

root = Path(r"C:\Users\emiapp11\OneDrive - Bravida\Documents\GitHub\items\items\ELINSTALLATION")
bad = []
quotes = []
for p in root.rglob("*.json"):
    data = json.loads(p.read_text(encoding="utf-8"))
    comments = data.get("itm_comments")
    if isinstance(comments, list):
        for i, c in enumerate(comments):
            ok = (
                isinstance(c, dict)
                and isinstance(c.get("text"), str)
                and c.get("text").strip()
                and set(c) <= {"text"}
            )
            if not ok:
                bad.append(f"{p.name} [{i}]")
    for t in data.get("itm_tasks") or []:
        if isinstance(t, dict):
            n = t.get("tsk_material_number")
            if isinstance(n, str) and "'" in n:
                quotes.append(f"{p.name} {n}")
print("bad_comments", len(bad))
for line in bad[:12]:
    print(line)
print("quotes", len(quotes))
