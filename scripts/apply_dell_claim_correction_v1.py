#!/usr/local/bin/python3
"""apply_dell_claim_correction_v1.py - correct a misread 1997 prediction.

Four observations from the 2026 Compaq studies say Aberdeen predicted in 1997
that Dell would surpass Compaq. The white paper (study ...surpa-905013) says
Compaq would be squeezed by direct sellers and by full-service HP and IBM. It
does not predict Dell passing Compaq in PC share.

Scope: metric_value/notes cells in _master_observations.csv only. No rows or
columns added or removed. Prescience scores are not touched.

Dry-run by default; --commit backs up, then writes.
"""
import argparse, csv, datetime as dt, difflib, io, os, shutil, sys
from pathlib import Path

DELL = "2026-kastner-compaq-dell-pc-clones-split-OBS-"
FALL = "2026-kastner-compaq-long-fall-demise-OBS-"
# (obs_id, column, exact old value, new value)
EDITS = [
    (DELL + "010", "metric_value",
     "Aberdeen's 1997 call that Dell would surpass Compaq was a hit (scorer 5/5), two years before the crossover.",
     "Aberdeen's 1997 call that Compaq would be squeezed by direct sellers such as Dell and Gateway, and by full-service HP and IBM, was a hit, two years before the crossover. The paper did not predict that Dell would pass Compaq in PC share."),
    (DELL + "011", "metric_value",
     "The 1997 white paper's HP-would-lead-NT-by-late-1998 call was wrong; the right prediction on Dell sat next to the wrong emphasis on the high-end server fight.",
     "The 1997 white paper's HP-would-lead-NT-by-late-1998 call was wrong; the right read of the Dell threat sat next to the wrong emphasis on the high-end server fight."),
    (DELL + "011", "notes",
     "'Right prediction, wrong emphasis' self-critique",
     "'Right threat, wrong emphasis' self-critique"),
    (DELL + "012", "notes",
     "Survey-derived Layer-C mechanism; the WHY behind the Dell call",
     "Survey-derived Layer-C mechanism; the WHY behind Dell's rise"),
    (FALL + "010", "metric_value",
     "Aberdeen named the central threat early: the 1997 Dell-surpasses-Compaq call (5/5), the pre-DEC services-gap diagnosis, and skepticism that an inward HP-Compaq integration would hand the field to Dell/IBM/Sun.",
     "Aberdeen named the central threat early: the 1997 call that Compaq would be squeezed by direct sellers and by full-service HP and IBM, the pre-DEC services-gap diagnosis, and the warning that an inward HP-Compaq integration would hand the field to Dell/IBM/Sun."),
]


def dump(header, rows):
    b = io.StringIO(newline="")
    w = csv.writer(b, quoting=csv.QUOTE_ALL, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return b.getvalue().encode("utf-8")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--archive", default=str(Path.home() / "Archive/aberdeen-group-archive"))
    p.add_argument("--out", default=str(Path.home() / "Archive/Perplexity_Only"))
    p.add_argument("--commit", action="store_true")
    a = p.parse_args()
    csv.field_size_limit(10**9)
    master = Path(a.archive).expanduser() / "_master_observations.csv"
    out = Path(a.out).expanduser()
    raw = master.read_bytes()
    rd = csv.reader(io.StringIO(raw.decode("utf-8"), newline=""), strict=True)
    header, *rows = list(rd)
    col = {c: i for i, c in enumerate(header)}
    if any(len(r) != len(header) for r in rows):
        sys.exit("ERROR: ragged rows; nothing written")
    same = dump(header, rows) == raw
    print(f"Mode: {'COMMIT' if a.commit else 'DRY-RUN'}")
    print(f"Untouched file re-serializes byte-for-byte: {same}")
    if not same:
        sys.exit("ERROR: a write would reformat unrelated rows; nothing written")

    done = 0
    for oid, c, old, new in EDITS:
        hits = [r for r in rows if r[col["obs_id"]] == oid]
        if len(hits) != 1:
            sys.exit(f"ERROR: {oid} found {len(hits)} times; nothing written")
        cur = hits[0][col[c]]
        if cur == new:
            print(f"\n{oid} [{c}] already corrected")
        elif cur == old:
            hits[0][col[c]] = new
            done += 1
            print(f"\n{oid} [{c}]\n  - {old}\n  + {new}")
        else:
            sys.exit(f"ERROR: {oid} [{c}] has unexpected text; nothing written:\n{cur}")

    result = dump(header, rows)
    check = list(csv.reader(io.StringIO(result.decode("utf-8"), newline="")))
    diff = list(difflib.unified_diff(raw.decode().split("\n"), result.decode().split("\n"),
                                     "before", "after", lineterm="", n=0))
    changed = sum(1 for d in diff if d.startswith("+") and not d.startswith("+++"))
    print(f"\nCells changed: {done}; lines changed: {changed}")
    print(f"Rows: {len(rows)} -> {len(check) - 1}; columns: {len(header)} -> {len(check[0])}")
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    if not a.commit:
        d = out / "audits"
        d.mkdir(parents=True, exist_ok=True)
        f = d / f"dell_claim_correction_v1_dryrun_{stamp}.diff"
        f.write_text("\n".join(diff) + "\n")
        print(f"Diff: {f}\nDRY-RUN - no master written.")
        return
    if not done:
        print("Already applied; nothing written.")
        return
    d = out / "backups"
    d.mkdir(parents=True, exist_ok=True)
    bak = d / f"_master_observations.csv.bak_dell_claim_v1_{stamp}"
    shutil.copy2(master, bak)
    tmp = master.with_name(master.name + ".tmp_dell_claim_v1")
    tmp.write_bytes(result)
    shutil.copymode(master, tmp)
    os.replace(tmp, master)
    print(f"Backup: {bak}\nWrote: {master}")


if __name__ == "__main__":
    main()
