#!/usr/local/bin/python3
"""gen_alias_maps.py - draft an entity alias map for one company cluster. Read-only on the masters.

  gen_alias_maps.py --cluster NAME --find "regex"                              list candidate records, write nothing
  gen_alias_maps.py --cluster NAME --ids a,b,c [--separate x,y] --out DIR      write entity_alias_map_v1_NAME_only.csv

The survivor is the --ids record cited by the most studies (ties: the shortest id). The other --ids become MERGE_INTO;
--separate records (people, subsidiaries, open questions) become KEEP_SEPARATE with a note to review. Choosing the ids is a
judgment call: check the candidates first. Stops if an id is not in the masters, a record already sits in another map,
or the output file exists."""
import argparse, collections, csv, datetime as dt, re, sys
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("--cluster", required=True); p.add_argument("--find"); p.add_argument("--ids", default="")
p.add_argument("--separate", default=""); p.add_argument("--out")
p.add_argument("--archive", default=str(Path.home() / "Archive/aberdeen-group-archive"))
a = p.parse_args()
csv.field_size_limit(10**9)
R = Path(a.archive)


def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


ENT = {r["entity_id"]: r for r in rows(R / "_master_entities.csv")}
refs = collections.defaultdict(set)
for r in rows(R / "_master_entity_studies.csv"):
    refs[r["entity_id"]].add(r["study_id"])
if a.find:
    hits = [i for i, r in ENT.items() if re.search(a.find, i + " " + r["entity_name"], re.I)]
    for i in sorted(hits, key=lambda i: -len(refs[i])):
        print(f"{len(refs[i]):5}  {i}  |  {ENT[i]['entity_name']}  |  {ENT[i]['entity_type']}")
    sys.exit()
ids, sep = ([x.strip() for x in s.split(",") if x.strip()] for s in (a.ids, a.separate))
if not ids or not a.out:
    sys.exit("ABORT give --find, or --ids with --out")
bad = [i for i in ids + sep if i not in ENT]
if bad or set(ids) & set(sep):
    sys.exit(f"ABORT not in the masters: {bad}; in both lists: {sorted(set(ids) & set(sep))}")
for f in sorted((R / "alias-maps").glob("entity_alias_map_*.csv")):
    used = {r["alias_entity_id"] for r in rows(f)} & set(ids + sep)
    if used:
        sys.exit(f"ABORT already in {f.name}: {sorted(used)}")
top = min(ids, key=lambda i: (-len(refs[i]), len(i), i))
out = Path(a.out) / f"entity_alias_map_v1_{a.cluster}_only.csv"
if out.exists():
    sys.exit(f"ABORT {out} exists")
today = dt.date.today().isoformat()
with open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, quoting=csv.QUOTE_ALL)
    w.writerow("alias_entity_id alias_entity_name_as_stored alias_occ alias_study_refs disposition canonical_entity_id confidence source_rule review_notes".split())
    for i in sorted(ids, key=lambda i: (i != top, -len(refs[i]), i)) + sep:
        d = "CANONICAL_SURVIVOR" if i == top else "MERGE_INTO" if i in ids else "KEEP_SEPARATE"
        w.writerow([i, ENT[i]["entity_name"], len(refs[i]), len(refs[i]), d, i if i in sep else top, "medium" if i in sep else "high",
                    "max_study_refs", f"{today}; " + ("REVIEW: kept separate" if i in sep else "draft, no master merge implied")])
print(f"{out}: survivor {top}, {len(ids) - 1} to merge, {len(sep)} kept separate")
