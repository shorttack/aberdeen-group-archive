#!/usr/local/bin/python3
# v4 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. It asks for audit_master_integrity_v8. Replaces apply_evidence_scores_v3.py, which is kept unchanged.
"""apply_evidence_scores_v4.py - put evidence-based scores into the masters.

v3: a placeholder rationale ("... Not yet scored.") is replaced, not kept as an earlier verdict.

Writes _master_studies.csv (prescience, prescience_rationale) and _master_prescience_scores.csv.
No column is added, removed or moved. The 3-year and 5-year scores are not touched.
Gaps-filled rule (approved 2026-12-28): GPT-6.2 Sol's score where it gave one, otherwise the
median of the three first-pass models; at least 3 scored claims; high >= 4.2, medium >= 3.0.

Claims: an existing score row is replaced, a missing one is appended. 0 = not enough evidence.
Other records in the same studies (facts, repeats, fragments) that carry an old 1-5 score:
  --other-rows retire   mark them prefiltered (-1), so only evidence-based scores count
  --other-rows keep     leave them as they are

Dry run by default. --commit backs up both masters to Claude-Only/backups, then writes.
--commit is refused while the archive has no audit_master_integrity_v8.py: v5 cannot read half points.
"""
import argparse, collections as K, csv, datetime as dt, io, os, shutil, sys
from pathlib import Path
from write_study_verdict_rule_a_v5 import dump, existing_note

HOME = Path.home() / "Archive"
ORDER = ("high", "medium", "low", "not-applicable")


def load(path):
    raw = path.read_bytes()
    eol = "\r\n" if raw.split(b"\n", 1)[0].endswith(b"\r") else "\n"
    header, *rows = csv.reader(io.StringIO(raw.decode("utf-8"), newline=""), strict=True)
    if dump(header, rows, eol) != raw:
        sys.exit(f"ERROR: a write would reformat unrelated rows in {path.name}; nothing written")
    return header, rows, eol, {n: i for i, n in enumerate(header)}


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--archive", default=str(HOME / "aberdeen-group-archive"))
    p.add_argument("--input", default=str(HOME / "Kastner_Only"))
    p.add_argument("--backups", default=str(HOME / "Claude-Only/backups"))
    p.add_argument("--other-rows", choices=("retire", "keep"), required=True)
    p.add_argument("--report", help="folder for the before-and-after lists")
    p.add_argument("--commit", action="store_true")
    a = p.parse_args()
    csv.field_size_limit(10**9)
    arc, inp = Path(a.archive).expanduser(), Path(a.input).expanduser()
    if a.commit and not (arc / "scripts/audit_master_integrity_v8.py").exists():
        sys.exit("ERROR: audit_master_integrity_v8.py is needed first; nothing written")
    claims, studies, notclaims = (read(inp / f"evidence_master_input_{n}_v2.csv") for n in ("claims", "studies", "not_claims"))
    new = {r["obs_id"]: r for r in claims}
    skip = {r["obs_id"]: r["reason"] for r in notclaims}
    rating = {r["study_id"]: r for r in studies}
    if len(new) != len(claims) or len(rating) != len(studies) or set(new) & set(skip):
        sys.exit("ERROR: repeated ids in the input; nothing written")
    with open(arc / "_master_observations.csv", newline="", encoding="utf-8-sig") as f:
        owner = {r["obs_id"]: r["study_id"] for r in csv.DictReader(f)}
    bad = [o for o, r in new.items() if owner.get(o) != r["study_id"] or r["study_id"] not in rating]
    if bad:
        sys.exit(f"ERROR: {len(bad)} claims do not match the observations master, e.g. {bad[0]}; nothing written")
    with open(arc / "_master_player_rebuttals.csv", newline="", encoding="utf-8-sig") as f:
        if {r["study_id"] for r in csv.DictReader(f)} & set(rating):
            sys.exit("ERROR: a study with a rebuttal on file is in the input; nothing written")

    # claim scores
    sp = arc / "_master_prescience_scores.csv"
    h, rows, eol, c = load(sp)
    n0, seen, tally, moved = len(rows), set(), K.Counter(), []
    before = K.Counter(r[c["prescience_score"]] for r in rows)
    for i, r in enumerate(rows):
        oid, old = r[c["obs_id"]], r[c["prescience_score"]]
        if oid in new:
            seen.add(oid)
            src = {**new[oid], "row_class": "scored"}
            rows[i] = [src[x] for x in h]
            tally["claim rows replaced"] += rows[i] != r
            moved.append({"obs_id": oid, "study_id": src["study_id"], "action": "replace", "score_before": old, "score_after": src["prescience_score"]})
        elif r[c["study_id"]] in rating and r[c["row_class"]] == "scored" and old not in ("", "0", "-1"):
            tally["other rows with an old 1-5 score"] += 1
            if a.other_rows == "retire":
                r = list(r)
                r[c["prescience_score"]], r[c["row_class"]] = "-1", "prefiltered"
                r[c["rationale"]] = (f"Not scored in the December 2026 evidence review: {skip.get(oid, 'not a forecast, judgment or advice')}. "
                                     f"Earlier score {old} by {r[c['model']]} retired.")
                r[c["scorer_version"]], r[c["source_pass"]] = "evidence_v1", "evidence_search_v1_prefilter"
                rows[i] = r
                tally["other rows retired"] += 1
                moved.append({"obs_id": oid, "study_id": r[c["study_id"]], "action": "retire", "score_before": old, "score_after": "-1"})
    for oid, src in new.items():
        if oid not in seen:
            rows.append([{**src, "row_class": "scored"}[x] for x in h])
            tally["claim rows added"] += 1
            moved.append({"obs_id": oid, "study_id": src["study_id"], "action": "add", "score_before": "", "score_after": src["prescience_score"]})
    if len({r[c["obs_id"]] for r in rows}) != len(rows):
        sys.exit("ERROR: repeated obs_id after the change; nothing written")
    after = K.Counter(r[c["prescience_score"]] for r in rows)
    usable = lambda t: sum(v for k, v in t.items() if k not in ("", "0", "-1"))

    # study ratings
    tp = arc / "_master_studies.csv"
    th, trows, teol, t = load(tp)
    dist0 = K.Counter(r[t["prescience"]] for r in trows)
    cross, hit, cells, listed = K.Counter(), 0, 0, []
    for r in trows:
        z = rating.get(r[t["study_id"]])
        if not z:
            continue
        hit += 1
        old_v, old_r = r[t["prescience"]], r[t["prescience_rationale"]]
        if old_r.startswith("Evidence rule over "):
            note = old_r.split("].", 1)[1].strip()
        else:
            managed, note = existing_note(old_r)
            if old_r.endswith("Not yet scored."):
                note = ""
            elif not managed:
                note = f"Replaces the earlier hand-written verdict '{old_v}'. Its reasoning: {old_r}" if old_r else ""
        new_r = (f"Evidence rule over {z['used']} scored of {z['claims']} claims (evidence_v1, searched sources; {z['scorer']}): "
                 f"mean={z['mean'] or 'n/a'} -> {z['rating']} [min 3 used, high>=4.2, medium>=3.0].{' ' + note if note else ''}")
        cross[old_v, z["rating"]] += 1
        for col, v in (("prescience", z["rating"]), ("prescience_rationale", new_r)):
            cells += r[t[col]] != v
            r[t[col]] = v
        listed.append({"study_id": r[t["study_id"]], "title": r[t["title"]], "date": r[t["date"]], "rating_before": old_v, "rating_after": z["rating"],
                       "changes": old_v != z["rating"], "mean": z["mean"], "claims_scored": z["used"], "rationale_before": old_r, "rationale_after": new_r})
    if hit != len(rating):
        sys.exit(f"ERROR: {len(rating) - hit} studies are not in the master; nothing written")
    dist1 = K.Counter(r[t["prescience"]] for r in trows)

    print(f"Mode: {'COMMIT' if a.commit else 'DRY RUN'}; other rows: {a.other_rows}")
    print(f"_master_studies.csv: rows {len(trows)} -> {len(trows)}; columns {len(th)}; studies {hit}; ratings that change {sum(v for (x, y), v in cross.items() if x != y)}; cells {cells}")
    for x in ORDER:
        print(f"  {x:>15} -> " + ", ".join(f"{y} {cross[x, y]}" for y in ORDER))
    print("  whole archive before:", {x: dist0[x] for x in ORDER}, "\n  whole archive after: ", {x: dist1[x] for x in ORDER})
    print(f"_master_prescience_scores.csv: rows {n0} -> {len(rows)}; columns {len(h)}; {dict(tally)}")
    print("  scores before:", dict(sorted(before.items())), "\n  scores after: ", dict(sorted(after.items())))
    print(f"  records with a score of 1 to 5: {usable(before)} -> {usable(after)}")
    if a.report:
        d = Path(a.report).expanduser()
        d.mkdir(parents=True, exist_ok=True)
        for name, x in ((f"dry_run_studies.csv", listed), (f"dry_run_scores_{a.other_rows}.csv", moved)):
            with open(d / name, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, x[0].keys(), quoting=csv.QUOTE_ALL)
                w.writeheader()
                w.writerows(x)
        print("Lists:", d)
    if not a.commit:
        print("DRY RUN - no master written.")
        return
    b = Path(a.backups).expanduser()
    b.mkdir(parents=True, exist_ok=True)
    ts = f"{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    out = [(sp, dump(h, rows, eol)), (tp, dump(th, trows, teol))]
    for path, _ in out:
        shutil.copy2(path, b / f"{path.name}.bak_evidence_v1_{ts}")
    for path, data in out:
        tmp = path.with_name(path.name + ".tmp_evidence_v1")
        tmp.write_bytes(data)
        shutil.copymode(path, tmp)
        os.replace(tmp, path)
        print(f"Wrote {path}; backup {b / (path.name + '.bak_evidence_v1_' + ts)}")


if __name__ == "__main__":
    main()
