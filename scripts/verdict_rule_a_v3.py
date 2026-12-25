#!/usr/local/bin/python3
"""verdict_rule_a_v3.py - what each study's long-range verdict would be under Rule A v3. Report only: it never writes a master.
Rule A v3: use only observations sorted F (a claim about the future) and only scores 1 to 5. A 0 means "could not assess", so it is left out
instead of counting as a wrong forecast. Mean 3.5 or more is high, 2.0 or more medium, lower is low. No such score: not-applicable if the study
makes no claim about the future, otherwise not-applicable with the reason "forecasts not yet assessed".
Studies whose rationale was written by hand or for that study keep their verdict and are listed separately.
Usage: verdict_rule_a_v3.py --classes fwd_v1.jsonl --out changes.csv [--scores other_scores.csv]"""
import argparse, collections as C, csv, json, re, statistics, sys
from pathlib import Path
p = argparse.ArgumentParser(); p.add_argument("--classes", required=True); p.add_argument("--out", required=True); p.add_argument("--scores"); a = p.parse_args(); R = Path(__file__).resolve().parents[1]
rd = lambda f: list(csv.DictReader(open(f, encoding="utf-8-sig", newline="")))
cl = {r["id"]: r["c"] for r in map(json.loads, open(a.classes))}; O = rd(R / "_master_observations.csv"); S = rd(R / "_master_studies.csv")
sc = {r["obs_id"]: r["prescience_score"] for r in rd(a.scores or R / "_master_prescience_scores.csv")}
miss = sum(o["obs_id"] not in cl for o in O)
if miss: print("WARNING: observations not sorted yet:", miss)
F, U = C.defaultdict(list), C.defaultdict(list)
for o in O:
    if cl.get(o["obs_id"]) == "F":
        F[o["study_id"]].append(o["obs_id"]); v = sc.get(o["obs_id"], "")
        if v in ("1", "2", "3", "4", "5"): U[o["study_id"]].append(int(v))
TEMPLATE = re.compile(r"^(Rule A|Pass C|No explicit prediction signa|No usable)", re.I); out = []; t = C.Counter()
for s in S:
    i, old = s["study_id"], s["prescience"]; u = U[i]; m = statistics.mean(u) if u else None
    new = "not-applicable" if m is None else "high" if m >= 3.5 else "medium" if m >= 2 else "low"
    kind = "rule" if TEMPLATE.match(s["prescience_rationale"]) or not s["prescience_rationale"].strip() else "written for this study"
    why = f"mean {m:.2f} over {len(u)} scored forecasts" if u else f"{len(F[i])} forecasts, none assessed yet" if F[i] else "no claim about the future"
    if new != old: out.append([i, s["title"], s["date"][:4], old, new, len(F[i]), len(u), f"{m:.2f}" if u else "", kind, why])
    t[kind, old, new] += 1
w = csv.writer(open(a.out, "w", newline="", encoding="utf-8"), quoting=csv.QUOTE_ALL); w.writerow("study_id title year verdict_now verdict_v3 forecasts scored mean rationale_kind reason".split()); w.writerows(sorted(out, key=lambda r: (r[8], r[3], r[4], r[0])))
for k in ("rule", "written for this study"):
    x = {q: n for q, n in t.items() if q[0] == k}; print(k, "studies", sum(x.values()), "would change", sum(n for q, n in x.items() if q[1] != q[2]))
    for q, n in sorted(x.items(), key=lambda z: -z[1]): print("   ", q[1], "->", q[2], n)
    print("    totals after:", dict(C.Counter({v: sum(n for q, n in x.items() if q[2] == v) for v in ("high", "medium", "low", "not-applicable")})))
