#!/usr/local/bin/python3
"""apply_source_check_decisions_v1.py - two changes Pete approved on 2026-12-24 after the source check.

1. Webinar: 13 percentages in soa-aon-webinar-022206a-125e6b sat on the wrong labels. Each is set from slides 10 and 11 of
   the archived source, and this script reads the slide itself and stops if a number is not beside its label.
2. Long-range scores: a record with a blank value, or only the canned "This study analyzes ..." sentence, has no claim to score.
   A score of 0 becomes -1 / prefiltered, the archive's existing way to leave a record out; the old score stays in the rationale.
   Rule A verdicts are recomputed only for studies where a score was dropped and the verdict came from Rule A.
Short-range scores do not change: that scorer read the notes, which survive in most blank records.
No rows or columns change. Dry-run by default; --commit backs up first.
"""
import argparse, collections, csv, datetime as dt, json, re, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
A = "soa-aon-webinar-022206a-125e6b"; DAY = "2026-12-24"
FIX = {"016": ("50%", "24%", r"Managing IT integration costs", "Managing IT integration costs was the #6 motive driving SOA adoption at 24%"),
 "017": ("44%", "37%", r"Alignment with the business", "Alignment with the business was the #4 motive driving SOA adoption at 37%"),
 "018": ("43%", "27%", r"Speed of IT implementations", "Speed of IT implementations was the #5 motive driving SOA adoption at 27%"),
 "019": ("37%", "43%", r"Re-usage of applications via Web Services", "Re-usage of applications via Web Services was the #3 motive driving SOA adoption at 43%"),
 "020": ("27%", "50%", r"Development of new business capabilities or", "Development of new business capabilities or new products/services was the #1 motive driving SOA adoption at 50%"),
 "021": ("24%", "44%", r"Management of IT complexity", "Management of IT complexity was the #2 motive driving SOA adoption at 44%"),
 "028": ("64%", "38%", r"Softw ?are maintenance costs", "38% cited software maintenance costs as a key IT efficiency performance indicator"),
 "029": ("54%", "30%", r"Revenue from new IT-enabled business", "30% cited revenue from new IT-enabled business as a key performance indicator"),
 "030": ("38%", "64%", r"IT cost of delivering/building new applications", "64% cited IT cost of delivering/building new applications as a key performance indicator"),
 "031": ("33%", "19%", r"Percent of IT budget spent on innovations", "19% cited percent of IT budget spent on innovations as a key performance indicator"),
 "052": ("42%", "33%", r"IT budget/number of employees", "33% cited IT budget/number of employees as a key IT efficiency performance indicator"),
 "053": ("19%", "42%", r"Quantifiable IT value delivered/IT budget", "42% cited quantifiable IT value delivered/IT budget as a key performance indicator"),
 "054": ("30%", "54%", r"IT budget as a percent of revenues", "54% cited IT budget as a percent of revenues as a key performance indicator")}
def rule(v):
    v = [x for x in v if x != -1]; m = sum(v) / len(v) if v else None
    return ("not-applicable" if m is None else "high" if m >= 3.5 else "medium" if m >= 2 else "low"), m, len(v)
def main():
    p = argparse.ArgumentParser(); p.add_argument("--records", required=True, help="flags_by_cause_v1.json"); p.add_argument("--commit", action="store_true"); a = p.parse_args(); R = c.R; new = {}
    def load(f):
        rows, fmt, rt = table(f.read_bytes())
        if not rt: sys.exit(f"ERROR: writing {f} would reformat other rows; nothing written")
        return rows, fmt
    slide = c.plain(Path.home() / f"Archive/Perplexity_Only/source_check_20261223/text/{A}.txt")
    for k, (_, v, lab, _) in FIX.items():
        m = re.search(lab + r"\s*(\d+%)", slide)
        if not m or m.group(1) != v: sys.exit(f"ERROR: slide does not show {v} beside {lab}: {m and m.group(1)}")
    print("slide confirms all", len(FIX), "numbers")
    for f in [R / "_master_observations.csv"] + [x for x in R.rglob("data/observations.csv") if x.parent.parent.name == A]:
        rows, fmt = load(f); h = rows[0]; o, v, nt = map(h.index, ("obs_id", "metric_value", "notes")); n = 0
        for r in rows[1:]:
            k = r[o][-3:] if r and r[o].startswith(A) else None
            if k in FIX:
                if r[v] != FIX[k][0]: sys.exit(f"ERROR: {r[o]} is {r[v]}, expected {FIX[k][0]}")
                r[v] = FIX[k][1]; r[nt] = f"{FIX[k][3]} [corrected {DAY} from the slide; was {FIX[k][0]}]"; n += 1
        print(f.relative_to(R), "rows", len(rows) - 1, "changed", n); new[f] = out(rows, fmt)
        if n != len(FIX): sys.exit("ERROR: expected 13")
    drop = {r["id"] for r in json.load(open(a.records)) if r["cause"][0] in "AB"}; vals = {r["obs_id"]: r["metric_value"] for r in c.rows(R / "_master_observations.csv")}
    bad = [i for i in drop if vals[i].strip() and not re.match(r"This study analyzes .*prepared extraction artifacts", vals[i])]
    if bad: sys.exit(f"ERROR: {len(bad)} records are neither blank nor canned, e.g. {bad[0]}")
    f = R / "_master_prescience_scores.csv"; rows, fmt = load(f); h = rows[0]; o, s, sc, ra, rc = map(h.index, ("obs_id", "study_id", "prescience_score", "rationale", "row_class")); old = collections.defaultdict(list); now = collections.defaultdict(list); n = already = 0; hit = set()
    for r in rows[1:]:
        try: x = float(r[sc])
        except ValueError: continue
        old[r[s]].append(x)
        if r[o] in drop:
            if x == -1: already += 1
            else: r[ra] = f"[left out of scoring {DAY}: no claim in the record; score was {r[sc]}] {r[ra]}"; r[sc] = "-1"; r[rc] = "prefiltered"; x = -1; n += 1; hit.add(r[s])
        now[r[s]].append(x)
    print(f.name, "rows", len(rows) - 1, "scores dropped", n, "| already left out", already); new[f] = out(rows, fmt)
    f = R / "_master_studies.csv"; rows, fmt = load(f); h = rows[0]; s, pv, pr = map(h.index, ("study_id", "prescience", "prescience_rationale")); mv = collections.Counter(); upd = {}
    for r in rows[1:]:
        if r[s] not in hit: continue
        a0, b0 = rule(old[r[s]]), rule(now[r[s]])
        if r[pv] != a0[0] or not re.search(r"rule a", r[pr], re.I): mv["left as is: verdict was not from Rule A"] += 1; continue
        why = f"Rule A over {b0[2]} scored obs (Pass C v7): mean={'n/a' if b0[1] is None else format(b0[1], '.2f')} -> {b0[0]} [high>=3.5, medium>=2.0]. Records with no claim left out {DAY}."
        upd[r[s]] = (r[pv], b0[0], why); mv[f"{r[pv]} -> {b0[0]}"] += 1
        if r[pv] != b0[0] and b0[0] != "not-applicable": print("   moves up:", r[s], r[pv], "->", b0[0], "on", b0[2], "score(s)")
        r[pv], r[pr] = b0[0], why
    print(f.name, "rows", len(rows) - 1, "| studies with a dropped score", len(hit), dict(mv)); new[f] = out(rows, fmt); k = 0
    for f in R.rglob("data/studies.csv"):
        i = f.parent.parent.name
        if i not in upd: continue
        rows, fmt = load(f); h = rows[0]
        if "prescience" not in h: continue
        for r in rows[1:]:
            if r and r[h.index("study_id")] == i and r[h.index("prescience")] == upd[i][0]:
                r[h.index("prescience")] = upd[i][1]
                if "prescience_rationale" in h: r[h.index("prescience_rationale")] = upd[i][2]
                new[f] = out(rows, fmt); k += 1
    print("study-folder verdicts updated", k)
    if not a.commit: print("DRY-RUN"); return
    b = R.parent / "Perplexity_Only/backups" / f"source_check_decisions_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for f, d in new.items(): q = b / f.relative_to(R); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, q); f.write_bytes(d)
    print("COMMITTED; backups", b)
if __name__ == "__main__": main()
