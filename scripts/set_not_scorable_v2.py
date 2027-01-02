#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces set_not_scorable_v1.py, which is kept unchanged.
"""set_not_scorable_v2.py - close out harvested studies that cannot be scored, so no later run picks them up again (Pete, 2026-12-31).

Selects studies whose reason is exactly the ingest placeholder "... Not yet scored." and that have no score rows, and changes the reason to "Not scorable: ...":
  - fewer than 3 forecasts, judgments or pieces of advice (a rating needs 3), or
  - listed in OTHERS: 3 or more, but the claim check found every one only reports someone else's plan or view.
A placeholder study that fits neither is still waiting to be scored; it is listed and left alone.
The rating stays "not-applicable". The matching README sentence changes too. No columns change. Rerun after each ingest-and-score batch.
Any scoring run must skip studies whose prescience_rationale starts with "Not scorable". Dry-run by default; --commit backs up first.
"""
import argparse, collections as C, csv, datetime as dt, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
from study_files_sync_v1 import table, out
R = Path(__file__).resolve().parent.parent; F = R / "_master_studies.csv"; DAY = f"{dt.date.today()}"
HOLD = "Rule A: no usable scored obs -> not-applicable. Not yet scored."
SCOPE = {"viability-prediction", "strategic-recommendation", "technology-assessment", "competitive-assessment", "market-assessment", "expert-opinion"}
OTHERS = {"hewlett-packards-front-office-solution-t-7b1cde", "strategic-industry-alliance-forms-to-dri-cb97d6"}
OLDS = ("They have not been scored for prescience.", "Records have not been scored for prescience.")
rd = lambda f: list(csv.DictReader(open(R / f, newline="", encoding="utf-8-sig")))
def main():
    p = argparse.ArgumentParser(); p.add_argument("--commit", action="store_true"); a = p.parse_args()
    n = C.Counter(r["study_id"] for r in rd("_master_observations.csv") if r["observation_type"] in SCOPE); has = {r["study_id"] for r in rd("_master_prescience_scores.csv")}
    rows, fmt, ok = table(F.read_bytes())
    if not ok: sys.exit("ERROR: writing would reformat other rows; nothing written")
    h = rows[0]; s, v, w = map(h.index, ("study_id", "prescience", "prescience_rationale")); before = [list(r) for r in rows]; why = {}; wait = []; c = C.Counter()
    for r in rows[1:]:
        if r[w] != HOLD: continue
        assert r[v] == "not-applicable" and r[s] not in has, r[s]; k = n[r[s]]
        if r[s] in OTHERS: t = f"all {k} of its forecasts, judgments and advice only report someone else's plan or view"
        elif k < 3: t = f"it has {k or 'no'} {'forecast, judgment or piece of advice' if k == 1 else 'forecasts, judgments or advice'}, and a rating needs at least 3"
        else: wait.append(r[s]); continue
        why[r[s]] = t; r[w] = f"Not scorable: {t}. Settled {DAY}; leave out of later scoring runs."; c["others' views" if r[s] in OTHERS else f"{k} in scope"] += 1
    ch = [(i, j) for i, (x, y) in enumerate(zip(before, rows)) for j in range(len(h)) if x[j] != y[j]]; assert all(j == w for i, j in ch) and len(ch) == len(why)
    print(f"_master_studies.csv: {len(before) - 1} -> {len(rows) - 1} rows; reasons changed {len(why)}", dict(c)); print("still waiting to be scored, left alone:", len(wait), wait[:10])
    new = {F: out(rows, fmt)}; m = 0; nor = []
    for x in why:
        f = next((R / d / x / "README.md" for d in ("kastner-author", "other-authors") if (R / d / x / "README.md").exists()), None); t = f.read_bytes().decode() if f else ""; o = next((z for z in OLDS if z in t), "")
        if not o: nor.append(x); continue
        assert t.count(o) == 1; new[f] = t.replace(o, f"The study is not scorable for prescience: {why[x]}.").encode(); m += 1
    print("READMEs to change", m, "| without the sentence", len(nor), nor[:5])
    for x in list(why)[:2] + sorted(OTHERS & set(why))[:1]: print("  ", x, "|", next(r[w] for r in rows if r[s] == x))
    if not a.commit: print("DRY-RUN"); return
    z = R.parent / "Claude-Only/backups" / f"set_not_scorable_v2_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for f, b in new.items(): q = z / f.relative_to(R); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, q); f.write_bytes(b)
    print("COMMITTED; backups", z)
if __name__ == "__main__": main()
