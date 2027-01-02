#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces replace_prescience_scores_v1.py, which is kept unchanged.
"""replace_prescience_scores_v2.py - replace existing Pass C rows after a claim is corrected.

promote_pass_c_v7_to_master_v1.py only appends and skips obs_ids already in the
master. This replaces rows in place, for the obs_ids named with --obs only.

Usage: replace_prescience_scores_v2.py --input batch.csv --obs ID1,ID2 [--commit]
Dry-run by default; --commit backs up to Claude-Only/backups, then writes.
"""
import argparse, csv, datetime as dt, io, os, shutil, sys
from pathlib import Path


def dump(header, rows, eol):
    b = io.StringIO(newline="")
    w = csv.writer(b, quoting=csv.QUOTE_ALL, lineterminator=eol)
    w.writerow(header)
    w.writerows(rows)
    return b.getvalue().encode("utf-8")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--obs", required=True)
    p.add_argument("--archive", default=str(Path.home() / "Archive/aberdeen-group-archive"))
    p.add_argument("--backups", default=str(Path.home() / "Archive/Claude-Only/backups"))
    p.add_argument("--commit", action="store_true")
    a = p.parse_args()
    csv.field_size_limit(10**9)
    want = [x.strip() for x in a.obs.split(",") if x.strip()]
    with open(a.input, newline="", encoding="utf-8") as f:
        inp = list(csv.DictReader(f))
    batch = {r["obs_id"]: r for r in inp}
    if len(batch) != len(inp) or set(batch) != set(want):
        sys.exit("ERROR: batch obs_ids do not match --obs exactly; nothing written")
    for r in inp:
        if r["parse_ok"] != "true" or r["prescience_score"] not in set("012345"):
            sys.exit(f"ERROR: unusable score for {r['obs_id']}; nothing written")

    master = Path(a.archive).expanduser() / "_master_prescience_scores.csv"
    raw = master.read_bytes()
    eol = "\r\n" if raw.split(b"\n", 1)[0].endswith(b"\r") else "\n"
    header, *rows = list(csv.reader(io.StringIO(raw.decode("utf-8"), newline=""), strict=True))
    if dump(header, rows, eol) != raw:
        sys.exit("ERROR: a write would reformat unrelated rows; nothing written")
    c = {n: i for i, n in enumerate(header)}
    print(f"Mode: {'COMMIT' if a.commit else 'DRY-RUN'}")
    changed = 0
    for oid in want:
        hits = [i for i, r in enumerate(rows) if r[c["obs_id"]] == oid]
        if len(hits) != 1:
            sys.exit(f"ERROR: {oid} found {len(hits)} times; nothing written")
        old, src = rows[hits[0]], {**batch[oid], "row_class": "scored"}
        if src["study_id"] != old[c["study_id"]]:
            sys.exit(f"ERROR: study_id mismatch for {oid}; nothing written")
        new = [src[n] for n in header]
        print(f"{oid}: score {old[c['prescience_score']]} -> {src['prescience_score']}; "
              f"scored_at {old[c['scored_at']]} -> {src['scored_at']}")
        changed += new != old
        rows[hits[0]] = new
    result = dump(header, rows, eol)
    n = len(list(csv.reader(io.StringIO(result.decode("utf-8"), newline="")))) - 1
    print(f"Rows: {len(rows)} -> {n}; columns: {len(header)}; rows replaced: {changed}")
    if not a.commit:
        print("DRY-RUN - no files written.")
        return
    if not changed:
        print("Already applied; nothing written.")
        return
    d = Path(a.backups).expanduser()
    d.mkdir(parents=True, exist_ok=True)
    bak = d / f"{master.name}.bak_rescore_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    shutil.copy2(master, bak)
    tmp = master.with_name(master.name + ".tmp_rescore_v1")
    tmp.write_bytes(result)
    shutil.copymode(master, tmp)
    os.replace(tmp, master)
    print(f"Backup: {bak}\nWrote: {master}")


if __name__ == "__main__":
    main()
