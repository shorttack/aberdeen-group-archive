# Decisions log entry — 2026-12-21 (ERP Beyond SAP longitudinal narrative accepted; ERP tag and date fix applied)

**Date:** 2026-12-21
**Session arc:**
1. Proposed 25 longitudinal candidates and researched the top five.
2. Set the build order: ERP, then HP, then Storage.
3. Built the ERP Beyond SAP study through all three Mode A phases: dossier, Kastner enrichment, narrative.
4. Along the way, fixed the over-applied ERP subject tag and the misdated studies in the masters.

## Decision 1 — ERP narrative accepted

- **Title:** *Nobody Owned the Decisions: ERP Beyond SAP, 1994–2006* (with a 2027 coda).
- **Thesis (Kastner):** ERP applications, SAP's above all, were hard to implement because they demanded so many user decisions, down to invoice detail.
- **Accepted by Pete:** 2026-12-21. The opening section was approved first, for voice; the full narrative was accepted after that.
- **Size:** about 5,300 words. It has a prologue, six chapters, a "what I got right, what I got wrong" reckoning, and the coda.
- **Citations:** 50 superscript citations. 46 are archive study_ids, and 4 are external web sources used only in the coda. Two archive citations are secondary sources (`adl-commercial-engagements-kastner-1972-1979-b8b001`, `volume-1-ch09-expert-witness-technology-on-trial-1992-2015`). The 2001 white papers are disclosed as Oracle-sponsored.
- **Facts on Pete's authority:** the Ocean Spray and USM facts come from memoir Vol. 2 Ch. 2 v4 (*Nobody Owned the Test*) and the Massachusetts court record it cites. That chapter is not yet in the archive.

### Stored with the other 2026 longitudinal studies (Memoirs, Volume 3 set)

| File | Location |
|---|---|
| Final narrative | `~/Desktop/Archive/Kastner_Only/Memoirs, Volume 2/final/ERP_NARRATIVE_KASTNER_v1-final.md` (SHA-256 `63a12657d6965255452e06053cb8e3bb8413de4d64060e30850ad3373dde03ff`) |
| Dossier v2 | `~/Desktop/Archive/Kastner_Only/Memoirs, Volume 2/ERP_DOSSIER_v2.md` |
| Working set (dossier v1/v2, tagged drafts, citation converter, extraction scripts) | `~/Desktop/Archive/Perplexity_Only/erp_study_20261221/` |

The folder is named "Volume 2" on disk but holds the 2026 longitudinal finals that make up the Volume 3 set. On 2026-12-21, with Pete's approval, the whole folder was moved unchanged from `~/Downloads/` to `~/Desktop/Archive/Kastner_Only/` (Pete's local-only staging folder, not in any repo). It was not renamed. `Memoirs production plan.txt` stays in Downloads; per Pete it is not a production plan for this set.

### Not done (needs separate approval)

The narrative is **not** registered in `_master_studies.csv` as a `2026-kastner-*` study, and it is not packaged under `kastner-author/`. That would be Mode B integration (Gates 5–6): a new master row, observations, Pass C scoring and a wiki rebuild.

## Decision 2 — ERP subject-tag and date fix applied (value-only, plus approved duplicate removal)

- **Script:** `Perplexity_Only/erp_study_20261221/apply_erp_fix_v2.py`. It was applied at 2026-12-21T19:15:56Z.
- **Backup and audit:** `Perplexity_Only/backups/erp_fix_20261221T191556Z/`, containing six pre-change masters and `erp_fix_v2_applied.csv`, which lists 152 changes.
- **Pete's decisions:**
  1. HCM studies, more than 5 of them, get the new value `human-capital-management`.
  2. Remove the AIM and Examen duplicates. Removed: `2004-aimsnapshot-6c49f0` and `2004-examensnapshot-171cca`. Kept, and re-dated to 2004: `aimsnapshot-8adfd4` and `examensnapshot-cf83e1`.
  3. Fix the dates (15 studies).
  4. Re-tag the curated ERP core to `ERP` (21 studies).
- **Other changes:** 39 corrections to v1 keyword-rule picks. The Oracle–PeopleSoft outcome now reads "Agreed December 2004; closed January 7, 2005."
- **Invariants:** byte-identical round-trip on untouched rows; column counts unchanged; row deltas of −2 only in studies, observations, prescience_scores and tech_studies.
- **Rebuild:** `pipeline_canonical_v4.sh --commit --only 1,2` returned PIPELINE_STATUS OK. Shape after the rebuild: 1515 studies, 25194 observations, 3324 entities, 4401 technologies, 913 high-prescience studies, 17030 short-horizon scores, 798 short-horizon verdicts.
- **Wiki:** the two removed study pages were moved to the Trash. A targeted Phase 3 refresh covered 124 studies (42 tier-1). Phases 4–6 followed, with 10,942 pages re-embedded; the run finished DONE at 2026-12-21T19:28:58Z. Log: `logs/erp_fix_wiki_refresh_20261221.log`.
- **Not yet committed:** ships with the EOD close.

## Open items

1. **Crossroads tagline.** The archive stores "process wear" (study title and `crossroads-ad-process-wear-enterprise-apps-9c8527-OBS-003`); Pete's correction is "processware". Queue it for the next value-fix batch.
2. **More likely duplicates:**
   - Dell, New Media and Silverpop pairs;
   - PSA 2001;
   - the financial value chain pair;
   - `09010005`;
   - Aberdeen collateral pairs;
   - three copies of Jones's Apps World 2002 piece.
3. **HCM studies outside the ERP tag** (six) still sit under other values.
4. **Possible founding-year dates** on about 14 more vendor snapshots dated 1983–1998.
5. **Memoir Vol. 2 Ch. 2 v4** is not yet ingested.
6. **Next longitudinal builds:** HP After the Minicomputer, then The Storage Pyramid.
