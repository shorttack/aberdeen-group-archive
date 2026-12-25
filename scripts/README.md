# scripts

| Path | Contents |
|---|---|
| `pipeline_canonical_v7.sh` | The canonical six-phase rebuild of the wiki, DuckDB and parquet layer from the masters |
| `build/` | Pipeline phases (`01_load_csvs` … `06_emit_scaffolding`) and their references |
| `run_prescience_pass_c_v7.py`, `promote_pass_c_v7_to_master_v1.py`, `recompute_rule_a_verdicts_batch_v1.py` | Long-horizon prescience scoring, promotion and verdicts |
| `generate_archive_stats_v2.py` | Writes `ARCHIVE_STATS.md` from the master CSVs (`--commit`); the integrity check fails if the two disagree |
| Other `*_v<N>` scripts | Single-purpose maintenance, backfill and audit scripts |

Script names carry a version suffix; a higher number supersedes a lower one. The `kastner-archive-pipeline` skill in `_skills/` documents which version of each step is current.
