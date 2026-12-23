#!/usr/local/bin/python3
"""hp_entity_mislabels_v1.py - second part of "hp-entity-merge".

In four studies HP's own observations were filed under another company's id,
although the study's data/entities.csv names that id as Hewlett-Packard. This
re-points those observations and study links to 'hewlett-packard'. It also corrects
the surviving entity's name, "Hewlett-Packard Company (Post-Merger)", because the
entity covers HP from 1939 to 2015.

Every study is checked against its own entities.csv before anything moves.
Dry-run by default; --commit backs up, then writes.
"""
import argparse, csv, datetime as dt, glob, os, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from hp_entity_merge_v1 import load, dump, ENT, JOIN, OBS, LINKS

HP = "hewlett-packard"
OLD_NAME, NEW_NAME = "Hewlett-Packard Company (Post-Merger)", "Hewlett-Packard Company"
WRONG = {
    "2001-hp-camera-lab-journal-prod-d90f3f": "digital-equipment-corporation",
    "1998-hp-high-availability-and-metadata-7d1276": "digital-equipment-corporation",
    "1997-commercial-risc-unix-1996-mvp-711569": "digital-equipment-corporation",
    "1998as400-1-146289": "yahoo",
}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--archive", default=str(Path.home() / "Archive/aberdeen-group-archive"))
    p.add_argument("--backups", default=str(Path.home() / "Archive/Perplexity_Only/backups"))
    p.add_argument("--commit", action="store_true")
    a = p.parse_args()
    csv.field_size_limit(10**9)
    arc = Path(a.archive).expanduser()
    for sid, eid in WRONG.items():
        found = glob.glob(f"{arc}/*/{sid}/data/entities.csv")
        if len(found) != 1:
            sys.exit(f"ERROR: {len(found)} packages for {sid}; nothing written")
        with open(found[0], newline="", encoding="utf-8") as f:
            names = [r["entity_name"] for r in csv.DictReader(f) if r["entity_id"] == eid]
        if len(names) != 1 or "hewlett" not in names[0].lower():
            sys.exit(f"ERROR: {sid} names {eid} as {names}; nothing written")
    data = {n: load(arc / n) for n in (ENT, JOIN, OBS, LINKS)}
    print(f"Mode: {'COMMIT' if a.commit else 'DRY-RUN'}")
    total = 0

    h, rows, _ = data[ENT]
    s = [r for r in rows if r[h.index("entity_id")] == HP]
    n = h.index("entity_name")
    if len(s) != 1 or s[0][n] not in (OLD_NAME, NEW_NAME):
        sys.exit("ERROR: unexpected HP entity row; nothing written")
    if s[0][n] == OLD_NAME:
        s[0][n] = NEW_NAME
        total += 1
        print(f"Entity name: {OLD_NAME!r} -> {NEW_NAME!r}")

    for name, pairs in ((OBS, [("entity_id", "study_id")]), (JOIN, [("entity_id", "study_id")]),
                        (LINKS, [(f"{x}_entity_id", f"{x}_study_id") for x in ("prediction", "outcome")])):
        h, rows, _ = data[name]
        for ec, sc in pairs:
            e, s_ = h.index(ec), h.index(sc)
            for sid, eid in WRONG.items():
                hit = [r for r in rows if r[s_] == sid and r[e] == eid]
                if name == JOIN and hit and any(r[s_] == sid and r[e] == HP for r in rows):
                    sys.exit(f"ERROR: {sid} already linked to HP; nothing written")
                for r in hit:
                    r[e] = HP
                total += len(hit)
                if hit:
                    print(f"{name} [{ec}] {sid}: {len(hit)} from {eid}")
    print(f"Cells changed: {total}; no rows added or removed")
    if not a.commit:
        print("DRY-RUN - no files written.")
        return
    if not total:
        print("Already applied; nothing written.")
        return
    b = Path(a.backups).expanduser()
    b.mkdir(parents=True, exist_ok=True)
    stamp = f"{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for name, d in data.items():
        out, dst = dump(*d), arc / name
        if out == dst.read_bytes():
            continue
        shutil.copy2(dst, b / f"{name}.bak_hp_mislabels_v1_{stamp}")
        t = arc / f"{name}.tmp_hp_mislabels_v1"
        t.write_bytes(out)
        shutil.copymode(dst, t)
        os.replace(t, dst)
        print(f"Wrote {name}")
    print(f"Backups: {b}/*.bak_hp_mislabels_v1_{stamp}")


if __name__ == "__main__":
    main()
