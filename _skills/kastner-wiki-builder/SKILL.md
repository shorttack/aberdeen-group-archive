---
name: kastner-wiki-builder
description: "One-time build skill for the Kastner Aberdeen Wiki — converts the master CSVs of the aberdeen-group-archive into a local-first Obsidian + DuckDB + Ollama research environment. Use when asked to build the Kastner Wiki, build a Karpathy-style wiki from the Aberdeen archive, build an Obsidian vault from the master CSVs, or produce a Parquet/DuckDB query layer alongside the wiki. Emits an Obsidian vault with [[wikilinks]], YAML frontmatter, Dataview queries, Bases (.base) files, a pre-built kastner.duckdb file, Parquet exports, a nomic-embed embedding index, AGENTS.md, and chat-starter.md."
license: CC-BY-4.0
metadata:
  author: peter-s-kastner
  version: '1.1'
  one_time: true
---

# Kastner Aberdeen Wiki Builder

> **Who runs this.** Since January 1, 2027, Claude runs the archive, working directly on Pete's Mac. This skill was first written for Perplexity. Where an older passage still says `pc bash -- '...'`, run the command itself; for `pc push` or `pc pull`, copy the file; "sandbox", "workspace" and "bridge" all mean this Mac. Work files go in `~/Archive/Claude-Only/work/`, backups in `~/Archive/Claude-Only/backups/`. `~/Archive/Perplexity_Only/` holds older material: read it, do not add to it. What needs Pete's approval has not changed.

> **Purpose**: Walk the master CSVs of `aberdeen-group-archive` once and emit
> a finished, read-optimized research environment: Obsidian vault + Parquet
> exports + pre-built DuckDB file + embedding index + agent docs. The wiki
> repo is the artifact; this skill is the build-time scaffold that produces it.

## 1. Activation Triggers

Activate when the user asks any of:

- "Build the Kastner Wiki"
- "Build the Karpathy wiki from the Aberdeen archive"
- "Build an Obsidian vault from the master CSVs"
- "Build the kastner-aberdeen-wiki repo"
- "Generate Parquet + DuckDB alongside the wiki"
- "Rebuild the wiki" (one-time; treat each invocation as a full rebuild)

## 2. Environment & Inputs

| Input | Default location | Required |
|---|---|---|
| Source archive | `~/Archive/Claude-Only/work/aberdeen-group-archive` (git checkout of `shorttack/aberdeen-group-archive`) | Yes |
| Master CSVs | `{archive}/_master_studies.csv`, `_master_entities.csv`, `_master_technologies.csv`, `_master_observations.csv`, `_known_entities.csv`, `_known_technologies.csv`, `_collection_stats.csv` | Yes |
| Output repo | `~/Archive/Claude-Only/work/kastner-aberdeen-wiki` (new, will be git-init'd) | Yes |
| Local model | Ollama on this Mac, chosen in `scripts/local_models_v1.py` (for tier-1 page summaries) | Yes |
| Nomic-embed model | Available via `pplx-tool` or HuggingFace download; used for ~8,500 embeddings | Yes |

## 3. Architecture: Six Phases

```
Phase 1: Load + validate master CSVs            (Python, in-process)
Phase 2: Emit Parquet + build kastner.duckdb    (DuckDB)
Phase 3: Generate Markdown vault                (templates + LLM for tier 1)
Phase 4: Generate Bases / Dataview / indices    (templates)
Phase 5: Compute and persist embedding index    (nomic-embed via pplx-tool)
Phase 6: Emit agent docs (AGENTS.md, chat-starter, README, Makefile, scripts)
```

Each phase writes to `{output_repo}/` and is independently re-runnable.

## 4. Output Repo Structure

```
kastner-aberdeen-wiki/
├── README.md                           # Human-facing intro
├── AGENTS.md                           # LLM-facing primer
├── chat-starter.md                     # Pre-warmed prompts
├── Makefile                            # `make duckdb`, `make verify`
├── .gitignore                          # Obsidian per-user state ignored
├── .vscode/settings.json               # Markdown linting/spell-check off for vault
├── wiki/                               # Obsidian vault root
│   ├── _index.md                       # Vault home
│   ├── studies/                        # 933 study pages (tier-1 or stub)
│   ├── entities/                       # 3,299 entity pages
│   ├── technologies/                   # 4,283 technology pages
│   ├── collections/                    # ~6 collection overviews
│   ├── volume-1/                       # 14 memoir-chapter pages
│   ├── themes/                         # 14 thematic rollup pages (from breadth memoir)
│   ├── decades/                        # 6 decade pages (1960s..2020s)
│   └── bases/                          # *.base files for Obsidian Bases
├── data/                               # DuckDB-native columnar
│   ├── studies.parquet
│   ├── entities.parquet
│   ├── technologies.parquet
│   ├── observations.parquet
│   ├── known_entities.parquet
│   ├── known_technologies.parquet
│   ├── embeddings.parquet              # 768-dim per wiki page
│   └── pages_manifest.parquet          # one row per emitted page
├── db/
│   ├── kastner.duckdb                  # Pre-built DuckDB with named views
│   └── queries/                        # *.sql files
├── scripts/
│   ├── rebuild.py                      # Full rebuild (rarely needed)
│   ├── semantic_search.py              # Local cosine-sim search
│   └── verify.py                       # Self-test
└── build_manifest.json                 # What was built, when, with what counts
```

## 5. Phase Details

Each phase is a separate Python script in `scripts/build/`. The skill executes
them in order. Read the referenced files when working in that phase.

### Phase 1: Load and validate CSVs
Run `scripts/build/01_load_csvs.py`. Reads the seven CSVs, validates row counts
and required columns, dedupes any rows with identical `study_id` (the archive
has known duplicates from path-merging), reports counts.

**Required column checks** — see `references/csv-schema.md`.

### Phase 2: Emit Parquet + build kastner.duckdb
Run `scripts/build/02_build_data_layer.py`. Writes seven Parquet files to
`data/`. Then creates `db/kastner.duckdb` by importing the Parquet files and
creating ~15 named views for common queries.

**View catalog** — see `references/duckdb-views.md`.

### Phase 3: Generate Markdown vault
Run `scripts/build/03_generate_vault.py`. Walks the master indices and emits
one Markdown page per logical entity/study/tech, plus collection/theme/decade
overviews and Volume 1 chapter pages.

**Tiering rules** — see `references/tiering-rules.md`.
**Page templates** — see `templates/` (entity.md, study.md, tech.md, etc.).
**Page-size caps** — see `references/page-size-caps.md`.
**Tier-1 LLM summaries** — script calls `pplx ask` with `--model claude_sonnet_4_6`
for each tier-1 page; falls back to template if LLM call fails.

### Phase 4: Indices + Bases + Dataview
Run `scripts/build/04_generate_indices.py`. Emits:
- `wiki/_index.md` (vault home with links to all index pages)
- Six decade overview pages with Dataview queries
- Fourteen theme overview pages (from breadth memoir taxonomy)
- Six collection overview pages
- `wiki/bases/*.base` files for Obsidian Bases (one per major view)

**Dataview query catalog** — see `references/dataview-queries.md`.
**Bases schema** — see `references/bases-schemas.md`.

### Phase 5: Embeddings
Run `scripts/build/05_compute_embeddings.py`. Iterates over every emitted
Markdown page, embeds title + first ~500 tokens + frontmatter using
`nomic-embed-text-v2-moe` (via `pplx-tool` if available; falls back to
`sentence-transformers/nomic-ai/nomic-embed-text-v1.5` via local pip).
Writes `data/embeddings.parquet`.

**Embedding spec** — see `references/embedding-spec.md`.

### Phase 6: Agent docs + scaffolding
Run `scripts/build/06_emit_scaffolding.py`. Writes:
- `README.md` — Human-facing intro (what the repo is, how to clone and open)
- `AGENTS.md` — LLM primer (file map, query recipes, naming conventions)
- `chat-starter.md` — 20 pre-warmed prompts in triple mode (NL + SQL + Dataview)
- `Makefile` — common commands
- `.gitignore`, `.vscode/settings.json`
- `scripts/rebuild.py`, `scripts/semantic_search.py`, `scripts/verify.py`
- `build_manifest.json` — what was built, when, with what counts

**Templates** — see `templates/AGENTS.md.j2`, `templates/chat-starter.md.j2`,
`templates/README.md.j2`.

## 6. Execution Protocol

When invoked, the agent must:

1. **Confirm inputs**: source archive path, output repo path.
2. **Bootstrap output repo**: `git init`, write `.gitignore`, create dir tree.
3. **Run phases 1-6 sequentially**, halting on any phase failure.
4. **After each phase**, log to `build_manifest.json` and report counts.
5. **After Phase 6**, run `scripts/verify.py` and surface any failures.
6. **Show the user**:
   - Build manifest summary (pages emitted, by tier and type)
   - Sample queries against `kastner.duckdb` to prove the data layer works
   - Verification result
7. **Ask before pushing** to GitHub — the user must approve the final repo
   contents before `git push`.

## 7. CSV Validation Gate

Same v18 spirit as archival-ingest, adapted to read-only consumption:

| Check | Action |
|---|---|
| All 7 source CSVs exist | Halt if missing |
| Each CSV has required columns | Halt if schema drift detected |
| `_master_studies.csv` has expected row count (>= 900) | Warn if below 900, halt if below 500 |
| Header row has commas + newline (anti-base64) | Halt if violated |
| `csv.QUOTE_ALL` is used on any CSV we re-emit | Enforced by writers |
| Parquet rowcounts match CSV rowcounts | Halt on mismatch |
| DuckDB views materialize without error | Halt on view-creation failure |
| Every emitted Markdown page is valid UTF-8 with frontmatter | Halt on violation |
| Page-size caps respected (see references/page-size-caps.md) | Truncate-with-pointer; log to build_manifest |

## 8. Tier-1 LLM Summarization

Per-page local-model calls during Phase 3. Total budget: **~420 pages**.

| Tier-1 set | Count | Rationale |
|---|---:|---|
| Studies with `prescience=high` OR `importance=high` not already in highlights | ~50 | Marquee analytical work |
| Entities appearing in >= 10 distinct studies (high-degree nodes) | ~200 | High-traffic graph nodes |
| Technologies appearing in >= 10 distinct studies | ~150 | High-traffic graph nodes |
| Volume 1 chapter pages (one per chapter) | 14 | Memoir spine |
| Collection overviews | 6 | Top-level navigation |

**Long tail (>8,000 pages)** is templated: title, frontmatter, top-20 observations,
linked relations, "see DuckDB" pointer. No LLM calls.

**LLM call shape** — see `references/llm-prompts.md`.

**Failure handling**: if the model fails, fall back to the long-tail template
for that page and log the failure to `build_manifest.json`. Do not retry; this
is a one-time build.

## 9. Wiki Conventions

| Aspect | Convention |
|---|---|
| Link syntax | `[[slug]]` or `[[slug\|alias]]` (Obsidian wikilinks) |
| Slug format | lowercase-hyphenated, matches CSV `entity_id` / `tech_id` / `study_id` |
| Aliases | YAML frontmatter `aliases: [Display Name, Variant1, Variant2]` |
| Page filename | `{slug}.md` |
| Subdir routing | entities/, technologies/, studies/, volume-1/, collections/, themes/, decades/ |
| Tags | YAML `tags: [type/entity, sector/PC-distribution, status/dissolved]` |
| Frontmatter required | `title`, `slug`, `page_type`, `aliases`, `tags`, `tier` (1 or 2), `source_csv` |
| Cross-link density | At least 3 outbound links per tier-1 page, 1+ per stub |

**Frontmatter schema per page type** — see `references/frontmatter-schemas.md`.

## 10. Page-Size Caps

| Page type | Token cap | Behavior on overflow |
|---|---:|---|
| Entity tier-1 full | 1,500 | Trim observations list to 20, add DuckDB pointer |
| Tech tier-1 full | 1,500 | Same |
| Study tier-1 full | 2,000 | Trim observations list to 25 |
| Volume 1 chapter | 3,500 | Trim observations to 50 |
| Collection / theme overview | 2,500 | Trim narrative; keep Dataview queries |
| Stub (any type) | 500 | Hard truncate; should rarely fire |
| Index pages | 1,500 | Mostly Dataview; sparse prose |
| AGENTS.md | 3,000 | Hard cap; if over, move detail to references in repo |
| chat-starter.md | 5,000 | Hard cap; trim least-useful prompts |

## 11. DuckDB Views (catalog)

The pre-built `kastner.duckdb` ships with these views (full list in
`references/duckdb-views.md`):

- `studies_with_high_prescience`
- `studies_by_decade`
- `entities_with_observation_count`
- `technologies_by_lifecycle`
- `entity_cooccurrence` (entities appearing in the same study)
- `tech_decade_distribution`
- `kastner_authored_studies`
- `kastner_quoted_studies`
- `top_vendors_by_mentions`
- `volume_1_chapters` (the 14 memoir chapters)
- `observations_by_year`

## 12. Self-Test (`scripts/verify.py`)

The bundled verify script runs on every build and re-runs whenever the user
wants to check repo integrity:

1. All Parquet files load
2. `kastner.duckdb` opens and all views materialize
3. Sample queries return non-zero rows
4. `data/embeddings.parquet` row count matches Markdown page count
5. Every Markdown page has valid frontmatter
6. Every `[[wikilink]]` in tier-1 pages resolves to an emitted slug
7. No page exceeds its token cap

Outputs a green/red summary; non-zero exit code on failure.

## 13. Lifecycle

This is a **one-time build skill**. After the wiki is built and pushed:

- Skill stays in user library (per user request)
- Skill is **not** designed for incremental updates — if the archive changes,
  rerun this skill end-to-end. The wiki is a derived artifact.
- If a small update is needed (e.g., a count fix), edit the wiki repo
  directly; do not re-run the skill.

## 14. Error Handling

| Failure | Action |
|---|---|
| Missing source CSV | Halt; report which file |
| Source CSV row count below threshold | Halt; report |
| Model call fails | Log, fall back to template, continue |
| Embedding model unavailable | Halt Phase 5; write empty embeddings.parquet with note in manifest |
| DuckDB view creation fails | Halt; report failing SQL |
| Page-size cap exceeded after retry | Truncate with pointer, log to manifest |
| `git init` already done in output dir | Skip init, continue |

## 15. References (load on demand)

| File | When to load |
|---|---|
| `references/csv-schema.md` | Phase 1: validating source CSVs |
| `references/duckdb-views.md` | Phase 2: building the view catalog |
| `references/tiering-rules.md` | Phase 3: deciding tier 1 vs stub per page |
| `references/page-size-caps.md` | Phase 3: enforcing per-page token budgets |
| `references/llm-prompts.md` | Phase 3: tier-1 LLM summarization |
| `references/frontmatter-schemas.md` | Phase 3: per-page-type YAML schema |
| `references/dataview-queries.md` | Phase 4: emitting Dataview queries |
| `references/bases-schemas.md` | Phase 4: emitting Obsidian Bases |
| `references/embedding-spec.md` | Phase 5: nomic-embed pipeline |
| `templates/*.md.j2` | Phases 3, 4, 6: rendering pages |
