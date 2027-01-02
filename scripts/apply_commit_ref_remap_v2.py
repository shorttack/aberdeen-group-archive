#!/usr/bin/env python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces apply_commit_ref_remap_v1.py, which is kept unchanged.
"""
apply_commit_ref_remap_v2.py — apply APPROVED commit-hash replacements produced by
check_commit_refs_v2.py. Dry-run by default; --commit writes.

Input: the checker CSV, with an optional `approve` column added by Pete
(yes/no). Rows are applied only when status == "remap" AND (approve == "yes", or
--approve-all-remaps is given). pruned / gone / ambiguous rows are never touched.

Replacement keeps the original length: an 8-char short hash becomes the new 8-char
short hash, a 40-char full hash becomes the new full hash. Only the exact token on
the exact file + line from the CSV is replaced; if the line no longer contains the
hash the row is reported as SKIPPED (file changed since the scan).

Backups: every touched file is copied first to
  <archive>/Claude-Only/backups/commit_ref_remap_<utc>/<repo>/<relpath>
(git-ignored; never /tmp).

Usage (Mac):
  cd ~/Desktop/Archive/aberdeen-group-archive
  /usr/local/bin/python3 scripts/apply_commit_ref_remap_v2.py \
     --csv ../Claude-Only/audits/commit_refs_<stamp>.csv \
     --repo aberdeen-group-archive=. \
     --repo kastner-aberdeen-wiki=$HOME/Repos/kastner-aberdeen-wiki \
     --backup-root ../Claude-Only/backups            # dry-run
  ... add --commit to write.
"""
import argparse, collections, csv, datetime, re, shutil, sys
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--repo", action="append", required=True, help="name=path")
    ap.add_argument("--backup-root", required=True)
    ap.add_argument("--approve-all-remaps", action="store_true")
    ap.add_argument("--commit", action="store_true")
    a = ap.parse_args()
    repos = {n: Path(p).expanduser().resolve() for n, p in (s.split("=", 1) for s in a.repo)}
    rows = list(csv.DictReader(open(a.csv, newline="", encoding="utf-8")))
    todo = [r for r in rows if r["status"] == "remap" and r.get("proposed_sha")
            and (a.approve_all_remaps or r.get("approve", "").strip().lower() == "yes")]
    by_file = collections.defaultdict(list)
    for r in todo:
        by_file[(r["scanned_repo"], r["file"])].append(r)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    bdir = Path(a.backup_root).expanduser() / f"commit_ref_remap_{stamp}"
    applied = skipped = 0
    print(f"Mode: {'COMMIT' if a.commit else 'DRY-RUN'}  rows approved: {len(todo)}  files: {len(by_file)}")
    for (repo, rel), rs in sorted(by_file.items()):
        path = repos[repo] / rel
        if not path.exists():
            print(f"  SKIPPED {repo}:{rel} (file not found)"); skipped += len(rs)
            continue
        with open(path, encoding="utf-8", newline="") as fh:
            lines = fh.read().split("\n")   # newline="" keeps CRLF intact
        changed = False
        for r in rs:
            i = int(r["line"]) - 1
            old = r["hash"]
            new = r["proposed_sha"][:len(old)] if len(old) < 40 else r["proposed_sha"]
            pat = re.compile(rf"(?<![0-9a-f]){re.escape(old)}(?![0-9a-f])")
            if i >= len(lines) or not pat.search(lines[i]):
                print(f"  SKIPPED {repo}:{rel}:{r['line']} {old} (line changed since scan)"); skipped += 1
                continue
            lines[i] = pat.sub(new, lines[i])
            print(f"  {repo}:{rel}:{r['line']}  {old} -> {new}")
            applied += 1; changed = True
        if changed and a.commit:
            dst = bdir / repo / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, dst)
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write("\n".join(lines))
    print(f"applied={applied} skipped={skipped}" + (f"  backups: {bdir}" if a.commit and applied else ""))
    if not a.commit:
        print("DRY-RUN only — re-run with --commit to write.")


if __name__ == "__main__":
    main()
