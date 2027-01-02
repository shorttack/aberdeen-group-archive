---
name: archive-queue-ingest
description: "Daily-driver markdown ingest for Pete Kastner's Aberdeen archive. Use when asked to ingest from the queue, process the ingest queue, check for duplicates in the archive, recurse the archive-ingest directory, move new markdown studies through dedupe + add-study, or add a markdown file to the archive without going through the heavyweight archival-ingest pipeline. Markdown-only — defers to archival-ingest v20 for PDF, DOCX, XLSX, and observation extraction. Successor to archival-ingest v20 for the lightweight daily case."
metadata:
  author: pete-kastner
  version: '2'
---

# Archive Queue Ingest

> **Who runs this.** Since January 1, 2027, Claude runs the archive, working directly on Pete's Mac. This skill was first written for Perplexity. Where an older passage still says `pc bash -- '...'`, run the command itself; for `pc push` or `pc pull`, copy the file; "sandbox", "workspace" and "bridge" all mean this Mac. Work files go in `~/Archive/Claude-Only/work/`, backups in `~/Archive/Claude-Only/backups/`. `~/Archive/Perplexity_Only/` holds older material: read it, do not add to it. What needs Pete's approval has not changed.

## When to Use This Skill

Use this skill when Pete asks to:

- "Process the ingest queue" / "Run the queue" / "Ingest from queue"
- "Check for duplicates in the archive against `<file>` or `<directory>`"
- "Recurse `~/Desktop/Archive/_ingest_queue/` and triage"
- "Add `<markdown-file>` to the archive" (single-file path)
- "Reject the dupes, keep the new ones"

**Do not activate for:**

- PDF, DOCX, XLSX, EPUB, or any non-markdown source — defer to **`archival-ingest`** v20
- Observation extraction (Pass A / B / C) — defer to **`archival-ingest`** v20
- Full data-layer rebuilds — defer to **`kastner-archive-pipeline`**
- GitHub commit mechanics — defer to **`kastner-github`** (this skill calls it for EOD ship)
- Memoirs that go to `kastner-author/memoirs/` straight from chat attachments — that's a one-off commit, not a queue

This is the **markdown-only, daily-driver** path. Heavyweight ingest stays in v20.

## Design philosophy

- **Append-only at the queue level.** Files in `_ingest_queue/` are read but not modified in place — they get moved out (to canonical destination or to `_rejects/`).
- **Forever-archive principle.** Duplicates go to `_rejects/<reason>/`, never deleted.
- **Pete-in-the-loop.** Every new study commit gets a confirmation step before write — the skill prepares the disposition, surfaces a one-screen summary, Pete approves.
- **Dry-run is default.** All scripts default to dry-run; `--commit` is opt-in (matches `kastner-archive-pipeline` Workflow A invariants).
- **Producer/consumer contract.** Writes to `_master_studies.csv` use the canonical 16-column schema (see §"Master schema" below). Gotcha 9 from `kastner-archive-pipeline` applies: never drift the schema without verifying consumers.

## Directory layout

The skill expects the following on Pete's Mac (`scott`):

```
~/Desktop/Archive/
├── _ingest_queue/                              ← drop new markdown files here
│   ├── *.md                                    ← raw input files
│   └── _rejects/                               ← duplicates land here, organized by reason
│       ├── content_hash_match/                 ← same body content as an existing study
│       ├── study_id_match/                     ← frontmatter study_id already exists
│       ├── title_slug_match/                   ← derived slug collides with existing
│       └── path_collision/                     ← target file already exists at destination
├── archive_masters/
│   └── _master_studies.csv                     ← source of truth, 16-column schema
└── scripts/
    └── queue_ingest_v1.py                      ← the recursion + dedupe driver (this skill writes it)
```

If `~/Desktop/Archive/_ingest_queue/` does not exist at first invocation, the skill creates it (including `_rejects/` and the four reason subdirs) and reports an empty-queue exit.

## Workflow A: Process the queue (typical invocation)

Use when Pete says "run the queue" or "process the ingest queue".

### Step 1: Discover

Recurse `~/Desktop/Archive/_ingest_queue/` (excluding `_rejects/`) collecting every `*.md` file. Report count to Pete:

```
Queue: 7 markdown files found.
  3 already exist in archive (duplicates → _rejects/)
  4 are new candidates for ingest
```

### Step 2: Dedupe pass

For each queued markdown file, compute three signals and check each against the archive:

1. **Content hash:** SHA-256 of file body (excluding leading YAML frontmatter if present). Compare against precomputed hashes of all existing wiki markdown + `kastner-author/` markdown. Match → reject as `content_hash_match/`.
2. **Frontmatter `study_id`:** if present, check against `_master_studies.csv` `study_id` column. Match → reject as `study_id_match/`.
3. **Title slug:** derive from frontmatter `title` (or file basename if no frontmatter), kebab-case. Compare against existing wiki slugs (`wiki/studies/*.md`, `kastner-author/*/*.md`). Match → reject as `title_slug_match/`.

Files matching any of (1), (2), (3) are moved to `_ingest_queue/_rejects/<reason>/<filename>`. The original mtime is preserved (Python `shutil.move` does this by default on the same filesystem).

For files that pass all three checks: report as candidates and proceed to Step 3.

### Step 3: New-candidate triage (per file)

For each new candidate, derive a proposed disposition and surface to Pete one at a time (or batched if Pete says "show me all then commit"). The proposed disposition is a dict:

```python
{
  "source_path": "~/Desktop/Archive/_ingest_queue/<filename>.md",
  "proposed_destination": "<one of: wiki/studies/, kastner-author/memoirs/, kastner-author/essays/, OTHER>",
  "proposed_slug": "<derived-kebab-case>",
  "proposed_study_id": "<generated, if going to wiki/studies/>",
  "proposed_master_row": {
    "study_id": "...",
    "title": "...",
    "author": "...",
    "date": "...",
    "type": "...",
    "subject_domain": "...",
    "methodology": "...",
    "source_file": "<filename>.md",
    "abstract": "...",
    "license": "CC-BY-NC-SA-4.0",  # default unless overridden
    "importance": "",  # left empty for Pete's later scoring
    "importance_rationale": "",
    "relevance": "",
    "relevance_rationale": "",
    "prescience": "[DEFERRED]",
    "prescience_rationale": ""
  },
  "extraction_confidence": "<high | medium | low>",
  "needs_pete_review": ["<list of fields that look uncertain>"]
}
```

Surface each proposed disposition with the `extraction_confidence` and `needs_pete_review` fields prominent. Pete approves, modifies, or rejects each.

### Step 4: Commit (only after Pete approves each disposition)

For each approved disposition:

1. Backup `_master_studies.csv` to `_master_studies.csv.bak_queue_ingest_<utc-stamp>Z`
2. Append the new row to `_master_studies.csv` using `csv.QUOTE_ALL` (mandatory — see Gotcha below)
3. Move the source file from `_ingest_queue/` to the proposed destination
4. Print a one-line audit row per file: `INGESTED <study_id> <proposed_destination>/<slug>.md FROM <source_filename>`

Audit trail goes to `~/Desktop/Archive/_ingest_queue/_audit_<utc-stamp>Z.txt` listing every file processed (rejected or ingested) with timestamps and destinations. This audit is committed to the repo via `kastner-github` skill on next EOD batch.

### Step 5: Hand off

After commit, remind Pete:

- "N studies added; M duplicates rejected. Audit: `~/Desktop/Archive/_ingest_queue/_audit_<utc-stamp>Z.txt`"
- "Run Phase 1+2 to refresh data layer: `kastner-archive-pipeline` Workflow B / Workflow C."
- "If any new studies should appear in `kw ask` retrieval, also run Phases 3-5."
- "EOD batch commit will ship: master CSV diff + audit + any new wiki pages. Use `kastner-github` skill."

## Workflow B: Single-file add (one-off)

Use when Pete says "add `<file>` to the archive" or drops a single attachment.

1. Place the file (or attached file content) into `~/Desktop/Archive/_ingest_queue/`
2. Run Workflow A on that single file
3. Same dedupe → triage → commit flow

This collapses to the queue path so there's exactly one ingest code path. No special-casing for single files.

## Master schema (mandatory contract)

`_master_studies.csv` has 16 columns, double-quoted, header at row 1:

| # | Column | Required for new row? | Default if not extracted |
|---|---|---|---|
| 1 | `study_id` | Yes | Generated: `study-<slug>-<6-char-hash>` |
| 2 | `title` | Yes | Required for ingest |
| 3 | `author` | Yes | `Kastner, Peter S.` (default; override from frontmatter) |
| 4 | `date` | Yes | Extract from frontmatter or filename; else prompt Pete |
| 5 | `type` | Yes | Inferred: `memoir`, `essay`, `methodology`, `study`, etc. |
| 6 | `subject_domain` | Yes | Inferred from content; else "" |
| 7 | `methodology` | No | Inferred from frontmatter; else "" |
| 8 | `source_file` | Yes | Original filename |
| 9 | `abstract` | Yes | First paragraph; else empty string |
| 10 | `license` | Yes | `CC-BY-NC-SA-4.0` (default) |
| 11 | `importance` | No | "" (Pete scores later) |
| 12 | `importance_rationale` | No | "" |
| 13 | `relevance` | No | "" |
| 14 | `relevance_rationale` | No | "" |
| 15 | `prescience` | No | `[DEFERRED]` |
| 16 | `prescience_rationale` | No | "" |

**Empty-string convention:** fields not extracted are written as `""` (double-quoted empty), NOT `NULL` or omitted. Phase 1's CSV reader expects strings; null handling is downstream.

## Gotchas (lessons codified from kastner-archive-pipeline + archival-ingest)

### Gotcha 1: Always `csv.QUOTE_ALL`

Pete's standing rule: *"Hard double-quotes absolutely need escape or the row count in the CSV gets screwed up."* Every CSV write — without exception — uses `csv.QUOTE_ALL`. Even if the field has no special characters today, the policy is uniform quoting.

### Gotcha 2: Backup before write

Convention from `kastner-archive-pipeline` Workflow A:
- `_master_studies.csv.bak_queue_ingest_<utc-stamp>Z`
- UTC timestamp, format `YYYYMMDDTHHMMSSZ`
- Backup BEFORE the write, not after

### Gotcha 3: Forever-archive — `_rejects/` not `rm`

Duplicates are moved to `_rejects/<reason>/`, never deleted. This serves two purposes: audit trail of what came through the queue, and recovery path if a "duplicate" decision turns out wrong.

### Gotcha 4: Producer/consumer contract — 16-column schema

If the master schema changes (new column added per `kastner-archive-pipeline` Workflow A), the skill's row-builder MUST be updated too. Run a one-time `head -1 _master_studies.csv` check at the top of every queue_ingest run; if the column count differs from 16, abort with a clear error.

### Gotcha 5: Slug derivation is deterministic

The slug for a new study is derived as:
```python
slug = re.sub(r'[^a-z0-9-]', '-', title.lower())
slug = re.sub(r'-+', '-', slug).strip('-')
slug = f"{slug[:60]}-{hashlib.sha256(content.encode()).hexdigest()[:6]}"
```

The 6-char hash suffix ensures uniqueness even for similar titles. Same input always produces the same slug — the dedupe pass relies on this.

### Gotcha 6: Frontmatter is optional but respected

If the markdown file has YAML frontmatter, it's the most authoritative source. The skill reads frontmatter first and uses extracted/inferred values only for missing fields:

```yaml
---
title: "The Long View"
author: "Kastner, Peter S."
date: 2026-05-30
type: essay
subject_domain: technology-history
license: CC-BY-NC-SA-4.0
---
```

If frontmatter has a `study_id`, the skill validates that ID isn't already in the master CSV before using it. If it is, that's a `study_id_match/` reject.

### Gotcha 7: Defer to archival-ingest v20 when out of scope

If a queued file is NOT markdown (e.g., `.pdf`, `.docx`, `.xlsx`), the skill prints a one-line notice and moves it to `_rejects/non_markdown/`. Pete then runs `archival-ingest` v20 on that file separately. This skill does not attempt PDF text extraction or any non-markdown parsing.

## The driver script

The skill's heart is `queue_ingest_v1.py` — a single Python file Pete runs after `git pull && cp`:

```bash
python3 ~/Desktop/Archive/scripts/queue_ingest_v1.py            # dry-run
python3 ~/Desktop/Archive/scripts/queue_ingest_v1.py --commit   # apply changes
python3 ~/Desktop/Archive/scripts/queue_ingest_v1.py --file path/to/specific.md  # single file
```

The script is structured in three phases mapping to Workflow A Steps 1-4:

1. `discover()` — walk `_ingest_queue/`, build candidate list
2. `dedupe()` — compute three signals per file, route duplicates to `_rejects/<reason>/`
3. `triage_and_commit()` — for survivors, derive disposition + commit (with `--commit`) or print dry-run summary

The script delivery follows the `kastner-github` protocol:
1. Author script in workspace (`~/Archive/Claude-Only/work/queue_ingest_v1.py`)
2. Commit to `shorttack/aberdeen-group-archive/scripts/queue_ingest_v1.py` via `gh api`
3. Pete `git pull && cp scripts/queue_ingest_v1.py ~/Desktop/Archive/scripts/`
4. Pete runs dry-run → reviews → `--commit`

## Pre-flight checklist (run through before any --commit)

1. Does `~/Desktop/Archive/_ingest_queue/` exist? If not, create it with subdirs.
2. Run `discover()` and report the count.
3. Run `dedupe()` and report rejects per reason.
4. For each new candidate, surface `proposed_disposition` to Pete for approval.
5. **Did I verify the master schema is still 16 columns?** (Gotcha 4)
6. **Did I back up `_master_studies.csv` before any write?** (Gotcha 2)
7. **Is the CSV write using `csv.QUOTE_ALL`?** (Gotcha 1)
8. Is the audit file written to `_ingest_queue/_audit_<utc-stamp>Z.txt`?
9. After ingest, did I remind Pete to run Phase 1+2 (and possibly 3-5) via `kastner-archive-pipeline`?
10. Is the EOD ship path through `kastner-github`?

## Cross-skill handoffs

- **For heavyweight ingest (PDF, observation extraction):** defer to `archival-ingest` v20
- **For data-layer rebuild after master changes:** defer to `kastner-archive-pipeline` Workflow A
- **For wiki refresh (Phases 3-6) after new studies:** defer to `kastner-archive-pipeline` Workflow C
- **For GitHub commit mechanics:** defer to `kastner-github`
- **For a new day's session start:** defer to `kastner-new-day`

## Known gaps (v1 → v2 backlog)

- **Embedding-based dedupe** — content-hash misses small edits (e.g., a typo fix on a file already in archive). A v2 feature could use bge-m3 cosine similarity > 0.95 as a soft duplicate signal.
- **Frontmatter author normalization** — variations like `"Peter S. Kastner"` vs `"Kastner, Peter S."` vs `"P. Kastner"` aren't deduped at the author field. v2 could normalize during dedupe.
- **Subject-domain inference** — currently relies on frontmatter or manual classification. v2 could use a small Ollama model to suggest a `subject_domain` based on content.
- **No auto-Phase-1+2 trigger** — the skill surfaces a reminder, but doesn't run them. A future v2 could optionally chain into `01_load_csvs_v2.py` if Pete passes `--rebuild`.
- **`kastner-author/` subdirectory taxonomy** — currently the skill guesses memoir vs essay vs other. The taxonomy is loosely defined; v2 should formalize.

## Producer/consumer impact

Writes to `_master_studies.csv` are consumed by:
- Phase 1 (`01_load_csvs_v2.py`) — reads all 16 columns
- All `v_*` DuckDB views — derived from the parquet output of Phase 1
- `kw_ask.py` — retrieves study pages
- All Phase 3 page generators that emit `wiki/studies/study-*.md`

Schema change to the master triggers Gotcha 9 fan-out review. **Verify before `--commit`.**

Moves to `wiki/studies/` or `kastner-author/*/` are consumed by:
- Phase 3 (page generation) — overwrites or extends if filename matches existing
- Phase 5 (embedding) — re-embed needed for `kw ask` to retrieve new content

If new files land in the wiki path, **the user must be reminded to run Phase 3-5** (or at minimum Phase 5) before `kw ask` will find them.
