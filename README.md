# Kastner IT Research Archive

[![DOI](https://zenodo.org/badge/1181715405.svg)](https://doi.org/10.5281/zenodo.20245076)

A structured archive of research studies, articles, memoirs, expert reports and related artifacts spanning **1972–2026**, centered on the work of **Peter S. Kastner** at Aberdeen Group, Arthur D. Little, PHI Computer Services, Prime Computer, Stratus Computer, Digital Equipment Corporation and Obian Group, with contributions from other Aberdeen analysts.

Every study is a self-contained [Frictionless Data Package](https://frictionlessdata.io/): structured CSV tables, a JSON descriptor, a Schema.org dataset descriptor and a human-readable README. Forecasts, judgments and advice are scored for **prescience** against what actually happened. Some studies also keep 3- and 5-year scores from an older method, frozen in June 2026.

**Current counts** — studies, observations, entities, technologies and prescience distributions — are counted from the master CSVs into [`ARCHIVE_STATS.md`](./ARCHIVE_STATS.md). This README does not repeat them.

## Repository layout

| Path | Contents |
|---|---|
| [`kastner-author/`](./kastner-author/) | Studies by Peter S. Kastner, grouped by employer (`employer/`), Digital Consumer Technology (`dct/`), memoir essays and topics |
| [`other-authors/`](./other-authors/) | Studies by other Aberdeen Group analysts and outside writers |
| [`kastner-memoir/`](./kastner-memoir/) | *Arguments with Reality*, Volume 1 chapter packages and the first Volume 2 chapters |
| [`FLORIDA/`](./FLORIDA/) | The FLORIDA System case archive: eight papers with court, audit and records-request sources |
| [`project-examples/`](./project-examples/) | Client engagements showing Aberdeen's RAMP method end to end |
| [`aberdeen-group-inc/`](./aberdeen-group-inc/) | Aberdeen Group corporate history and company documents |
| [`aberdeen-outbound-marketing/`](./aberdeen-outbound-marketing/) | Aberdeen marketing collateral, packaged as studies |
| `_master_*.csv`, `_known_*.csv`, `_collection_stats.csv` | Corpus-wide master tables (at the root, where the pipeline reads them) |
| [`alias-maps/`](./alias-maps/) | Per-vendor entity alias maps used by longitudinal studies |
| [`_skills/`](./_skills/) | The agent skills that ingest, score, rebuild and release the archive |
| [`scripts/`](./scripts/) | Pipeline (`scripts/build/`, `pipeline_canonical_v5.sh`) and maintenance scripts |
| [`docs/`](./docs/) | Prescience scoring guide, design decisions, tools and the off-GitHub file register |
| [`reports/`](./reports/) | Audit, validation and provenance outputs |
| [`releases/`](./releases/) | Release notes and manifests |
| [`data_sources/`](./data_sources/) | Processed source bundles from the original ingest passes |
| [`in-process/`](./in-process/) | Work in progress: the session worklist and manuscripts under review |

Large source files (court reels, scanned audits, PDFs over GitHub's size guidance) are kept off GitHub and listed in [`docs/OFF-GITHUB-MANIFEST.md`](./docs/OFF-GITHUB-MANIFEST.md).

## For researchers

The archive is organized by who wrote each study and, for Peter S. Kastner's own work, by which employer he was at when the study was produced. Most readers will start in `kastner-author/` and drill into the employer subdirectory of interest.

### Key reading paths

- **`kastner-author/employer/aberdeen-group/`** — Kastner's published Aberdeen Group analyst work (1988–2007 core), including the SOA / BPM / EII / outsourcing series of 2003–2007.
- **`kastner-author/employer/stratus-computer/`** — Stratus Computer marketing/sales-support era (1981–1985), including corporate overviews, fault-tolerant market analyses, the Stratus-Tandem competitive series, and Kastner's June 1983 IEEE *Database Engineering Bulletin* technical article on the Stratus/32 architecture.
- **`kastner-author/employer/DEC/`** — Digital Equipment Corporation engineering, competitive-marketing, and OLTP/Debit-Credit performance memos (1986–1989).
- **`kastner-author/employer/arthur-d-little/`** — ADL consulting engagements (1972–1979), including 9-1-1 / CAD public-safety systems and the ASE/ASEP two-way power-line communications study.
- **`kastner-author/employer/phi-computer-services/`** — PHI Computer Services (1969–1972) and the 1995 Wang Labs *Riding the Runaway Horse* retrospective.
- **`kastner-author/employer/prime-computer/`** — Prime Computer Market Planning era (1979–1981), built around the July 15, 1981 *Industry Product Requirements Plan* — the principal surviving Kastner-authored five-year strategic plan covering all Prime vertical markets, seven System Use Categories, and the 1981 product-gap priority list against DEC VAX.
- **`kastner-author/employer/obian-group/`** — Obian Group consulting engagements.
- **`kastner-author/dct/`** — Digital Consumer Technology (DCT) studies.
- **`kastner-author/`** (top level) — Studies that pre-date the employer-scoped reorganization or sit outside any single employer (memoirs, AI responses, technology topics, expert reports, video transcripts, the Top-100 Economic Calls ranking, and the Prescience Methodology Demo).
- **`other-authors/`** — Studies by other Aberdeen analysts and outside writers.
- **`project-examples/`** — Client-engagement studies (Maxtor Midline Storage RAMP, Sun AS/400 RAMP, the 2026 Kastner Technology Breadth Memoir, etc.) showing the full Aberdeen RAMP methodology in action and the meta-narrative of the archive's coverage.
- **`aberdeen-group-inc/`** — Aberdeen Group corporate / about-the-company files.
- **`aberdeen-outbound-marketing/`** — Period marketing collateral as analyzable studies.
- **`kastner-memoir/`** — Volume 1 of *Arguments with Reality: Fifty Years in Computing, Consulting, and Consequence* (2026), as chapter-level study packages (Introduction, ten chapters, Epilogue, About the Author, career-timeline Appendix), plus the first chapters of Volume 2.
- **`FLORIDA/`** — The FLORIDA System case archive: the 1988–1997 Florida HRS public-benefits eligibility system built by EDS and IBM, the 1988–89 Unisys bid protests, *EDS v. HRS* (Leon County Case 1992 CA 003618), and the 2012 successor procurement. Eight papers plus court, audit and records-request sources.

### Companion wiki: Kastner Aberdeen Wiki

A second-pass deliverable built directly from this archive's master CSVs.

- **Format**: Obsidian vault + DuckDB query layer + Parquet exports + bge-m3 embedding index (1024-dim).
- **Pages**: study, entity, tech, and code pages plus decade/theme/collection/index pages, all rebuilt against the current masters. Study pages carry a **Short-horizon prescience** section rendering the frozen 3y/5y verdicts, where a study has them, so `kw ask` can answer horizon questions from retrieved text.
- **Embedding index**: bge-m3 (1024-dim); page count in [`ARCHIVE_STATS.md`](./ARCHIVE_STATS.md).
- **Cross-linking**: Every study page emits `[[entity-slug]]` and `[[tech-slug]]` wikilinks, powering Dataview reverse-lookups on every entity and technology page.
- **Local-first**: Opens in Obsidian, queryable from DuckDB, browsable from Python/pandas via the Parquet exports.
- **Builder skill**: [`_skills/kastner-wiki-builder/`](./_skills/kastner-wiki-builder/).
- **GitHub mirror**: [shorttack/kastner-aberdeen-wiki](https://github.com/shorttack/kastner-aberdeen-wiki)

### Prescience ratings

Each study is rated for the prescience of its forecasts when checked against subsequent history. **Current distribution counts: [`ARCHIVE_STATS.md`](./ARCHIVE_STATS.md).**

Three prescience surfaces are exposed in `v_studies`, and they measure different things:

- **`study_prescience_enum`** — the *mean* verdict (high at 4.2, medium at 3.0, low, or not-applicable). The scorer makes the call; verdicts are not hand-overridden, with one documented exception (`_master_player_rebuttals.csv`). Since December 2026, studies are scored from searched, quoted sources and need at least 3 scored claims; their `study_prescience_rationale` starts "Evidence rule over". The other studies keep older model scores and need 5. How it works, and how far to trust it: [`docs/prescience-scoring-guide_v2.md`](./docs/prescience-scoring-guide_v2.md).
- **`prescience_max ≥ 4`** (loose) — flags any study with at least one observation scored 4–5. This is what the `v_studies_with_high_prescience` view filters on, and what the "high-prescience studies" corpus headline refers to.
- **`prescience_mean ≥ 4.2`** (tight) — the strictest mean threshold.

Pick the surface that fits your question. Exact current counts for all three are in [`ARCHIVE_STATS.md`](./ARCHIVE_STATS.md).

### Short-horizon prescience (3-year / 5-year): frozen

**These scores are frozen.** They were made in June 2026 by an older method (Perplexity Sonar), without quotations checked against their sources, and no study added or scored since then has them. They are kept as a record. Do not compare them with the overall rating: they use a different scale and lower cutoffs (high at 3.5, medium at 2.0).

For the studies that have them, observations were scored at **3 years** and **5 years** after their anchor year, with rolled-up `prescience_3y_enum` / `prescience_5y_enum` study verdicts. Current 3y/5y verdict counts and the per-horizon high/medium/low distribution live in [`ARCHIVE_STATS.md`](./ARCHIVE_STATS.md) and the `v_sh_3y_distribution` / `v_sh_5y_distribution` views.

The observation-level scores live in `_master_prescience_short_horizon.csv` and are exposed as `v_prescience_sh`, `v_studies_with_sh_verdicts`, `v_observations_with_sh`, `v_sh_3y_distribution`, and `v_sh_5y_distribution`. Sentinel values: `-1` = prefiltered / parse-reject; `-2` = window not elapsed. Both are excluded from verdict means.

### Aberdeen Group Category Creator roster

Eight Aberdeen analysts are credited with creating practice areas at the firm. Their entity rows in this archive carry an `Aberdeen Group Category Creator: …` prefix in `notes`, credited by Peter S. Kastner. "Midline storage" came out of Aberdeen's 2003 work for Maxtor, where Kastner recalls Stephen DiFranco as a major contributor. The earliest known use is Aberdeen's survey report of May 20, 2003; the files do not show who coined it. Hill and Kastner created the "Pools of Storage" category.

| Analyst | Practice |
|---|---|
| David Hofferberth | PSA |
| Christopher Fletcher | CRM |
| Jack Maynard | EAS |
| Valerie O'Connell | Enterprise Management |
| Wayne Kernochan | Platform Infrastructure |
| Joyce Becknell + James Gruener | Platforms Group |
| David Alschuler | B-to-B e-Business & SCM |
| Tim Minahan | Supply Chain Management / e-Procurement / e-Sourcing |

### Citing a study

Each study's `datapackage.json` carries a stable `study_id` and a Schema.org `Dataset` descriptor in `schema/schema_org.json`. Cite by `study_id` plus the path to the package directory. See citation rules below.

### License & citation

Structured artifacts (CSVs, descriptors, code, schemas, READMEs) are released
under **CC-BY-4.0** — see [`LICENSE`](./LICENSE) for the full text. Original
source content (analyst studies, trade-press articles, vendor brochures,
photographs, etc.) remains the property of its respective rights holders.

For academic / data-set citation, use [`CITATION.cff`](./CITATION.cff) or:

> Kastner, Peter S. (2026). *Kastner IT Research Archive*, version 2.4.0.
> Licensed under CC-BY-4.0. DOI: 10.5281/zenodo.20245076.

Version history: [`CHANGELOG.md`](./CHANGELOG.md) and [`releases/`](./releases/).

---

---

## For data engineers and analysts

### Master tables (repository root)

| File | Contents |
|---|---|
| `_master_studies.csv` | One row per study, including the prescience rating and, for some, the frozen 3-year and 5-year verdicts |
| `_master_observations.csv` | Every structured observation |
| `_master_entities.csv` · `_master_technologies.csv` | Per-study entity and technology rows |
| `_master_entity_studies.csv` · `_master_tech_studies.csv` | Entity→study and technology→study bridges |
| `_known_entities.csv` · `_known_technologies.csv` | Deduplicated entity and technology caches |
| `_master_codes.csv` | Controlled vocabulary for observation types |
| `_master_prescience_scores.csv` | Observation-level long-horizon (holistic) scores |
| `_master_prescience_short_horizon.csv` | Observation-level 3-year and 5-year scores, frozen June 2026 |
| `_master_quotations_prescience.csv` | Scored Kastner press quotations |
| `_master_player_rebuttals.csv` | Author rebuttals of scorer verdicts |
| `_master_entity_field_conflicts.csv` | Entity-field conflict audit |
| `_prediction_outcome_links.csv` | Links from predictions to observed outcomes |
| `_collection_stats.csv` | Per-collection statistics |

Row counts are in [`ARCHIVE_STATS.md`](./ARCHIVE_STATS.md). When in doubt, the `_master_*.csv` files are the source of truth.

### Per-study layout (Frictionless Data Package)

```
<study-slug>/
├── datapackage.json             # Frictionless descriptor (resources, schemas)
├── README.md                    # Human-readable narrative
├── data/
│   ├── studies.csv              # 1 row of study metadata
│   ├── entities.csv             # Organizations / people referenced
│   ├── technologies.csv         # Technologies with lifecycle stage
│   ├── observations.csv         # Structured analytical observations
│   └── codes.csv                # Controlled vocabulary for observation_type
├── schema/
│   └── schema_org.json          # Schema.org Dataset metadata
├── source/                      # Original source PDFs / docs / extracted text
└── scripts/
    └── demo_analysis.py         # Self-contained validation + demo
```

### Canonical CSV schemas

**`studies.csv`** (per-study package) — 16 columns: `study_id, title, author, date, type, subject_domain, methodology, source_file, abstract, license, importance, importance_rationale, relevance, relevance_rationale, prescience, prescience_rationale`. The aggregate `_master_studies.csv` carries **4 additional v2.0 columns** — `prescience_3y_enum, prescience_3y_rationale, prescience_5y_enum, prescience_5y_rationale` (20 columns total).

**`entities.csv`** — 9 columns: `entity_id, entity_name, entity_type, sector, status, successor, years_active, study_id, notes`.

**`technologies.csv`** — 9 columns: `tech_id, tech_name, category, vendor, era, lifecycle_at_study, lifecycle_current, study_id, notes`.

**`observations.csv`** — 12 columns including `obs_id, study_id, entity_id, tech_id, observation_type, finding, evidence, confidence, importance, relevance, prescience, notes`.

All CSVs follow §16.5 write rules: `csv.writer` with `quoting=csv.QUOTE_ALL`, lowercase ratings (`low | medium | high`), license string `CC-BY-4.0`, lowercase confidence.

### Quickstart — pandas

```python
import pandas as pd

studies = pd.read_csv("_master_studies.csv")
obs     = pd.read_csv("_master_observations.csv")
ents    = pd.read_csv("_known_entities.csv")    # deduped
techs   = pd.read_csv("_known_technologies.csv")  # deduped

# How many high-prescience studies per author/employer combo?
(studies[studies.prescience == "high"]
   .groupby("author")
   .size()
   .sort_values(ascending=False)
   .head(10))

# Top 20 entities by observation count
(obs.merge(studies[["study_id", "date"]], on="study_id")
    .groupby("entity_id").size()
    .sort_values(ascending=False).head(20))

# All studies authored by Kastner
kp = studies[studies.author.str.contains("Kastner", na=False)]
```

### Quickstart — DuckDB

```python
import duckdb

con = duckdb.connect()
con.execute("""
  CREATE VIEW studies     AS SELECT * FROM read_csv_auto('_master_studies.csv');
  CREATE VIEW observations AS SELECT * FROM read_csv_auto('_master_observations.csv');
  CREATE VIEW entities    AS SELECT * FROM read_csv_auto('_known_entities.csv');
  CREATE VIEW techs       AS SELECT * FROM read_csv_auto('_known_technologies.csv');
""")

# Most-cited technologies across the whole archive
con.sql("""
  SELECT t.tech_name, COUNT(*) AS n_obs
  FROM observations o
  JOIN techs t ON o.tech_id = t.tech_id
  GROUP BY t.tech_name
  ORDER BY n_obs DESC
  LIMIT 25
""").show()

# High-prescience observations from the 1990s, with study context
con.sql("""
  SELECT s.date, s.title, o.finding
  FROM observations o
  JOIN studies s USING (study_id)
  WHERE o.prescience = 'high'
    AND s.date BETWEEN '1990-01-01' AND '1999-12-31'
  ORDER BY s.date
""").show()
```

For a fully pre-built DuckDB database and Parquet exports against these same masters, see the companion **Kastner Aberdeen Wiki** at `~/Repos/kastner-aberdeen-wiki/` ([shorttack/kastner-aberdeen-wiki](https://github.com/shorttack/kastner-aberdeen-wiki)).

### Ingestion and maintenance

Studies are added with the [`archival-ingest`](./_skills/archival-ingest/SKILL.md) skill (v26): one record per title, always the deepest version, and every claim checked against the exact words of its source. The ingest script proposes rows and writes nothing until it is given `--commit`:

```bash
python3 scripts/ingest_harvest_v7.py --work WORK_FOLDER
```

Every study is audited at three layers: per-study referential integrity (A), CSV write validation (B) and cross-study cache integrity (C).

The masters feed a six-phase rebuild of the companion wiki (`scripts/pipeline_canonical_v14.sh`, phases in `scripts/build/`) and the prescience passes. The skills in [`_skills/`](./_skills/) document each operation:

| Skill | Purpose |
|---|---|
| `archival-ingest` | Add source documents as study metadata and quote-checked claims |
| `archive-queue-ingest` | Daily Markdown ingest with duplicate checks |
| `expand-pc-deals` | Re-extract the PC Deals sub-corpus as per-SKU price journeys |
| `kastner-archive-pipeline` | Master edits, backfills, wiki/DuckDB rebuilds, prescience scoring |
| `kastner-wiki-builder` | Build the Obsidian + DuckDB + embedding wiki from the masters |
| `duckdb-queries` | Read-only SQL and semantic retrieval over the archive |
| `kastner-longitudinal-study-builder` · `kastner-build-study-on-mac` | Build longitudinal studies from archive evidence |
| `florida-changes` | Batch new FLORIDA evidence into scheduled correction sweeps |
| `local-model-upgrade-gates` | Evaluate a new local model before adopting it |
| `kastner-github` · `kastner-eod` · `kastner-new-day` | Commit, release and session mechanics |

The skills were written for the maintainer's own agent (Claude since January 2027, Perplexity before) and refer to his local paths; adapt them before use elsewhere.

## Versions

Release notes for every version are in [`releases/`](./releases/); the summary is in [`CHANGELOG.md`](./CHANGELOG.md). Each GitHub release is archived on Zenodo under the concept DOI [10.5281/zenodo.20245076](https://doi.org/10.5281/zenodo.20245076).
