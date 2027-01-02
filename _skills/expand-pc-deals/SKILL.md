---
name: expand-pc-deals
description: "Model-extraction (agent-as-extraction-brain) re-ingest of Pete Kastner's Aberdeen PC Deals DCT sub-corpus. Use when asked to re-ingest, re-extract, model-extract, rebuild, or expand the PC Deals studies; to fix extraction loss modes (truncated fragments, quota-padding placeholders, phantom entities/technologies, type-miscast forecasts, lossy over-aggregation of dense tabular sources); or to convert the access PC Deals spreadsheet into per-SKU price journeys. The agent itself reads the B-side full text and authors faithful 5-CSV v20 packages; archival-ingest v20 supplies only the packaging skeleton. Hands off Pass C scoring and wiki rebuild to Pete's Mac."
license: CC-BY-4.0
metadata:
  author: Peter S. Kastner
  version: '1.1'
  packaging_dependency: archival-ingest v20
  scope_note: PC Deals DCT sub-corpus (~44 studies, 2002-2003)
---

# Expand PC Deals (Model-Extraction Re-Ingest)

## When to Use This Skill

Use when re-ingesting or repairing studies in the **PC Deals DCT sub-corpus**
of the Aberdeen archive (`kastner-author/dct/`, 2002-2003 weeklies + the
`access PC Deals 2002-2003.xls` aggregate). Trigger phrases: "re-ingest PC
Deals", "model-extract these studies", "rebuild the PCT section", "fix the
loss modes", "per-SKU price journeys".

**Core principle (Pete, verbatim):** "No, only ingests a study, this time with
a newer, better model, you." The extraction brain is the **agent** doing
model-grade reading — NOT a patched script. archival-ingest v20 supplies only
the packaging skeleton (5-CSV schema, datapackage.json, directory layout,
obs_id format/normalizer).

## The Loss Taxonomy This Skill Repairs

Legacy (A-side) extractions were schema-valid but unfaithful. Watch for and fix:

| Code | Loss mode | Fix |
|---|---|---|
| L1 | Window-fragment truncation (sentences sliced mid-word) | Read source; author clean, attributed facts |
| L2 | Relational table collapse | Preserve row relationships as discrete obs |
| L3 | Quota padding / placeholders ("see original_text.md") | Delete; replace with real recovered content |
| L4 | Duplicated source spans | Deduplicate |
| L5 | Phantom entities/technologies (never in source) | Verify every entity/tech against source text; kill fabrications (e.g. "Intel Pentium 4-M (Mobile)") |
| L6 | Type miscasting (interpretation mis-typed as forecast) | Recast present-tense reads as `expert-opinion`; reserve `viability-prediction` for genuine forward-looking claims; drop phantom paired `actual-outcome` |
| L7 | Lossy over-aggregation of dense tabular source | For the access DB, emit **per-SKU price journeys** (one obs per PCmaker×SKU), NOT monthly averages |

## Workflow

1. **Fetch B-side full text** for each study (`source/original_text.md` from
   the archive repo) plus the A-side `observations.csv` for the A:B diff.
2. **Read as an analyst.** Author the 5 CSVs by hand-reading the source:
   - `studies.csv` (16 cols), `entities.csv` (9), `technologies.csv` (9),
     `observations.csv` (12), `codes.csv`.
   - Suffix study_id with **`-mx`** so new rows coexist with originals in the
     masters/DuckDB for live A:B querying. Promotion (drop old, strip suffix)
     is deferred until Pete approves.
   - obs_id format: `{study_id}-OBS-{NNN}` (e.g. `dct-weekly-2003-06-08-mx-OBS-007`).
3. **DCT entity/tech canon (v20 §13.6):** reuse canonical retailer ids
   (`best-buy`, `bestbuy-com`, `circuit-city`, `compusa`, `staples`, `dell-online`,
   `hpshopping`, `radioshack`...) and PCmaker ids (`dell`, `compaq`,
   `hewlett-packard`, `gateway-inc`, `sony`, `alienware`, `emachines`,
   `vpr-matrix`...). Normalize source variants (e.g. Best Buy/VPR/vprMatrix →
   `vpr-matrix`) and typos (Althon→Athlon, Penitum→Pentium) for ids while
   preserving raw strings in the observation value.
4. **Access DB (L7) — per-SKU journeys:** parse all rows, group by
   (PCmaker, SKU), emit one `market-data` obs per journey with: first/last
   price + dates, min/max, $ and % delta, channel set, dominant CPU class.
   This is an **intentional departure from v20 §13.6 rule #1** (which says
   aggregate 2000+ row files) — flag it. Full row data still preserved in
   `source/_raw_text.txt`.
5. **Write with `csv.QUOTE_ALL`.** This is the only permitted write method
   (v20 §16.2 Check 4). Read back and assert column counts after every write.
6. **Validate** against the v20 CSV Validation Gate: column counts
   (16/9/9/12), enum values, QUOTE_ALL, obs_id format + uniqueness, and **FK
   integrity** (every non-empty entity_id/tech_id must resolve to its table).
   A second entity referenced in a row goes in `notes`, never in `tech_id`.
7. **Generate** `codes.csv` + `datapackage.json` per study (Mac-side assembler
   does this in production; a minimal inline generator suffices for smoke tests).
8. **A:B compare** old vs new: count fragments removed, placeholders removed,
   phantoms killed, miscasts recast, per-SKU journeys captured, FK links added.

## Deliverable Boundary (cost control, Pete's rule)

The agent's deliverable ends at **validated 5-CSV packages + A:B comparison**.
These run on **Pete's Mac** (well-proven, far cheaper than credits):
- masters merge (versioned/suffixed: old + `-mx` coexist)
- Pass C prescience scoring + roll-up
- wiki rebuild + re-embedding
- report rewrite (A-side vs B-side)

## Standing Rules (Pete)

- No mid-session commits (EOD batch only).
- Script versioning mandatory (`_v1`, `_v2`).
- `csv.QUOTE_ALL` on all writes.
- Backup before any master edit.
- Work files: `~/Archive/Claude-Only/work/expand_pc_deals/`, or the folder named in `PC_DEALS_WORK`. The `_v2` scripts use it.

## Reference Numbers (3-study smoke test, 2026-06-27)

| Study | A obs | B obs | Headline fix |
|---|---|---|---|
| dct-weekly-2003-06-08-mx | 25 | 25 | 5 frags→facts, P4-M phantom killed, S4000 NX/T/Z/V/J taxonomy recovered, 1 miscast recast |
| dct-weekly-2002-12-01-mx | 15 | 17 | 7 frags→facts, 3 placeholders removed |
| dct-access-pc-deals-2002-2003-mx | 122 | 249 | per-SKU journeys (L7); FK links 119→498 |

Corpus-wide (3 studies): 14 fragments→0, 3 placeholders→0, 1 phantom→0,
FK links 144→549, 249 per-SKU journeys recovered.
