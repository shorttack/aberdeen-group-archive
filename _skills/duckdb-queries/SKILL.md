---
name: duckdb-queries
description: "Open read-only DuckDB connections to Pete Kastner's Aberdeen archive and answer questions over it. Use when asked to query the archive, run DuckDB/SQL against kastner.duckdb, count/list studies-observations-entities-technologies, attach or scan parquet/master CSVs under ~/Repos or ~/Desktop/Archive, ask the wiki a question, run kw ask, or do semantic/RAG retrieval over the wiki. Uses the duckdb command on the Mac, read-only; wraps Pete's kw ask CLI for embedding/RAG questions."
license: MIT
metadata:
  author: pete-kastner
  version: '1.3'
---

# DuckDB Queries — Kastner Aberdeen Archive

> **Who runs this.** Since January 1, 2027, Claude runs the archive, working directly on Pete's Mac. This skill was first written for Perplexity. Where an older passage still says `pc bash -- '...'`, run the command itself; for `pc push` or `pc pull`, copy the file; "sandbox", "workspace" and "bridge" all mean this Mac. Work files go in `~/Archive/Claude-Only/work/`, backups in `~/Archive/Claude-Only/backups/`. `~/Archive/Perplexity_Only/` holds older material: read it, do not add to it. What needs Pete's approval has not changed.

Read-only query access to the Kastner Aberdeen archive: the 27-view DuckDB query
layer, the parquet exports, and the master CSVs — plus a wrapper around Pete's
`kw ask` RAG CLI for semantic/embedding questions.

## When to Use This Skill

- "Query the archive" / "run SQL against kastner.duckdb" / "how many studies/observations/entities/technologies"
- "Top prescient studies", "prescience by decade", "studies with high prescience"
- "Attach the parquet files" / "scan the master CSVs" / cross-file ad-hoc joins under `~/Repos` or `~/Desktop/Archive`
- "Ask the wiki ..." / "kw ask ..." / semantic search / RAG retrieval over wiki pages
- Any read-only analytical question over the archive

This skill is **read-only by contract**. Never write, INSERT, UPDATE, DELETE,
CREATE, or ATTACH read-write. For pipeline changes (master edits, rebuilds,
Pass C) use `kastner-archive-pipeline`, not this skill.

## How to run a query

There are two ways. Choose by the question:

### 1. The duckdb command (default)
Always open the database read-only:

```bash
/opt/homebrew/bin/duckdb -readonly ~/Repos/kastner-aberdeen-wiki/db/kastner.duckdb -c "SELECT COUNT(*) FROM v_studies;"
```

Or use the helper, `scripts/run_query_v2.sh`, with the query as its argument or `--file QUERY.sql`.

The bridge in `~/Repos/mac_mcp_bridge/` still serves chat programs that cannot run commands on this Mac. Claude does not need it.

### 2. `kw ask` wrapper (semantic / RAG / embedding questions)
For natural-language questions that need retrieval + LLM synthesis (not exact
SQL), wrap Pete's CLI. **`kw` is not on the non-login PATH** — always call it by
absolute path `/Users/scott/bin/kw`.

```bash
/Users/scott/bin/kw ask "what did Aberdeen get right about cloud computing?"
```

Decision rule:
- Exact/quantitative ("how many", "list", "top N by score") → SQL (path 1).
- Interpretive/semantic ("what did they get right about X", "summarize the thesis") → `kw ask` (path 2).
- Mixed → run SQL for the numbers, then `kw ask` for the narrative.

## Canonical paths & constants

- Device: Mac mini, M5 Pro, 64 GB.
- DuckDB: `/Users/scott/Repos/kastner-aberdeen-wiki/db/kastner.duckdb` (27 views)
- duckdb CLI: `/opt/homebrew/bin/duckdb` (open with `-readonly`)
- venv python w/ duckdb 1.5.4: `/Users/scott/Repos/mac_mcp_bridge/.venv/bin/python`
- kw CLI: `/Users/scott/bin/kw` (impl: `/Users/scott/Repos/kastner-aberdeen-wiki/bin/kw`)
- Wiki root (KW_ROOT): `/Users/scott/Repos/kastner-aberdeen-wiki`
- Archive root: `/Users/scott/Desktop/Archive`
- Archive repo (masters live at ROOT, not under master_csvs/): `/Users/scott/Desktop/Archive/aberdeen-group-archive`
- Parquet exports: `/Users/scott/Repos/kastner-aberdeen-wiki/data/*.parquet` and `.../data/_validated/*.parquet`

Shape sanity check (current baseline): `v_studies` ≈ **1454**.

## The 27 views

Full catalog with one-line purpose in `references/views.md` — read it before
composing a query so you pick the right view instead of raw masters. Most-used:
`v_studies`, `v_observations`, `v_entities`, `v_technologies`,
`v_top_prescient_studies`, `v_studies_with_high_prescience`,
`v_prescience_by_decade`, `v_observations_with_prescience`,
`v_entity_studies`, `v_tech_studies`, `v_collection_overview`.

Discover columns with `DESCRIBE <view>`.

## Attaching / scanning parquet + master CSVs (path 1)

The DuckDB file already exposes the views; reach for raw files only for ad-hoc
cross-file work or to inspect a master not surfaced by a view.

```sql
-- parquet (preferred — typed, validated copies live under data/_validated/)
SELECT * FROM read_parquet('/Users/scott/Repos/kastner-aberdeen-wiki/data/_validated/studies.parquet') LIMIT 5;

-- master CSV at archive repo ROOT (note leading underscore; root, NOT master_csvs/)
SELECT COUNT(*) FROM read_csv_auto('/Users/scott/Desktop/Archive/aberdeen-group-archive/_master_observations.csv');
```

Master CSVs at archive repo root: `_master_studies.csv`, `_master_observations.csv`,
`_master_entities.csv`, `_master_technologies.csv`, `_master_codes.csv`,
`_master_entity_studies.csv`, `_master_tech_studies.csv`,
`_master_prescience_scores.csv`, `_master_quotations_prescience.csv`,
`_master_player_rebuttals.csv`, `_master_entity_field_conflicts.csv`,
`_known_entities.csv`, `_known_technologies.csv`.

Schemas of masters DIFFER from per-study schemas — for any master-shape
question consult `Perplexity_Reference/MASTERS_NOTES.md` before trusting columns.

## Recipe: list synthetic / longitudinal studies

"Synthetic" is a **convention, not a stored column** — there is no `synthetic`
field in the masters. The synthetic studies are the Pete/Perplexity-assembled
ones identified by **`study_id` prefix `2026-kastner-`** and **`type =
'topic-analysis'`**. The "longitudinal" subset is those whose title contains
"longitudinal" (vendor-decade arcs like DEC/IBM/Intel/Oracle). Use exact SQL for
this — `kw ask` cannot reliably filter on a convention and may miss or invent
rows.

**All synthetic studies (canonical query):**
```sql
SELECT study_id, title, pub_year,
       (SELECT COUNT(*) FROM v_observations o WHERE o.study_id = s.study_id) AS obs
FROM v_studies s
WHERE study_id LIKE '2026-kastner-%'
ORDER BY study_id;
```

**Longitudinal subset only:**
```sql
SELECT study_id, title, pub_year
FROM v_studies
WHERE study_id LIKE '2026-kastner-%' AND lower(title) LIKE '%longitudinal%'
ORDER BY study_id;
```

**Bundled helper** (runs the canonical query read-only via the CLI, no quoting pain):
```bash
bash ~/Archive/aberdeen-group-archive/_skills/duckdb-queries/scripts/list_synthetic_studies_v2.sh
```

Baseline as of 2026-07-10: **9** synthetic `2026-kastner-*` studies (all
`topic-analysis`, pub_year 2026); **4** titled/scoped as vendor longitudinals
(DEC, IBM, Intel, Oracle). One methodology-demo v2 has 0 observations (a
hand-authored zero-obs synthetic). Cite these as scaffolding/secondary, never
period-primary.

**Robustness note:** the `2026-kastner-` prefix is the current convention; if a
future synthetic study lands with a different prefix, widen the filter to
`type = 'topic-analysis' AND author LIKE '%Kastner%'` or grep titles for
"Longitudinal"/"Across % Decades", and update this recipe + the helper.

## Gotchas

- **Read-only always.** Always pass `-readonly`.
- **`kw console` uses port 8765 — the SAME port as the MCP bridge.** Do not run `kw console` while the bridge is serving, or set `KW_CONSOLE_PORT` to something else.
- **`kw` absolute path.** `kw` may not be on the PATH; call it at `/Users/scott/bin/kw`.
- **DuckDB CLI quirk.** `information_schema.tables.table_type` values are `VIEW` / `BASE TABLE` — filter as strings; bare-word `VIEW` triggers a Binder Error.

## kw ask flag quick-ref

`--k N` (sources, default 6) · `--model NAME` (default qwen3.6:27b-mlx) ·
`--cloud` (Claude Opus through the Claude API, paid: ask Pete first) · `--type study|entity|technology|theme|chapter|note` ·
`--no-notes` (archive only) · `--only-notes` (Pete's interpretive layer) ·
`--no-llm` (retrieval hits only) · `--no-stream` · `--temperature F` · `--max-tokens N`.
Sibling: `kw search QUESTION` (semantic search, no LLM).

## Examples

- "How many high-prescience studies?" → `SELECT COUNT(*) AS n FROM v_studies_with_high_prescience;`
- "Top 10 most prescient studies" → `SELECT * FROM v_top_prescient_studies LIMIT 10;`
- "Prescience by decade" → `SELECT * FROM v_prescience_by_decade ORDER BY decade;`
- "What did Aberdeen get right about cloud?" → `/Users/scott/bin/kw ask "what did Aberdeen get right about cloud computing?"`
- "List the synthetic / longitudinal studies" → `SELECT study_id, title, pub_year FROM v_studies WHERE study_id LIKE '2026-kastner-%' ORDER BY study_id;` (see Recipe above; 9 synthetic, 4 longitudinal as of 2026-07-10)
- "Count rows in the observations master" → path 1: `read_csv_auto('.../aberdeen-group-archive/_master_observations.csv')`
