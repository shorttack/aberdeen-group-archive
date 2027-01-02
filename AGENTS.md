# AGENTS.md — Kastner IT Research Archive

Operating rules for coding agents (Claude Code first; also Codex and others) working in
`shorttack/aberdeen-group-archive`. Read before editing anything. The README is for researchers;
this file is for agents.

Claude has run the archive since January 1, 2027. Perplexity did before that. Scripts it wrote are kept; the newest
`_vN` is the one to use.

## Where things live (Pete's Mac)

| What | Path |
|---|---|
| This repo (git working tree, masters at root) | `~/Archive/aberdeen-group-archive/` |
| Scripts Pete runs | `~/Archive/scripts/` (mirrors `scripts/` here) |
| Agent backups, audits, scratch (git-ignored) | `~/Archive/Claude-Only/` — never `/tmp`. Work before 2027 is in `~/Archive/Perplexity_Only/`: read it, do not add to it |
| Agent reference notes: schemas, canonical IDs, pipeline and Ollama gotchas (git-ignored) | `Perplexity_Reference/` in this repo — renamed from `Perplexity_Only/` on 2026-12-23. Not the same folder as `~/Archive/Perplexity_Only/` |
| Live wiki + DuckDB (`kw ask` target) | `~/Repos/kastner-aberdeen-wiki/` and `.../db/kastner.duckdb` |
| Read-only MCP bridge, for chat programs that cannot run commands on the Mac | `~/Repos/mac_mcp_bridge/` |
| Private source PDFs and copyrighted captures (`shorttack/kastner-restricted-sources`, private) | `~/Repos/kastner-restricted-sources/` — never copy into this repo. FLORIDA press and mirror captures are in its `florida/`; `FLORIDA/PDFs/press` and `FLORIDA/PDFs/mirrors` here are git-ignored symlinks to them |

`~/Archive/` moved off the iCloud-synced Desktop on 2026-12-21; `~/Desktop/Archive` is a symlink to it, so
older paths still work. Prefer `~/Archive/` in new scripts and docs.

`Pete_Only/` never goes to GitHub. This repo is public: no credentials, tokens or personal data in
any committed file, commit message or log.

## Hard rules

1. **Masters are truth.** The `_master_*.csv` files at the repo root are canonical; parquets and the
   DuckDB are derived. Never edit parquets or DuckDB tables directly.
2. **Ask before changing master shape.** Adding, removing, renaming or moving a master column or a
   master file needs Pete's explicit permission. Row edits go through a versioned apply script.
3. **Apply-script invariants.** Dry-run by default, `--commit` to write; backup first
   (`.bak_<reason>_<UTC>Z` or `Claude-Only/backups/`); `csv.QUOTE_ALL` on every write;
   print row counts before/after.
4. **Version every script and doc** `_v1`, `_v2` … and never overwrite a shipped version. A file whose name is fixed
   (`SKILL.md`, for example) carries its version inside.
5. **Deletions go to the Trash**, not `rm`. Removed repo files: `git rm` only after Pete approves.
6. **Pin the interpreter.** Use `/usr/local/bin/python3` (pandas + pyarrow + duckdb); Homebrew's
   `python3` lacks pyarrow.
7. **Bash blocks Pete pastes** start with an explicit `cd` and run independently.
8. **No commits mid-session** unless Pete asks; end-of-day ships one batch commit per repo
   (`kastner-eod` skill). Commit messages end with the `Co-authored-by` trailer when an agent wrote
   the change.
9. **Never force-push `main`** without first pushing an archival tag of the old head.
10. Before giving Pete a runnable script, state its rationale, scope and risks.

## Checks to run

```bash
cd ~/Desktop/Archive/aberdeen-group-archive
/usr/local/bin/python3 scripts/audit_master_integrity_v8.py --archive . \
  --baseline scripts/ci/master_integrity_baseline_v1.json \
  --out ../Claude-Only/audits/master_integrity_$(date -u +%Y%m%dT%H%M%SZ)
/usr/local/bin/python3 scripts/check_commit_refs_v2.py --repo aberdeen-group-archive=. \
  --repo kastner-aberdeen-wiki=$HOME/Repos/kastner-aberdeen-wiki \
  --out ../Claude-Only/audits/commit_refs_$(date -u +%Y%m%dT%H%M%SZ).csv
```

The same integrity gate runs on every push in `.github/workflows/archive-integrity.yml`. It fails only
on regression against the frozen baseline; re-freeze with `--write-baseline` after Pete approves fixes.

## Pipeline

After a masters edit: `bash ~/Desktop/Archive/scripts/pipeline_canonical_v14.sh --commit --only 1,2`
(Phase 1+2). Phases 3–6 (pages, indices, embeddings, scaffolding) only when `kw ask` or README counts
must change; see the `kastner-archive-pipeline` skill in `_skills/`. Shape-audit before and after.

## Local models

`scripts/local_models_v1.py` says which local model does which job (sorting, source checks, `kw ask`, wiki summaries,
voice, search). Import it; do not hard-code a model name. Run it to check the models are installed. Picks are frozen until
2027-03-24. No local model is approved for prescience scoring. The Perplexity Sonar scorers (`run_prescience_pass_c_*`,
`run_prescience_short_horizon_*`, `score_quotations_*`) are retired: do not run them; see `archival-ingest`. Ollama needs `"think": false` at the top level of a request;
nested under `options` it is ignored and the answer can come back blank.

## FLORIDA

New FLORIDA evidence is cached in `FLORIDA/PENDING-CHANGES.md` and applied in scheduled sweeps (the
`florida-changes` skill). Do not edit the eight published papers ad hoc. OCR quotations need Pete's
check against the page image before they are printed.

## Worklist

`_master_worklist.csv` and `_master_sessions.csv` are canonical. `in-process/WORKLIST.md` is a rendered view: never edit it by
hand. Use `scripts/wl_v2.py` (`show`, `add`, `edit`, `close`, `defer`, `drop`), then `scripts/render_worklist_v2.py --write`.

## Which scripts folder

| Folder | Holds |
|---|---|
| `scripts/build/` | The numbered pipeline phases (01 to 07) and their helpers |
| `scripts/` | Everything else: the pipeline runner, apply scripts, audits, ingest, worklist |
| `~/Archive/scripts/` | The copy Pete runs from. Copy a new pipeline script there and here in the same session |
| `~/Repos/kastner-aberdeen-wiki/scripts/` | What the `kw` command calls: `kw_ask.py`, `kw_note.py`, `verify.py` |

## Skills

The archive's own skills are in `_skills/` (ingest, pipeline, GitHub, EOD, FLORIDA,
DuckDB queries). Prefer them over re-deriving procedures.
