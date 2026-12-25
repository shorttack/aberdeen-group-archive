# Aberdeen Group analyst quotations (other than Peter S. Kastner)

Press quotations by Aberdeen Group analysts other than Peter S. Kastner. Kastner's own quotes stay in
`kastner-author/quotations/kastner_quotes_clean.csv`.

## Files

| File | Purpose |
|---|---|
| `aberdeen_analyst_quotes.csv` | Source table, one row per quote (22 columns, QUOTE_ALL). |
| `article_corpus_aq_v1.json` | Article bodies for full-context scoring: `{"articles":[{"source":"ia","source_idx":<article_seq>,"headline":..,"body":..}]}`. |
| `routing_aq_v1.json` | Horizon routing built by `scripts/route_analyst_quotations_v1.py`. |
| `quotations_corpus_aq_v1.csv/.jsonl/_report.md` | Scorer outputs from `scripts/score_analyst_quotations_v1.py`. |

## Columns

These follow `kastner_quotes_clean.csv`, with `kastner_quotation` renamed `quotation` and five columns added: `analyst`, `analyst_title`, `source_url`, `source_page` and `author`.

- **row_id:** `AQ-00001` and up. The prefix keeps these rows distinct from Kastner integer row_ids in `_master_quotations_prescience.csv`.
- **article_seq:** joins to `article_corpus_aq_v1.json`. It is `source_idx` with `source` = `ia`.
- **analyst:** the canonical display name, such as "Beth Enslow", matching the author forms in `_master_studies.csv`.
- **forecast_horizon_years:** `0` means not predictive. Accepted forms are an integer, a range such as `3-7`, or open-ended such as `5+`. These drive routing.

## Scoring path (into the shared quotations master)

1. `python3 scripts/route_analyst_quotations_v1.py` is a dry-run. Add `--commit` to write `routing_aq_v1.json`.
2. `python3 scripts/score_analyst_quotations_v1.py` is a dry-run. Add `--commit` to make API calls. This is the same sonar-reasoning-pro P2 → P1-tiebreak scorer as the Kastner corpus, with the analyst's name in the prompt.
3. `python3 scripts/promote_quotations_to_master_v3.py --corpus aberdeen-group-inc/quotations/quotations_corpus_aq_v1.csv --append` is a dry-run. Add `--commit` to append the rows to `_master_quotations_prescience.csv`, with `analyst` populated. Columns are unchanged at 31.

Queries separate the two populations by `analyst` (blank or "Peter S. Kastner" means Kastner) or by the `AQ-` row_id prefix.
