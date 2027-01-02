---
name: kastner-archive-pipeline
description: "Operating Pete Kastner's Aberdeen archive pipeline: modifying master CSVs, backfills, rebuilding the DuckDB + parquet layer, refreshing wiki markdown + embeddings, Pass C prescience scoring. Use for adding a column to a master, backfilling, correcting rows, rebuilding wiki/DuckDB, regenerating parquets/pages, refreshing scaffolding, re-embedding, fixing shape numbers, running Pass C, rolling up verdicts. Codifies the SH-aware Phase 1-6 chain via pipeline_canonical_v14.sh, shape-audit query, stale-embeddings gotcha, Pass C. v1.19: orchestrator v12; 762 studies carry evidence-based scores that Pass C must not touch (3 usable scores; others 5; cutoffs 4.2/3.0). v1.12 (2026-07-11): canonical Pass C promote is promote_pass_c_v7_to_master_v1.py (--input); study verdicts use write_study_verdict_rule_a_v7.py; two v7 traps documented (manifest needs full obs rows incl metric_value; --output is a resume-skip list). v1.11: orchestrator v3 pins the Python interpreter (Gotcha 14)."
metadata:
  author: pete-kastner
  version: '1.22'
---

# Kastner Archive Pipeline

> **Who runs this.** Since January 1, 2027, Claude runs the archive, working directly on Pete's Mac. This skill was first written for Perplexity. Where an older passage still says `pc bash -- '...'`, run the command itself; for `pc push` or `pc pull`, copy the file; "sandbox", "workspace" and "bridge" all mean this Mac. Work files go in `~/Archive/Claude-Only/work/`, backups in `~/Archive/Claude-Only/backups/`. `~/Archive/Perplexity_Only/` holds older material: read it, do not add to it. What needs Pete's approval has not changed.

## When to Use This Skill

Activate whenever the task involves modifying the master CSVs in Pete's Aberdeen archive and propagating those changes through to the live wiki. Specifically:

- "Add a column to `_master_studies.csv`" (or any master)
- "Backfill missing `<column>` values"
- "Correct these rows in the master"
- "Rebuild the DuckDB" / "Refresh the wiki" / "Regenerate the parquets"
- "Re-run Phase 1 + Phase 2"
- "Regenerate the wiki pages" / "Refresh the README" / "Re-embed the wiki"
- "Fix the archive shape numbers" / "`kw ask` is returning stale counts"
- Adding a generated study (memoir, methodology demo, theme overview) that needs to appear in `kw ask` results
- Anything that touches a CSV under `~/Desktop/Archive/aberdeen-group-archive/` (repo root — the 7 `_master_*.csv` files)

**Do not activate for**:
- One-time ingest of new study files (use `archival-ingest` skill instead)
- A fresh full wiki build from scratch (use `kastner-wiki-builder` skill instead)
- GitHub commit operations standalone (use `kastner-github` skill — this skill defers to that one for EOD shipping)

## The Three Locations (memorize this)

The single biggest source of confusion in this archive is that **three different directories look like wikis**. Only one is the live query target.

| # | Path on Mac (`scott`) | Role | Status |
|---|---|---|---|
| 1 | `~/Desktop/Archive/aberdeen-group-archive/` | **Source of truth (repo root).** The master CSVs live directly at repo root: `_master_studies.csv`, `_master_entities.csv`, `_master_technologies.csv`, `_master_observations.csv`, `_master_prescience_scores.csv`, `_master_prescience_short_horizon.csv`, `_master_prescience_sh_verdicts.csv`, plus supporting files. This IS the git working tree — edits are committed via `git commit && git push` at EOD. | **READ + WRITE here for masters edits** |
| 2 | `~/Repos/kastner-aberdeen-wiki/` | **Live working wiki.** Contains enriched parquets in `data/` and the live DuckDB at `db/kastner.duckdb`. This is what `kw ask` queries. Migrated here from `~/Desktop/kastner_wiki/` on 2026-06-01 to escape the iCloud Desktop trap. | **READ for verification; WRITTEN BY Phase 1+2** |
| 3 | `~/Desktop/kastner_wiki/` | **DELETED 2026-06-01.** Former live wiki location. | **DO NOT USE — does not exist.** |

There is also a fourth path that appears in old runbooks:

| # | Path | Role | Status |
|---|---|---|---|
| 4 | `~/Desktop/Archive/kastner_duckdb_build/` | Temp output dir from `build_duckdb_only_v3.py` | **DO NOT use for masters-edit rebuilds.** This script does NOT derive `pub_year` and produces unenriched parquets that break the live wiki if promoted. |

**Retired path (do not use — was retired 2026-06-24):**

| # | Path | Former role | Status |
|---|---|---|---|
| R | `~/Desktop/Archive/archive_masters/` | Former masters location (pre-2026-06-24) | **RETIRED.** Masters now live at repo root (row #1). Any script that still writes here is stale — patch to use `~/Desktop/Archive/aberdeen-group-archive/`. Old backup dirs `archive_masters/*.bak_*` may still exist locally as forensic history but are not read by any live pipeline phase. |

**Verification rule**: when running any `duckdb` sanity check after a rebuild, the path MUST be `~/Repos/kastner-aberdeen-wiki/db/kastner.duckdb`. Do NOT use the old `~/Desktop/kastner_wiki/` path — it was deleted on 2026-06-01 and any query against it will fail with `IO Error: Cannot open file`.

## Scripts (where they live)

Scripts on the Mac live in **`~/Desktop/Archive/scripts/`** with this layout (mirrors the archive repo at `shorttack/aberdeen-group-archive/scripts/` after the 2026-06-01 §11j cleanup):

- **`scripts/build/`** — the 6 canonical pipeline phase scripts + `_llm_helper_v6.py`. Run pipeline phases from here. Model names come from `scripts/local_models_v1.py`; run it to check they are installed.
- **`scripts/build/_legacy/`** — superseded pipeline versions (do not run).
- **`scripts/`** (flat root) — canonical one-off utilities at current versions (apply_*, extract_*, migrate_*, pre_filter_*, roll_up_*, route_*, run_prescience_*, etc.).
- **`scripts/_legacy/`** — superseded one-offs (do not run).

Forever-archive principle: nothing is deleted; legacy versions are visibility-segregated only.

| Script | Phase | What it does |
|---|---|---|
| `01_load_csvs_v5.py` | Phase 1 | **SH-AWARE.** Reads masters from `--archive`, derives enriched columns (`pub_year`, prescience rollups, occurrence counts, joins), loads `_master_prescience_short_horizon.csv` + `_master_prescience_sh_verdicts.csv`, writes 14 parquets to `<wiki>/build_workspace/` and logs to `build_manifest.json`. v5 (2026-12-28) needs 3 usable scores for evidence-rule studies, 5 for others. v4 (2026-12-25) leaves -1 and 0 out of `prescience_mean`, which is NULL under 5 usable scores. v3 (2026-06-30, v2.0 release) adds SH ingest; v2 (pre-SH) is `_legacy/`. |
| `02_build_data_layer_v5.py` | Phase 2 | Promotes parquets from `build_workspace/` to `<wiki>/data/`, creates `<wiki>/db/kastner.duckdb` with **32 views** including 5 new SH views (`v_prescience_sh`, `v_studies_with_sh_verdicts`, `v_prescience_sh_3y`, `v_prescience_sh_5y`, `v_prescience_sh_by_horizon`). v5 (2026-06-30) is SH-aware; v4 (2026-05-31 pre-SH) fixed the v3 decade-bucket bug (`//` integer division) and is at `_legacy/`. |
| `07_audit_masters_v2.py` | Phase 0 | **REGRESSION HARNESS.** Runs after Phase 2 as a gate. Compares live DuckDB against `Claude-Only/audit_masters_baseline.json`: entity/tech collision ratios, tech-congruence violators (grandfathered set), successor-bleed anti-patterns. Fails loudly if any regression detected. Read-only. |
| `03_generate_vault_v9.py` | Phase 3 | Writes wiki markdown pages under `<wiki>/wiki/`, with a model-written summary on tier-1 pages. v9 (2027-01-01) checks each draft by script and has it redrafted once if needed; `--cache FILE` lets a stopped run resume. After it, run `check_wiki_summaries_v1.py` and read what it flags. v8 (2026-12-30) puts the overall verdict in the page text. v7 (2026-12-28) follows the evidence rule and shows half points. v6 (2026-12-25) matches the Phase 1 v4 `prescience_mean`; v5 (2026-12-24) uses the wiki pick in `local_models_v1.py` for every page, rejects blank or cut-off text and removes citations that were not supplied. v1 to v4 produced blank summaries. About 8 hours for some 1,250 summaries. |
| `04_generate_indices_v9.py` | Phase 4 | Indices, Bases, Dataview queries. No model runs. Names both scoring methods. |
| `05_compute_embeddings_v5.py` | Phase 5 | Embeds pages with **bge-m3 (1024-dim)** via Ollama, only those whose text changed (hashes in `data/embeddings_hashes.json`); `--full` redoes all. Same six columns `kw_ask.py` reads: `(page_path, page_type, slug, title, vector, dim)`. Exits 1 if a page has no vector. v4 (qwen3-embedding) was rejected 2026-07-01. |
| `06_emit_scaffolding_v10.py` | Phase 6 | AGENTS.md, chat-starter, README. v10 (2027-01-01) adds the second search. v9 (2026-12-28) describes the evidence-based scores. v8 (2026-12-26) keeps the existing `.gitignore` and adds only missing required lines. v7 (2026-12-24) credits the prescience scores to `sonar-reasoning-pro`; v6 (2026-12-15): the generated .gitignore keeps `data/embeddings.parquet` and `data/_validated/` out of git. v2 (2026-07-01) is SH-aware — README lists both LH (Pass C, 8589 scored obs) and SH (17030 scores, 792 verdicts) with the dual-horizon architecture explained. Item #9 on WORKLIST (2026-07-08) proposes v3 that injects live DuckDB shape counts into the templates. |
| `pipeline_canonical_v14.sh` | Orchestrator | **CANONICAL ENTRY POINT.** Runs Phase 1→2→0→3→4→5→6 with `--commit`, `--only`, `--skip`, `--resume-from`; dry-run by default. v14 (2027-01-01) uses 03_v9. v13 (2027-01-01) used 07_v2 and `generate_archive_stats_v6.py`, and reads the Phase 0 baseline from `Claude-Only`. v12 (2027-01-01) used 04_v9, 06_v10 and `generate_archive_stats_v5.py`. v11 (2026-12-30) uses 03_v8. v10 (2026-12-28) uses 01_v5, 03_v8, 04_v8, 06_v9 and `generate_archive_stats_v4.py`. v9 (2026-12-26) used 06_v8; do not run v7 or v8, whose Phase 6 wipes the wiki `.gitignore`. v8 moved to 01_v4, 03_v6 and `generate_archive_stats_v3.py`; v7 checks the models before Phase 3; v5 switched the count step to `generate_archive_stats_v2.py`. Pins the Python interpreter (Gotcha 14) and writes nothing in a dry run (Gotcha 13). |
| `build_duckdb_only_v3.py` | (partial) | **AVOID for masters-edit rebuilds.** Loads tables only; does NOT derive `pub_year` or other enriched cols. |

**For a typical masters-edit refresh, only Phase 1 and Phase 2 need to run** to update the DuckDB. **But Phases 3-6 are NOT optional if `kw ask` results need to reflect the change** — the wiki markdown pages, scaffolding docs (README, AGENTS.md, chat-starter.md), and the bge-m3 embedding index are downstream of Phases 1+2 and will silently report stale numbers if not refreshed. See Workflow C below for the decision tree, and Gotcha 7 for the stale-embeddings failure mode that prompted version 1.1 of this skill.

**Preferred way to run the full chain**: use the canonical orchestrator, not hand-invoked python calls:

```bash
bash ~/Desktop/Archive/scripts/pipeline_canonical_v14.sh            # dry-run (prints plan, no writes)
bash ~/Desktop/Archive/scripts/pipeline_canonical_v14.sh --commit   # run all phases
bash ~/Desktop/Archive/scripts/pipeline_canonical_v14.sh --commit --only 1,2  # partial rebuild
```

The orchestrator locks the version chain (01_v5, 02_v5, 07_v1, 03_v8, 04_v8, 05_v5, 06_v9), runs Phase 0 as a regression gate between Phase 2 and Phase 3, tees each phase's stdout/stderr to `<archive>/logs/pipeline_<STAMP>/<phase>.log`, writes STATUS_OK / STATUS_FAIL sentinels, and fires a macOS notification on completion or failure. Hand-invoking individual phases (as the tables below show) is still supported for re-runs and debugging, but a full rebuild goes through the orchestrator.

## Workflow A: Adding a column to a master CSV

Use when Pete asks "add a `<colname>` column to `_master_<table>.csv`".

### Step 1: Confirm scope

Ask if not specified:
- Which master? (`_master_studies.csv`, `_master_entities.csv`, `_master_technologies.csv`, `_master_observations.csv`)
- Column name? Column type? (`int`, `varchar`, `date` — ISO `YYYY-MM-DD` string)
- Default value? (empty string, `NULL`, `0`, a computed value, etc.)
- Source: is the column derived from existing data, populated from an external file, or hand-filled by Pete?

### Step 2: Write the column-add script

Path: `~/Archive/Claude-Only/work/add_<colname>_to_<table>_v1.py`

Pattern (mandatory):
```python
import csv, shutil, datetime, sys
from pathlib import Path

ARCHIVE = Path.home() / "Desktop/Archive/aberdeen-group-archive"  # v1.8: repo root, not the retired archive_masters/
MASTER  = ARCHIVE / "_master_<table>.csv"
COL     = "<colname>"
DEFAULT = ""  # or whatever

commit = "--commit" in sys.argv

# read
with open(MASTER, newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    rows   = list(reader)

if COL in header:
    sys.exit(f"Column '{COL}' already exists. Aborting.")

# backup before any write
ts = datetime.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
bak = MASTER.with_suffix(f".csv.bak_add_{COL}_{ts}")
shutil.copy2(MASTER, bak)
print(f"Backup: {bak}")

# add column
header.append(COL)
for r in rows:
    r.append(DEFAULT)

print(f"Mode: {'COMMIT' if commit else 'DRY-RUN'}")
print(f"Rows: {len(rows)}, cols: {len(header)-1} -> {len(header)}")

if commit:
    with open(MASTER, "w", newline="") as f:
        w = csv.writer(f, quoting=csv.QUOTE_ALL)  # mandatory per §16.5
        w.writerow(header)
        w.writerows(rows)
    print(f"Wrote: {MASTER}")
else:
    print("DRY-RUN only — pass --commit to write.")
```

**Mandatory invariants** (do not skip):
- `csv.QUOTE_ALL` on every write (Excel-touched CSVs are not trusted; we own format)
- Backup before write, timestamp in UTC, suffix `.bak_<reason>_<utc-stamp>`
- Dry-run is default; `--commit` is opt-in
- Row count preserved (`len(rows)` before == after); print both
- Column count delta = +1 (print before/after)

### Step 3: Ship the script to Pete

Per `kastner-github` skill protocol:
1. Save to `~/Archive/Claude-Only/work/add_<colname>_to_<table>_v1.py`
2. Commit to `shorttack/aberdeen-group-archive/scripts/add_<colname>_to_<table>_v1.py` via `gh api PUT` (sandbox)
3. Tell Pete to `git pull` and `cp scripts/add_<colname>_to_<table>_v1.py ~/Desktop/Archive/scripts/`
4. Pete runs `python3 ~/Desktop/Archive/scripts/add_<colname>_to_<table>_v1.py` (dry-run) → paste output → `--commit` after agent approves

### Step 4: Rebuild the live data layer

After Pete confirms the masters edit committed, run **Phase 1 + Phase 2**:

```bash
python3 ~/Desktop/Archive/scripts/build/01_load_csvs_v5.py \
  --archive ~/Desktop/Archive/aberdeen-group-archive \
  --wiki ~/Repos/kastner-aberdeen-wiki

python3 ~/Desktop/Archive/scripts/build/02_build_data_layer_v5.py \
  --wiki ~/Repos/kastner-aberdeen-wiki
```

Look for:
- Phase 1: `loaded _master_<table>.csv: N rows, M cols` — confirm `M` is +1 from previous run
- Phase 2: `[view] v_<table>: N rows` — confirm row count unchanged

### Step 5: Verify

```bash
duckdb ~/Repos/kastner-aberdeen-wiki/db/kastner.duckdb -c \
  "SELECT '<colname>' AS col, COUNT(*) AS total, COUNT(<colname>) AS non_null, \
   COUNT(*) - COUNT(<colname>) AS null_count FROM v_<table>;"
```

Sanity: `total` matches expected row count for the table, `non_null` reflects what was actually populated. If the column is meant to be filled later, `null_count` should equal `total`.

### Step 6: If the column needs Phase 1 derivation logic

If the new column is meant to be **derived** (e.g., `pub_year` from filename + date string), the column add in Step 2 is just the storage. You also need to:
1. Patch `01_load_csvs_v5.py` to compute the value during Phase 1
2. Ship the patched script via the same protocol (next version number)
3. Re-run Phase 1+2

**Defer this to a separate backlog item** if the derivation logic is non-trivial — first ship the empty column, then a backfill script (Workflow B), then optionally fold the logic into Phase 1.

## Workflow D: Targeted incremental refresh (small study batches — AVOID the 6.5h overnight)

**Established 2026-07-14** while ingesting six synthetic `2026-kastner-*` studies. This is the fast path when you add a **handful of studies** (not a corpus-wide change) and need `kw ask` to see them **tonight**, without the ~6.5h tier-1 LLM Phase 3 run over all ~1500 studies.

### The key facts learned (why a full Phase 3 is usually overkill)

1. **Phase 3 (`03_generate_vault_v9.py`) has NO skip-existing logic** unless `--cache FILE` names a file of finished summaries. Every run re-emits every page of the selected `--only-type`. The cheap part is the markdown scaffold; the **expensive** part is the tier-1 LLM enrichment, gated per-row by `local_do_llm = do_llm and (sid in high_psc_studies)`.
2. **Tier-1 = `prescience_max >= 4`** (max *observation* prescience score, NOT the study enum). Freshly-scored synthetic studies with any obs at 4-5 therefore qualify as tier-1 and WILL get LLM-enriched.
3. **`--limit-llm N` caps TOTAL LLM calls but does not target specific studies.** Because studies iterate in frame order and new `2026-kastner-*` studies sort last, a bare `--limit-llm 6` burns the budget on the first 6 tier-1 studies alphabetically — NOT the new ones. Same ordering trap as Pass C's `--limit`. Do not rely on `--limit-llm` to scope to new studies.
4. **The emitters are self-contained.** `emit_study(row, study_obs, wiki, tier1, do_llm)` reads only from the parquets Phase 1 wrote (`<wiki>/data/studies.parquet`, `observations.parquet`) and writes one page to `<wiki>/wiki/studies/study-<slug>.md`. Nothing else is touched. So you can import `emit_study` and drive it over a filtered study set — identical page shape as a full run, no forked logic.
5. **Phase 5 (`05_compute_embeddings_v5.py`) re-embeds only changed pages**; a full run is ~15 min on the M4 Pro. The 6.5h cost was ALWAYS Phase 3's LLM, never Phase 5.
6. **Phase 4 (indices) and Phase 6 (scaffolding) are fast** (no or minimal LLM) and safe to run in full every time.

### The canonical script: `refresh_wiki_pages_for_studies_v5.py`

Lives at `scripts/refresh_wiki_pages_for_studies_v5.py` (archive repo). It imports the canonical `emit_study` from `03_generate_vault_v8.py`, loads the parquets, subsets to the study_ids you name, computes the tier-1 set EXACTLY as a full Phase 3 does (`prescience_max >= 4`), and calls `emit_study` with `do_llm=True` for each — writing ONLY those pages.

```bash
# Phase 3 (targeted) — regenerate only the named study pages, tier-1 LLM on
python3 ~/Desktop/Archive/scripts/refresh_wiki_pages_for_studies_v5.py \
  --wiki ~/Repos/kastner-aberdeen-wiki \
  --study-ids <sid1>,<sid2>,<sid3>          # comma list, no spaces
# add --skip-llm for a structural dry check (scaffold only, no LLM)

# Phase 4 — indices (fast)
python3 ~/Desktop/Archive/scripts/build/04_generate_indices_v9.py --wiki ~/Repos/kastner-aberdeen-wiki

# Phase 5 — re-embed (full, bge-m3, ~15 min; needs ollama serving bge-m3)
caffeinate -i python3 ~/Desktop/Archive/scripts/build/05_compute_embeddings_v5.py --wiki ~/Repos/kastner-aberdeen-wiki

# Phase 6 — scaffolding (README/AGENTS/chat-starter counts)
python3 ~/Desktop/Archive/scripts/build/06_emit_scaffolding_v10.py --wiki ~/Repos/kastner-aberdeen-wiki
```

**Prereq (CRITICAL ordering — learned the hard way 2026-07-14):** Phase 1+2 must run **AFTER Pass C promote + Rule A verdicts**, not merely after the masters merge. The targeted refresh's tier-1 gate reads `prescience_max` from `studies.parquet`. If you rebuilt the parquets right after the merge but before promoting scores, `prescience_max` is still NULL and `study_prescience_enum` is `[DEFERRED]` — so **every new study emits as tier-2 with NO LLM enrichment** (pages written, but only scaffold + obs tables, no analytical narrative). The symptom is `[tier-2] -> None` for studies you know are high/medium. Fix: re-run `pipeline_canonical_v14.sh --commit --only 1,2` so the parquets pick up the promoted scores + verdicts, confirm `prescience_max` is non-NULL (4-5) for the new studies, THEN run the targeted Phase 3. Correct sequence for a new-study batch: **merge masters → Phase 1+2 → Pass C score+promote+verdicts → Phase 1+2 AGAIN → targeted Phase 3 → Phase 4/5/6.** The second Phase 1+2 is non-optional.

**Smoke test after:** `kw ask` a question that only the new studies can answer; confirm they're retrieved.

### When to use Workflow D vs. the full canonical run

| Situation | Path |
|---|---|
| Added ≤ ~20 studies; need `kw ask` recall tonight | **Workflow D** (targeted Phase 3 + full 4/5/6) — minutes, not hours |
| Corpus-wide change (new column affecting all pages, re-scored whole archive, version bump) | Full `pipeline_canonical_v14.sh --commit` (the 6.5h overnight is correct here). If only facts or scores changed, not the summaries: Phases 1 and 2, then `scripts/refresh_wiki_pages_v7.py --scratch EMPTY_FOLDER --commit` (archive repo), then Phases 4, 5 and 6 |
| Only need SQL/DuckDB to see the change (not `kw ask`) | Phase 1+2 only — skip 3-6 entirely |

The rule of thumb from the decision tree still holds — but Workflow D means "pages + embeddings need refreshing for a SMALL set" no longer implies an overnight. Reserve the full Phase 3 for changes that actually touch most pages.

## Workflow C decision tree (which phases to run)

Before committing to a rebuild, decide what changed and what needs refreshing. **Always run the shape audit (below) before AND after** so the delta is visible.

| What changed | Phase 1+2 | Phase 3 (pages) | Phase 4 (indices) | Phase 5 (embed) | Phase 6 (scaffolding) |
|---|:---:|:---:|:---:|:---:|:---:|
| Added a column to a master | ✓ | — | — | — | — |
| Backfilled values in an existing column (no new rows) | ✓ | — | — | — | — |
| Backfill exposed in `kw ask` (e.g., pub_year affects decade pages) | ✓ | ✓ | ✓ | ✓ | ✓ |
| Added rows to a master (new study, new entity, new tech) | ✓ | ✓ | ✓ | ✓ | ✓ |
| Edited an individual wiki page by hand | — | — | — | ✓ | — |
| README / AGENTS.md / chat-starter.md show stale counts | — | — | — | — | ✓ |
| Added a generated study (memoir, methodology demo, theme overview) | — | ✓ | ✓ | ✓ | — |
| Full wiki refresh after version bump | ✓ | ✓ | ✓ | ✓ | ✓ |

**Rule of thumb**: if the answer to "would `kw ask` give a different answer after this change?" is yes, you need Phase 5 (re-embed). If the answer to "would the README count change?" is yes, you need Phase 6. If you don't know, run all six.

## Shape audit (mandatory before and after every rebuild)

The canonical archive-shape query — paste the output into every EOD decisions log entry. Any future `kw ask` answer that quotes different numbers is provably stale.

```bash
duckdb ~/Repos/kastner-aberdeen-wiki/db/kastner.duckdb -c "
SELECT 
  (SELECT COUNT(*) FROM v_studies) AS studies,
  (SELECT COUNT(*) FROM v_observations) AS observations,
  (SELECT COUNT(*) FROM v_entities) AS entities,
  (SELECT COUNT(*) FROM v_technologies) AS technologies,
  (SELECT COUNT(*) FROM v_studies WHERE pub_year IS NOT NULL) AS studies_with_pub_year,
  (SELECT COUNT(DISTINCT (CAST(pub_year AS INTEGER)//10)*10) FROM v_studies WHERE pub_year IS NOT NULL) AS decades_covered,
  (SELECT COUNT(*) FROM v_studies_with_high_prescience) AS high_prescience_studies;
"
```

Expected baseline as of 2026-07-08 (post-v2.0 SH release + SAP-unblock cleanse):
- studies: 1504
- observations: 24842
- entities: 3288 (post-cleanse; was 3293 pre-cleanse)
- technologies: 4368 (post-cleanse; was 4376 pre-cleanse)
- studies_with_pub_year: 1504
- decades_covered: 6 (1970s–2020s; use integer-division `//`, the DOUBLE-arithmetic bug produces 38)
- high_prescience_studies: 876 (`v_studies_with_high_prescience` = `prescience_max ≥ 4`; not the study rating). Ratings since 2026-12-28: high 246, medium 467, low 36, not-applicable 812; `ARCHIVE_STATS.md` has current counts

**Extended shape audit (v2.0 SH-aware — paste both blocks into the EOD `_decisions_log.md`):**

```bash
duckdb ~/Repos/kastner-aberdeen-wiki/db/kastner.duckdb -c "
SELECT
  (SELECT COUNT(*) FROM v_prescience_sh) AS sh_scores,
  (SELECT COUNT(*) FROM v_studies_with_sh_verdicts) AS sh_verdicts;
"
```

Expected SH baseline (2026-07-08): sh_scores=17030, sh_verdicts=792 (3y: 522H/264M/4L/1na/1pend; 5y: 518H/268M/4L/1na/1pend).

Prior baselines for regression comparison:
- 2026-06-13 (post-v1.6.1 + Pass B, pre-SH): 1452 / 23926 / 3276 / 4361 / 125-high; no SH views yet
- 2026-05-27 (post-v6+v6.1, pre-v1.6): 1434 / 23605 / 3207 / 4312 / 109-high

If any of these numbers differ wildly from prior session's audit, something is wrong. If the audit matches but `kw ask` returns different numbers, the embeddings are stale (run Phase 5).

## Workflow B: Row-level data backfill or correction

Use when Pete asks "fill missing `<col>` values" or "correct these rows" — the canonical example being the 2026-05-27 pub_year backfill.

### Step 1: Diagnose

Confirm in the live DuckDB before touching anything:
```bash
duckdb ~/Repos/kastner-aberdeen-wiki/db/kastner.duckdb -c \
  "SELECT COUNT(*) AS total, \
          COUNT(<col>) AS populated, \
          COUNT(*) - COUNT(<col>) AS missing \
   FROM v_<table>;"
```

Also check the master directly (the live view might be a derivation; the master is truth):
```bash
duckdb -c "SELECT COUNT(*), COUNT(<col>) FROM read_csv_auto('~/Desktop/Archive/aberdeen-group-archive/_master_<table>.csv');"
```

If the counts disagree, the column is derived in Phase 1 — fix the masters, the derivation will catch up.

### Step 2: Extract candidates

Build an extractor script (e.g., `extract_<col>_candidates_v1.py`) that produces a candidates CSV:
- Columns: `<row_id>, current_value, proposed_value, source, confidence`
- `source` indicates extraction rule (filename pattern, raw-text grep, hand-fill, etc.)
- `confidence` lets Pete sort review by trust level

Save to `~/Archive/Claude-Only/work/<col>_candidates_v1.csv`. Bump version on every iteration.

### Step 3: Pete reviews

Pete typically opens the candidates CSV in Numbers, hand-edits, and returns a vN file. Read it back with `numbers-parser` if needed.

### Step 4: Apply

Write `apply_<col>_v<N>.py` following the same invariants as Workflow A Step 2 (backup, QUOTE_ALL, dry-run default, row-parity check). Apply to the master, not the parquet:

```python
MASTER = Path.home() / "Desktop/Archive/aberdeen-group-archive/_master_<table>.csv"  # v1.8: repo root
CANDIDATES = "/path/to/<col>_candidates_v<N>.csv"
```

Audit trail: write `pub_year_apply_v<N>_applied.txt` listing every change with old → new values.

### Step 5: Rebuild + verify

Same Phase 1 + Phase 2 sequence as Workflow A Step 4. Verify the missing-count is now zero (or whatever the target was).

If a sanity range applies (e.g., dates must be in [1970, 2026]), run a range query too:
```bash
duckdb ~/Repos/kastner-aberdeen-wiki/db/kastner.duckdb -c \
  "SELECT <col>, COUNT(*) FROM v_<table> \
   WHERE <col> < <min> OR <col> > <max> GROUP BY <col>;"
```
Expected: zero rows.

**Then consult the Workflow C decision tree** — does the backfill affect anything `kw ask` retrieves or anything the README counts? If yes, run Phases 3-6 as well. The pub_year backfill on 2026-05-27 SKIPPED this step and as a result `kw ask` still quotes pre-v6 study counts hours later — the canonical example of why Workflow C exists.

## Workflow C: Refreshing wiki content + embeddings from updated DuckDB

Use when Phase 1+2 have already run (DuckDB is current) but `kw ask`, README, AGENTS.md, chat-starter, decade pages, or individual study/entity/tech pages still reflect the old state.

### Step 1: Confirm scope

Run the shape audit (above). Then ask:
- Did the masters change in a way that affects page content (new rows, changed pub_year, new prescience scores)?
- Did the masters change in a way that affects archive-level counts (README/AGENTS.md/chat-starter)?
- Are there hand-authored pages that need to appear in retrieval (e.g., a new methodology-demo study with zero observations)?

### Step 2: Run the affected phases

In order. Each is independently re-runnable.

```bash
# Preferred: use the orchestrator to run all downstream phases in order
bash ~/Desktop/Archive/scripts/pipeline_canonical_v14.sh --commit --only 3,4,5,6

# Or hand-invoke individual phases (canonical versions locked as of 2026-07-08 v1.8):

# Phase 3 — regenerate wiki/*.md pages (study, entity, tech, decade, theme, collection)
python3 ~/Desktop/Archive/scripts/build/03_generate_vault_v9.py --wiki ~/Repos/kastner-aberdeen-wiki

# Phase 4 — indices, Dataview, Bases
python3 ~/Desktop/Archive/scripts/build/04_generate_indices_v9.py --wiki ~/Repos/kastner-aberdeen-wiki

# Phase 5 — re-embed (bge-m3 1024-dim via Ollama; `ollama pull bge-m3` ~1.2 GB)
python3 ~/Desktop/Archive/scripts/build/05_compute_embeddings_v5.py --wiki ~/Repos/kastner-aberdeen-wiki

# Phase 6 — README, AGENTS.md, chat-starter.md (scaffolding — SH-aware)
python3 ~/Desktop/Archive/scripts/build/06_emit_scaffolding_v10.py --wiki ~/Repos/kastner-aberdeen-wiki
```

**Time budget**:
- Phase 3: ~30 sec for stub pages only; **~6h34m (394 min) for full tier-1 LLM regeneration on the 1,504-study v2.0 corpus** — measured 2026-07-08 from `pipeline_20260708T163120Z` (Phase 0 audit done 12:31:22 → Phase 3 done 19:05:13 = 6h 33m 51s; 876 tier-1 study pages + 200 entities + 150 techs, 10,457 pages total). The prior "~3h / 180 min" figure was measured 2026-05-31 on the pre-SH corpus and is retired — injecting SH sections into 792 gradeable study pages roughly doubled the tier-1 LLM workload. Plan unattended runs around ~6.5h; tee + caffeinate are mandatory. Consult `kastner-wiki-builder` skill §8 for tier-1 details.
- Phase 4: <30 sec
- Phase 5: **~15 min for re-embed of ~10,862 pages (v2.0 corpus, bge-m3 1024-dim)**. Rate scales roughly linearly with page count.
- Phase 6: <30 sec
- Phase 0 (audit): <10 sec

### Step 3: Validate `kw ask` reflects the change

Ask the same question that exposed stale numbers (e.g., "what is the shape of the Kastner archive") and confirm the response now matches the shape audit. If not, Phase 5 didn't re-embed the changed pages.

### Step 4: For hand-authored generated studies

If adding a new wiki page that isn't derived from the masters (e.g., a methodology explainer study with `observation_count = 0`):
1. Hand-author the markdown at `~/Repos/kastner-aberdeen-wiki/wiki/studies/<slug>.md` with frontmatter matching `kastner-wiki-builder` skill §9 conventions
2. Skip Phase 3 (would overwrite the hand-authored page) UNLESS the page is also represented in the masters
3. Run Phase 5 (re-embed) so `kw ask` can retrieve it
4. Optionally Phase 4 if it should appear in indices
5. Add an entry to `_master_studies.csv` if it should appear in `v_studies` counts — but flag it with a `synthetic: true` field or similar so it's distinguishable from ingested studies

### Step 5: iCloud trap (HISTORICAL — obsolete since 2026-06-01)

**Status: not an active risk.** The live wiki was migrated from `~/Desktop/kastner_wiki/` to `~/Repos/kastner-aberdeen-wiki/` on 2026-06-01 specifically to escape iCloud Drive's "Desktop & Documents" sync. `~/Repos/` is not iCloud-synced.

The historical failure mode: iCloud would rename mid-flight files written by Phase 5 to `... 2.md` and corrupt the working tree. This cost a full Phase 5 run in pre-migration days.

Keep this section as archaeology. If Pete ever moves the wiki back under `~/Desktop/`, this risk reactivates. Detailed history in `kastner-github` skill under "The iCloud Desktop trap".

## The pipeline gotchas (lessons earned the hard way)

### Gotcha 1: build_duckdb_only_v3.py is not Phase 1

This script loads CSVs into a fresh DuckDB but **does not run derivation logic**. It produces parquets at `~/Desktop/Archive/kastner_duckdb_build/data/` that **lack** `pub_year`, prescience rollups, and occurrence counts. **Never promote these parquets to `~/Repos/kastner-aberdeen-wiki/data/`.** The wiki will break.

**Rule**: after any masters edit, the correct rebuild is `01_load_csvs_v5.py` → `02_build_data_layer_v5.py` (or `pipeline_canonical_v14.sh --commit --only 1,2`). Not `build_duckdb_only_v3.py`.

### Gotcha 2: The wiki path migrated 2026-06-01 — old `~/Desktop/` path is dead

Until 2026-06-01 the live wiki lived at `~/Desktop/kastner_wiki/`. On that date it was migrated to `~/Repos/kastner-aberdeen-wiki/` to escape iCloud Desktop sync corruption, and the Desktop copy was deleted. Any command that still references `~/Desktop/kastner_wiki/` will fail with `IO Error: Cannot open file`.

**Rule**: every `duckdb` query, every `--wiki` argument, every Phase 1-6 invocation uses `~/Repos/kastner-aberdeen-wiki/`. Always. The repo at `~/Repos/kastner-aberdeen-wiki/` is BOTH the live working wiki AND the GitHub clone — Phase 2 writes the DuckDB there, and `git push` ships releases from the same tree.

### Gotcha 3: The `v_*` views read from absolute paths

Phase 2 creates views like:
```sql
CREATE VIEW v_studies AS
  SELECT * FROM read_parquet('/Users/scott/Repos/kastner-aberdeen-wiki/data/studies.parquet');
```
The path inside the view is **hardcoded absolute**. If you copy `kastner.duckdb` to a different machine or directory, the views will return errors. The DB file alone is not portable; the `data/` directory must be at the path the views expect.

**Rule**: do not copy or move `kastner.duckdb` independently of `data/`. Always treat `<wiki>/db/kastner.duckdb` + `<wiki>/data/*.parquet` as a single atomic unit.

### Gotcha 4: The masters are truth, not the parquets

If a masters CSV says X and the parquet says Y after a rebuild, the parquet is wrong. Re-run Phase 1. The masters are the only thing committed to GitHub at row-level granularity; the parquets are derived artifacts.

**Rule**: edits go to `~/Desktop/Archive/aberdeen-group-archive/*.csv` (repo root, per v1.8 path migration). Never edit parquets directly. Never edit the DuckDB tables directly via `UPDATE` SQL.

### Gotcha 5: Backup paths and naming convention

Every masters edit produces a backup. Convention:
- `_master_<table>.csv.bak_<reason>_<utc-stamp>Z`
- `<utc-stamp>` = `YYYYMMDDTHHMMSS`
- Reason is short and slug-style: `add_year_observed`, `pub_year_v6`, `pub_year_v6_1`, etc.

These backups stay in `~/Desktop/Archive/aberdeen-group-archive/` alongside the live file (repo root). Backups are `.gitignore`d locally so they don't clutter `git status`, but if a backup MUST be preserved in version control, mirror it under `archive_masters_pre_<change>_<utc-stamp>Z/<filename>` in the same EOD batch commit (see `kastner-github` skill). The backup subdir name still uses `archive_masters_pre_*` for historical continuity even though the live masters no longer sit under `archive_masters/`.

### Gotcha 6: Versioning is mandatory

Per Pete's standing rule:
- Every script gets `_v1` from creation, bumped on every change
- Every candidates / audit CSV gets `_vN`
- Apply scripts get `apply_<col>_v<N>.py` matching the candidates version

Never overwrite a `_v1`. If you'd edit it, save as `_v2`.

### Gotcha 7: Stale embeddings silently lie

**Failure mode**: Phase 1+2 update the DuckDB views with the correct row counts. But the wiki markdown pages and the bge-m3 embedding index still encode the PRE-edit content. `kw ask` retrieves real pages (so the citations look authoritative), but the retrieved text contains old numbers. The LLM synthesizes a confident answer that is provably wrong against the live DuckDB.

**How this happened on 2026-05-27**: v6 + v6.1 pub_year backfill ran. Phase 1+2 rebuilt cleanly. `v_studies` correctly reported 1,434 studies, 23,605 observations. But the `wiki/README.md` (written at v1.4 build time) still claimed 933 studies. Embeddings still pointed at the v1.4 README. `kw ask "what is the shape of the Kastner archive"` returned "933 studies, 19,175 observations" with high confidence and three retrieval citations.

**Detection**: any time the shape-audit output disagrees with what `kw ask` says, the embeddings are stale. Build the habit of running the shape audit before AND after every session and pasting it into the decisions log entry.

**Resolution**: Workflow C. Phase 5 + Phase 6 minimum, ideally Phases 3-6 to also refresh the per-page counts that show up in study/entity/tech body text.

### Gotcha 8: Phase 6 scaffolding overwrites README and AGENTS.md

Phase 6 (`06_emit_scaffolding_v10.py`) regenerates `README.md`, `AGENTS.md`, and `chat-starter.md` **from templates**. Any hand-edits to those files between builds are lost.

**Mitigations**:
- If you need a hand-authored note in those docs, put it in a section the template preserves (consult `kastner-wiki-builder` skill §5 Phase 6 for template structure)
- Or store the hand-authored content in a separate file (`wiki/_notes/<topic>.md`) and reference it from the templated docs

**Rule**: assume `README.md`, `AGENTS.md`, `chat-starter.md` are regenerated artifacts, not hand-edited docs.

### Gotcha 10: Phase 1 PRESERVES the authored prescience enum — it does NOT recompute from observation mean

**Failure mode (mine, 2026-06-13 §11v cont 2)**: I told Pete that if he authored `prescience=high` in `_master_studies.csv` but the underlying observation scores averaged below 3.5, Phase 1 would "overwrite" his authored verdict with the math-derived value. **This is wrong.** Phase 1 reads the `prescience` column from `_master_studies.csv` and passes it through as `study_prescience_enum` in `v_studies`. The `prescience_mean` / `prescience_max` / `prescience_obs_count` columns are computed *alongside* it, not in place of it.

**Canonical proof (2026-06-13)**: Plaza DECtp transcript — authored `prescience=high` with a player-rebuttal rationale; underlying 26 scored observations averaged 0.46. After Phase 1+2 rebuild, `v_studies_with_high_prescience` increased by 2 rows (Plaza was one of them) and Plaza's `study_prescience_enum` was `high` with `prescience_mean` = 0.46 displayed alongside. The authored verdict survived.

**Architectural meaning**: this is what makes Path B (player rebuttal) work. The scorer's math is preserved in `prescience_mean` for transparency, but the human-authored verdict in `prescience` is what drives `v_studies_with_high_prescience` and `kw ask`. **Do not re-derive `prescience` from `prescience_mean` in Phase 1 logic** — that would break Path B and silently overwrite every rebuttal.

**Rule**: when explaining what Phase 1 does, the `prescience` column is **pass-through, not recomputed**. The math columns are additive context, not a replacement.

### Gotcha 11: v_studies column names — `study_prescience_enum`, not `prescience`

**Failure mode (2026-06-13 §11v cont 2)**: after Phase 1+2, ran `SELECT prescience FROM v_studies WHERE ...` and got `Binder Error: Referenced column "prescience" not found in FROM clause`. The `v_studies` view exposes the prescience metadata under **different column names** than the raw master CSV.

**Mapping**:

| Raw master (`_master_studies.csv`) column | `v_studies` view column |
|---|---|
| `prescience` (the authored enum: high/medium/low/not-applicable) | `study_prescience_enum` |
| `prescience_rationale` (the prose explanation) | `study_prescience_rationale` |
| `collection_type` / bucket type (memoir, video-transcript, dct, etc.) | **`type`** (NOT `collection_type` — see Gotcha 12) |
| — (computed from `_master_prescience_scores.csv`) | `prescience_mean` |
| — (computed) | `prescience_max` |
| — (computed) | `prescience_obs_count` |

**Rule**: when querying `v_studies` for prescience-related data, use `study_prescience_enum` and `study_prescience_rationale`. When reading the master CSV directly with `read_csv_auto`, use `prescience` and `prescience_rationale`. The view `v_studies_with_high_prescience` filters on `study_prescience_enum = 'high'` — that filter respects the authored verdict per Gotcha 10.

**Discovery query that works** (verifies all 5 transcript verdicts):
```sql
SELECT study_id, study_prescience_enum, prescience_mean, prescience_obs_count
FROM v_studies
WHERE study_id IN ('dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836',
                   'tandem-himalayan-airport-commercial-tpc-c-0b1c60', ...)
ORDER BY study_id;
```

### Gotcha 13: Orchestrator dry-run must not touch the filesystem

**Failure mode (2026-07-08 during v1→v2 orchestrator hardening)**: `pipeline_canonical_v1.sh` unconditionally ran `mkdir -p "$LOG_DIR"` and executed the BEFORE shape-audit (which `tee`s to `$LOG_DIR/shape_audit_BEFORE.txt`) in the preflight, **before** checking whether `--commit` was set. On any restricted volume, in CI, or under any sandboxed shell, the bare invocation `bash pipeline_canonical_v1.sh` printed `Operation not permitted` and tripped the `ERR` trap — which then tried to write `STATUS_FAIL` to the same unwritable directory. Even on Pete's Mac with normal permissions, every dry-run silently created empty log directories that accumulated indefinitely.

**Fix landed in v2 (2026-07-08)**: guard both the `mkdir` and the BEFORE shape-audit behind `if [ "$COMMIT" = "1" ]`. A dry-run is now genuinely read-only: it prints the phase plan, verifies canonical script existence on disk, and exits 0 with zero side effects.

**General rule for pipeline orchestrators, apply scripts, and any tool that supports dry-run**: dry-run means *read-only*. No `mkdir`, no `touch`, no log files, no state files, no journal appends. If a script has side effects even in dry-run mode, treat that as a bug of the same class as `apply --commit` being missing — users will invoke the dry-run repeatedly to explore, and each invocation must be safe.

Pre-flight for any dry-run-supporting script:
1. Every `mkdir -p`, `touch`, `>` redirect, `tee`, `git`, `python <writes>` must be inside `if commit` or gated by an equivalent flag
2. `trap ... ERR` blocks are not exempt — an error handler that writes STATUS_FAIL will crash if it fires in dry-run mode on a read-only volume
3. Test the dry-run on a read-only volume (or under `pc bash` for Pete's sandbox) before committing; a clean invocation must produce zero filesystem changes

### Gotcha 14: Never trust a bare `python3` — the pipeline must pin its interpreter

**Failure mode (2026-07-09, poolsofstoragewp-3a0151 repair)**: after a clean masters edit, `pipeline_canonical_v2.sh --commit --only 1,2` died in Phase 1 with `ImportError: Unable to find a usable engine; tried using: 'pyarrow', 'fastparquet'`. The masters were fine. The cause: the orchestrator (and the phase scripts' `#!/usr/bin/env python3` shebang) invoked a **bare `python3`**, which follows `$PATH`. On 2026-05-25 Homebrew had upgraded `/opt/homebrew/bin/python3` to 3.14 **without pyarrow**, and because Homebrew is first on `$PATH`, it silently shadowed the working python.org framework build at `/usr/local/bin/python3` — which had `pyarrow 24.0.0` + pandas + duckdb all along. Every future overnight run would have hit this.

**Diagnosis pattern**: when a phase fails on an *import* (not on data), the masters are almost certainly innocent. Check WHICH interpreter ran and what it can import:
```bash
for p in /usr/local/bin/python3 /opt/homebrew/bin/python3 $(command -v python3); do
  echo "== $p =="; "$p" -c 'import pandas,pyarrow,duckdb; print("OK")' 2>&1 | tail -1
done
```
The one printing `OK` is the interpreter the pipeline should use.

**Fix landed in `pipeline_canonical_v3.sh` (2026-07-09; carried forward in v4)**: the orchestrator now resolves `PYTHON_BIN` at startup by probing candidates (`/usr/local/bin/python3`, `/opt/homebrew/bin/python3`, `$(command -v python3)`, `/usr/bin/python3`) for the ability to `import pandas, pyarrow, duckdb`, uses the first that passes, prints it in the plan header (`Python: /usr/local/bin/python3`), and **fails preflight with an actionable message if none work** (both dry-run and commit — the probe is read-only, so Gotcha 13 dry-run-safety is preserved). Override explicitly with `PYTHON_BIN=/path/to/python3 bash pipeline_canonical_v14.sh ...`. All `run_phase` invocations call `"$PYTHON_BIN"`, not bare `python3`.

**General rule**: any orchestrator or long-running script in this archive that shells out to `python3` MUST pin the interpreter (resolve-and-verify at startup, or accept a `PYTHON_BIN` override). A bare `python3` is a latent trap — a `brew upgrade` months later can silently repoint it to an interpreter missing a compiled dep, and the failure surfaces as a confusing mid-phase ImportError, not as "wrong python". The phase scripts' own `#!/usr/bin/env python3` shebangs share this weakness; running them *through* the orchestrator (which pins the interpreter) is safer than invoking them directly. If you must hand-invoke a phase, prefix it: `/usr/local/bin/python3 03_generate_vault_v8.py ...`.

### Gotcha 12: v_studies bucket-type column is `type`, NOT `collection_type`

**Failure mode (2026-06-13 §11v cont 5)**: KW Console v1's `list_studies()` query selected `collection_type` from `v_studies`. First browse-by-type click crashed with `BinderException: Referenced column "collection_type" not found in FROM clause`. Pete's `DESCRIBE v_studies` output (pasted into the chat) showed the actual column is named **`type`**.

**Why this happens**: the master CSV may use `collection_type` as the column header (per the six Kastner collection types: video-transcript, memoir, employer-record, ai-response, technology-topic, dct), but Phase 2's view-creation SQL renames or aliases this to `type` in `v_studies`. Likely a legacy short-name from early pipeline versions.

**Authoritative column list for `v_studies` (verified 2026-06-13 via `DESCRIBE v_studies`)**:
```
study_id, title, author, date, type, subject_domain, methodology,
source_file, abstract, license, importance, importance_rationale,
relevance, relevance_rationale, study_prescience_enum,
study_prescience_rationale, pub_year, prescience_max, prescience_mean,
prescience_obs_count
```
(20 columns total.)

**Rule**: any code that queries `v_studies` for the bucket-type column uses `type`, not `collection_type`. When in doubt, run `DESCRIBE v_studies` first — never assume column names from the master CSV transfer unchanged.

**Companion check for the other views**: if downstream code browses `v_entities` or `v_technologies` by type and hits a similar BinderError, run `DESCRIBE v_<view>` and confirm the column name before patching the SQL. The aliasing rule may or may not be consistent across views — verify per-view, don't assume.

### Gotcha 15: Moving or renaming a master needs permission first

Never move, rename, add or drop a master file or column without the user's explicit approval of that exact change. Row edits go through a versioned, dry-run-by-default script.

### Gotcha 16: A column that already exists is a backfill, not an error

An apply script that finds its target column must switch to filling the blank cells and report how many it filled. It must not abort, and it must not overwrite a filled cell.

### Gotcha 17: Embed one item per page

bge-m3 reads about 8,192 tokens and Phase 5 sends the first 2,000 characters of a page. A page holding many quotes or records is searchable only by its top. Give each item its own page, as `quote-<row_id>` pages do.

### Gotcha 18: Dates and study-scoped ids

Write `2004` or `2004-03` when that is all a document shows. Never default to January 1, and never take a year from a founding date or from digits in a file name. Never reuse ids like `TECH-S1-001` across studies; check `alias-maps/` for retired ids before creating one.

### Gotcha 19: Counts and links are checked, so fix the cause

Run `scripts/audit_master_integrity_v8.py` after every master edit. G7 means `ARCHIVE_STATS.md` is stale: run `scripts/generate_archive_stats_v6.py --commit`. D4 or D5 means missing study links: run `scripts/add_missing_study_links_v3.py`. After a full rebuild run `scripts/write_wiki_redirects_v2.py`.

### Gotcha 9: Producer/consumer schema drift — verify the contract empirically, never trust docstrings

**Failure mode**: Phase N emits a data file (parquet, CSV, JSON). Phase N+M (or a downstream script like `kw_ask.py`, `semantic_search.py`, a wiki page generator) reads that file expecting a specific schema. Producer and consumer were written at different times by different intents. The producer's docstring says one thing about the schema; the consumer assumes another. **The contract is never verified empirically before commit.** Output looks fine in isolation (producer runs clean, file is written), but the consumer fails at first read.

**Canonical example (2026-05-31)**: `05_compute_embeddings_v2.py` emitted columns `(path, slug, embedding, dim)`. Its docstring claimed *"embeddings.parquet schema unchanged"* — wrong; the v1.4 schema had been `(page_path, page_type, slug, title, vector, dim)`. `kw_ask.py` (the primary consumer, used by Pete daily) was still coded against the v1.4 schema and crashed on first query with `Binder Error: Referenced column "vector" not found in FROM clause`. Phase 5 v2 ran clean. Phase 5 v2's tests (whatever they were) didn't include a `kw_ask.py` retrieval. The schema drift sat hidden until the first user query — after a 17-min Phase 5 run — forced a full Phase 5 v3 + re-run.

**Detection rule**: any time a producer script claims its output schema or format, **read the consumer's first query against that file and verify by name that every column it references actually exists in the producer's output**. If they don't match, the producer is wrong (or the consumer is wrong, but you have to know before you ship).

**Mandatory pre-commit verification** for any pipeline phase that writes a file consumed by another script:
1. List the columns/fields the producer writes (read the `to_parquet()`, `to_csv()`, `json.dump()` call site)
2. List the columns/fields each consumer reads (grep for `SELECT`, `df[`, `row[`, `record[` in every consumer script)
3. Diff the two lists. **Every consumer reference must have a producer source.** Renames count as breaking changes; new columns added by the producer are OK; columns removed by the producer that are referenced by a consumer are bugs.
4. If the producer docstring claims the schema, validate the docstring against the actual code. Stale docstrings are a leading indicator of this gotcha.

**Why this matters more in this archive than most projects**: the Kastner pipeline has many small scripts produced over multiple sessions by multiple agents. There's no test harness that runs producer + consumer together. The first detection of schema drift is always a user query failure — expensive in wall-clock and credits.

**Rule**: creators of contractual code MUST verify with consumers before committing. Never ship a producer whose docstring claims a schema the consumer doesn't match.

## Quick command reference

| Action | Command |
|---|---|
| Verify masters column count | `duckdb -c "SELECT * FROM read_csv_auto('~/Desktop/Archive/aberdeen-group-archive/_master_studies.csv') LIMIT 1;"` |
| Verify live DuckDB | `duckdb ~/Repos/kastner-aberdeen-wiki/db/kastner.duckdb -c "SELECT COUNT(*) FROM v_studies;"` |
| **Shape audit (run before AND after every rebuild)** | See "Shape audit" section above |
| Full pipeline (canonical) | `bash ~/Desktop/Archive/scripts/pipeline_canonical_v14.sh --commit` |
| Full pipeline dry-run | `bash ~/Desktop/Archive/scripts/pipeline_canonical_v14.sh` |
| Partial rebuild (Phase 1+2 only) | `bash ~/Desktop/Archive/scripts/pipeline_canonical_v14.sh --commit --only 1,2` |
| Phase 1 (derive, SH-aware) | `python3 ~/Desktop/Archive/scripts/build/01_load_csvs_v5.py --archive ~/Desktop/Archive/aberdeen-group-archive --wiki ~/Repos/kastner-aberdeen-wiki` |
| Phase 2 (DuckDB, 32 views) | `python3 ~/Desktop/Archive/scripts/build/02_build_data_layer_v5.py --wiki ~/Repos/kastner-aberdeen-wiki` |
| Phase 0 (audit regression) | `python3 ~/Desktop/Archive/scripts/build/07_audit_masters_v2.py --db ~/Repos/kastner-aberdeen-wiki/db/kastner.duckdb --baseline ~/Desktop/Archive/Claude-Only/audit_masters_baseline.json` |
| Phase 3 (pages, SH-aware) | `python3 ~/Desktop/Archive/scripts/build/03_generate_vault_v9.py --wiki ~/Repos/kastner-aberdeen-wiki` |
| Phase 4 (indices) | `python3 ~/Desktop/Archive/scripts/build/04_generate_indices_v9.py --wiki ~/Repos/kastner-aberdeen-wiki` |
| Phase 5 (embed) | `python3 ~/Desktop/Archive/scripts/build/05_compute_embeddings_v5.py --wiki ~/Repos/kastner-aberdeen-wiki` (v3 emits `kw_ask.py`-compatible 6-column schema; see Gotcha 9) |
| Phase 6 (scaffolding, SH-aware) | `python3 ~/Desktop/Archive/scripts/build/06_emit_scaffolding_v10.py --wiki ~/Repos/kastner-aberdeen-wiki` |
| List `v_*` views | `duckdb ~/Repos/kastner-aberdeen-wiki/db/kastner.duckdb -c "SHOW TABLES;"` (DuckDB shows views here too) |
| Check Phase 1 manifest | `cat ~/Repos/kastner-aberdeen-wiki/build_manifest.json` |
| Validate kw ask matches shape | `kw ask "what is the shape of the Kastner archive"` then compare to shape-audit numbers |

## End-of-day shipping

After Phase 1 + Phase 2 succeed and verification passes, route through `kastner-github` skill for the EOD batch commit. Typical artifacts:

1. The updated `_master_<table>.csv` at repo root of `aberdeen-group-archive`
2. A backup tree entry under `archive_masters_pre_<change>_<utc-stamp>Z/_master_<table>.csv` (backup dir name retained for historical continuity)
3. New scripts under `scripts/`
4. Candidates CSV (if it represents a source of truth for the change, like `pub_year_candidates_v6.csv`)
5. Audit trail (`<col>_apply_v<N>_applied.txt`)
6. Worklist: record changes with `scripts/wl_v2.py`, then `scripts/render_worklist_v2.py --write`. Never edit `in-process/WORKLIST.md` by hand.
7. `_decisions_log.md` append — **must include the shape-audit output** (before + after)
8. `future_work_v<N>.md` (if items deferred)

**Repo path layout** (v1.8: unified — Mac and repo now share the same tree):
- Mac: `~/Desktop/Archive/aberdeen-group-archive/_master_studies.csv` (this IS the git working tree)
- Repo: **`/_master_studies.csv`** (repo root)
- Backups go to `archive_masters_pre_<change>_<utc-stamp>Z/_master_<table>.csv` at repo root (backup dir name retained)

One commit to `shorttack/aberdeen-group-archive`. If Workflow C ran (Phases 3-6), the regenerated wiki pages, scaffolding docs, and embeddings parquet typically need to ship to `shorttack/kastner-aberdeen-wiki` too — that repo IS the live working wiki at `~/Repos/kastner-aberdeen-wiki/` (since the 2026-06-01 path migration), so a `git push` from that tree both updates the public release AND captures the latest local state in version control.

## Cross-skill handoffs

- **For the GitHub commit mechanics**: defer to `kastner-github` skill (Git Data API patterns, large-blob handling, sha-match invariants)
- **For ingesting new study files**: defer to `archival-ingest` skill (Pass A/B/C, observation extraction)
- **For full wiki rebuild from scratch**: defer to `kastner-wiki-builder` skill (Phases 3-6 templates, tier-1 LLM rules, frontmatter conventions, page-size caps)
- **For wiki markdown regeneration after a masters edit**: Workflow C of this skill handles routine refreshes; consult `kastner-wiki-builder` for template details if pages emit incorrectly

## Pre-flight checklist (run through this before any masters edit)

1. Did I run the **shape audit** to capture the current baseline? (Output goes in the EOD decisions log entry.)
2. Am I editing a master CSV at `~/Desktop/Archive/aberdeen-group-archive/` (repo root, per v1.8)? Any path under `archive_masters/` is stale — retired 2026-06-24.
3. Is the script versioned `_v1`+ from the start?
4. Does the script default to dry-run with `--commit` as opt-in?
5. Does the script use `csv.QUOTE_ALL` on write?
6. Does the script write a backup `_master_<table>.csv.bak_<reason>_<utc-stamp>` BEFORE the write?
7. Does the script preserve row count and report it?
8. After the edit, am I running Phase 1 (`01_load_csvs_v5.py`) and Phase 2 (`02_build_data_layer_v5.py`) — preferably via `pipeline_canonical_v14.sh --commit --only 1,2`?
9. **Did I consult the Workflow C decision tree** to determine whether Phases 3-6 also need to run? (If `kw ask` results matter, the answer is usually yes.)
10. Am I verifying against `~/Repos/kastner-aberdeen-wiki/db/kastner.duckdb` (not the deleted `~/Desktop/kastner_wiki/` path)?
11. Did I run the **shape audit again** after the rebuild and confirm the delta matches expectations?
12. If Phase 5 ran, did I confirm `kw ask` returns updated numbers?
13. Have I delivered the script via the repo (`scripts/<file>` → `git pull` → `cp`), not the file panel?
14. Is the EOD shipping handed off to `kastner-github` skill (no per-file commits during the session)?
15. Does the EOD `_decisions_log.md` entry include both shape-audit outputs (before + after)?
16. **Producer/consumer contract check** (see Gotcha 9): if I touched a script that writes a file consumed by another script (parquet, CSV, JSON), did I grep every consumer for every column reference and confirm each one exists in the producer's output? Did I diff the producer's docstring against the actual code? **No script that writes a contractual artifact ships without this verification.**

## Pass C: retired January 1, 2027 (kept as a record)

> **The 3- and 5-year scores are frozen** (Pete, January 1, 2027). Keep them as they are and give none to new studies; an empty 3- or 5-year field on a new study is correct.
>
> **Do not run these scripts.** Pete retired the Perplexity Sonar scorers (`run_prescience_pass_c_v5`, `v7` and `v8`, `run_prescience_short_horizon_v10`, `score_quotations_corpus_v1`, `score_quotations_calibration_*`) on January 1, 2027. The files stay, unchanged, and old scores keep the name of the scorer that gave them. New scores come from searched, quoted evidence: see "Scoring" in `archival-ingest` and `docs/prescience-scoring-guide_v2.md`. `generate_baseline_v1.py` is retired too: it would write July 2026 numbers over the Phase 0 baseline.
>
> Still in force below: the verdict rule, `write_study_verdict_rule_a_v7.py`, and the player-rebuttal steps.

Pass C was cloud-API prescience scoring via Perplexity Sonar. **v1.9 (2026-07-08)** collapses the previous three-file architecture: v7 sweeps unscored observations directly against `_master_prescience_scores.csv` and writes results to a user-specified `--output` file, which is then merged into the master via `promote_pass_c_to_master_v1.py`. The old File 1 (`prescience_scores_pass_c_cloud_v1.csv`) is retired; v5 lives in `scripts/_legacy/` as of the 2026-07-08 legacy-moves batch.

### Canonical v7 workflow

| Artifact | Path | Notes |
|---|---|---|
| Runner (canonical) | `~/Desktop/Archive/aberdeen-group-archive/scripts/run_prescience_pass_c_v7.py` | **v7 (2026-07-01)**. Reads master, sweeps unscored obs, respects prescience=`not-applicable` studies. `--input-manifest <csv>` for calibration or batched subsets. `--output <csv>` separates per-batch output. `--limit N` for dry cost probes. |
| Score master | `~/Desktop/Archive/aberdeen-group-archive/_master_prescience_scores.csv` | 11 cols. Canonical scored-observations table. Both v7's resume logic and the promote script read this directly. |
| Promote (v7) | `~/Desktop/Archive/aberdeen-group-archive/scripts/promote_pass_c_v7_to_master_v1.py` | **CANONICAL as of 2026-07-11.** Takes `--input <v7 batch CSV>`, maps the 11-col v7 batch onto the 12-col score master (synthesizes `row_class`='scored'/'prefiltered'), dedupes on `obs_id`, backup + QUOTE_ALL, dry-run default. **Use this, not the v5 `promote_pass_c_to_master_v1.py`** (that one is v5-era: hardcoded File-1 input path, no `--input`, omits `row_class` — it errors on `--input` and will not promote a v7 batch). |
| Verdict (Rule A) | `~/Desktop/Archive/aberdeen-group-archive/scripts/write_study_verdict_rule_a_v7.py` | Computes a study's `prescience` enum from its scored obs (Rule A) and writes `prescience` + `prescience_rationale` into `_master_studies.csv`. `--study <id>`, or `--all --report <csv>`; dry-run default. Do not run v1 to v3: they use old cutoffs and count 0 as a score. `--include-authored` replaces hand-written verdicts, so use it only when the user approves that. |
| Studies master (verdicts) | `~/Desktop/Archive/aberdeen-group-archive/_master_studies.csv` | Canonical for the `prescience` enum + rationale. Edit directly; commits ship at EOD. |
| Master obs (v7 reads) | `~/Desktop/Archive/aberdeen-group-archive/_master_observations.csv` | Full observation universe. v7 sweeps unscored rows from here. |
| Logs | `~/Desktop/Archive/logs/pass_c_sonar_v1_*.{md,jsonl}` | Per-run report, failures, prefilter audit. |
| API key | `~/.config/adoptex/perplexity.env` | sonar-reasoning-pro |

**v7 field values (differ from v5!):**
- `source_pass` = `pass_c_sonar_v1` for API-scored rows; `pass_c_prefilter_v1` for rule-based skips (was `pass_c_cloud` in v5)
- `scorer_version` = `v7` (was `cloud_v1` in v5)

When promoting v7 batches to the master, use the v7 defaults (they're the runner's actual output). When querying legacy File 2 rows to distinguish v5 from v7 provenance:
```sql
SELECT source_pass, scorer_version, COUNT(*) FROM v_prescience_scores GROUP BY 1, 2 ORDER BY 3 DESC;
```

### Path A — scorer-is-judge, math-driven (v7)

Not for evidence-rule studies (see "Evidence rule"). A full unscored sweep would also pick up their non-claim records, so pass an `--input-manifest` that leaves those studies out.

1. **Score** (calibration or full sweep):
   ```bash
   # Custom subset (calibration sample, Tier A batch, etc.)
   python3 scripts/run_prescience_pass_c_v7.py \
     --input-manifest /path/to/subset.csv \
     --output /Users/scott/Desktop/Archive/pass_c_v7_batch_<label>.csv \
     --limit 10  # dry cost probe first!

   # Full unscored sweep against master
   python3 scripts/run_prescience_pass_c_v7.py \
     --output /Users/scott/Desktop/Archive/pass_c_v7_full_<utc-stamp>.csv \
     --limit 5000
   ```
2. **Promote** the batch into the score master with the **v7** appender (dry-run first, then `--commit`):
   ```bash
   python3 scripts/promote_pass_c_v7_to_master_v1.py --input /Users/scott/Desktop/Archive/pass_c_v7_batch_<label>.csv          # dry-run
   python3 scripts/promote_pass_c_v7_to_master_v1.py --input /Users/scott/Desktop/Archive/pass_c_v7_batch_<label>.csv --commit
   ```
   It reads `scorer_version`/`source_pass`/`row_class` from the batch rows themselves (no flags needed) and dedupes on `obs_id`. **Do NOT use the old `promote_pass_c_to_master_v1.py`** — it takes no `--input`, reads a hardcoded retired File-1 path, and omits `row_class`.
3. **Compute + write verdict** (Rule A) with the helper:
   ```bash
   python3 scripts/write_study_verdict_rule_a_v7.py --study <study_id>            # dry-run
   python3 scripts/write_study_verdict_rule_a_v7.py --study <study_id> --commit
   ```
4. **Commit at EOD.** No separate sync step.

**Worked example:** scores `[4,3,4]` → `not-applicable`, because Rule A needs at least 5 usable scores. Scores `[5,4,4,5,4,0,-1]` → 5 usable, mean 4.40 → `high`.

### Path B — player rebuttal overrides scorer

1. Steps 1+2 above still record raw scores in the master (for transparency).
2. Author rebuttal note at `kastner-author/notes/<study_id>_prescience_rationale_<date>.md`.
3. Author verdict + rationale directly in `_master_studies.csv` `prescience` and `prescience_rationale` columns.
4. Add the study to `_master_player_rebuttals.csv` (`study_id`, `rebuttal_path`, `recorded_at`, `recorded_by`, `scorer_verdict`, `scorer_mean`, `scorer_n_obs`, `scorer_model`). This row is what stops the Rule A script from replacing the verdict.
5. Commit at EOD.
6. Scorer-is-judge satisfied: the player's argument is recorded alongside the verdict.

### v7 quirks

1. **Docstring still references 492 prepared studies** — that's v5 archaeology in the version-history block; v7 does not use `prepared/` at all.
2. **`--input-manifest` CSV must carry the FULL observation rows, not just `obs_id`/`study_id`.** ⚠️ TRAP (hit 2026-07-11): v7 does NOT join a manifest back to `_master_observations.csv` — it reads `metric_value` (the claim text) and all scoring fields directly from the manifest file itself. A manifest with only `obs_id,study_id` sends an EMPTY claim to Sonar, which then returns score 0 with rationale "no claim text provided." Build the manifest by selecting the full obs-master rows for the study: `rows=[r for r in DictReader(_master_observations.csv) if r['study_id']==sid]` → write all 17 columns. (The prior guidance here — "v7 joins against the observations master by obs_id" — was wrong.)
3. **Prefilter is still rule-based.** Prefiltered obs land in the output with empty `prescience_score`, `source_pass='pass_c_prefilter_v1'`. They count toward `n_total`, not `n_used`.
4. **Resume reads the canonical master** — v7 will skip any obs already present in `_master_prescience_scores.csv` (regardless of prior `source_pass`/`scorer_version`). To rescore, delete the row from the master first.
5. **`--limit` is a hard ceiling, not a rate.** Set it low on first run to bound cost.

### Retired v5 (do not run)

`scripts/_legacy/run_prescience_pass_c_v5.py` is preserved for forensic value only. Key differences vs v7 (in case you're reading old logs or the 2026-06-13 §11v decisions log):

- **v5 scope**: locked to 492 studies in `~/Desktop/Archive/prepared/<study_id>/` (a directory whitelist).
- **v5 output**: appended to `~/Desktop/Archive/prescience_scores_pass_c_cloud_v1.csv` ("File 1"). v5 read+wrote that same file for resume.
- **v5 field values**: `source_pass='pass_c_cloud'`, `scorer_version='cloud_v1'`.
- **v5 quirks that no longer apply**: hardcoded `obs in 492 prepared studies` string; `load_already_scored()` reading only File 1; no `--study-ids` flag.
- The old "three-file architecture" (File 1 live output / File 2 master / File 3 repo snapshot) is a v5-era mental model. Post-v6+: one master + per-batch output files. "File 3" (a repo snapshot of File 1) is no longer refreshed at all — the CSV that used to sit at `aberdeen-group-archive/prescience_scores_pass_c_cloud_v1.csv` is a frozen forensic artifact from the v5 era.

### Evidence rule (982 studies, January 1, 2027)

A study whose `prescience_rationale` starts "Evidence rule over" was scored from searched, quoted sources (`scorer_version` = `evidence_v1`). It needs 3 usable scores, half points are allowed, and the cutoffs are the same (4.2 and 3.0). Pass C and `write_study_verdict_rule_a_v7.py` must not touch these studies. They were written by `scripts/apply_evidence_scores_v4.py` (v2 for the first 762). Never score from a model's memory. From the first batch after January 1, 2027, claims GPT-6.2 Sol finds too little evidence for get a second search by Haiku, through Claude Code, and one more look by Sol; the `rationale` says so. Steps: `_skills/archival-ingest/SKILL.md`, "Scoring". Explanation for readers: `docs/prescience-scoring-guide_v2.md`.

### Verdict rules (Rule A, all other studies)

Approved 2026-12-25. `write_study_verdict_rule_a_v7.py` and `audit_master_integrity_v8.py` both apply it.

```
used = [s for s in pass_c_scores if s not in (-1, 0)]   # -1 = prefiltered, 0 = cannot assess
mean = sum(used)/len(used) if used else None

if len(used) < 5:  verdict = 'not-applicable'
elif mean >= 4.2:  verdict = 'high'
elif mean >= 3.0:  verdict = 'medium'
else:              verdict = 'low'
```

A study with a rebuttal in `_master_player_rebuttals.csv` keeps its hand-written verdict (Path B).

### Diagnosis tree: "0 to process"

Walk in order.

**Step 1 — obs exist in `_master_observations.csv`?** (v1.9: `prepared/` directory check removed — v7 does not use it)
```bash
python3 -c "import csv; print(sum(1 for r in csv.DictReader(open('/Users/scott/Desktop/Archive/aberdeen-group-archive/_master_observations.csv')) if r['study_id']=='<study_id>'))"
```
If 0: run Pass B ingest first.

**Step 2 — already scored in the master?**
```bash
python3 -c "
import csv
target = {r['obs_id'] for r in csv.DictReader(open('/Users/scott/Desktop/Archive/aberdeen-group-archive/_master_observations.csv')) if r['study_id'] == '<study_id>'}
hits = sum(1 for r in csv.DictReader(open('/Users/scott/Desktop/Archive/aberdeen-group-archive/_master_prescience_scores.csv')) if r['obs_id'] in target)
print(f'in master: {hits} / {len(target)}')
"
```
Or via DuckDB (faster, if the pipeline has been rebuilt):
```bash
duckdb -readonly ~/Repos/kastner-aberdeen-wiki/db/kastner.duckdb -c "
SELECT COUNT(*) AS scored, (SELECT COUNT(*) FROM v_observations WHERE study_id='<study_id>') AS total
FROM v_prescience_scores p JOIN v_observations o USING (obs_id)
WHERE o.study_id = '<study_id>';
"
```
If all present: skip v7; compute verdict (Step 3), then Path A or B above.

**Step 3 — compute verdict directly** (no API call needed): use Rule A above.

**Step 4 — diagnostic: `Pass C says 0 to process`?** v7 is doing the right thing — all observations for this study are already scored (or the study is `prescience='not-applicable'` and v7 correctly skipped it). Confirm via Step 2's master-query; if hits == total, there is nothing to score.

### Pass C gotchas

- **v5 is retired.** Run `run_prescience_pass_c_v7.py`. Do not run `run_prescience_pass_c_v5.py` from `scripts/_legacy/` — its output writes to a retired path and uses the old `pass_c_cloud` provenance labels, which will confuse queries and downstream promote steps.
- ⚠️ **The `--output` file doubles as a resume-skip list.** TRAP (hit 2026-07-11): v7's `load_already_scored()` reads already-scored obs from the master AND from the `--output` CSV. If a prior (bad) run wrote rows to that same `--output` path, a re-run sees them as "already scored" and reports `todo: 0`. **Before re-running a batch, `rm` the stale `--output` file** (the master is the durable record; the batch output is disposable until promoted).
- ⚠️ **Promote with the v7 appender, not the v5 script.** `promote_pass_c_v7_to_master_v1.py` (has `--input`, adds `row_class`). The old `promote_pass_c_to_master_v1.py` errors on `--input` and targets a retired File-1 path.
- **`--limit` first, `--commit` never automatic.** v7's `--output` writes new rows but the *master* is only updated by `promote_pass_c_to_master_v1.py`. Always run a small-limit dry probe (`--limit 10`) before an unlimited sweep to confirm the cost and prompt behavior.
- **`[DEFERRED]` studies may already be scored.** Check the master (`_master_prescience_scores.csv`) for the study_id's obs_ids before running v7. The 2026-06-13 §11v session burned credits planning an API run for 5 studies that turned out fully scored (4 all-prefiltered = not-applicable; 1 with 26 scored obs = low).
- **Legacy score rows have different provenance labels.** Rows from the v5 era carry `source_pass='pass_c_cloud'` + `scorer_version='cloud_v1'`; v6/v7 rows carry `pass_c_sonar_v1`/`v7`. If you're computing a study-level verdict via Rule A, both count — the raw scores are equivalent. If you're auditing provenance or re-running a subset, filter on these fields.
- **Roll-up v3 (`scripts/v3_obsolete/roll_up_prescience_v3.py`) is doubly deprecated.** It read the old File 2 and only flipped `[DEFERRED]`. Replaced by the manual write + EOD commit workflow described in Path A above.
- **Masters live at repo root** (post-2026-06-24). Edit `_master_studies.csv` directly; no sync script needed. Pre-2026-06-24 sessions may reference `archive_masters/_master_studies.csv` as "canonical" — that guidance is stale.

The companion runbook lives at `~/Desktop/Archive/Perplexity_Only/PASS_C_RUNBOOK.md`. **The runbook is stale for v7 as of 2026-07-08 skill v1.9 patch** — update on next Pass C run.
