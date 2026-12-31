# Decisions, 2026-12-30: second Internet Archive batch

**Approved by Pete Kastner.**

- **Studies.** 36 documents ingested: 29 new studies and 7 that replace a thinner record. The published interBiz BizWorks paper replaces the 1999 draft. Scoring followed the same day (see the last entry).
- **Press quotations.** 887 quotations of named Aberdeen analysts added: 68 by Peter S. Kastner in `kastner-author/quotations/`, 819 by others in `aberdeen-group-inc/quotations/`. They are not scored. Quotations from machine-read scans need a page-image check before print. Those from advertisements are typed `advertisement`.
- **Attribution rule.** A quotation is added only when the source ties the words to the speaker. Three quotations in a 1994 Informix advertisement were held because readable copies of the advertisement credit analysts at other firms.
- **Analyst biographies.** Aberdeen's own bio pages (1997 to 1999) and one 1999 press release were condensed into the `notes` of each analyst's row in `_master_entities.csv`: 43 existing rows and 23 new ones. Contact details, family and hobbies were left out. Each bio lists the archived pages it came from.
- **Integrity baseline** reset after the 7 replacements: score rows 22,475 to 22,447, short-horizon rows 16,343 to 16,315, prediction links 3,290 to 3,283.
- **Duplicate analyst rows merged.** 41 duplicate rows folded into 33 analysts (entities 2,954 to 2,913). Study links and claims moved to the kept rows. The map is `alias-maps/entity_alias_map_v1_aberdeen-analysts_only.csv`. Gerry Hemmendinger was then merged into Eric Hemmendinger, confirmed by Pete (entities 2,912 to 2,911).
- **James and Jamie Bedard merged** as the same Aberdeen CEO, confirmed by Pete (`jamie-bedard` kept; entities 2,913 to 2,912).
- **Scores.** 31 studies from this batch scored from searched, quoted evidence, by the method used for the first batch: 17 high, 11 medium, 2 low, 1 unrated for too few scored claims. 318 claim rows added (22,447 to 22,765), 259 with a score of 1 to 5. 21 claims that only report someone else's view were left out. GPT-6.2 Sol rechecked 20 borderline studies, and 11 rose from medium to high.
- **One claim left unscored by Pete's decision.** The 1998 Cognos claim about stored procedures in Impromptu had been graded against a manual for version 6.0, which does not show what the 1998 version supported.
