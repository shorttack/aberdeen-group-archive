# 2027-01-01 (evening): scoring check, wiki summaries, sixth harvest batch

**Scoring models stay as they are.** In a blind test on 29 claims, GPT-6.2 Sol averaged 4.62 and Pete 4.55; they were within one point on 25. Claude Opus was within one point on 27 but averaged 4.07, and Claude Sonnet was no closer than Sol. That was not enough reason to change the scorers. No rating changed.

**Blind check of the sixth batch.** Pete graded 30 claims from nine papers before seeing any score: average 4.43 against 4.05. On the 15 claims picked at random, 8 grades were the same and 11 were within one point. Grades do not change scores.

**Sixth harvest batch: read and scored, not yet in the masters.** Ten Aberdeen papers from IBM's and Sun's old web sites, 225 claims, 106 of them in the score file. Nine papers get a rating; the tenth has too few claims to score. Pete approved adding them once the rebuilt wiki is in place.

**Wiki summaries.** All study, company and technology summaries are being rewritten on a copy by `scripts/build/03_generate_vault_v9.py` with a local model. `scripts/check_wiki_summaries_v1.py` then compares them with the claims. It misses most dropped hedges such as "probably", so those are also looked for by hand. The live pages change only after that check.

**Local first read of new papers** (`scripts/local_first_read_v1.py`, `scripts/presort_claims_v1.py`) is on trial. Do not use the presort to drop claims.
