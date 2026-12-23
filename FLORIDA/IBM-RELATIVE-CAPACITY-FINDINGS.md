# IBM relative capacity in the court record: findings

*Revised December 23, 2026 (sweep, row 193): the caution on the 8.8-percent margin, dropped December 20 as rounding, is restored as a finding: the Special Master corrected it to 9.95 percent on September 5, 1995 (Reel 2575 pp. 1621–1622). Logged in `PENDING-CHANGES.md` § 5.*

December 20, 2026. Brief on the working table `_working/IBM-RELATIVE-CAPACITY-EVIDENCE_v1.md` (40 entries from Reels 2573 and 2574), written by the AI agent at Kastner's direction. The table sets each processor-to-processor capacity claim in the record against IBM's own figures: IBM's LSPR table (`sources/ibm-lspr-os390v1r1-itr-ratios-2001-03-16.md`, IMS and mixed workloads) and IBM Announcement Letter 190-125 (Sept. 5, 1990). Changes to the papers are logged in PENDING-CHANGES.md, rows 176–184; no paper has been edited.

**Evidence status.** Every page cited here was read from the page images by the agent and checked by Kastner on December 20, 2026: Reel 2573 pp. 1317–1320, 1327 and 1336 and Reel 2574 pp. 1292 and 1367 (the first batch), and the remaining pages (images in `Perplexity_Only/relcap_20261220/img/ocr_check/`). The agent's read corrected the table in several places; they are listed under Files at the end. Agent arithmetic and inference are labeled as such.

## What the analysis found

### 1. IBM's own capacity table for the 1991 upgrade is in the record

"Additional Capacity Options, FLORIDA Project, 08/15/91" (Reel 2573 pp. 1317–1320) [image]. Its assumptions: a 3090-300J handles 1.2 million transactions a day at 80 percent utilization and about 1.5 million at most; the project needs 5 million a day temporarily and 3.7 million long term. It rates thirteen machines against the 300J (= 1.000), from the 300S (0.875) to the 9021-900 (3.663), with millions of transactions a day at 80 and 100 percent. The 720 and the 3090-600J are each 1.832: 2.20 million at 80 percent, 2.75 million at 100.

- **Who wrote it.** The page carries no author, Bates stamp or exhibit label, only a handwritten "I-9". Exhibit H-129 is a letter of August 16, 1991 "from Mr. Wewerka" "To Robert Poston," with this document behind it; Broadbent calls Poston "the manager of the IBM component of the FLORIDA project" and says Poston "responded identifying options" to a request from Wewerka (TT 2460–2461, Reel 2574 pp. 2027–2028) [image]. Poston signs other letters "IBM FLORIDA Project Director" (Reel 2574 pp. 748, 1047). Broadbent: "This was a list of potential options. I don't know that IBM would be willing to say they're recommending them" (TT 2461) [image]. Wewerka called it "the list IBM presented" (dep. Tr. 76, Reel 2573 p. 1868) [image]. The Kalmes deposition places it at Bates 10000759 (Reel 2573 pp. 1915–1916). Earlier drafts of this note called H-129 "IBM's letter of Aug. 16, 1991 to Wewerka"; the transcript puts the letter the other way, from Wewerka to Poston.
- **What it offered.** Ten two-machine options, in three scenarios [image]. Every used machine is "not available at this time" except interim eight-month rentals of a 400S or a 600E beside an upgraded 600J. At 80 percent those two pairs give 3.56 and 3.47 million a day, below IBM's own 3.7 million long-term need (agent arithmetic). The 720 appears in no scenario. On IBM's single-machine figures, only the 860 (3.88 million) and the 900 (4.40 million) meet 3.7 million at 80 percent; Kalmes and Broadbent agreed when HRS counsel put that reading to them [image].

### 2. IBM's 1991 figures are IBM's standard ratios, not FLORIDA measurements

IBM's August 1991 ratios fall within about 5 percent of its LSPR mixed-workload ratios for every model except the 600E (8 percent lower). They sit up to 9 percent above LSPR's IMS ratios, the 820 most (agent arithmetic) [image]. In the same table the 900 is 2.0 times the 600J, above IBM's 1990 announcement claim of 1.7–1.9 times; LSPR (1.99) agrees with the 1991 table.

### 3. The coupled 720 and 600J were never rated by IBM as a pair

The 4.4 million (80 percent) and 5.5 million (100 percent) figures for the 720 and 600J are the sum of IBM's two single-machine figures. The Final Report gives IBM's information machine by machine: "a 720 and a 600 could each handle 2.2 million transactions per day at 80 percent utilization and 2.75 million … at 100 percent" (FR 25, Reel 2574 p. 1703) [image]. The sums are HRS's: its counsel put them to Broadbent as what "an untrained individual" would conclude, and Broadbent agreed that "seems reasonable for someone that isn't familiar with the operation of systems" (TT 2465) [image]; HRS's Exceptions state the Special Master's implied warranty as 4.4 million at 80 percent and 5.5 at 100 (Reel 2573 p. 1229) [image]. Every total in IBM's own scenarios is likewise a plain sum, with no deduction for coupling the two machines through IRLM [image]. Asked whether the document takes "into account IRLM or, frankly, any other overhead that might be associated with pairing these two machines together," Broadbent answered "Not that I can tell" (TT 2466) [image]. A different 4.4 million should not be confused with this one: HRS's own estimate of its 1993 demand, which it raised by 20 percent to reach 5.1 million (FR 26 n. 10) [image]; 4.4 × 1.2 is 5.28, so that step does not reproduce exactly (agent arithmetic).

The measured result fits the missing overhead. The March 13, 1992 benchmark, run with IRLM operating, gave 3.69 million a day at 80 percent, 16 percent below the additive 4.4 (FR 28) [image]. The Final Report says "the IRLM required about 20 percent of the system's capacity to operate" (FR 27, Reel 2574 p. 1705) [image], and HRS's 1992 capacity analysis measured IRLM overhead of 16–38 percent (Reel 2573 p. 866) [image].

### 4. Where the record's claims agree with IBM

- **300E to 300J.** EDS's Amendment 3 letter reports that "IBM assesses the throughput increase of the 300J over the 300E at between 30 percent and 60 percent," adding that the increase "depends upon the mix of activity" (Reel 2573 p. 1336) [image]. LSPR gives +44 percent for IMS and +25 to +58 percent across its workloads.
- **400J to 300J.** IBM's March 9, 1990 SNAP/SHOT letter to Secretary Coler (Zaffaroni, Reel 2574 p. 1367) implies a 400J at 1.24 times the 300J [image]. LSPR gives 1.26, the 1990 chart 1.31 and IBM's 1991 table 1.289.
- **720 and 600J.** Wewerka's "relative size is 1.8" and the 720's rating equal to the 600J's both match IBM's table [image].

### 5. Where the record's claims depart from IBM

- **EDS's bid.** The 1988 proposal said the 3090 family "provides over 100 percent performance growth beyond 1993 volume" over the 300E (p. IX-C-7, Reel 2574 p. 1292) [image]. On IBM's figures the largest E model, the 600E, gives about +60 percent. The claim holds only for the 600S (+112 percent) or the later 600J. Whether the S models were shipping at the bid date is not settled.
- **EDS in court, 1995.** EDS wrote that "An IBM 600J has approximately double the computing power of an IBM 300J," that the 720 "is also about double," and that the MOU upgrade "was approximately a fourfold increase in raw computing capacity," which "boosted raw computing power by a factor of about four" (memorandum, pp. 29–30 and n. 17, Reel 2573 pp. 1137–1138) [image]. IBM's table gives 1.83 and 3.66, before any coupling overhead.
- **The Final Report: the 820.** It says IBM's information showed HRS "needed at least an 820" (FR 24–25) [image]. On IBM's table the 820 gives 3.24 million at 80 percent, below both the 3.356 million benchmark volume and the 3.7 million need.
- **The Final Report: the 35 percent.** It puts the margin at "approximately 35 percent" from 5.1 million against the requirement (FR 26 and n. 11) [image]. Its 33.3 and 34.2 percent are the difference as a share of 5.1 million. Against the requirement, 5.1 ÷ 3.356 is 52 percent more (agent arithmetic). The report itself adds that "the 35 percent figure was negotiated" and was "based on HRS's expected increase in capacity from the 300J to the 720/600" (FR 26 n. 11) [image].
- **Corrected December 23, 2026 (row 193).** The Final Report's 8.8 percent margin does not reproduce (about 10 percent). On December 20, 2026 Kastner ruled the difference a rounding error, and this bullet recorded the caution as dropped. The Special Master's own Recommended Nunc Pro Tunc Amendment of September 5, 1995 shows a formula error: HRS "actually received only 9.95 percent more capacity than required by the original contract," and the Counterclaim V set-off fell from $4,241,228.60 to $3,329,737 (Reel 2575 pp. 1621–1622). Kastner, December 23, 2026: "Webster overrides Kastner's passing comment."

### 6. A conflict of record

Asked "Did you share this document with HRS?", Broadbent answered "No"; he received it about August 16, 1991, "Probably" from Wewerka (TT 2466) [image]. The Final Report says "IBM provided EDS and HRS with information showing the number of transactions various CPUs could process at 80 percent utilization" (FR 24, Reel 2574 p. 1702) [image]. Logged as an open question (PENDING § 3, item 10).

## What this means (inference, the agent's)

The capacity figures used to choose and judge the October 1991 configuration were IBM's standard single-image ratios for each machine, added together. IBM's own table says how much capacity the state needed, and its two available interim options did not supply it at the contract's 80 percent ceiling. The benchmark shortfall against the additive rating is about what the record says coupling cost. None of this makes IBM's ratios wrong: they track IBM's published LSPR. The problem lies in how the parties and the Special Master combined them.

## How it changes the main report

Each change is a PENDING-CHANGES row; nothing is edited until a sweep. All rows now rest on image-checked pages.

| Row | Section | Change | Priority |
|---|---|---|---|
| 176 | § 6, benchmark paragraph | "IBM rated the 720 and 600 together at 4.4 million … 5.5 million" is wrong as attribution. IBM rated each machine singly (2.20 / 2.75); the pair totals are HRS's sums, and IBM's table offers no 720 + 600J option | P1 |
| 177 | § 6, caution 1 | Delete the 8.8 percent caution (Kastner, Dec. 20: rounding) | P2 |
| 178 | § 6, benchmark paragraph | Add a caution: the Final Report's 35 percent is computed on the 5.1 million base; against the requirement it is 52 percent | P2 |
| 179 | § 6, benchmark paragraph | Add: the benchmark came in 16 percent below the additive 4.4 million, consistent with the roughly 20 percent IRLM overhead in the Final Report | P3 |
| 180 | § 3 and § 4a; Annals; row 82 | Add IBM's August 15, 1991 options as documentary fact: only the 860 or 900 met the long-term need singly; the two available pairs fell short at 80 percent; the 720 was not among IBM's options | P2 |
| 181 | § 4a, "the processor bid" | Add EDS's "over 100 percent performance growth" claim and IBM's figures against it | P3 |
| 182 | Appendix A, row 7 | Add IBM's 30–60 percent assessment of the 300J over the 300E, consistent with LSPR | P3 |
| 183 | COLLECTION-PLAN § 1.6; SOURCES; row 88 | Applied December 20, 2026 (Kastner's ruling): single-machine ratios may be printed from IBM's period figures, with LSPR as corroboration; coupled totals stay out of print | P2, applied |
| 184 | § 6 | Optional: the Final Report's "at least an 820" and EDS's "approximately double" and "approximately a fourfold increase" against IBM's table | P3 |

## Files

- `_working/IBM-RELATIVE-CAPACITY-EVIDENCE_v1.md` and `.csv`: the 40-entry table.
- Builder: `Perplexity_Only/relcap_20261220/build_relcap_table_v5.py` (not in the repo); page images in `Perplexity_Only/relcap_20261220/img/`.
- The agent read the page images for table rows 1–2, 9 and 23–40 on December 20, 2026 and corrected the table: the 1988 memo's author (Jerry D. Pace), date (June 30, 1988), exhibit (H-11) and Bates numbers (10000700–10000702, not QQ000701); its 3081-D figure (3.44, not 2.44); the direction of the H-129 letter; and Broadbent's answers, which are assent to HRS counsel's questions rather than his own words.
- Kastner approved the image check for this note and the table on December 20, 2026; both publish with the end-of-day commit.
