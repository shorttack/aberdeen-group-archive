#!/usr/local/bin/python3
"""small_master_fixes_v1.py - worklist fixes of 2026-12-24. No master gains or loses a row or column, except one duplicate company id is folded.
1 TECH-S1..S5 records: descriptive fields had come from other studies' technologies; restored from the study package that holds the same name.
2 _prediction_outcome_links.csv: old-style observation ids replaced by current ones; company, technology and year re-read from the observation.
3 Memoir chapter 6: blank TPC tags filled. 4 ENT-SGI-006 folded into tpc. 5 Three wrong notes. 6 Blog page furniture cut from five quotations.
Dry-run by default; --commit backs up first."""
import argparse, collections, csv, datetime as dt, glob, re, shutil, sys
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
p = argparse.ArgumentParser(); p.add_argument("--commit", action="store_true"); a = p.parse_args(); R = c.R; n = collections.Counter()
F = {}
def load(name):
    rows, fmt, ok = table((R / name).read_bytes())
    if not ok: print(f"NOTE: {name} is not byte-stable on rewrite; will be written QUOTE_ALL")
    F[name] = (rows, fmt); return rows[0], rows[1:]
def rd(f): return list(csv.DictReader(open(f, encoding="utf-8-sig", newline="")))
# 1
h, T = load("_master_technologies.csv"); P = {}
for f in glob.glob(str(R / "**/data/technologies.csv"), recursive=True):
    for r in rd(f): P.setdefault((r.get("tech_id"), (r.get("tech_name") or "").lower()), r)
I = {x: h.index(x) for x in h}
for r in T:
    if re.match(r"TECH-S[1-5]-\d", r[0]):
        q = P.get((r[0], r[I["tech_name"]].lower()))
        if not q: print("  no package record for", r[0], r[I["tech_name"]]); continue
        for x in h[2:]:
            if q.get(x) and q[x] != r[I[x]]: r[I[x]] = q[x]; n["tech cells"] += 1
    if r[0] in ("ibm-mqseries", "ms-sql-server-65"):
        parts = r[I["notes"]].split("\n---\n"); keep = [x for x in parts if not x.startswith(("[merged from TECH-S3-007]", "[merged from microsoft-excel]"))]
        if len(keep) < len(parts): r[I["notes"]] = "\n---\n".join(keep); n["tech notes trimmed"] += 1
# 3
h, O = load("_master_observations.csv"); I = {x: h.index(x) for x in h}
for r in O:
    if r[I["study_id"]].startswith("volume-1-ch06") and "tpc" in " ".join((r[I["metric_name"]], r[I["metric_value"]], r[I["notes"]])).lower():
        if not r[I["tech_id"]]: r[I["tech_id"]] = "tpc-benchmark"; n["memoir tech"] += 1
        if not r[I["entity_id"]]: r[I["entity_id"]] = "tpc"; n["memoir company"] += 1
B = {r[I["obs_id"]]: r for r in O}; G = {(r[I["study_id"]], r[I["legacy_obs_id"]]): r for r in O if r[I["legacy_obs_id"]]}
# 2
h, L = load("_prediction_outcome_links.csv"); J = {x: h.index(x) for x in h}
for r in L:
    for s in ("prediction", "outcome"):
        i, sd = r[J[s + "_obs_id"]], r[J[s + "_study_id"]]; m = re.search(r"(\d+)$", i)
        x = B.get(i) or G.get((sd, i)) or (m and B.get(f"{sd}-OBS-{int(m[1]):03d}"))
        if not x: n["link ends with no record"] += 1; continue
        for col, v in ((s + "_obs_id", x[I["obs_id"]]), (s + "_entity_id", x[I["entity_id"]]), (s + "_tech_id", x[I["tech_id"]]), (s + "_year", x[I["year_observed"]])):
            if r[J[col]] != v: r[J[col]] = v; n["links " + col.split("_", 1)[1]] += 1
# 4, 5
h, E = load("_master_entities.csv"); I2 = {x: h.index(x) for x in h}; k = len(E); E[:] = [r for r in E if r[0] != "ENT-SGI-006"]; F["_master_entities.csv"][0][1:] = E; n["company rows folded"] = k - len(E)
for r in E:
    if r[0] == "dean-mccarron-insight64" and "Insight 64" in r[I2["notes"]]: r[I2["notes"]] = "President and principal analyst, Mercury Research (semiconductor market research). The id's 'insight64' is an early mistake, kept so references stay valid."; n["company notes"] += 1
h, S = load("_master_entity_studies.csv"); e, s = h.index("entity_id"), h.index("study_id"); have = {(r[e], r[s]) for r in S}; keep = []
for r in S:
    if r[e] == "ENT-SGI-006":
        if ("tpc", r[s]) in have: n["study links dropped as repeats"] += 1; continue
        r[e] = "tpc"; n["study links moved"] += 1
    keep.append(r)
F["_master_entity_studies.csv"][0][1:] = keep
known = R / "_known_entities.csv"
if known.exists():
    h, K = load("_known_entities.csv"); k = len(K); i = h.index("entity_id"); F["_known_entities.csv"][0][1:] = [r for r in K if r[i] != "ENT-SGI-006"]; n["known list"] = k - len(F["_known_entities.csv"][0]) + 1
# 6
h, Q = load("_master_quotations_prescience.csv"); I = {x: h.index(x) for x in h}
for r in Q:
    i = r[0]
    if i in ("1180", "1186", "1187", "1193", "1199", "1208"): r[I["publication"]] = "Kastner Blog"; r[I["analyst"]] = "Peter S. Kastner"; n["quote credits"] += 1
    if i in ("1187", "1193", "1199", "1208", "1186"):
        q = r[I["quote"]]; q = re.sub(r"^.*June 06, 2005 ", "", q) if i == "1186" else re.sub(r"\s*(?:-- )?Peter S\. Kastner Posted by.*$", "", q)
        if q != r[I["quote"]]: r[I["quote"]] = q; r[I["blog_scrape_contamination_flag"]] = "false"; n["quotes cut"] += 1; print("  ", i, "|", q[:70], "...", q[-60:])
new = {R / k: out(*v) for k, v in F.items()}; new = {f: d for f, d in new.items() if d != f.read_bytes()}
print(dict(n)); print("files", [f.name for f in new])
if not a.commit: sys.exit("DRY-RUN")
b = R.parent / "Perplexity_Only/backups" / f"small_master_fixes_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"; b.mkdir(parents=True)
for f, d in new.items(): shutil.copy2(f, b / f.name); f.write_bytes(d)
print("COMMITTED", b)
