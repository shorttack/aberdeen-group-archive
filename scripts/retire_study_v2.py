#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces retire_study_v1.py, which is kept unchanged.
"""retire_study_v2.py - take a study out of the public archive and keep everything about it in the private repo.

Removes the study's rows from every master, and the entities and technologies that no other study uses. The removed rows, the
study folder and any --also folders go to kastner-restricted-sources/retired-studies/<study_id>/. Nothing is deleted.
Older GitHub commits still hold the study. Dry-run by default; --commit backs up the masters first.
"""
import argparse, collections, csv, datetime as dt, re, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
PRIV = Path.home() / "Repos/kastner-restricted-sources/retired-studies"
MASTERS = ["studies", "observations", "entity_studies", "tech_studies", "prescience_scores", "prescience_short_horizon", "quotations_prescience", "player_rebuttals"]
def main():
    p = argparse.ArgumentParser(); p.add_argument("study"); p.add_argument("--reason", required=True); p.add_argument("--also", nargs="*", default=[]); p.add_argument("--commit", action="store_true"); a = p.parse_args(); R = c.R; S = a.study; new = {}; cut = {}
    use = collections.defaultdict(set)
    for f, ks in (("observations", ("entity_id", "tech_id")), ("entity_studies", ("entity_id",)), ("tech_studies", ("tech_id",))):
        for r in c.rows(R / f"_master_{f}.csv"):
            for k in ks:
                for v in re.split(r"[;|]", r[k]):
                    if v.strip(): use[k, v.strip()].add(r["study_id"])
    gone = {k: {v for (kk, v), s in use.items() if kk == k and s == {S}} for k in ("entity_id", "tech_id")}
    def edit(name, test, key=None):
        f = R / name; rows, fmt, rt = table(f.read_bytes()); h = rows[0]
        if not rt: sys.exit(f"ERROR: writing {f} would reformat other rows; nothing written")
        keep, x, ch = [h], [h], 0
        for r in rows[1:]:
            d = dict(zip(h, r))
            if test(d): x.append(r); continue
            if key and S in d.get(key, ""):
                i = h.index(key); m = re.search(r"\s*[;|,]\s*", r[i]); sep = m.group(0) if m else ";"; r[i] = sep.join(v for v in re.split(r"\s*[;|,]\s*", r[i]) if v != S); ch += 1
            keep.append(r)
        print(f"{name}: {len(rows) - 1} -> {len(keep) - 1} (removed {len(x) - 1}{f', edited {ch}' if ch else ''})")
        if len(x) > 1 or ch: new[f] = out(keep, fmt)
        if len(x) > 1: cut[name] = out(x, fmt)
    for m in MASTERS: edit(f"_master_{m}.csv", lambda d: d.get("study_id") == S)
    edit("_prediction_outcome_links.csv", lambda d: S in (d.get("prediction_study_id"), d.get("outcome_study_id"))); edit("_collection_stats.csv", lambda d: d.get("study_id") == S)
    for n, k in (("entities", "entity_id"), ("technologies", "tech_id")):
        edit(f"_master_{n}.csv", lambda d: d[k] in gone[k]); edit(f"_known_{n}.csv", lambda d: d[k] in gone[k], "source_studies")
    print("used by no other study:", sorted(gone["entity_id"]), sorted(gone["tech_id"]))
    dirs = [d for d in R.rglob(S) if d.is_dir()] + [R / x for x in a.also]
    print("folders to move:", *[f"{d.relative_to(R)} ({sum(x.is_file() for x in d.rglob('*'))} files)" for d in dirs]); dest = PRIV / S
    if len(cut["_master_studies.csv"].splitlines()) != 2 or dest.exists() or not all(d.exists() for d in dirs): sys.exit("ERROR: study not found once, a folder is missing, or it is already retired")
    if not a.commit: print("DRY-RUN"); return
    b = R.parent / "Claude-Only/backups" / f"retire_study_v2_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"; b.mkdir(parents=True)
    for f in new: shutil.copy2(f, b / f.name)
    (dest / "master_rows").mkdir(parents=True)
    for n, d in cut.items(): (dest / "master_rows" / n).write_bytes(d)
    for d in dirs:
        n = sum(x.is_file() for x in d.rglob("*")); shutil.copytree(d, dest / d.name)
        if sum(x.is_file() for x in (dest / d.name).rglob("*")) != n: sys.exit(f"ERROR: copy of {d} incomplete; masters not changed")
    (dest / "RETIRED.md").write_text(f"# Retired study: {S}\n\nTaken out of the public archive on {dt.date.today()}. Reason: {a.reason}\n\n`master_rows/` holds the rows removed from each master. The folders are complete copies.\n", encoding="utf-8")
    for f, d in new.items(): f.write_bytes(d)
    for d in dirs: shutil.move(str(d), str(Path.home() / ".Trash" / f"{d.name}_retired_{dt.datetime.now():%Y%m%d%H%M%S}"))
    print("COMMITTED; kept in", dest, "| backups", b)
if __name__ == "__main__": main()
