#!/usr/local/bin/python3
# v6 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces generate_archive_stats_v5.py, which is kept unchanged.
"""generate_archive_stats_v6.py - the one place archive counts come from.

v5 (2027-01-01): the note says evidence scoring has run since December 2026. The counts are unchanged from v4.

v4 (2026-12-28): studies rated by the evidence rule (rationale starts "Evidence rule over") need 3 scored claims
for the "tight" count; all other studies still need 5. min_used() is shared with the integrity audit.

v3 (2026-12-25): the "tight" count follows Rule A v4 — the study mean leaves out -1 and 0,
needs at least 5 usable scores, and the threshold is 4.2 (the high cutoff). Key tight_mean42
replaces tight_mean35. Everything else is unchanged from v2.

v1 counted the DuckDB, so the published numbers were wrong whenever the masters had changed since the last rebuild.
v2 counts the _master_*.csv files themselves. The DuckDB is only compared, and any difference is printed as "rebuild due".
audit_master_integrity_v8.py imports counts() and fails if ARCHIVE_STATS.json or .md disagrees with the masters.

  (no option)   dry run: show old and new numbers      --commit   back up, then write ARCHIVE_STATS.md and .json
The embedding page count is the one number that is not in the masters; it comes from the wiki's embeddings.parquet.
"""
import argparse, collections, csv, datetime, json, shutil, sys
from pathlib import Path
csv.field_size_limit(10**9)
ROOT = Path(__file__).resolve().parent.parent
if not (ROOT / "_master_studies.csv").exists(): ROOT = ROOT / "aberdeen-group-archive"  # when run from ~/Archive/scripts
WIKI = Path.home() / "Repos/kastner-aberdeen-wiki"
SHAPE = {"studies": "_master_studies.csv", "observations": "_master_observations.csv", "entities": "_master_entities.csv", "technologies": "_master_technologies.csv",
         "lh_scores": "_master_prescience_scores.csv", "sh_scores": "_master_prescience_short_horizon.csv"}

EVIDENCE = "Evidence rule over "
def min_used(rationale):
    """How many usable scores a study needs before it gets a rating."""
    return 3 if (rationale or "").startswith(EVIDENCE) else 5

def counts(root):
    R = {}
    for k, f in SHAPE.items():
        with open(Path(root) / f, encoding="utf-8-sig", newline="") as h: R[k] = list(csv.DictReader(h))
    st = R["studies"]; years = [int(r["date"][:4]) for r in st if r["date"][:4].isdigit()]; enum = collections.Counter(r["prescience"] for r in st)
    obs = {r["obs_id"] for r in R["observations"]}; by = collections.defaultdict(list); scored = set()
    for r in R["lh_scores"]:
        try: v = float(r["prescience_score"])
        except ValueError: continue
        by[r["study_id"]].append(v)
        if r["obs_id"] in obs: scored.add(r["obs_id"])
    need = {r["study_id"]: min_used(r["prescience_rationale"]) for r in st}; ids = set(need); by = {s: v for s, v in by.items() if s in ids}
    return dict(studies=len(st), observations=len(R["observations"]), entities=len(R["entities"]), technologies=len(R["technologies"]),
        decades=len({y // 10 for y in years}), year_min=min(years), year_max=max(years), lh_scores=len(R["lh_scores"]), lh_obs_scored=len(scored),
        enum_high=enum["high"], enum_medium=enum["medium"], enum_low=enum["low"], enum_na=enum["not-applicable"],
        view_high_max4=sum(max(v) >= 4 for v in by.values()), tight_mean42=sum(len(u) >= need[s] and sum(u) / len(u) >= 4.2 for s, u in ((s, [x for x in v if x not in (-1.0, 0.0)]) for s, v in by.items())),
        sh_scores=len(R["sh_scores"]), sh_verdicts=sum(bool(r["prescience_3y_enum"] or r["prescience_5y_enum"]) for r in st))

ROWS = [("Corpus shape", [("Studies", "studies"), ("Observations", "observations"), ("Entity rows", "entities"), ("Technology rows", "technologies"), ("Decades covered", "decades")]),
    ("Long-horizon (holistic) prescience", [("Observation-level scores (`_master_prescience_scores.csv`)", "lh_scores"), ("Observations carrying a long-horizon score", "lh_obs_scored"),
        ("Verdict enum = high", "enum_high"), ("Verdict enum = medium", "enum_medium"), ("Verdict enum = low", "enum_low"), ("Verdict enum = not-applicable", "enum_na"),
        ("`prescience_max ≥ 4` (loose view, `v_studies_with_high_prescience`)", "view_high_max4"), ("`prescience_mean ≥ 4.2` (tight; 0 and -1 left out; at least 3 evidence-based scores, or 5 older ones)", "tight_mean42")]),
    ("Short-horizon prescience (3y / 5y)", [("Short-horizon observation scores (`_master_prescience_short_horizon.csv`)", "sh_scores"), ("Studies with rolled-up 3y/5y verdicts", "sh_verdicts")]),
    ("Wiki", [("Embedding index pages (bge-m3, 1024-dim)", "embed_pages")])]
NOTE = """
The **enum** is the mean verdict (the scorer makes the call; not hand-overridden). Studies whose
rationale starts "Evidence rule over" have been scored since December 2026 from searched, quoted
sources and need 3 scored claims. The others carry the older model scores and need 5.
The **loose view** flags studies with any single obs scored 4–5. The **tight** surface is
the strictest mean threshold. They measure different things — pick per your question.
"""
def cell(S, k):
    if S.get(k) is None: return "n/a"
    return f"{S[k]} ({S['year_min']}–{S['year_max']})" if k == "decades" else f"{S[k]:,}"
def table(S, title, rows): return [f"## {title}", "| Metric | Count |", "|---|---:|"] + [f"| {l} | {cell(S, k)} |" for l, k in rows]
def markdown(S, ts):
    out = ["# Archive Stats — canonical counts", "", "<!-- GENERATED by scripts/generate_archive_stats_v6.py from the _master_*.csv files.", "     DO NOT hand-edit. Do NOT copy these numbers into prose elsewhere —",
           "     link to this file instead. Regenerate after every masters change. -->", "", f"_Generated {ts} from the master CSVs. The embedding page count is from the wiki's last build._", ""]
    for t, rows in ROWS: out += table(S, t, rows) + ([NOTE] if t.startswith("Long") else [""])
    return "\n".join(out).rstrip() + "\n"
def mismatches(root):
    """Published numbers (.json and .md) that disagree with the masters. Used by the integrity checker, including on GitHub."""
    root = Path(root); S = counts(root); bad = []
    try: J = json.loads((root / "ARCHIVE_STATS.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e: J = {}; bad.append(("ARCHIVE_STATS.json", f"unreadable: {e}"))
    if J: bad += [(f"ARCHIVE_STATS.json {k}", f"published {J.get(k)}, masters {v}") for k, v in S.items() if J.get(k) != v]
    try: L = (root / "ARCHIVE_STATS.md").read_text(encoding="utf-8").splitlines()
    except OSError as e: return bad + [("ARCHIVE_STATS.md", f"unreadable: {e}")]
    return bad + [(f"ARCHIVE_STATS.md {k}", f"masters {cell(S, k)}; the table row is missing or different") for _, rows in ROWS for l, k in rows if k in S and f"| {l} | {cell(S, k)} |" not in L]
def duck(db):
    import duckdb
    c = duckdb.connect(str(db), read_only=True); one = lambda q: c.execute(q).fetchone()[0]; y = "CAST(pub_year AS INTEGER)"
    D = {k: one(f"SELECT COUNT(*) FROM {v}") for k, v in dict(studies="v_studies", observations="v_observations", entities="v_entities", technologies="v_technologies", lh_scores="v_prescience_raw",
        lh_obs_scored="v_observations_with_prescience", view_high_max4="v_studies_with_high_prescience", sh_scores="v_prescience_sh", sh_verdicts="v_studies_with_sh_verdicts").items()}
    D |= {k: one(f"SELECT COUNT(*) FROM v_studies WHERE study_prescience_enum='{v}'") for k, v in dict(enum_high="high", enum_medium="medium", enum_low="low", enum_na="not-applicable").items()}
    D |= dict(tight_mean42=one("SELECT COUNT(*) FROM v_studies WHERE prescience_mean >= 4.2"), decades=one(f"SELECT COUNT(DISTINCT {y}//10) FROM v_studies WHERE pub_year IS NOT NULL"),
              year_min=one(f"SELECT MIN({y}) FROM v_studies"), year_max=one(f"SELECT MAX({y}) FROM v_studies")); c.close(); return D
def main():
    p = argparse.ArgumentParser(); p.add_argument("--archive", default=str(ROOT)); p.add_argument("--db", default=str(WIKI / "db/kastner.duckdb")); p.add_argument("--commit", action="store_true"); a = p.parse_args()
    root = Path(a.archive).expanduser().resolve(); S = counts(root); old = json.loads((root / "ARCHIVE_STATS.json").read_text()) if (root / "ARCHIVE_STATS.json").exists() else {}
    try:
        import duckdb; S["embed_pages"] = duckdb.sql(f"SELECT COUNT(*) FROM read_parquet('{WIKI / 'data/embeddings.parquet'}')").fetchone()[0]
    except Exception as e: S["embed_pages"] = old.get("embed_pages"); print("embedding count kept from the last file:", e)
    for k, v in S.items(): print(f"  {k:16}{old.get(k)!s:>8} -> {v!s:>8}{'   CHANGED' if old.get(k) != v else ''}")
    try: d = {k: (v, S[k]) for k, v in duck(a.db).items() if v != S[k]}; print("DuckDB agrees with the masters" if not d else "DuckDB REBUILD DUE (database, masters): " + str(d))
    except Exception as e: print("DuckDB not compared:", e)
    if not a.commit: print("DRY RUN - nothing written"); return
    now = datetime.datetime.now(datetime.timezone.utc); b = root.parent / "Claude-Only/backups" / f"archive_stats_v6_{now:%Y%m%dT%H%M%SZ}"; b.mkdir(parents=True)
    for n in ("ARCHIVE_STATS.md", "ARCHIVE_STATS.json"):
        if (root / n).exists(): shutil.copy2(root / n, b / n)
    ts = f"{now:%Y-%m-%dT%H:%M:%SZ}"; (root / "ARCHIVE_STATS.md").write_text(markdown(S, ts), encoding="utf-8"); (root / "ARCHIVE_STATS.json").write_text(json.dumps({"generated_utc": ts, **S}, indent=2), encoding="utf-8")
    print("WROTE ARCHIVE_STATS.md and .json; backup", b); left = mismatches(root); print("still wrong:", left) if left else print("published numbers match the masters")
    sys.exit(bool(left))
if __name__ == "__main__": main()
