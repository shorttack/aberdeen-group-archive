#!/usr/local/bin/python3
"""replace_pass_c_scores_v1.py - replace existing rows in _master_prescience_scores.csv
with re-scored rows from a Pass C batch (from rescore_pass_c_obs_v1.py or the v8 runner).

Why: promote_pass_c_v7_to_master_v1.py only appends and dedupes on obs_id, so it skips a
re-score of an obs that is already in the master. This script replaces such rows in place.

Invariants: dry-run by default; each batch obs_id must appear exactly once in the master;
row count unchanged; only the replaced rows change (every other row is checked byte-for-byte);
file line endings kept; QUOTE_ALL; backup to Perplexity_Only/backups before writing;
old -> new audit trail written beside the backup.

Usage:
  replace_pass_c_scores_v1.py --input <batch.csv>            # dry-run
  replace_pass_c_scores_v1.py --input <batch.csv> --commit
"""
import argparse, csv, datetime as dt, io, shutil, sys
from pathlib import Path


def dump(header, rows, eol):
    b = io.StringIO(newline="")
    w = csv.writer(b, quoting=csv.QUOTE_ALL, lineterminator=eol)
    w.writerow(header); w.writerows(rows)
    return b.getvalue().encode("utf-8")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--archive", default=str(Path.home() / "Archive/aberdeen-group-archive"))
    p.add_argument("--backups", default=str(Path.home() / "Archive/Perplexity_Only/backups"))
    p.add_argument("--commit", action="store_true")
    a = p.parse_args()
    csv.field_size_limit(10**9)
    master = Path(a.archive).expanduser() / "_master_prescience_scores.csv"
    raw = master.read_bytes()
    eol = "\r\n" if b"\r\n" in raw[:20000] else "\n"
    rd = csv.reader(io.StringIO(raw.decode("utf-8"), newline=""))
    header = next(rd); rows = list(rd)
    if dump(header, rows, eol) != raw:
        sys.exit("master does not round-trip byte-for-byte under QUOTE_ALL; refusing to write")
    ix = {c: i for i, c in enumerate(header)}
    batch = list(csv.DictReader(open(a.input, newline="", encoding="utf-8")))
    if not batch:
        sys.exit("empty batch")
    pos = {}
    for n, r in enumerate(rows):
        pos.setdefault(r[ix["obs_id"]], []).append(n)
    audit, new_rows = [], [list(r) for r in rows]
    for b in batch:
        hits = pos.get(b["obs_id"], [])
        if len(hits) != 1:
            sys.exit(f"{b['obs_id']}: found {len(hits)} rows in master (need exactly 1)")
        n = hits[0]; old = rows[n]
        new = list(old)
        for c in ("model", "prescience_score", "confidence", "rationale", "scored_at",
                  "scorer_version", "source_pass", "elapsed_sec", "parse_ok"):
            new[ix[c]] = b[c]
        if old[ix["study_id"]] != b["study_id"]:
            sys.exit(f"{b['obs_id']}: study_id mismatch")
        new[ix["row_class"]] = "prefiltered" if b["source_pass"] == "pass_c_prefilter_v1" else "scored"
        new_rows[n] = new
        audit.append((b["obs_id"], old[ix["prescience_score"]], new[ix["prescience_score"]],
                      old[ix["scored_at"]], new[ix["scored_at"]], old[ix["scorer_version"]], new[ix["scorer_version"]]))
    changed = [i for i in range(len(rows)) if rows[i] != new_rows[i]]
    assert len(new_rows) == len(rows)
    assert len(changed) <= len(batch)
    print(f"Mode: {'COMMIT' if a.commit else 'DRY-RUN'}  master rows: {len(rows)} -> {len(new_rows)}  rows changed: {len(changed)}")
    for t in audit:
        print(f"  {t[0]}: score {t[1]} -> {t[2]}  scored_at {t[3]} -> {t[4]}  scorer {t[5]} -> {t[6]}")
    if not a.commit:
        print("DRY-RUN only. Pass --commit to write."); return
    ts = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    bdir = Path(a.backups).expanduser(); bdir.mkdir(parents=True, exist_ok=True)
    bak = bdir / f"_master_prescience_scores.csv.bak_replace_pass_c_{ts}"
    shutil.copy2(master, bak)
    master.write_bytes(dump(header, new_rows, eol))
    with open(bdir / f"replace_pass_c_scores_v1_applied_{ts}.txt", "w") as f:
        f.write(f"input: {a.input}\nbackup: {bak}\n")
        for t in audit:
            f.write("\t".join(t) + "\n")
    print(f"Backup: {bak}\nWrote: {master}")


if __name__ == "__main__":
    main()
