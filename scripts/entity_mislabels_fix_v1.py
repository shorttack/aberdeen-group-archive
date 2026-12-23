#!/usr/local/bin/python3
"""entity_mislabels_fix_v1.py - move observations filed under the wrong company.

Older ingest batches used study-local ids that were later mapped to one company
everywhere, so a study's own entities.csv can name an id as a different company from
the one in the master. The pairs below were checked on 2026-12-23 against observation
text. All moves are computed from the original ids in one pass, because some chain
(A -> B while B -> C in the same study).

Every move is checked against the study's entities.csv first. Dry-run by default;
--commit backs up, then writes. Study packages are not changed.
"""
import argparse, collections, csv, datetime as dt, os, re, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from hp_entity_merge_v1 import load, dump, ENT, JOIN, OBS, LINKS
KNOWN = "_known_entities.csv"

# company name in the study file -> correct master entity id ("" = no company)
TARGET = {
    "ALR (Advanced Logic Research)": "advanced-logic-research", "ANGOSS International Ltd.": "angoss-software",
    "Aberdeen Group": "aberdeen-group", "Andyne Computing Ltd.": "andyne-computing",
    "Arkansas Blue Cross Blue Shield": "arkansas-blue-cross-blue-shield", "Baan Company": "baan-corporation",
    "Brooktrout Technologies": "brooktrout-technologies", "Bull (Groupe Bull)": "bull", "Cisco": "cisco-systems",
    "Compaq": "compaq", "Constellar Corporation": "constellar-corporation", "D&B Software": "dun-bradstreet-software",
    "Data Distilleries B.V.": "data-distilleries", "Data General": "data-general-corporation",
    "DataFocus Incorporated": "datafocus", "Dell Computer Corp.": "dell",
    "Digital Equipment Corporation": "digital-equipment-corporation",
    "Digital Equipment Corporation (DEC)": "digital-equipment-corporation", "DoveBid": "dovebid-viant", "EMC": "emc",
    "Evolutionary Technologies International (ETI)": "evolutionary-technologies", "Fujitsu": "fujitsu",
    "Global 1000": "", "Holistic Systems Inc.": "holistic-systems", "HyperParallel Inc.": "hyperparallel-inc",
    "IBM": "ibm", "IBM Corporation": "ibm", "IMI Americas": "ENT-S5-001", "IRI Software": "iri-software",
    "Information Advantage Inc.": "information-advantage", "Intel": "intel", "Intel Corporation": "intel",
    "Kenan Systems Corporation": "kenan-systems", "MKS Inc. (Mortice Kern Systems)": "mks-mortice-kern-systems",
    "Marathon Technologies": "marathon-technologies", "MicroStrategy Inc.": "microstrategy", "Microsoft": "microsoft",
    "Microsoft Corporation": "microsoft", "Mitel Networks": "mitel-corporation",
    "NeoVista Software Inc.": "neovista-solutions", "Network Computer Inc. (NCI)": "network-computer-inc",
    "Nortel Networks": "ENT-NOR-001", "Oracle Corporation": "oracle-corporation",
    "Pennsylvania Department of Labor and Industry": "pennsylvania-dept-of-labor-and-industry",
    "Prism Solutions": "prism-solutions", "Purdue University": "purdue-university", "SAP AG": "sap-ag",
    "Silicon Graphics Inc.": "silicon-graphics", "Silicon Graphics Inc. (SGI)": "silicon-graphics",
    "Stanford Technology Group": "ENT-STG-001", "Sun Microsystems": "sun-microsystems", "Sybase Inc.": "sybase",
    "Tandem Computers": "tandem-computers", "Thinking Machines Corporation": "thinking-machines",
    "Transaction Processing Council (TPC)": "tpc-council", "Trusted Computing Group": "trusted-computing-group",
    "U.S. Veterans Administration": "us-veterans-administration", "WebEx Communications": "webex-communications",
    "Western Digital": "western-digital", "i2 Technologies": "i2-technologies",
}
NEW = {  # no master row existed
    "advanced-logic-research": ("ALR (Advanced Logic Research)", "computer-systems"),
    "andyne-computing": ("Andyne Computing Ltd.", "business-intelligence"),
    "arkansas-blue-cross-blue-shield": ("Arkansas Blue Cross Blue Shield", "healthcare"),
    "brooktrout-technologies": ("Brooktrout Technologies", "computer-telephony"),
    "constellar-corporation": ("Constellar Corporation", "data-integration"),
    "datafocus": ("DataFocus Incorporated", "software-development-tools"),
    "holistic-systems": ("Holistic Systems Inc.", "business-intelligence"),
    "mks-mortice-kern-systems": ("MKS Inc. (Mortice Kern Systems)", "software-development-tools"),
}
RENAME = {"cognos-corp": ("Sun Microsystems", "Cognos Corp.")}   # id and links right, name wrong
NOT_ERRORS = {"ibm-corporation", "walmart", "phi-computer-services", "cognos-corp"}  # name variants / RENAME
KEEP = {  # obs already on the right company
    ("1997-datafocus'-nutcracker--enterprise-c-bfc11e", "sequent-computer-systems"),
}
KEEP_OBS = {"1997-digital-ramps-up-for-the-leadership-fb5854-OBS-010"}   # Sun, in a group that is otherwise IBM


def package_names(arc, wanted):
    out = collections.defaultdict(lambda: collections.defaultdict(set))
    for root, dirs, files in os.walk(arc):
        if Path(root) == arc:
            dirs[:] = [d for d in dirs if d not in (".git", "reports", "Perplexity_Only", "Perplexity_Reference", "Pete_Only", "_skills")]
        if "observations.csv" in files and "entities.csv" in files:
            with open(Path(root) / "observations.csv", newline="", encoding="utf-8-sig") as f:
                ids = {r.get("study_id") for r in csv.DictReader(f)} & wanted
            for s in ids:
                with open(Path(root) / "entities.csv", newline="", encoding="utf-8-sig") as f:
                    for r in csv.DictReader(f):
                        out[s][r["entity_id"]].add(r["entity_name"])
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--archive", default=str(Path.home() / "Archive/aberdeen-group-archive"))
    p.add_argument("--candidates", default=str(Path.home() / "Archive/Perplexity_Only/audits/entity_mislabel_candidates_v1.csv"))
    p.add_argument("--backups", default=str(Path.home() / "Archive/Perplexity_Only/backups"))
    p.add_argument("--commit", action="store_true")
    a = p.parse_args()
    csv.field_size_limit(10**9)
    arc = Path(a.archive).expanduser()
    with open(Path(a.candidates).expanduser(), newline="", encoding="utf-8-sig") as f:
        cand = list(csv.DictReader(f))
    move = {}
    for c in cand:
        k = (c["study_id"], c["entity_id"])
        if c["entity_id"] in NOT_ERRORS or k in KEEP:
            continue
        move[k] = (c["name_in_study_file"], TARGET[c["name_in_study_file"]])
    pk = package_names(arc, {s for s, _ in move})
    for (s, e), (name, _) in move.items():
        if name not in pk[s].get(e, ()):
            sys.exit(f"ERROR: {s} names {e} as {sorted(pk[s].get(e, []))}, not {name!r}; nothing written")
    data = {n: load(arc / n) for n in (ENT, JOIN, OBS, LINKS, KNOWN)}
    print(f"Mode: {'COMMIT' if a.commit else 'DRY-RUN'}")
    before = {n: len(d[1]) for n, d in data.items()}

    h, rows, _ = data[ENT]
    I = {c: i for i, c in enumerate(h)}
    have = {r[I["entity_id"]] for r in rows}
    if have & set(NEW):   # chained moves must not run twice
        sys.exit("Already applied (the new entities exist); nothing written")
    miss = {t for _, t in move.values() if t and t not in have and t not in NEW}
    if miss:
        sys.exit(f"ERROR: targets not in master: {sorted(miss)}; nothing written")
    for eid, (old, new) in RENAME.items():
        for r in rows:
            if r[I["entity_id"]] == eid and r[I["entity_name"]] == old:
                r[I["entity_name"]] = new
                print(f"Renamed {eid}: {old!r} -> {new!r}")
    kh, krows, _ = data[KNOWN]
    for eid, (name, sector) in NEW.items():
        if eid not in have:
            v = {"entity_id": eid, "entity_name": name, "entity_type": "company", "sector": sector,
                 "status": "unknown", "notes": "Added 2026-12-23 when misfiled observations were moved here."}
            rows.append([v.get(c, "") for c in h])
            if not any(r[kh.index("entity_id")] == eid for r in krows):
                krows.append([v.get(c, "") for c in kh])
            print(f"New entity: {eid} ({name})")

    h, rows, _ = data[OBS]
    o, s, e = (h.index(c) for c in ("obs_id", "study_id", "entity_id"))
    newid, tally, left = {}, collections.Counter(), collections.defaultdict(set)
    for r in rows:
        k = (r[s], r[e])
        if k in move and r[o] not in KEEP_OBS:
            newid[r[o]] = (r[e], move[k][1])
            tally[k] += 1
            r[e] = move[k][1]
        left[r[s]].add(r[e])
    for k, n in sorted(tally.items()):
        print(f"  {k[0]}: {n:>2} {k[1]} -> {move[k][1] or '(none)'}")
    print(f"Observations moved: {sum(tally.values())} in {len({k[0] for k in tally})} studies")

    h, rows, _ = data[LINKS]
    n = 0
    for x in ("prediction", "outcome"):
        oi, ei = h.index(f"{x}_obs_id"), h.index(f"{x}_entity_id")
        for r in rows:
            if r[oi] in newid and r[ei] == newid[r[oi]][0]:
                r[ei] = newid[r[oi]][1]
                n += 1
    print(f"Prediction-outcome link cells updated: {n}")

    # study links: every touched study keeps a link only if an observation, or a correctly
    # named entry in its own entity list, still supports it.
    h, rows, _ = data[JOIN]
    ei, si = h.index("entity_id"), h.index("study_id")
    drop = {k for k in tally if k[1] not in left[k[0]]}
    kept = [r for r in rows if (r[si], r[ei]) not in drop]
    pairs = {(r[si], r[ei]) for r in kept}
    add = sorted({(k[0], move[k][1]) for k in tally if move[k][1]} - pairs)
    for st, en in add:
        r = [""] * len(h)
        r[ei], r[si] = en, st
        kept.append(r)
    print(f"Study links: {len(rows) - len(kept) + len(add)} wrong removed, {len(add)} right added")
    rows[:] = kept

    print("Rows before -> after: " + "; ".join(f"{n} {before[n]:,} -> {len(d[1]):,}" for n, d in data.items()))
    if not a.commit:
        print("DRY-RUN - no files written.")
        return
    if not tally:
        print("Already applied; nothing written.")
        return
    b = Path(a.backups).expanduser()
    b.mkdir(parents=True, exist_ok=True)
    stamp = f"{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for name, d in data.items():
        out, dst = dump(*d), arc / name
        if out == dst.read_bytes():
            continue
        shutil.copy2(dst, b / f"{name}.bak_entity_mislabels_v1_{stamp}")
        t = arc / f"{name}.tmp_entity_mislabels_v1"
        t.write_bytes(out)
        shutil.copymode(dst, t)
        os.replace(t, dst)
        print(f"Wrote {name}")
    print(f"Backups: {b}/*.bak_entity_mislabels_v1_{stamp}")


if __name__ == "__main__":
    main()
