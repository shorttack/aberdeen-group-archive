# Decisions log entry — 2026-12-29 (Internet Archive ingest)

**Decided by Pete Kastner**
- The documents stay at their Internet Archive addresses. The masters hold the metadata, the claims and the addresses, not the files.
- Ingest metadata is public in the masters.
- A study needs a source file before it is scored.
- The list of Aberdeen publications from 1988 to 1998 is kept in the archive, with a column showing what the archive holds.

**Rights and duplicates**
- Internet Archive's terms allow use for scholarship and research and grant no license to the documents. Private copies are kept because pages can be removed.
- When a document is already held, its address is added as a further source and the existing claims and scores stay as they are.

**Written to the masters**
- 332 new studies, and fuller copies of 6 studies already held. 3,365 claims added.
- 177 extra addresses for documents already held or found more than once, in `data_sources/internet_archive_links.csv` (515 rows in all).
- Four documents that gave no claims were held out.
- 38 studies have a date known only to the year.

| Master | Before | After |
|---|---|---|
| Studies | 1,561 | 1,893 |
| Observations | 25,617 | 28,982 |
| Entities | 2,797 | 2,920 |
| Technologies | 4,041 | 4,388 |

**Scores, approved by Kastner on December 30**
- 192 of the new studies had at least three forecasts, judgments or advice in them and went through evidence-based scoring by the December method. 98 rate high, 65 medium and 7 low; 22 had too little evidence for a rating.
- `_master_prescience_scores.csv`: 1,376 rows added, 21,382 to 22,758. 1,078 of them have a score.
- 105 claims that only report another party's plan or view are not scored. Very general claims were kept, as in December.
- 53 of the 98 highs rest on three or four scored claims. The share of highs is larger than in December (51% against 29%), and the reason is not established.
- One search route used in December returned nothing, so a second round of ordinary web searches replaced it.

| All 1,893 studies | High | Medium | Low | No rating |
|---|---|---|---|---|
| Before | 246 | 467 | 36 | 1,144 |
| After | 344 | 532 | 43 | 974 |

**Not scored**
- The other new studies have fewer than three claims that can be scored.

**Wiki, December 30**
- Every study page now states its overall verdict in the text, with the average and the number of scored claims. `03_generate_vault_v8.py`, `refresh_wiki_pages_v6.py` and `pipeline_canonical_v11.sh` do this.
- One record per title (Kastner, December 30, 2026): the archive keeps the deepest version of a report and scraps abstracts, fragments and second copies. A text comparison of every study found 37 titles held more than once. 49 records were dropped, with 320 claims and 283 long-horizon score rows, by `scripts/merge_duplicate_studies_v3.py`. Studies went from 1,893 to 1,844 and claims from 28,982 to 28,662. Old IDs point to the kept study in `alias-maps/`. Kept studies' ratings did not change. Left as separate records: yearly editions, the `-mx` PC Deals set, per-supplier versions of one paper, and the 2002 contents page of Enterprise Information Integration, whose full report is held only in its 2003 second edition.
