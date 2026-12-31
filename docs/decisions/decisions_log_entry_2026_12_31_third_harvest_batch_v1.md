# Decisions, 2026-12-31: third Internet Archive batch and PathWorks correction

**Approved by Pete Kastner.**

- **Studies.** 7 Aberdeen publications ingested from Digital's and Tandem's old web sites: 6 new studies, and the full text of "Compaq and Oracle Clustering Technology", which replaces the abstract. The abstract's 8 claims all appear word for word in the full text and moved to it with their scores. Studies 1,873 to 1,879; claims 29,414 to 29,601.
- **Author of "Tandem's Himalaya K10000: King of the Parallel Mountain".** The paper has no byline. Aberdeen's publications list (no. 907, July 1994) names Peter S. Kastner, and he confirmed it on December 30, 2026.
- **Copies.** 10 files are further copies of 6 held studies; only their addresses were added.
- **Quotations.** 3 added: 2 by Peter S. Kastner, 1 by Bob Moran. Tandem brochures that quote "Aberdeen Group" without naming an analyst were left out, as were reworded reprints and a sentence taken from the K10000 paper itself.
- **Scores.** The 6 new studies were scored from searched, quoted evidence, by the method used for the earlier batches: 1 high, 4 medium, 1 unrated for too few scored claims. 51 claim rows added (22,765 to 22,816), 34 with a score of 1 to 5. 6 claims that only report someone else's view were left out.
- **PathWorks correction.** 26 claims from the first batch were linked to Digital (PathWorks) and now link to Digital Equipment (`scripts/fix_pathworks_links_v1.py`). The ingest rule for "Digital" named an id that had been merged away. `scripts/ingest_harvest_v3.py` corrects that rule and three like it, and stops if a rule names a missing id.
