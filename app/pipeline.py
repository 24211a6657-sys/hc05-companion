"""Order matters: danger gate, then prescribing refusal, then retrieval."""
import json
import re
import sys
from pathlib import Path
from app.gate import check
from app.retrieval import Index

PLANS = json.loads(Path("sample/emergency_plans.json").read_text(encoding="utf-8"))
VACCINE = re.compile(r"\b(tt|td|tt2|vaccine|vaccination|teeka|tika|immunisation|immunization)\b", re.I)
PRESCRIBE = re.compile(r"\b(dose|dosage|dawai|dawa|medicine|tablet|injection|antibiotic|prescribe|mg)\b", re.I)


def answer(query, index):
    hit = check(query)
    if hit:
        return {"type": "urgent", "plan": PLANS[hit], "text": f"URGENT: possible {hit}. Refer to a PHC/CHC doctor now."}
    found = [m.lower() for m in PRESCRIBE.findall(query)]
    if VACCINE.search(query):  # "TT injection" is a schedule question, not prescribing
        found = [m for m in found if m != "injection"]
    if found:
        return {"type": "refer", "text": "Medicine and dose questions must go to a PHC/CHC doctor."}
    doc = index.search(query)
    if not doc:
        return {"type": "refer", "text": "No matching protocol section found. Please ask a PHC/CHC doctor."}
    body = "; ".join(doc.get("info", []) + doc.get("steps", []))
    return {"type": "answer", "doc": doc, "text": f"{body} [Source: {doc['id']}, {doc['title']}]"}


if __name__ == "__main__":
    print(answer(" ".join(sys.argv[1:]), Index())["text"])
