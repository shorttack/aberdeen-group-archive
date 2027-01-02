#!/usr/local/bin/python3
"""fix_readme_scored_line_v3.py - study READMEs written at ingest say the claims "have not been scored for prescience"; correct those whose study now has a rating.

v3 (2027-01-01): backups go to Claude-Only. v2: also covers the older wording, "Records have not been scored for prescience."
Reads the rating and score counts from the masters. Changes one sentence per README; unrated studies are left alone. Rerun after each scoring batch. Dry-run by default; --commit backs up first.
"""
import argparse, collections as C, csv, datetime as dt, shutil
from pathlib import Path
R = Path(__file__).resolve().parent.parent; OLDS = ("They have not been scored for prescience.", "Records have not been scored for prescience.")
rd = lambda f: list(csv.DictReader(open(R / f, newline="", encoding="utf-8-sig")))
def main():
    p = argparse.ArgumentParser(); p.add_argument("--commit", action="store_true"); a = p.parse_args(); new = {}; n = C.Counter(); show = []
    S = {r["study_id"]: r["prescience"] for r in rd("_master_studies.csv")}; ok = C.defaultdict(set)
    for r in rd("_master_prescience_scores.csv"):
        try: v = float(r["prescience_score"])
        except ValueError: continue
        if v >= 1: ok[r["study_id"]].add(r["obs_id"])
    for d in ("kastner-author", "other-authors"):
        for f in sorted((R / d).glob("*/README.md")):
            b = f.read_bytes(); t = b.decode("utf-8"); s = f.parent.name
            OLD = next((x for x in OLDS if x in t), "")
            if not OLD: continue
            if S.get(s) not in ("high", "medium", "low"): n["still unrated, left alone"] += 1; continue
            k = len(ok[s]); assert t.count(OLD) == 1 and k >= 3, (s, k)
            new[f] = t.replace(OLD, f"{k} {'claims' if OLD[0] == 'R' else 'of them'} have been scored for prescience against searched, cited evidence, and the study is rated {S[s]}. Scores and evidence are in `_master_prescience_scores.csv`.").encode("utf-8"); n[S[s]] += 1; show.append((s, k, S[s]))
    print("READMEs to change", len(new), dict(n)); [print("  ", *x) for x in show[:3]]
    if not a.commit: print("DRY-RUN"); return
    z = R.parent / "Claude-Only/backups" / f"fix_readme_scored_line_v3_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for f, b in new.items(): q = z / f.relative_to(R); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, q); f.write_bytes(b)
    print("COMMITTED; backups", z)
if __name__ == "__main__": main()
