#!/usr/local/bin/python3
"""apply_source_check_decisions_v2.py - Pete's rulings of 2026-12-24, second set.

1. Quotation row 1101 (an Edupage summary of an IDC study, not Kastner's words) leaves _master_quotations_prescience.csv.
2. The remaining canned "This study analyzes ... prepared extraction artifacts" records leave long-range scoring: score 0 becomes -1 /
   prefiltered, with the old score kept in the rationale. Rule A verdicts are recomputed where a score was dropped.
The removed row is kept in the backup folder. Dry-run by default; --commit backs up first.
"""
import argparse, collections, datetime as dt, re, shutil, sys
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
from apply_source_check_decisions_v1 import rule, DAY
CANNED = re.compile(r"\W*This study analyzes .*prepared extraction artifacts", re.S)
def main():
    p = argparse.ArgumentParser(); p.add_argument("--commit", action="store_true"); a = p.parse_args(); R = c.R; new = {}
    def load(f):
        rows, fmt, rt = table(f.read_bytes())
        if not rt: sys.exit(f"ERROR: writing {f} would reformat other rows; nothing written")
        return rows, fmt
    f = R / "_master_quotations_prescience.csv"; rows, fmt = load(f); i = rows[0].index("row_id"); keep = [r for r in rows if r[i] != "1101"]
    print(f.name, len(rows) - 1, "->", len(keep) - 1)
    if len(rows) - len(keep) != 1: sys.exit("ERROR: row 1101 not found once")
    new[f] = out(keep, fmt)
    drop = {r["obs_id"] for r in c.rows(R / "_master_observations.csv") if CANNED.match(r["metric_value"])}
    f = R / "_master_prescience_scores.csv"; rows, fmt = load(f); o, s, sc, ra, rc = map(rows[0].index, ("obs_id", "study_id", "prescience_score", "rationale", "row_class")); old = collections.defaultdict(list); now = collections.defaultdict(list); hit = set(); n = 0; was = collections.Counter()
    for r in rows[1:]:
        try: x = float(r[sc])
        except ValueError: continue
        old[r[s]].append(x)
        if r[o] in drop and x != -1: was[r[sc]] += 1; r[ra] = f"[left out of scoring {DAY}: canned sentence, no claim; score was {r[sc]}] {r[ra]}"; r[sc] = "-1"; r[rc] = "prefiltered"; x = -1; n += 1; hit.add(r[s])
        now[r[s]].append(x)
    print(f.name, "rows", len(rows) - 1, "| canned records", len(drop), "| scores dropped", n, dict(was)); new[f] = out(rows, fmt); upd = {}
    f = R / "_master_studies.csv"; rows, fmt = load(f); s, pv, pr = map(rows[0].index, ("study_id", "prescience", "prescience_rationale")); mv = collections.Counter()
    for r in rows[1:]:
        if r[s] not in hit: continue
        a0, b0 = rule(old[r[s]]), rule(now[r[s]])
        if r[pv] != a0[0] or not re.search(r"rule a", r[pr], re.I): mv["left as is: verdict was not from Rule A"] += 1; continue
        why = f"Rule A over {b0[2]} scored obs (Pass C v7): mean={'n/a' if b0[1] is None else format(b0[1], '.2f')} -> {b0[0]} [high>=3.5, medium>=2.0]. Records with no claim left out {DAY}."
        upd[r[s]] = (r[pv], b0[0], why); mv[f"{r[pv]} -> {b0[0]}"] += 1; r[pv], r[pr] = b0[0], why
    print(f.name, "rows", len(rows) - 1, dict(mv)); new[f] = out(rows, fmt); k = 0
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
    b = R.parent / "Perplexity_Only/backups" / f"source_check_decisions_v2_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for f, d in new.items(): q = b / f.relative_to(R); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, q); f.write_bytes(d)
    print("COMMITTED; backups", b)
if __name__ == "__main__": main()
