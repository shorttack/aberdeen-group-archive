# Decisions log entry — 2026-12-25 (Storage study approved and added)

**Decision:** Pete approved the storage narrative, cleared the private papers it quotes, and approved adding it to the masters.

- **Title:** *There Are No Categories of One: Maxtor, Aberdeen and Midline Storage, 1994–2026*
- **Record:** `2026-kastner-maxtor-midline-storage`, 20 records, not scored for prescience. Full text in `kastner-author/`. Volume 3 now lists nine studies.
- **Final copy:** `~/Archive/Kastner_Only/Memoirs, Volume 2/final/STORAGE_NARRATIVE_KASTNER_v5-final.md` (SHA-256 `cec161fa9d682f3233834a4b9a691de67b8790277e4b79775a5f27e5b0548e91`)
- **Masters:** studies 1,558 to 1,559; observations 25,568 to 25,588.

**Corrected**

- The two records of Pete's Computerworld file copy (`computerworld-ilm-waiting-2004`, `computerworld-ilm-article-15f604`) now carry the published title and date, August 18, 2004, and point to the published article's own record, `a-six-step-recipe-for-adopting-ilm-over-8cb71a`. The document text is unchanged.
- The README no longer says who coined "midline storage." The earliest known use is Aberdeen's survey report of May 20, 2003; the files do not show who said it first.

**Script:** `scripts/add_storage_study_v1.py`

**Open:** the integrity check fails on G1 (257 studies against a baseline of 63) because of the new prescience thresholds set earlier on 2026-12-25, not because of this change. G4 rose from 651 to 652, as expected for one new unscored study. The baseline has not been re-frozen.
