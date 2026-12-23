# FLORIDA System — Processor Capacity Over Time, 1988–1998

*Revised December 23, 2026 (sweep, row 193): the benchmark bullet gives the Special Master's September 5, 1995 correction of the 8.8 percent margin to 9.95 percent; it had given the agent's "about 10 percent" beside the report's figure. Logged in `PENDING-CHANGES.md` § 5.*

*Revised December 20, 2026 (sweep, rows 176 and 185): the December 16 benchmark bullet no longer says that "IBM rated the 720 plus 600 at 4.4 million a day at 80 percent and 5.5 million at 100 percent"; IBM rated each machine singly, at 2.2 and 2.75 million, and the 4.4 and 5.5 million are those figures added by HRS. Transaction volumes are now labeled internal transactions or screens (COLLECTION-PLAN § 1.6 item 6). Logged in `PENDING-CHANGES.md` § 5.*

*Revised December 15, 2026 (sweep): the October 1991 rows now rest on the signed memorandum of understanding (Compl. Exh. B); § 3a adds the October 1991 benchmark workload agreement and the 2012 workload figures; the 982 row quotes AG 12581; the Amendment 3 allegation is added to the 300J row. Logged in `PENDING-CHANGES.md` § 5.*

*Brief prepared October 29, 2026; demand and workload sections (§§ 3a–3b) added the same day. Working document for the IEEE Annals article ("Bought After the Fact") and the next PENDING-CHANGES sweep. It changes no published paper. New facts here are logged as proposed pending rows in § 6 rather than carried into the papers.*

---

## 1. Purpose and bottom line

This brief lists every IBM processor the record places under the FLORIDA System, from the November 1988 bid to the 1998 as-built system, with the source and evidentiary standing for each step. It then adds the first IBM-published capacity figures the archive has held for these machines.

Bottom line, stated as inference from the figures in § 3:

- The bid machine (3090-300E) had roughly **one-fifteenth** of the nominal processor capacity installed by 1998, and about **one-seventh** of the capacity in production in 1995, which still ran at 90–97 percent busy.
- Demand grew too: Food Stamp cases reached 1.72× the RFP design point by 1992, and access-device counts went from 8,158 in 1993 to about 16,000 in 1995, though the two counts cover different classes of device (§ 3a). Capacity grew faster than caseload and still saturated, so cost per transaction, not case count alone, was the larger miss (§ 3b).
- Each upgrade came after the workload had already overrun the machine in place: the 300J was replaced in 1991, the 720 and 600J pair was collapsed in 1992, the 900 was installed before it was approved, and the 900 was saturated by 1995. Capacity was bought after the fact at every step.
- The ES/9000 Model 720 used the same engine as the 3090-J. The 720 and 600J pair was therefore two six-way J-class machines with the same nominal capacity, coupled by IRLM. The single ES/9021-900 that replaced them in 1992 equals the pair's combined nominal capacity on IBM's own constants, in one MVS image and without the IRLM overhead. On IBM's announcement dates the 900 was shipping before the October 1991 MOU, so Duggar's single-host alternative existed as a product when the coupled configuration was chosen. (Inference; see § 4.)

## 2. Standing key

| Tag | Meaning |
|---|---|
| **Documentary** | Stated in an Auditor General report, DOAH order, court opinion, or IBM publication |
| **Testimony** | Stated in the 1993 Leon County grand jury presentment, which rests on uncross-examined testimony |
| **IBM reference** | IBM product or constant data, not a FLORIDA record |
| **Inference** | Kastner's or the archive's reasoning from the above; not to be printed as fact |

## 3. Timeline with capacity proxy

**Capacity proxy.** IBM publishes an SRM constant (service units per CPU-second) for each processor model. IBM describes the constant as the factor that "relates processor execution time to the CPU/SRB portion of service" calculated by the MVS System Resources Manager ([IBM, Processor version codes and SRM constants](https://www.ibm.com/support/pages/processor-version-codes-and-srm-constants)). Multiplying the per-engine constant by the engine count gives a nominal total. **This is a relative indicator, not MIPS and not an LSPR workload measurement.** It already includes some multiprocessor fall-off, because the per-engine constant drops as engine count rises, but it does not capture cache, I/O, IMS, or IRLM effects. The "× bid" column divides each total by the 3090-300E's total.

| Date | Processor | Engines | SU/sec per engine | Nominal total | × bid | Role and event | Standing | Source |
|---|---|---:|---:|---:|---:|---|---|---|
| Nov. 1988 | 3090-300E | 3 | 724.7 | 2,174 | 1.00 | Production host as bid by EDS | Documentary | [DOAH 89-0003BID](<PDFs/Unisys v. HRS — DOAH Case 89-0003BID Recommended Order (Mar. 14, 1989).pdf>) ¶¶71–72 |
| Nov. 1988 | 3090-400E | 4 | 700.0 | 2,800 | 1.29 | Machine the EDS demonstration actually ran on; hearing officer noted the discrepancy and let it stand | Documentary | [DOAH 89-0003BID](<PDFs/Unisys v. HRS — DOAH Case 89-0003BID Recommended Order (Mar. 14, 1989).pdf>) ¶¶71–72 |
| Before Oct. 1991 | 3090-300J | 3 | 1,069.4 | 3,208 | 1.48 | Production host at the MOU; the 300E-to-300J step is now documented by Amendment 3 itself (below); earlier versions called it undocumented. EDS alleged the central-site equipment installed in October 1989 was "later upgraded pursuant to Contract Amendment 3 in December 1990" (Compl. ¶79, p. 22; OCR); the pleading alone left the step to inference. Reel 2573 p. 1327, in Amendment 3 (image-checked by Kastner, December 16, 2026), describes an upgrade "from a model 3090-300E to a model 3090-300J" in pages that appear to be Amendment 3 (p. 1329: "This Third Amendment") | Testimony; EDS allegation; reel OCR unverified | [Presentment](sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md) ¶49 |
| Oct. 1991 (MOU dated Oct. 4; Amendment One dated "as of" Oct. 18, which the grand jury's "on or about Oct. 18" most likely refers to, inference) | ES/9021-720 | 6 | 941.6 | 5,649 | 2.60 | Replaces the 300J under the MOU; computer units capped at $11,615,000, plus about $2,046,500 one-time, $140,000 a month and $258,000 a year, cost shared 65% EDS / 35% HRS (MOU ¶¶1B, 1E). The 65/35 is a cost split, not a CPU-utilization percentage; the presentment's "over 11 million dollars" matches the cap | Documentary (MOU); testimony | EDS v. HRS Compl. Exh. B pp. 44–45, 52; [Presentment](sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md) ¶49; [AG 12061](PDFs/auditor-general/AG-12061.md) ¶57 |
| Oct. 1991 | 3090-600J | 6 | 941.6 | 5,649 | 2.60 | Bought from EDS; coupled to the 720 by IRLM (two-image IMS block-level data sharing) | Testimony; IBM reference | [Presentment](sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md) ¶¶49–50; [PRESENTMENT-1993-FINDINGS](PRESENTMENT-1993-FINDINGS.md) § 2.3a |
| Oct. 1991–mid-1992 | 720 + 600J pair | 12 | — | 11,298 nominal | 5.20 nominal | Nominal sum before IRLM, VTAM notification, and buffer re-read overhead; the grand jury's "40 percent or more" overhead remains testimony | Inference | [PRESENTMENT-1993-FINDINGS](PRESENTMENT-1993-FINDINGS.md) § 2.3a |
| July–Aug. 1992 | ES/9021-720 alone | 6 | 941.6 | 5,649 | 2.60 | Pair consolidated onto the 720 after Advanced Computer Services traced response problems partly to the two-machine configuration; memory from the WIC/PI machine added | Documentary (consultant via AG); testimony | [AG 12061](PDFs/auditor-general/AG-12061.md) ¶¶18, 49–59; [Presentment](sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md) ¶53 |
| (Recommended, not bought) | ES/9021-860 | 5 | 1,976.3 | 9,881 | 4.54 | IBM's own "Snapshot" study recommended this model | Testimony | [Presentment](sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md) ¶54 |
| Mid-Aug. 1992 | ES/9021-900 | 6 | 1,883.2 | 11,299 | 5.20 | Installed on trial before ITRPAC review. A December 1992 capacity review by Ethridge and Morais (Cutler-Williams engagement) found the 900 ("FLIH") saturated in the morning peak while the 600J ("FLIF") ran at 38 percent, and recommended acquiring the 900 (Reel 2573 pp. 912, 923, 927, Kastner's reading of the images); approved after the fact Dec. 29, 1992; $9,150,000 paid Feb. 12, 1993 | Documentary (AG); testimony | [AG 12061](PDFs/auditor-general/AG-12061.md) ¶¶18–21; [Presentment](sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md) ¶¶53–58 |
| 1993–Apr. 1995 | ES/9021-900 | 6 | 1,883.2 | 11,299 | 5.20 | "Approximately 95 percent capacity during regular workday hours"; deemed inadequate | Documentary | [AG 12581](PDFs/auditor-general/AG-12581.pdf) p. 29; [AG-12581-13043-FINDINGS](AG-12581-13043-FINDINGS.md) |
| Apr. 22–23, 1995 | ES/9021-982 | 8 (six of eight "brought on-line" per AG) | 2,323.9 (8-way) | 18,591 (8-way); about 14,668 if six-active is read as the 962 constant | 8.55 / about 6.75 | Replaces the 900; $5,438,079.75. AG 12581: "only six of the eight CPU processors were brought on-line to closely monitor the impact of the new computer and reduce the possibility of System problems associated with implementing a new CPU," and "the CPU, with six of the eight processors, was running between 90 and 97.5 percent capacity as of May 1, 1995" (PDF p. 55, agent OCR) | Documentary; the 962-constant reading is inference | [AG 12581](PDFs/auditor-general/AG-12581.pdf) pp. 29, 55, ¶¶9, 23 |
| 1995 | 3090-600J | 6 | 941.6 | 5,649 | 2.60 | Still installed, "utilized for training, development, and data communications"; about 16,000 network devices | Documentary; "offload" reading is inference | [AG 12581](PDFs/auditor-general/AG-12581.pdf) ¶9, p. 27 |
| 1998 | ES/9021-982 + 9672-R83 + 9672-R44 | 8 + 8 + 4 | 2,323.9 / 904.7 / 2,038.2 | 33,982 combined | 15.63 | Three machines "linked together in a Sysplex environment"; no 3090 present. Sysplex is documented only here | Documentary | [AG 13287 via AG-1998-SYSTEMS-REVIEW-FINDINGS](AG-1998-SYSTEMS-REVIEW-FINDINGS.md); AG 13287 p. 15 |

All SU/sec constants come from the [IBM SRM constants table](https://www.ibm.com/support/pages/processor-version-codes-and-srm-constants). The table lists the 9021-720 as a six-engine model, with a separate "partitioned 5-way" entry. That resolves the archive's earlier gap on the 720's engine count, subject to confirming which form HRS had.

## 3a. Demand over time: cases, devices, users

Capacity only means something against the load it carried. The record documents load growth in three units: cases, network devices, and user populations. Each is reported in a different unit and year, so the figures should not be combined into one growth ratio.

| Date | Measure | Figure | Standing | Source |
|---|---|---|---|---|
| May 1988 (RFP design point) | Food Stamp cases the system had to handle in FY 1992-93 | 265,546 plus 20 percent = **318,655** | Documentary | [AG 12061](PDFs/auditor-general/AG-12061.md) ¶54 |
| 1987–1992 | Public assistance caseload growth | **162.5 percent**, while program staffing grew 3.7 percent | Department's own response, not an audit finding | [AG 12061](PDFs/auditor-general/AG-12061.md), Response #7; [AG-12061-FINDINGS](AG-12061-FINDINGS.md) |
| FY 1991-92 | Food Stamp cases | Rose from 427,066 to **547,159**, which is **1.72×** the RFP design point and 2.06× its base | Documentary | [AG 12061](PDFs/auditor-general/AG-12061.md) ¶54 |
| Oct. 4, 1991 | Benchmark workload agreed under the MOU | "the actual per-case transaction rates by the RFP 1993+20% caseload volumes for PA and CSE": rates re-measured from production, caseload kept at the RFP projection. That the test therefore answered the contract's workload rather than the State's is inference | Documentary | Wewerka letter, REF E1794, EDS v. HRS Compl. Exh. B pp. 50–51; MOU ¶1D |
| Q1 2012 (averages) | Workload stated in the replacement ITN | 4,673,852 unduplicated individuals; 2,532,681 unduplicated households; 1,041,109 applications and reviews a month; 2,380,145 call-centre calls a month. Different units; not combined into one ratio against the 1988 design point | Documentary (DCF) | ITN 03F12GC1 p. 2 (F4863 PDF p. 6) |
| Q1 2012 | Calls per household (Kastner's arithmetic, Nov. 22, 2026) | 2,380,145 ÷ 2,532,681 = **0.94** calls per household a month. The call figure excludes Florida Healthy Kids calls (Inquiry 174), so 0.94 is a floor, not the whole of call volume (inference from the wording). Reading it as a symptom of limited self-service is inference | Arithmetic on DCF figures | ITN pp. 2, 47; Q&A Inquiry 174 (F26854) |
| FY 1991-92 | Causes the Department gave for the caseload growth | The economic downturn, unauthorized extension of certification periods, and "the outreach effort built into the FLORIDA System" | Documentary (Department, via AG) | [AG 12061](PDFs/auditor-general/AG-12061.md) ¶54 |
| May 13, 1992 | Measured response time | 2.8 minutes average, against a contract requirement of one to eight seconds | Documentary | [AG 12061](PDFs/auditor-general/AG-12061.md) ¶53 |
| Nov. 1992–Apr. 1993 | Conversion | All districts on FLORIDA by Nov. 20, 1992; the full PA caseload not converted until April 1993. Load kept rising after the 900 went in | Documentary | [AG 12581](PDFs/auditor-general/AG-12581.pdf) ¶13 |
| May 1993 | Stated system targets | 5 million transactions a day, 2.3 million welfare cases, 12,000 terminals | Press; presumably the contract targets, not counts; the press does not say whether internal transactions or screens | [Los Angeles Times, May 2, 1993](https://www.latimes.com/archives/la-xpm-1993-05-02-mn-30237-story.html) |
| Jan. 21, 1993 | Access devices | **6,678 terminals and 1,480 PCs**, at headquarters and 11 districts | Documentary | [AG 12061](PDFs/auditor-general/AG-12061.md), background section |
| Jan. 1995 | Network devices | About **16,000** terminals, workstations, printers, and controllers, at the Central Office and 15 districts | Documentary | [AG 12581](PDFs/auditor-general/AG-12581.pdf) p. 27 |
| Oct. 1994 | CPU load on the 900 | About 95 percent most of the workday, 100 percent at peaks; the industry norm was about 65 percent | Documentary (consultant, via AG) | [AG 12581](PDFs/auditor-general/AG-12581.pdf) p. 23 |
| June 1994 onward | Demand suppression | Cap on concurrent users; staff scheduled for "off-peak hours (including nights and Saturdays)" | Documentary | [AG 12581](PDFs/auditor-general/AG-12581.pdf) ¶47 |
| 1994–1995 | Unmet demand | "the unmet user demands … continued to quickly utilize the capacity provided by each performance enhancement" | Documentary | [AG 12581](PDFs/auditor-general/AG-12581.pdf) p. 23 |

Two cautions:

- The devices grew from 8,158 in 1993 to about 16,000 in 1995, roughly 2×. The 1995 count also includes printers and controllers, and the district count changed from 11 to 15. That makes "about double" an inference, not a measured ratio.
- The archive's documented wording is nights and Saturdays. "Six-day, round-the-clock" scheduling is not yet sourced.

## 3b. What was added to the load, and what was not

**Documented additions to the FLORIDA workload or user base:**

| Date | Addition | Effect on load | Standing | Source |
|---|---|---|---|---|
| 1987–88 (original scope) | Two parts from the start: Public Assistance (AFDC, Food Stamps, Medicaid, Refugee Assistance) and Child Support Enforcement (CSE) | CSE was in scope from the outset; it was not a later migration | Testimony | [Presentment](sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md) ¶7 |
| Dec. 1991 (plan) | FLITES network consolidation: all HRS networks onto SNA so "one terminal would take you everywhere" | Network consolidation, not application migration. A plausible source of terminal traffic on the communications host (inference) | Testimony | [Presentment](sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md) ¶65 |
| July 1, 1993 | FLORIDA becomes a multi-department system: Medicaid moves to AHCA, and AHCA staff become end users | New user population; same application | Documentary | [AG 12581](PDFs/auditor-general/AG-12581.pdf) p. 27 |
| July 1, 1994 | CSE moves to the Department of Revenue, and FDOR staff become end users | New user population; same application | Documentary | [AG 12581](PDFs/auditor-general/AG-12581.pdf) p. 27 |
| 1995 (pending) | CSE financial management module, still incomplete as of May 4, 1995; the consultant named it as an "anticipated increase in the workload" justifying the 982 | Workload growth inside the original scope, deferred and then delivered onto a saturated host | Documentary | [AG 12581](PDFs/auditor-general/AG-12581.pdf) ¶¶13, 48 |
| 1995 | Redesigned PA/CSE interface | Batch and interface load | Documentary | [AG 12581](PDFs/auditor-general/AG-12581.pdf), Department actions |
| 1998 | 1,774 production programs; 33 PA and CSE modules (37 in 1995) | Scale of the as-built application | Documentary | [AG-1998-SYSTEMS-REVIEW-FINDINGS](AG-1998-SYSTEMS-REVIEW-FINDINGS.md) |

**Not documented, and not to be printed as fact:**

- **No source shows WIC, Project Independence, or any 9370-hosted application moving onto the FLORIDA hosts.** In the presentment, the 9370 failed for capacity reasons. Project Independence and WIC then went to a separate IBM 3081, later a 9021-340, with a Model 500 upgrade proposed in 1992. The only documented transfer between the two systems runs the other way: in 1992, memory was taken from the WIC/PI machine and put on the FLORIDA 720 ([Presentment](sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md) ¶¶53, 60–68).
- **No source shows client-server applications being moved back onto the mainframe.**
- **No source says what ran on the two 9672s in 1998.** Report 13287 names the three machines and the Sysplex, but not how the work was divided among them.

If you remember applications that were moved onto the FLORIDA hosts after 1993, that is a Kastner-firsthand item, and it should be logged with a request for the HRS or DCF data center's records to confirm it (see § 6, row 85).

**What this does to the argument (inference).** The documented caseload overrun explains roughly 1.7× to 2.6× of the load growth, depending on the measure. Nominal capacity rose about 5.2× by 1992 and about 6.75× by 1995, and each machine was still saturated. The gap between those multiples has to come from cost per transaction, not case count. The record names those costs: the IRLM coupling, retention of obsolete data, and "two critical system transactions" ([AG 12061](PDFs/auditor-general/AG-12061.md) ¶¶54–55; [AG 12581](PDFs/auditor-general/AG-12581.pdf) p. 23). That fits the archive's thesis that the 1988 workload inputs, not just the case counts, were never validated.

## 4. Supporting IBM product facts

| Fact | Standing | Source |
|---|---|---|
| The lower six water-cooled ES/9000 models, including the 720, "used the same processor as the 3090-J," with unchanged per-engine performance; only the 820 and 900 were a new design | IBM reference (secondary; confirm against IBM announcement letter before print) | [Wikipedia, IBM ES/9000 water-cooled models](https://en.wikipedia.org/?title=IBM_9672), citing IBM's ES/9000 announcement |
| 9021-720 shipping from September 1990; 9021-900 shipping from September 1991 | IBM reference (secondary; confirm) | [Wikipedia, IBM ES/9000 water-cooled models](https://en.wikipedia.org/?title=IBM_9672) |
| Model 900 commercial performance "1.7 to 1.9 times that of the Model 600J"; double the 600J's processor storage | IBM claim, reproduced from IBM Archives text (secondary copy; locate the IBM original) | [IBM ES/9000 archive text as reproduced](https://drhart.ucoz.com/index/ibm/0-118) |
| Pre-Sysplex IRLM data sharing limited to two MVS images; each image could be an N-way multiprocessor | Documentary (IBM) | [PRESENTMENT-1993-FINDINGS](PRESENTMENT-1993-FINDINGS.md) § 2.3a |

**Cross-check.** IBM's SRM constants put the 900 at 2.0× the 600J (11,299 ÷ 5,649). IBM's marketing claim was 1.7–1.9× on commercial work. The two agree in direction and differ by about what one would expect between a dispatching constant and a workload measurement. This is why the brief treats the SRM figures as a proxy only.

### Response-time measures (added December 15, 2026)

The contract's six standards are user-view times, "until … [the result] begins to appear on the terminal device" (contract p. VIII-34, Reel 2573 pp. 276–277); Amendment 3 changed new screen/page from 1 to 3 seconds (p. 1329), so the amended standards ran from 3 to 8 seconds. The capacity models report processor time: SNAP/SHOT in 1988, EDS's Amendment 3 modelling of the 300J ("less than 1 second … add approximately 1.5 seconds for network delay," p. 1327, archive OCR), and the December 1992 Capacity Review. The March 13, 1992 benchmark's 94.9 percent under 7 s is end to end, by NPM and RTM (Attachment A, pp. 1350–1360). Network allowances in the record: about 1.5 s (EDS, Amendment 3), 1.5 to 2 s (Capacity Review), and 1.61 to 1.75 s between the benchmark's NPM and SLR averages (agent's computation, approximate). Each figure stays with its measurer and tool; none is combined into one series. The 95%/7 s is EDS's proposed criterion, not the contract standard (Kastner's observation, December 10, 2026; record checks in `KALMES-DEPOSITION-1995-FINDINGS.md` § 5).

### Added in the December 16, 2026 sweep (Kastner image checks)

- **The modelling error is a finding of fact.** The Special Master found that "[b]y no later than June 1991, EDS had discovered the source of the problem", two internal transactions rather than one per screen, and that EDS "Signed the MOU knowing it had made a capacity modeling error" (Final Report pp. 7, 27; Reel 2574 pp. 1685, 1705). EDS told HRS by July 1991 that the system was undersized, but not why (Reel 2573 pp. 1140–1145, 1217–1222).
- **The Kalmes deposition, February 25, 1995.** Asked by HRS counsel whether the mistake was made in the 1988 model and "carried forward to 1989" and into 1990, EDS's planner agreed (Tr. 33, 42); in his own words, "the model did not account for the reality of the FLORIDA application" (Tr. 34). By the agent's computation, the 1988 model ran at about 37 percent of the contract peak (the model's 36.27 screens a second against 97–98 internal transactions a second); converted at two internal transactions per screen and allowing for the model's normal 1993 load without the 20 percent, about 1.1 of the gap remains (computed; `_working/FLORIDA-LOAD-RECONCILIATION_v1.md`). The benchmark day ran about 3.8 million internal transactions, the sum of Kalmes's two region totals (computed; Tr. 51–52).
- **The benchmark volume.** The contract volume was 3.356 million internal transactions a day (about 1.68 million worker screens, at CRIS-E's two internal transactions per screen). The benchmark gave 3.69 million at 80 percent, which the August 14 report calls "only 8.8 percent more capacity" (pp. 11, 28, 35). The Special Master corrected it on September 5, 1995: "an incorrect formula was used," HRS "actually received only 9.95 percent more capacity," and the set-off fell from $4,241,228.60 to $3,329,737 (Recommended Nunc Pro Tunc Amendment, Reel 2575 pp. 1621–1622). IBM rated the 720 and the 600J each at 2.2 million a day at 80 percent and 2.75 million at 100 (IBM's table of August 15, 1991, Reel 2573 p. 1317; Final Report p. 25); the 4.4 and 5.5 million are those figures added together by HRS, with no allowance for coupling the machines, and the benchmark came in 16 percent below the added 4.4 (computed; `IBM-RELATIVE-CAPACITY-FINDINGS.md`). HRS estimated its need at 5.1 million and paid 35 percent of the upgrade (pp. 26, 29, 35). Daily totals are not combined here with the SRM proxy in § 3.
- **The utilization terms.** The 120 percent is RFP § 5.2.2 (Reel 2574 p. 599). The 80 percent is the Contract's Attachment 1 Part D ¶14, "Maximum Utilization Cap", for any individual CPU at average volume against the projected 1993 caseload plus 20 percent (Reel 2573 pp. 731–732).
- **Response time.** The 95 percent/7 s standard is the Special Master's August 1995 gap-fill, not a term agreed between the parties (pp. 37–39).

- **P3 additions.** These are approved by Kastner; where a figure is someone else's, the bullet names who produced it.
  - **The bid machine in 1988.** A SNAP/SHOT page dated 8/28/88, "FLA CENTRAL SITE - NORMAL 1993 LOAD -300E", shows a 3090-300E at 60.92 percent average CPU (Reel 2573 p. 1280, Kastner's image reading). That it is EDS's bid sizing run is inference.
  - **Maximus, by EDS's account.** HRS's consultant reported on March 21, 1991 that the 300J "would have to be upgraded to an IBM 400J" (Reel 2573 pp. 1129, 1159). This is EDS's description of its exhibits 22C–22D, not the exhibits themselves.
  - **The benchmark monitor.** The NPM monitor recorded 557,488 transactions from 12:00 to 3:00 p.m., at 3.17 s average end-to-end, on the 1995 benchmark statistics exhibit (Reel 2573 p. 1355). Kastner's note: "2 transactions equals one user screen (transaction)." These are hourly means, not percentiles.
  - **The 2012 procurement.** The Department said the incumbent "has not prepared benchmarks" (Inquiry 85), and that transaction counts "are based on a legacy architecture" (Inquiry 62). It gave no user count (Inquiry 166) and no remaining hardware life (Inquiry 54). It said the ITN promised a remediation addendum that never came (F4863 p. 5; Addenda 1–15).

## 5. Gaps still open

1. The 300E-to-300J step: Amendment 3 (Reel 2573 pp. 1326–1336, image-checked by Kastner December 16, 2026) documents it. Its date, signatories and cost are still to be transcribed. Earlier versions said the date, cost and approval were undocumented.
2. Which form of the 720 HRS installed: six-way or partitioned five-way.
3. The 982's six engines on-line: AG 12581's wording is now quoted in § 3 (PDF p. 55: six of eight "brought on-line to closely monitor the impact of the new computer"). Still open: whether the other two were later brought on-line, and whether a 962-equivalent setting applied.
4. No workload-measured capacity (LSPR ITR ratios) is in hand for the 3090-E/J or 9021 lines. The SRM proxy should be replaced or corroborated with period LSPR tables before any capacity ratio goes into the Annals text.
5. The 9672-R83 per-engine constant (904.7) is lower than the R44's (2,038.2). This reflects different 9672 generations, which should be confirmed before the 1998 total is quoted.

## 6. Proposed pending rows (for the next sweep; not applied)

| Row | Priority | Change |
|---|---|---|
| 80 | P2 | Row 78 (no period capacity source) is partly resolved: IBM SRM constants are now cited as a relative proxy, labeled "not MIPS." Keep the prohibition on printing MIPS. |
| 81 | P2 | 9021-720 engine count: six-way per IBM SRM table (confirm against HRS configuration). |
| 82 | P3 | 720 used the 3090-J engine, and the 900 was shipping from September 1991. Supports the inference that a single-host alternative existed at the October 1991 MOU. Confirm against the IBM announcement letter, then use in Annals § on the MOU. |
| 83 | P2 | Caseload design point: RFP sized for 318,655 Food Stamp cases in FY 1992-93; actual 547,159 in FY 1991-92 (AG 12061 ¶54). Add to the Annals outline and to the main report § 8a. |
| 84 | P2 | User-base additions: AHCA users from July 1, 1993; FDOR users from July 1, 1994; CSE financial management module deferred past May 1995 (AG 12581). |
| 85 | P3 | Applications moved onto the FLORIDA hosts after 1993 (WIC/PI, 9370, client-server) are undocumented. Record Kastner's recollection, if any, as firsthand, and add a records request for the HRS/DCF data center workload inventory, 1993–1998. |

## 7. Archive files referenced

- [PRESENTMENT-1993-FINDINGS.md](PRESENTMENT-1993-FINDINGS.md)
- [AG-12061-FINDINGS.md](AG-12061-FINDINGS.md)
- [AG-12581-13043-FINDINGS.md](AG-12581-13043-FINDINGS.md)
- [AG-1998-SYSTEMS-REVIEW-FINDINGS.md](AG-1998-SYSTEMS-REVIEW-FINDINGS.md)
- [DOAH-2026-09-06-FINDINGS.md](DOAH-2026-09-06-FINDINGS.md)
- [PENDING-CHANGES.md](PENDING-CHANGES.md)
- [SOURCES.md](SOURCES.md)
