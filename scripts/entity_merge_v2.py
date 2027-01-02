#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces entity_merge_v1.py, which is kept unchanged.
"""entity_merge_v2.py - fold duplicate company/person ids into one, for any alias map.

General form of hp_entity_merge_v1.py. Each --map is an alias-maps/ CSV; MERGE_INTO rows are folded into their
canonical_entity_id and KEEP_SEPARATE rows are never touched. Re-points observations, study links, prediction/outcome
links and the successor column, and removes the aliases from _known_entities.csv so an ingest cannot bring them back.

Safety stop: if a study's own data/entities.csv says an alias meant a differently named party, nothing is written
unless the word test in --names passes. Survivor fields listed in FIELDS are corrected from the merged records.
Scores and study packages are not touched. Dry-run by default; --commit backs up first.
"""
import argparse, csv, datetime as dt, glob, os, re, shutil, sys
from collections import Counter
from pathlib import Path
sys.dont_write_bytecode = True
from hp_entity_merge_v1 import load, dump, ENT, JOIN, OBS, LINKS, KNOWN
csv.field_size_limit(10**9)
# survivor values that belonged to another record or were left unresolved; replacements come from the merged records
FIELDS = {
    "ibm": dict(status="active", successor="", years_active="1911-present"),
    "digital-equipment-corporation": dict(years_active="1957-1998", successor="Compaq (1998); HP (2002)"),
    "oracle-corporation": dict(years_active="1977-present"),
    "microsoft": dict(years_active="1975-present"),
    "maxtor": dict(status="acquired"),
    "emc": dict(status="acquired", years_active="1979-2016"),
}
STOP = {"the", "inc", "corp", "corporation", "company", "co", "of", "and", "ltd", "international", "computer", "systems", "software"}
def words(s): return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--archive", default=str(Path.home() / "Archive/aberdeen-group-archive"))
    p.add_argument("--map", action="append", required=True)
    p.add_argument("--commit", action="store_true")
    a = p.parse_args(); arc = Path(a.archive); to, keep = {}, set()
    for m in a.map:
        with open(m, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["disposition"] == "MERGE_INTO": to[r["alias_entity_id"]] = r["canonical_entity_id"]
                else: keep.add(r["alias_entity_id"])
    if set(to) & (keep | set(to.values())): sys.exit("ERROR: an id is both merged and kept; nothing written")
    T = {n: load(arc / n) for n in (ENT, JOIN, OBS, LINKS, KNOWN)}
    eh, er, _ = T[ENT]; ei = eh.index("entity_id"); by = {r[ei]: r for r in er}
    gone = set(to) - set(by); print(f"Mode: {'COMMIT' if a.commit else 'DRY-RUN'}; aliases {len(to)}, not in masters {len(gone)}")
    if not set(to) - gone: print("Already applied; nothing written."); return
    if gone: sys.exit(f"ERROR: partial state: {sorted(gone)}; nothing written")
    if set(to.values()) - set(by): sys.exit(f"ERROR: survivor missing: {sorted(set(to.values()) - set(by))}")

    named = {}
    for f in glob.glob(str(arc / "**/data/entities.csv"), recursive=True):
        with open(f, encoding="utf-8-sig", newline="") as h:
            for r in csv.DictReader(h): named.setdefault((r.get("study_id") or Path(f).parent.parent.name, r.get("entity_id")), []).append(r.get("entity_name") or "")
    nm = eh.index("entity_name"); trouble, unseen, moved = [], Counter(), Counter()
    for n in (JOIN, OBS):
        h, rows, _ = T[n]; i, s = h.index("entity_id"), h.index("study_id")
        for r in rows:
            if r[i] in to:
                names = named.get((r[s], r[i])); good = words(by[to[r[i]]][nm]) | words(by[r[i]][nm])
                if not names: unseen[n] += 1
                elif not any(words(x) & good for x in names): trouble.append((n, r[s], r[i], names))
    print(f"Study-file name check: {len(trouble)} conflicts; no study-file entry for {dict(unseen)}")
    for t in trouble: print("  CONFLICT", *t)
    if trouble: sys.exit("ERROR: resolve the conflicts first; nothing written")

    en = eh.index("notes"); su = eh.index("successor")
    for r in er:
        if r[ei] in to and r[en].strip():
            k = by[to[r[ei]]]; k[en] = "\n---\n".join(x for x in (k[en].strip(), f"[merged from {r[ei]}] {r[en].strip()}") if x)
    for e, d in FIELDS.items():
        if e in to.values():
            for c, v in d.items():
                if by[e][eh.index(c)] != v: print(f"  {e}.{c}: {by[e][eh.index(c)]!r} -> {v!r}"); by[e][eh.index(c)] = v
    new_e = [r for r in er if r[ei] not in to]
    for r in new_e: r[su] = to.get(r[su], r[su])
    jh, jr, _ = T[JOIN]; ji, js = jh.index("entity_id"), jh.index("study_id")
    have = {(r[ji], r[js]) for r in jr if r[ji] not in to}; new_j, dup = [], 0
    for r in jr:
        if r[ji] in to:
            r[ji] = to[r[ji]]
            if (r[ji], r[js]) in have: dup += 1; continue
            have.add((r[ji], r[js]))
        new_j.append(r)
    oh, orows, _ = T[OBS]; oi = oh.index("entity_id")
    for r in orows:
        if r[oi] in to: r[oi] = to[r[oi]]; moved[r[oi]] += 1
    lh, lr, _ = T[LINKS]; nl = 0
    for r in lr:
        for c in (lh.index("prediction_entity_id"), lh.index("outcome_entity_id")):
            if r[c] in to: r[c] = to[r[c]]; nl += 1
    kh, kr, _ = T[KNOWN]; ki, ks = kh.index("entity_id"), kh.index("successor"); known = {r[ki] for r in kr}
    for r in kr:  # survivor absent from the known list: keep one alias row under the survivor's id
        if r[ki] in to and to[r[ki]] not in known: r[ki] = to[r[ki]]; known.add(r[ki]); print(f"  known list: entry kept as {r[ki]}")
    new_k = [r for r in kr if r[ki] not in to]
    for r in new_k: r[ks] = to.get(r[ks], r[ks])
    if len(new_e) != len(er) - len(to) or len(new_j) != len(jr) - dup: sys.exit("ERROR: self-check failed; nothing written")
    print(f"Entities {len(er)} -> {len(new_e)}; study links {len(jr)} -> {len(new_j)} (duplicates dropped {dup}); "
          f"observations {len(orows)} -> {len(orows)}; link cells moved {nl}; known list {len(kr)} -> {len(new_k)}")
    for k, v in moved.most_common(): print(f"  {v:5} observations moved to {k}")
    if not a.commit: print("DRY-RUN - no files written."); return
    b = arc.parent / "Claude-Only/backups" / f"entity_merge_v2_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"; b.mkdir(parents=True)
    out = {ENT: new_e, JOIN: new_j, OBS: orows, LINKS: lr, KNOWN: new_k}
    for n, rows in out.items():
        shutil.copy2(arc / n, b / n); t = arc / (n + ".tmp_entity_merge"); t.write_bytes(dump(T[n][0], rows, T[n][2]))
        shutil.copymode(arc / n, t); os.replace(t, arc / n)
    print("COMMITTED; backups", b)
if __name__ == "__main__": main()
