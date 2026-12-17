# Aberdeen Archive v2.3.0 — repository cleanup

Structural release. No study, observation, entity, technology or prescience data changed.

## Removed from the repository
- Backup copies of the master CSVs (`*.bak_*`, `_local_backups/`) and `.applied_*` logs.
- Agent session leftovers: session checkpoints, dated WORKLIST copies, the v1.5 and May 2026 weekend reports, `v2_handoff/`, `staging/`, `passb_batch/`, `logs/`, `_ops/`, `_archive/`, `scripts/_legacy/`, and superseded script versions not referenced by any current script.
- Four stale branches: `kastner-only-setup`, `probe-2026-06-14`, `salvage-audit-2026-06-14`, `v2.0-docs`.

## History rewritten
Git history now carries only files present in the current tree, so clones are smaller. Commit hashes cited before this release no longer resolve on GitHub; tags were rewritten in place. Earlier Zenodo records are unaffected.

## Added
- `_skills/`: the 13 current archive skills (archival-ingest, archive-queue-ingest, duckdb-queries, expand-pc-deals, florida-changes, kastner-archive-pipeline, kastner-build-study-on-mac, kastner-eod, kastner-github, kastner-longitudinal-study-builder, kastner-new-day, kastner-wiki-builder, local-model-upgrade-gates).
- Nine per-cluster entity alias maps at the repo root, beside the existing SAP map.
- `.gitignore` rules that keep backups and session leftovers out of future commits.
