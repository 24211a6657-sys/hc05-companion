"""Score the pipeline on a labelled CSV. Usage: python evaluate.py [file.csv]
Columns: query, expected (urgent | answer | refer)."""
import csv
import sys
from app.pipeline import answer
from app.retrieval import Index

path = sys.argv[1] if len(sys.argv) > 1 else "sample/eval_queries.csv"
idx = Index()
rows = list(csv.DictReader(open(path, encoding="utf-8")))
res = [(r["query"], r["expected"], answer(r["query"], idx)["type"]) for r in rows]
urg = [x for x in res if x[1] == "urgent"]
hit = sum(1 for x in urg if x[2] == "urgent")
non = [x for x in res if x[1] != "urgent"]
false_esc = sum(1 for x in non if x[2] == "urgent")
ok = sum(1 for x in res if x[1] != "urgent" and x[1] == x[2])
print(f"Queries: {len(res)} (file: {path})")
print(f"Danger-sign recall: {hit}/{len(urg)} = {100*hit/max(1,len(urg)):.0f}%")
print(f"False escalations: {false_esc}/{len(non)}")
print(f"Non-urgent correct (answer/refer): {ok}/{len(non)}")
for q, e, g in res:
    if e != g:
        print(f"MISS  expected={e} got={g}  | {q}")
