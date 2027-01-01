# Decisions, 2027-01-01: fifth Internet Archive batch and a second search for hard-to-check claims

**Approved by Pete Kastner.**

- **Studies.** 3 Aberdeen papers ingested: "NCR System 3000: The Champion of Intel/Unix Multiuser Systems" (1993, by Peter S. Kastner, found at pc-freak.net), "SAP Implementations Using IBM DB2 and Sun Solaris" (2000) and "Sun's Grid Computing Solutions Outdistance the Competition" (2002). Studies 1,885 to 1,888; claims 29,808 to 29,884; companies and people 2,913 to 2,914; technologies 4,465 to 4,473.
- **Scores.** Scored from searched, quoted evidence, by the method used for the earlier batches. 1 high (SAP, 4.23), 2 medium (Sun 3.83, NCR 3.58). 34 claim rows added (22,886 to 22,920).
- **Close call.** SAP stays high at 4.23; the line is 4.2. In a test of the new second search it came out at 4.15, which would be medium. The test was not applied, because the new step starts with the next batch.
- **Sol stays the checker for close cases.** GPT-6.2 Sol found too little evidence for 19 of the 34 claims, and the three-model median stands for those. Where Sol did score, 14 of 15 scores were within one point of the median. The `rationale` of the 19 claims now says that Sol found too little evidence, and why.
- **Second search, from the next batch on.** When Sol finds too little evidence for a claim, Claude Haiku searches again for that claim, and Sol looks once more if a new checked quotation turns up. There is no third look. Earlier ratings are not redone.
- **Haiku runs through Claude Code,** not by API key. It finds evidence; it does not score.
- **Left out.** 99 single abstracts whose text is already in the archive's held "Abstracts" studies, and 3 IBM press releases.
- **Held-text check.** Every batch is now compared with the full text of the held studies before any paid reading (`scripts/check_held_text_v1.py`). `scripts/ingest_harvest_v6.py` refuses a document that fails the check unless a reason for adding it is on file. The 99 abstracts were all caught when the check was run on them.
- **Publications list.** 2 more of the 1,065 listed publications of 1988 to 1998 are marked as in the archive: 385. One is the NCR paper. The other is no. 841, the April 1995 revision of "Client/Server Benchmarks: IBM Sets the Standard", which is the version held since December 31. 104 more are marked as found but not ingested, and 3 as possible matches.
- **Documents.** `docs/prescience-scoring-guide.md` is rewritten to describe the method in use. The ingest skill is now v22.
- **Wiki summaries.** Two phrases written by the local model were corrected by hand against the papers: LSF stands for Load Sharing Facility, and the NCR 3700 would "probably" use Pentium processors.

Database counts before and after the rebuild:

| | Studies | Claims | Companies and people | Technologies | Studies with a claim scored 4 or 5 | Short-horizon scores | Short-horizon verdicts |
|---|---:|---:|---:|---:|---:|---:|---:|
| Before | 1,885 | 29,808 | 2,913 | 4,465 | 1,123 | 16,315 | 755 |
| After | 1,888 | 29,884 | 2,914 | 4,473 | 1,126 | 16,315 | 755 |
