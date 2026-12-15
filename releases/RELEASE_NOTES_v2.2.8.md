# Release v2.2.8 — Pass C completion, two verdict changes, and two pipeline fixes

**December 15, 2026**

A maintenance release covering the archive and the companion wiki (`shorttack/kastner-aberdeen-wiki`). It adds no new sources.

## Prescience scoring (Pass C v7)

- Pass C scored the 26 remaining eligible observations, spread over 22 studies: 23 by API call (sonar-reasoning-pro) and 3 skipped by rule. Observations in studies marked not-applicable stay out of scope by design. `_master_prescience_scores.csv` grows from 21,828 to 21,854 rows, and 21,601 observations now carry a long-horizon score, up from 21,575.
- The Rule A verdicts were recomputed for those studies. Two changed from low to medium:
  - *Electronic Commerce Professional Services: 1998 Practice Summary* (`ecpspr~1-4968bf`): mean 2.07 over 30 scored observations;
  - *The Business Value in IT Outsourcing* (`the-business-value-in-it-outsourcing-7d5f23`): mean 2.06 over 18.
- Studies whose verdict rationale was written by hand were left unchanged. One of them is *Founding Aberdeen, 1988–1997* (memoir Volume 1, Chapter 7). It keeps its verdict of high by Kastner's decision, although Rule A over its 105 scored observations gives a mean of 2.24 (medium).
- Verdict counts are now 472 medium and 504 low, previously 470 and 506. `ARCHIVE_STATS.md` is regenerated from the live DuckDB.
- The archive's shape is unchanged: 1,517 studies, 25,196 observations, 3,324 entities, 4,401 technologies, 913 studies with a maximum observation score of 4 or more.

## Wiki

- The 22 affected study pages were regenerated, along with the indices, the embeddings (bge-m3) and the scaffolding.
- An earlier wiki commit today carried the October 28, 2026 correction to the Tallahassee expert-witness memoir page, which now reads "mainframe plus IMS" where it read "DB2".

## Pipeline fixes

- `scripts/pipeline_canonical_v4.sh` makes two changes from v3:
  - Phase 6 now runs `06_emit_scaffolding_v6.py`. The v2 template rewrote the wiki's `.gitignore` without the lines that keep `data/embeddings.parquet` and `data/_validated/` out of git, about 98 MB of regenerated files. v6 keeps both lines. The v3–v5 files in `scripts/build/` are an older, separate lineage.
  - The `ARCHIVE_STATS.md` step now runs the repo copy `scripts/generate_archive_stats.py` and writes `ARCHIVE_STATS.md` at the repo root. v3 looked for the script in the wrong folder, so the stats file had not been regenerated since July 20, 2026.
- New script `scripts/recompute_rule_a_verdicts_batch_v1.py`, written by the agent. It recomputes Rule A verdicts after a Pass C promote and never changes a verdict whose rationale was written by hand.

## Also in this release

- The USM v. ADLS material, moved this morning to `Kastner Memoir/volume-2-ch02-usm-v-adls-turnkey-precedent/`, was released in v2.2.7.
