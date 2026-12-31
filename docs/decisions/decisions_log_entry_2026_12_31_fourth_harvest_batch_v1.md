# Decisions, 2026-12-31: fourth Internet Archive batch and studies that can't be scored

**Approved by Pete Kastner.**

- **Studies.** 9 Aberdeen publications ingested, from IBM's and Sun's old web sites: 6 new studies, and the full text of 3 papers by Wayne Kernochan ("IBM AS/400 Java Strategy", "Server Consolidation", "IBM AS/400e: The Power of an Integrated Architecture") that replace the abstracts. The abstracts' 15 claims moved to the full papers with their scores. Studies 1,879 to 1,885; claims 29,601 to 29,808.
- **Scores.** Scored from searched, quoted evidence, by the method used for the earlier batches. The 9 papers: 4 high, 4 medium, 1 low. 70 claim rows added (22,816 to 22,886). "IBM AS/400e: The Power of an Integrated Architecture" goes from medium to high; the other two Kernochan papers stay high.
- **Close calls.** Two ratings turn on one claim each.
  - "Sun Fire V480 and V880" (Sun paid for the research): the forecast that DB2 "should be available" on Linux for pSeries in 2003 counts as Aberdeen's own, because the paper states it in its own voice. The study is medium with it, low without it.
  - "IBM AS/400 Integrated PC Server": the guidance to expect Windows NT 5.0 support on OS/400 V4R3 counts as Aberdeen's own. The study is low with it, medium without it.
- **Left out.** 2 claims that only report Sun's or Baan's plans were not scored.
- **Client/Server Labs.** Treated as at arm's length from IBM, running IBM's benchmark (RPMark95) under license.
- **Not scorable.** 126 studies are marked "Not scorable" at the start of `prescience_rationale`; the rating stays "not-applicable". 124 have fewer than three forecasts, judgments or pieces of advice, and 2 only report other people's views. Future scoring runs skip them (`scripts/set_not_scorable_v1.py`).
- **Publications list.** 4 more of the 1,065 listed publications of 1988 to 1998 are in the archive: 383.
