#!/usr/local/bin/python3
# v3 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces add_missing_study_links_v2.py, which is kept unchanged.
"""add_missing_study_links_v3.py - v1 plus the studies' own files: a study whose data/entities.csv or data/technologies.csv lists a company or technology
gets its link in _master_entity_studies.csv or _master_tech_studies.csv. Retired ids are followed through alias-maps/. A link is added only if the study file
and the master agree on the name: at least one real word in common, or the whole name for study-numbered ids such as ENT-001.
Adds rows only. Dry-run by default; --commit backs up first."""
import argparse, collections, csv, datetime as dt, glob, re, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
p = argparse.ArgumentParser(); p.add_argument("--commit", action="store_true"); a = p.parse_args(); R = c.R; new = {}
rd = lambda f: list(csv.DictReader(open(f, encoding="utf-8-sig", newline="")))
STOP = set("the and of for inc corp corporation company co ltd group system systems software technology technologies server data management service services computer international".split())
W = lambda s: set(re.findall(r"[a-z0-9]+", s.lower())); flat = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
al, sal = {}, {}
for f in glob.glob(str(R / "alias-maps/*alias_map*.csv")):
    for r in rd(f):
        if "old_study_id" in r: sal[r["old_study_id"]] = r["kept_study_id"]
        elif r.get("disposition") == "MERGE_INTO": al[r.get("alias_entity_id") or r.get("alias_tech_id")] = r.get("canonical_entity_id") or r.get("canonical_tech_id")
def res(x, m):
    for _ in range(8): x = m.get(x, x)
    return x
S = {s["study_id"] for s in rd(R / "_master_studies.csv")}; O = rd(R / "_master_observations.csv")
for m, j, k, nm in (("entities", "_master_entity_studies.csv", "entity_id", "entity_name"), ("technologies", "_master_tech_studies.csv", "tech_id", "tech_name")):
    M = {r[k]: r for r in rd(R / f"_master_{m}.csv")}; rows, fmt, ok = table((R / j).read_bytes())
    if not ok: sys.exit("ERROR: " + j + " would be reformatted")
    h = rows[0]; x, s = h.index(k), h.index("study_id"); have = {(r[x], r[s]) for r in rows[1:]}; add = {(o[k], o["study_id"]) for o in O if o[k] in M} - have; held = []
    for f in glob.glob(str(R / f"**/data/{m}.csv"), recursive=True):
        if "Pete_Only" in f: continue
        for r in rd(f):
            sid = res(r.get("study_id") or Path(f).parent.parent.name, sal); i = res(r.get(k) or "", al); n0 = r.get(nm) or ""
            if i not in M or sid not in S or (i, sid) in have or (i, sid) in add: continue
            n1 = M[i][nm]; merged = i != r.get(k)
            good = flat(n0) == flat(n1) or merged or (not re.match(r"(?i)(ent|tech|t\d+|e)-?\d", i) and bool((W(n0) - STOP) & (W(n1) - STOP)))
            (add.add if good else held.append)((i, sid) if good else (i, n1, n0, sid))
    zero = set(M) - {r[x] for r in rows[1:]} - {o[k] for o in O}
    for e, st in sorted(add): r = [""] * len(h); r[x], r[s] = e, st; rows.append(r)
    print(j, "rows", len(rows) - 1 - len(add), "->", len(rows) - 1, "| ids with no study before", len(zero), "after", len(zero - {e for e, _ in add}), "| held, names differ", len(held)); [print("   held", q) for q in held[:12]]; new[R / j] = out(rows, fmt)
if not a.commit: sys.exit("DRY-RUN")
b = R.parent / "Claude-Only/backups" / f"add_missing_study_links_v3_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"; b.mkdir(parents=True)
for f, d in new.items(): shutil.copy2(f, b / f.name); f.write_bytes(d)
print("COMMITTED", b)
