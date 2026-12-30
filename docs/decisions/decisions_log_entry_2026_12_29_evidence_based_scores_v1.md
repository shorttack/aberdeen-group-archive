# Decisions log entry — 2026-12-29 (evidence-based prescience scores, release v2.5.0)

All items were approved by Pete Kastner between December 27 and 29, 2026.

**Scoring approach**
- A forecasts-only pilot scored from a model's memory was rejected. Scores now rest on searched sources, and a claim with no source gets no score.
- Forecasts, judgments and advice all count.
- Three models score each claim and the median is used, so half points occur. Studies near the "high" line get a second look by one stronger model, whose scores are used.
- An evidence-based study needs at least three scored claims for a rating. High is a mean of 4.2, medium 3.0.

**Written to the masters, December 28**
- 762 studies carry evidence-based scores; 392 ratings changed.
- `_master_prescience_scores.csv`: 4,962 rows replaced, 560 added, 20,822 to 21,382 rows. 4,745 older scores on records that make no claim were retired. Records scored 1 to 5 went from 10,648 to 6,391: 4,413 evidence-based and 1,978 older.
- 241 ratings rest on three or four claims, including 91 of the 223 highs among the 762.
- The other 799 studies keep their older scores (109 of them have a rating) and still need five. The 3-year and 5-year scores are unchanged. No column was added, removed or moved.

| All 1,561 studies | High | Medium | Low | No rating |
|---|---|---|---|---|
| Before | 65 | 581 | 49 | 866 |
| After | 246 | 467 | 36 | 812 |

**Corrected**
- The Volume 3 introduction's sentence on scoring, which gave the old counts.

**Release**
- Version 2.5.0 is a clean new release. Git history and earlier Zenodo versions are left as they are.

**Tools and skills**
- Pipeline v10 and integrity check v6 follow both rules. The integrity check passed with no regression.
- Shape after the rebuild: 1,561 studies, 25,617 observations, 2,797 entities, 4,041 technologies, 921 studies with at least one score of 4 or more.

**Held for the next end of day** (added December 29, after the release)
- Show the overall prescience verdict in the text of every study page, beside the 3-year and 5-year verdicts. It is now only in the page header, which `kw ask` does not pass to the model, so `kw ask` cannot answer questions about overall ratings. Needs a new page builder version, a refresh of all 1,561 study pages and new search data. No scores or masters change. Kastner decided on December 29 to hold it until then.
