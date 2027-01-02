# How Prescience Scoring Works

*Version 2, January 1, 2027. This replaces version 1 (February 2026), which described an earlier method.*

Prescience asks one question: **did what the analyst said hold up?** It is separate from importance (how much the study mattered at the time) and relevance (how useful it is now).

Each claim gets a score. A study's rating is the average of its claims' scores. Current counts are in [`ARCHIVE_STATS.md`](../ARCHIVE_STATS.md).

## Two methods are in use

| | Evidence-based | Older |
|---|---|---|
| Used for | Most rated studies, since December 2026 | Studies not yet scored again |
| Basis | Quotations found by searching, checked against their pages | One model's assessment, with no quotations to check |
| Scored claims needed for a rating | 3 | 5 |
| How to tell | The study's `prescience_rationale` starts "Evidence rule over" | Any other text |

The rest of this guide describes the evidence-based method, except where it says otherwise.

## What gets scored

Forecasts, judgments and advice. Plain facts, product descriptions, and plans or views that belong to someone other than the analyst are not scored.

## How a claim is scored

1. **Search.** AI models search the web for what happened after the study was published, looking for evidence on both sides. Pages on archive.org are left out, and so are the study itself and the analyst's own later statements.
2. **Check the quotations.** A script looks for each quotation on the page it came from, word for word. If it is not there, it is not used.
3. **Three models score the claim:** GPT-6 Luna, MiniMax M3.1 Flash and Muse Ember. Each sees the same quotations and is told to use only those, not its own knowledge. The middle score (the median) counts if at least two of them gave one. With two scores the median can be a half point.
4. **A stronger model checks the close cases.** If a study averages from 3.5 up to 4.2 on at least three claims, it could be near the "high" line. GPT-6.2 Sol then scores all its claims, and its scores replace the medians.
5. **A second search, when Sol finds too little evidence.** Claude Haiku searches again for just those claims, told what Sol said was missing. If it finds a new quotation that passes the check, Sol looks once more. There is no third look.
6. **If Sol still gives no score,** the three-model median stands. If there is no median either, the claim gets 0 and is left out of the average.

| Score | Meaning |
|---:|---|
| 5 | Held up essentially as stated |
| 4 | Right in direction, with size or timing somewhat off |
| 3 | Mixed: part right, part wrong |
| 2 | Mostly wrong |
| 1 | Contradicted by events |
| 0 | Not enough evidence, or later events cannot test it |
| -1 | Not scored, for example because the record makes no claim |

Advice is scored on whether events showed it was sound. A claim with a condition ("unless", "if") is judged with its condition.

## How a study is rated

The rating is the average of the claims scored 1 to 5. Zeros and -1 are left out.

| Rating | Average |
|---|---|
| high | 4.2 or more |
| medium | 3.0 up to 4.2 |
| low | below 3.0 |
| not-applicable | too few scored claims, or nothing to score |

"Not-applicable" is not a bad mark. It means the archive cannot say.

Ratings are not adjusted by hand. One study is an exception: the transcript of Digital's July 1988 DECtp press conference, where the rating rests on a written rebuttal by Peter Kastner. It is listed in `_master_player_rebuttals.csv` with the original score.

## What changed on January 1, 2027

- **Claude Haiku searches alongside the other search.** It runs in Claude Code and finds evidence only; it does not score. Two searches were used for the first 762 studies in December 2026. The batches from December 29 through January 1 had one, because the service Haiku then ran on stopped returning search results.
- **The second search was added** (step 5). Before this, a claim Sol could not score went straight to the median.
- **Sol's refusals are now on record.** The claim's `rationale` says when Sol found too little evidence, and why. It also says when a score came from the second look.

The first and second changes apply to studies scored after January 1, 2027. The third also covers the three papers added that day. Earlier scores were not redone, so an older row does not show whether Sol declined the claim.

## How far to trust a rating

- **Evidence is often thin.** Sol has declined 37% of the claims it was given (1,485 of 3,962 through January 1, 2027). Old trade claims are hard to check, and much of the press of the time is not online.
- **Some ratings rest on few claims.** Of the 838 evidence-based studies with a high, medium or low rating on that date, 315 rest on three or four scored claims.
- **Close calls can go either way.** Asked again about 19 claims it had declined, with the same evidence, Sol gave a score to 3. A study averaging close to 4.2 or 3.0 could land on either side.
- **A median that stands after Sol declines is weaker.** It rests on three smaller models that are more willing to give a score.
- **The scorers are AI models,** not historians. The quotations are checked by script; the judgment is the models'.

The reason and the web addresses behind each score are kept with it, so anyone can check a score or apply a different rule to the same ones.

## Where to find it

| File | Holds |
|---|---|
| `_master_prescience_scores.csv` | One row per claim: score, model, reason and web addresses. `scorer_version` is `evidence_v1` for evidence-based scores. |
| `_master_studies.csv` | Each study's rating (`prescience`) and how it was reached (`prescience_rationale`) |
| `_master_prescience_short_horizon.csv` | Separate scores for how claims looked 3 and 5 years on. **Frozen:** made in June 2026 with the older method, and not given to any study since. Here 0 means wrong at that point, and the cutoffs are lower (high 3.5, medium 2.0). |

Older scores use the same file with a different `scorer_version`. They came from one model, on an earlier scale and with no quotations to check, so compare them with evidence-based scores cautiously.

The decision to move to searched evidence is recorded in [`decisions/decisions_log_entry_2026_12_29_evidence_based_scores_v1.md`](decisions/decisions_log_entry_2026_12_29_evidence_based_scores_v1.md). The steps for running it are in [`_skills/archival-ingest/SKILL.md`](../_skills/archival-ingest/SKILL.md).
