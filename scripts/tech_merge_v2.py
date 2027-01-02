#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces tech_merge_v1.py, which is kept unchanged.
"""tech_merge_v2.py - fold duplicate technology ids into one, from an alias map.

Same rules as entity_merge_v1.py, for technologies: re-points observations, study links and prediction/outcome links,
and removes aliases from _known_technologies.csv. Also re-points technology vendor cells that hold a company id merged
by the entity maps. Stops if a study's own data/technologies.csv gave an alias an unrelated name.
Scores and study packages are not touched. Dry-run by default; --commit backs up first.
"""
import argparse, csv, datetime as dt, glob, os, re, shutil, sys
from collections import Counter
from pathlib import Path
sys.dont_write_bytecode = True
from hp_entity_merge_v1 import load, dump, OBS, LINKS
csv.field_size_limit(10**9)
TEC, JOIN, KNOWN = "_master_technologies.csv", "_master_tech_studies.csv", "_known_technologies.csv"
STOP = {"the", "and", "of", "for", "system", "systems", "software", "technology", "server", "data", "management"}
def words(s):
    w = set(re.findall(r"[a-z0-9]+", s.lower())); return w - STOP or w
def merges(path):
    with open(path, newline="", encoding="utf-8") as f: rows = list(csv.DictReader(f))
    k = "alias_tech_id" if "alias_tech_id" in rows[0] else "alias_entity_id"; c = k.replace("alias", "canonical")
    return {r[k]: r[c] for r in rows if r["disposition"] == "MERGE_INTO"}
def main():
    p = argparse.ArgumentParser()
    p.add_argument("--archive", default=str(Path.home() / "Archive/aberdeen-group-archive"))
    p.add_argument("--map", required=True); p.add_argument("--commit", action="store_true")
    a = p.parse_args(); arc = Path(a.archive); to = merges(a.map); ent = {}
    for m in glob.glob(str(arc / "alias-maps/entity_alias_map_*.csv")): ent.update(merges(m))
    for _ in range(4): ent = {k: ent.get(v, v) for k, v in ent.items()}
    T = {n: load(arc / n) for n in (TEC, JOIN, OBS, LINKS, KNOWN)}
    h, rows, _ = T[TEC]; ti, tn, tv, no = (h.index(x) for x in ("tech_id", "tech_name", "vendor", "notes")); by = {r[ti]: r for r in rows}
    gone = set(to) - set(by); print(f"Mode: {'COMMIT' if a.commit else 'DRY-RUN'}; aliases {len(to)}, not in masters {len(gone)}")
    if gone == set(to): print("Already applied; nothing written."); return
    if gone or set(to.values()) - set(by) or set(to) & set(to.values()): sys.exit("ERROR: bad map or partial state; nothing written")
    named = {}
    for f in glob.glob(str(arc / "**/data/technologies.csv"), recursive=True):
        with open(f, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh): named.setdefault((r.get("study_id") or Path(f).parent.parent.name, r.get("tech_id")), []).append(r.get("tech_name") or "")
    bad, unseen = set(), Counter()
    for n in (JOIN, OBS):
        hh, rr, _ = T[n]; i, s = hh.index("tech_id"), hh.index("study_id")
        for r in rr:
            if r[i] in to:
                nm = named.get((r[s], r[i]))
                if not nm: unseen[n] += 1
                elif not any(words(x) & words(by[r[i]][tn]) for x in nm): bad.add((r[i], by[r[i]][tn], r[s], nm[0]))
    print(f"Study-file name check: {len(bad)} conflicts; no study-file entry for {dict(unseen)}")
    for b in sorted(bad): print("  CONFLICT", *b, sep=" | ")
    if bad: sys.exit("ERROR: hold these ids first; nothing written")
    for r in rows:
        if r[ti] in to and r[no].strip():
            k = by[to[r[ti]]]; k[no] = "\n---\n".join(x for x in (k[no].strip(), f"[merged from {r[ti]}] {r[no].strip()}") if x)
    nv = 0
    new = [r for r in rows if r[ti] not in to]
    kh, kr, _ = T[KNOWN]; ki, kv = kh.index("tech_id"), kh.index("vendor"); known = {r[ki] for r in kr}
    for r in kr:
        if r[ki] in to and to[r[ki]] not in known: r[ki] = to[r[ki]]; known.add(r[ki])
    new_k = [r for r in kr if r[ki] not in to]
    for rr, c in ((new, tv), (new_k, kv)):
        for r in rr:
            if r[c] in ent: r[c] = ent[r[c]]; nv += 1
    jh, jr, _ = T[JOIN]; ji, js = jh.index("tech_id"), jh.index("study_id"); have = {(r[ji], r[js]) for r in jr if r[ji] not in to}; new_j = []
    for r in jr:
        if r[ji] in to:
            r[ji] = to[r[ji]]
            if (r[ji], r[js]) in have: continue
            have.add((r[ji], r[js]))
        new_j.append(r)
    oh, orows, _ = T[OBS]; oi = oh.index("tech_id"); mo = 0
    for r in orows:
        if r[oi] in to: r[oi] = to[r[oi]]; mo += 1
    lh, lr, _ = T[LINKS]; nl = 0
    for r in lr:
        for c in (lh.index("prediction_tech_id"), lh.index("outcome_tech_id")):
            if r[c] in to: r[c] = to[r[c]]; nl += 1
    if len(new) != len(rows) - len(to): sys.exit("ERROR: self-check failed; nothing written")
    print(f"Technologies {len(rows)} -> {len(new)}; study links {len(jr)} -> {len(new_j)}; observations {len(orows)} -> {len(orows)} "
          f"({mo} moved); link cells moved {nl}; vendor cells {nv}; known list {len(kr)} -> {len(new_k)}")
    if not a.commit: print("DRY-RUN - no files written."); return
    b = arc.parent / "Claude-Only/backups" / f"tech_merge_v2_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"; b.mkdir(parents=True)
    for n, rr in {TEC: new, JOIN: new_j, OBS: orows, LINKS: lr, KNOWN: new_k}.items():
        shutil.copy2(arc / n, b / n); t = arc / (n + ".tmp_tech_merge"); t.write_bytes(dump(T[n][0], rr, T[n][2]))
        shutil.copymode(arc / n, t); os.replace(t, arc / n)
    print("COMMITTED; backups", b)
if __name__ == "__main__": main()
