#!/usr/local/bin/python3
"""hp_entity_merge_v1.py - "hp-entity-merge": fold 17 duplicate HP entities into one.

Reads alias-maps/entity_alias_map_v1_hp_only.csv. Unlike
apply_entity_aliases_v2_sap.py, it also re-points _master_observations.csv, so no
observation is left naming a deleted entity, and the two files that copy entity ids:
_prediction_outcome_links.csv (re-pointed) and _known_entities.csv (aliases removed, so
a later ingest does not bring them back).

Exceptions: in three studies the id 'hewlett-packard-hp' was attached to another
company (see each study's data/entities.csv). Those go to that company, not HP.

Writes those two plus _master_entities.csv, _master_entity_studies.csv and
_master_observations.csv.
KEEP_SEPARATE entities, scores and per-study packages are not touched.
Dry-run by default; --commit backs up all five files first.
"""
import argparse, csv, datetime as dt, io, os, shutil, sys
from collections import Counter
from pathlib import Path

ENT, JOIN, OBS = "_master_entities.csv", "_master_entity_studies.csv", "_master_observations.csv"
LINKS, KNOWN = "_prediction_outcome_links.csv", "_known_entities.csv"
# (alias id, study_id) -> correct entity
EXCEPTIONS = {
    ("hewlett-packard-hp", "marathon-d186ab"): "tandem-computers",
    ("hewlett-packard-hp", "2002-webex--taking-conferencing-to-the-summit-05f195"): "microsoft",
    ("hewlett-packard-hp", "1998as400-1-146289"): "silicon-graphics",
}


def load(path):
    raw = path.read_bytes()
    eol = "\r\n" if raw.split(b"\n", 1)[0].endswith(b"\r") else "\n"
    header, *rows = csv.reader(io.StringIO(raw.decode("utf-8"), newline=""), strict=True)
    if any(len(r) != len(header) for r in rows):
        sys.exit(f"ERROR: ragged rows in {path.name}; nothing written")
    if dump(header, rows, eol) != raw:
        sys.exit(f"ERROR: writing {path.name} would reformat unrelated rows; nothing written")
    return header, rows, eol


def dump(header, rows, eol):
    b = io.StringIO(newline="")
    w = csv.writer(b, quoting=csv.QUOTE_ALL, lineterminator=eol)
    w.writerow(header)
    w.writerows(rows)
    return b.getvalue().encode("utf-8")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--archive", default=str(Path.home() / "Archive/aberdeen-group-archive"))
    p.add_argument("--map", default=None)
    p.add_argument("--backups", default=str(Path.home() / "Archive/Perplexity_Only/backups"))
    p.add_argument("--commit", action="store_true")
    a = p.parse_args()
    csv.field_size_limit(10**9)
    arc = Path(a.archive).expanduser()
    mp = Path(a.map).expanduser() if a.map else arc / "alias-maps/entity_alias_map_v1_hp_only.csv"
    with open(mp, newline="", encoding="utf-8") as f:
        m = list(csv.DictReader(f))
    pick = lambda d: [r["alias_entity_id"] for r in m if r["disposition"] == d]
    surv, merge, keep = pick("CANONICAL_SURVIVOR"), set(pick("MERGE_INTO")), set(pick("KEEP_SEPARATE"))
    if len(surv) != 1 or merge & (keep | set(surv)):
        sys.exit("ERROR: bad map; nothing written")
    surv = surv[0]

    eh, er, ee = load(arc / ENT)
    jh, jr, je = load(arc / JOIN)
    oh, orows, oe = load(arc / OBS)
    lh, lr, le = load(arc / LINKS)
    kh, kr, ke = load(arc / KNOWN)
    ei, en = eh.index("entity_id"), eh.index("notes")
    ids = {r[ei] for r in er}
    print(f"Mode: {'COMMIT' if a.commit else 'DRY-RUN'}   hp-entity-merge -> {surv}")
    if not merge & ids:
        print("Already applied; nothing written.")
        return
    if merge - ids:
        sys.exit(f"ERROR: partial state, already gone: {sorted(merge - ids)}; nothing written")
    lost = ({surv} | keep | set(EXCEPTIONS.values())) - ids
    if lost:
        sys.exit(f"ERROR: required entities missing: {sorted(lost)}; nothing written")

    def target(eid, sid):
        return EXCEPTIONS.get((eid, sid), surv)

    # entities: drop aliases, append their notes to the survivor
    extra = [f"[merged from {r[ei]}] {r[en].strip()}" for r in er if r[ei] in merge and r[en].strip()]
    new_e = [list(r) for r in er if r[ei] not in merge]
    s = next(r for r in new_e if r[ei] == surv)
    s[en] = "\n---\n".join([x for x in [s[en].strip()] if x] + extra)

    # joins: re-point, then drop only duplicates created by the re-pointing
    ji, js = jh.index("entity_id"), jh.index("study_id")
    have = {(r[ji], r[js]) for r in jr if r[ji] not in merge}
    new_j, moved_j, dup = [], Counter(), 0
    for r in jr:
        if r[ji] in merge:
            r = list(r)
            r[ji] = target(r[ji], r[js])
            moved_j[r[ji]] += 1
            if (r[ji], r[js]) in have:
                dup += 1
                continue
            have.add((r[ji], r[js]))
        new_j.append(r)

    # observations: re-point
    oi, os_, oid = oh.index("entity_id"), oh.index("study_id"), oh.index("obs_id")
    moved_o, exc = Counter(), []
    for r in orows:
        if r[oi] in merge:
            t = target(r[oi], r[os_])
            if t != surv:
                exc.append((r[oid], t))
            r[oi] = t
            moved_o[t] += 1

    # links: copy the observation's new entity id
    now = {r[oid]: r[oi] for r in orows}
    moved_l = 0
    for r in lr:
        for side in ("prediction", "outcome"):
            c = lh.index(f"{side}_entity_id")
            if r[c] in merge:
                # some old link rows cite obs_ids no longer in the master
                new = target(r[c], r[lh.index(f"{side}_study_id")])
                r[c] = now.get(r[lh.index(f"{side}_obs_id")], new)
                moved_l += 1

    # known entities: drop aliases
    ki = kh.index("entity_id")
    if surv not in {r[ki] for r in kr}:
        sys.exit("ERROR: survivor missing from _known_entities.csv; nothing written")
    new_k = [r for r in kr if r[ki] not in merge]

    left = [r for r in new_j if r[ji] in merge] + [r for r in orows if r[oi] in merge]
    if left or len(new_e) != len(er) - len(merge):
        sys.exit("ERROR: self-check failed; nothing written")
    print(f"Entities:     {len(er)} -> {len(new_e)} ({len(merge)} merged, {len(keep)} kept separate)")
    print(f"Study links:  {len(jr)} -> {len(new_j)} (moved {dict(moved_j)}, duplicates dropped {dup})")
    print(f"Observations: {len(orows)} -> {len(orows)} (moved {dict(moved_o)})")
    print(f"Links file:   {len(lr)} -> {len(lr)} (cells moved {moved_l})")
    print(f"Known list:   {len(kr)} -> {len(new_k)}")
    print("Sent to another company, not HP:")
    for o, t in exc:
        print(f"  {o} -> {t}")
    if not a.commit:
        print("DRY-RUN - no files written.")
        return
    bdir = Path(a.backups).expanduser()
    bdir.mkdir(parents=True, exist_ok=True)
    stamp = f"{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    out = [(ENT, dump(eh, new_e, ee)), (JOIN, dump(jh, new_j, je)), (OBS, dump(oh, orows, oe)),
           (LINKS, dump(lh, lr, le)), (KNOWN, dump(kh, new_k, ke))]
    for name, _ in out:
        shutil.copy2(arc / name, bdir / f"{name}.bak_hp_entity_merge_v1_{stamp}")
    tmps = []
    for name, data in out:
        t = arc / f"{name}.tmp_hp_entity_merge_v1"
        t.write_bytes(data)
        shutil.copymode(arc / name, t)
        tmps.append((t, arc / name))
    for t, dst in tmps:
        os.replace(t, dst)
    print(f"Backups: {bdir}/*.bak_hp_entity_merge_v1_{stamp}\nWrote all five files.")


if __name__ == "__main__":
    main()
