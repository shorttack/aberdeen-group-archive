# Kalmes Deposition, February 25, 1995: Capacity Modelling Findings

**Source:** Leon County Clerk microfilm Reel 2573, EDS v. HRS, Case 92-3618. Deposition of Gary Kalmes, taken at the instance of the Defendants, Saturday, February 25, 1995, 11:05 a.m. to 1:15 p.m., 101 North Monroe Street, Suite 1000, Tallahassee. Reported by Mary Allen Neel. Examined by Steve Parton for HRS and cross-examined by John Radey for EDS; Charles W. Broadbent present. Exhibits: Kalmes 1, "1989 SNAP/SHOT results"; Kalmes 2, "3/13/92 SLR reports." Reel pp. 1882–1968, transcript pp. 1–87. The Joe Wewerka deposition, taken the same afternoon from 1:45 to 3:40 p.m., is at reel pp. 1793–1881.

**Text status:** archive OCR, except for the passages Kastner read from the images on December 9, 2026 (marked K). Transcript page = reel page − 1881, except at reel pp. 1931–1936, which were filmed out of order (they carry transcript pp. 54, 53, 51, 50, 52 and 55).

**Witness status:** these pages do not call Kalmes an expert. He testifies as the EDS capacity planner who joined the project after the proposal ("subsequent to my coming on board," Tr. 23) and helped prepare EDS Exhibits 69 and 71 (Tr. 71).

**Figures:** every number in this note is in the companion workbook, `KALMES-DEPOSITION-1995-FIGURES.xlsx`.

*Updated December 20, 2026 (sweep, row 185): § 2 now labels the units. The SNAP/SHOT model rates count one transaction per screen; the 3.356 million target, its 81.06 and 97.3 a second, the benchmark-day SLR counts and MAXIMUS's saturation figure count CRIS-E internal transactions, two per screen (COLLECTION-PLAN § 1.6 item 6; `_working/FLORIDA-LOAD-RECONCILIATION_v1.md`). Finding 3 is revised accordingly. Logged in `PENDING-CHANGES.md` § 5.*

**Added December 16, 2026 (sweep).** The Special Master's Final Report of August 14, 1995 (Reel 2574 pp. 1677–1741, image-checked by Kastner) makes the modelling gap a finding of fact after trial. It is no longer only Kalmes's concession. "By no later than June 1991, EDS had discovered the source of the problem", two internal transactions rather than one per screen (p. 7), and EDS "Signed the MOU knowing it had made a capacity modeling error and that HRS was unaware of the mistake" (p. 27). The report calls 3.69 million a day the capacity "at 80 percent utilization" (pp. 28, 35), where this note, following MAXIMUS, calls it the saturation point. Both readings stand; neither is reconciled with the other. The 95 percent/7 s standard is the Special Master's gap-fill (pp. 37–39), as § 5 says.

## 1. Kastner's reading, December 9, 2026

Recorded as he gave it. My assessment follows each item.

| Kastner's note | Reel p. | Assessment |
|---|---|---|
| Kalmes on comparing the 1990 and 1989 SNAP/SHOT results (spreadsheet), lines 12–24 | 1923 | **Confirmed.** At Tr. 42 Kalmes agrees ("Yes") that the 1991 shortfall came from "an error … made in the original modeling that had been carried over to the modeling in 1990"; the quoted words are HRS counsel's question. The 1990-against-1989 comparison is at Tr. 29–30, from Exhibit H-10, Bates 10000656. Kalmes never saw the input spreadsheets (Tr. 27, 32). |
| "the transaction level would be about 98 per second to emulate the peak loads under the RFP" (line 9) | 1940 | **Confirmed, but the words are Parton's.** He is describing a Broadbent memo from mid-to-late February 1992. Kalmes recalls a memo on the workload needed and does not confirm the 98. |
| "Yes, 3.3 happens to be close to the RFP target." | 1943 | **Confirmed** (Tr. 62, Kalmes). |
| Many days with thousands of transactions over 5 minutes. A "ringer" day for the ART test? | 1941–1945 | **Kastner's question.** See § 3. The page counts are Parton's representations from SLR exception reports that are not in the reel. |
| The RFP recognized 6 transaction types | 1949 | **Confirmed** (Tr. 68). The words "six categories" are Parton's; Kalmes agrees "some transactions require more work." |
| Peak throughput at 2 s is 120 tps, then the hockey stick; works to 3.5M a day (line 19) | 1954 | **Small correction.** On Friday, April 24, 1992, Kalmes reads the curve as reaching about **130 tps** at an average of about 2 s, with a rise past **about 120 tps**. The 3.5 million a day is Parton's representation of that day's volume. |
| "84.5 tps" = 3.5M a day (line 9) | 1956 | **Confirmed.** 3,500,000 ÷ 41,400 s (an 11.5-hour day) = 84.54. Kalmes's companion "3.3 million representing about 81 per second" fits 3.356 million (81.06), not 3.3 million (79.7). |
| Saturation point is 89.165 tps (line 10) | 1957 | **Confirmed, and the measurer is MAXIMUS.** The figure comes from its December 3 report to HRS (X430002): 321,000 an hour ÷ 3,600 = 89.17. ×11.5 = 3.69 million a day. |
| 95% in 7 seconds | 1946 | **Confirmed.** Kalmes says EDS's benchmark reports concluded that "95 percent of the work was done in less than seven seconds." |
| RFP 3.356 × 125%, "growth number of 135%" | 1958–1960 | **The transcript says 125%, not 135%.** See § 4. 135% does not appear on these pages. |
| "miscalculation in the SNAP/SHOT in 1988 and again in 1989" | 1965 | **Parton's wording, not Kalmes's.** Kalmes answers that he made no such study "other than the observations of the real FLORIDA System versus the SNAP/SHOT run." His own words on the error are at Tr. 33–34, in § 2. |

## 2. The models compared with what ran

All rates in this section are transactions or messages per second. The model rates (first table) count one transaction per screen, as the models assumed; the targets and what ran (second table) count CRIS-E internal transactions, two per screen, so a model rate must be doubled before it is compared with them. The day-totals are in a different unit and are converted only where the 11.5-hour day is stated.

**The SNAP/SHOT model's peaked arrival rate at the central CPU**

| Model | Rate | Measurer / source | Reel p. |
|---|---|---|---|
| 1988 proposal, "original SNAP/SHOT" | ~32 | Parton's figure; Kalmes "Yes" | 1906 |
| 1988 RFP model, statewide (centralized), peak | **36.27** | Kalmes Exh. 1, Bates E0871479 | 1910 |
| August 28, 1988 SNAP/SHOT page (p. 1280, logged earlier) | 36.16 terminal-generated; 36.33 total | the p. 1280 page | 1280 |
| October 1989 model, centralized, peak | 65.7 (Tr. 29) and 66.7 (Tr. 30); both confirmed from the images by Kastner, December 10, 2026, so the transcript itself is inconsistent | Kalmes Exh. 1 / H-10 | 1910–1911 |
| February 1990 model | 50.6 | H-10, Bates 10000656 | 1911 |
| Kalmes's summary of the 1990 model | "about 40 a second or about 1.3 million a day" | Kalmes | 1905–1906 |

**What ran, and what the targets were**

| Measure | Figure | Measurer / source | Reel p. |
|---|---|---|---|
| RFP benchmark target, as translated through the MOU | 3.356 million a day | agreed by Kalmes and Wewerka | 1861, 1916 |
| The same target as an average rate | 81.06/s | computed: 3,356,000 ÷ 41,400 | — |
| The same target at the 120% peak rule | 97.3/s | computed: 81.06 × 1.2 | — |
| Broadbent memo, February 1992 | 98/s "to emulate the peak loads under the RFP" | Parton describing the memo | 1940 |
| March 13, 1992, the benchmark day | P2 on the 720: 2,572,000+; P1 on the 600J: 1,242,000; about 3.8 million in all | SLR reports run by John Howard, MSDA (Kalmes Exh. 2) | 1933, 1935, 1941 |
| April 24, 1992 | about 2 s average at about 130/s; rising past about 120/s | Kalmes reading EDS Exhs. 69 and 71 | 1954 |
| MAXIMUS saturation, 600J plus 720 | 321,000/hr = 89.17/s ≈ 3.69 million a day | MAXIMUS, December 3 report | 1957 |

**Findings**

1. **The 1988 model's rate matches the p. 1280 page.** The 36.27 for the 1988 RFP centralized peak is within 0.3% of p. 1280's 36.16 and 36.33 messages a second. That supports reading p. 1280 as a page from the 1988 proposal sizing run, which was logged earlier as inference. It is still inference: the Bates prefix "E08" on Exhibit 1 suggests an EDS production, but these pages do not say that p. 1280 is the same run.
2. **The 98 tps can be reconstructed from the 120% peak rule.** Kalmes says the models put peak at 120% of average (Tr. 31–32). 3.356 million over 11.5 hours, × 1.2, gives 97.3 a second, close to the 98 in the Broadbent memo. That this is how the 98 was derived is inference; the memo is not in the reel.
3. **The models fell well short of the load the system was measured against.** On a peaked basis the 1988 model's 36.27 is about 37% of the 97–98 RFP peak, a factor of about 2.7. Broadbent's 2-to-1 internal-transaction error (logged earlier) accounts for a factor of 2, if it applies here. **Revised December 20, 2026 (row 185):** the two rates are in different units. Doubled to internal transactions, the 1988 model's 36.27 is about 72.5 a second; it modeled the normal 1993 load (p. 1280, by inference), and with the contract's 20 percent added it is about 87 a second, so about 1.1 of the 2.7 remains (computed). On IBM's 1991 figures the larger error is in capacity, not load: the bid 300E could carry about a quarter of the contract load, and beyond the two-to-one about 2.2 remains that these pages do not explain (`_working/FLORIDA-LOAD-RECONCILIATION_v1.md`). Earlier versions said the remainder after the factor of 2 was not explained and set the model's rate directly against the target's. The October 1989 rerun nearly doubled the rate to 65.7 or 66.7, and the February 1990 rerun cut it to 50.6, mainly through "radical changes … in the loading factors" (Tr. 32). That runs the wrong way, five months before the 300J upgrade.
4. **Kalmes's own position** (Tr. 33–34): asked by HRS counsel whether there had been a mistake in modelling "both in 1988, and then it was carried forward to 1989," he answered "I believe that was my testimony" (Tr. 33; the quoted words are counsel's); in his own words, "the model did not account for the reality of the FLORIDA application" (Tr. 34). He cannot say whether the error came from CRIS-E or from the FLORIDA changes, because he did not know CRIS-E.
5. **The benchmark day's count and the 3.69 million capacity figure are different measures.** About 3.8 million on March 13, the sum of Kalmes's two region totals (computed), is a one-day transaction count (SLR reports run by John Howard of HRS's MSDA, Kalmes Exh. 2). The 3.69 million is a capacity figure: MAXIMUS computed it as a saturation point, and the Final Report calls it the capacity "at 80 percent utilization" (pp. 28, 35). The comparison is Kalmes's own: "the 13th of March was significantly higher than 3.69" (Tr. 77). This note draws no conclusion from setting the two side by side. Earlier versions of this conclusion said "The benchmark day ran above MAXIMUS's saturation point" and that the 95%-under-7-seconds result "came from a day loaded beyond the consultant's computed saturation"; both set a count against a capacity figure and are withdrawn (December 19, 2026 sweep, Kastner's rule). Measurers: SLR (HRS's MSDA) for the volume, MAXIMUS for the saturation figure, EDS for the 95%/7 s result.

## 3. A "ringer" day? (Kastner's question)

**The record on these pages:**

| Day | Weekday | Volume | Pages of transactions over 5 minutes |
|---|---|---|---|
| March 11, 1992 | Wednesday | 3.3 million | "160 plus" (Kalmes deposition); "164" (Wewerka deposition) |
| March 13, 1992, benchmark | Friday | about 3.8 million | 9 |
| March 27, 1992 | Friday | 3.1 million | 38 |

All three volumes and all three page counts are Parton's representations of SLR reports run for HRS. He says "I'll represent to you that … the evidence will show." They are not exhibits in these pages.

**Kalmes's answers:**
- No other days were planned for the live test and then dropped (Tr. 60).
- The variation could reflect a 15- to 30-minute system problem on a given day (Tr. 61–63).
- March 13 "happened to be a Friday … Fridays were typically lower activity days" (Tr. 64).

**Wewerka's answers:** March 13 "looked like a typical day," and nothing was done differently that day (reel pp. 1877–1879).

**Assessment:** the Friday explanation does not fit Parton's figures. March 13 was the highest-volume day of the three, not a light one. March 27, also a Friday, had 0.7 million fewer transactions and four times the exception pages.

On the other side, the pages give no evidence that the day was chosen after the fact. Both EDS witnesses deny it, and the test had been planned from a February memo.

What the figures do show is that at similar volumes the over-5-minute count varied about eighteen-fold within one month. A single day's benchmark could not characterize that system. This is inference from the attorney's figures.

Records that would settle it:
- the March 1992 SLR exception reports;
- the Broadbent February 1992 memo;
- any HRS or MAXIMUS analysis of the month.

## 4. MAXIMUS's "25 percent above the RFP"

MAXIMUS's December 3 report said the 321,000-an-hour saturation was about 25% above "1993 plus 20 percent." Kalmes's arithmetic in the deposition:
- 3.69 million is not 25% above 3.356 million; 3,356,000 × 1.25 = 4,195,000 (Tr. 77–78).
- Asked whether MAXIMUS's confirmation used total transactions of "2 million, 900 and some odd thousand" (X430014), Kalmes answered "Yes, that is the number they used in their study" (Tr. 78); asked whether that was "not the RFP level," he answered "No. I recall the RFP level was higher than that" (Tr. 79). Both quoted phrases are HRS counsel's.
- 125% of that figure is about 3.68 to 3.69 million (Tr. 78–79).

Measured against the agreed 3.356 million, the saturation point is 3.69 ÷ 3.356 = **about 10% above the RFP**, not 25%. The arithmetic was HRS's consultant's; HRS counsel drew out the error and EDS's witness agreed with it. The source of the 2.9 million base is not on these pages.

## 5. Response-time and utilization standards in the testimony

- **Utilization:** the contract required average utilization under 80% on each processing unit, by Kalmes's recollection (Tr. 56–57). He set out his calculation method in the DSIP, or in the CDD or DSD, and recalls no objection (Tr. 57).
- **Response time:** the benchmark statement that 95% finished in under 7 seconds was made "in lieu of any other agreement on what response time should be." Categories with separate objectives "was not done at the time of the benchmark" (Tr. 71). Kalmes agrees that under a 95% rule "There is no attention paid to how long it took for the remaining 5 percent" (Tr. 67–68).
- **Not the same goals:** the 95%-in-7 s benchmark finding and the December 1992 Capacity Review's goal of 5 s for 95% (logged earlier) are different standards from different measurers. Do not combine them.
- **User-view against processor time** (Kastner's observation, December 10, 2026, as revised by him the same day; the record checks below are the agent's). The contract measures response time from the user's side: each standard runs until the result "begins to appear on the terminal device" or is "received by the terminal device" (contract p. VIII-34, reel pp. 276–277). The 1988 SNAP/SHOT page, EDS's Amendment 3 statement on the 300J ("internal response time of less than 1 second … add approximately 1.5 seconds for network delay," reel p. 1327, archive OCR) and the December 1992 Capacity Review charts report processor time only; the SLR exception lists in this deposition are IMS-log reports (Tr. 62). The March 13, 1992 benchmark is the exception: its Attachment A reports end-to-end time by two tools, NPM 94.9 percent under 7 s and RTM, from the 3174 controllers, 94.9 percent under 7 s (reel pp. 1350–1360), so **the 95%/7 s result is end to end**. Kalmes did not state its basis (Tr. 64–65, 71); the report does.
- **The network allowance.** Over the same hours the NPM end-to-end average exceeds the SLR internal average by 1.61 to 1.75 s (agent's computation; the tools count slightly different messages, so the gap is approximate). The record's other allowances are about 1.5 s average (EDS, Amendment 3) and 1.5 to 2 s (Capacity Review, December 1992). An average network delay cannot be subtracted from a 95th-percentile threshold to get an internal target; that needs the joint distribution. Kastner's first version of this point, a 1.2 s allowance, was withdrawn by him; no source for 1.2 s appears in the pages read.
- **No single agreed standard.** The contract has only the six category standards; Amendment 3 changed new screen/page from 1 s to 3 s at 95 percent (reel p. 1329). The October 4, 1991 benchmark agreement set the categories aside in favour of "a more appropriate methodology" that was never developed (reel pp. 251–252). The 95%/7 s and the 18-of-20 under 5 s and 19-of-20 under 7 s figures are EDS's proposed criteria (E1849, cited in E2455, reel p. 1347), and Webster found seven seconds "a reasonable response time" (reel p. 999). Do not call 95%/7 s the contract standard. That a 7 s threshold is looser than every Amendment 3 category except case assessment (8 s) is arithmetic; what it meant for the mix is inference, because the record does not give the mix by category.

## 6. The 1991 machine options

Exhibit H-129 (Bates 10000759) is an IBM relative-size table with a 300J base. By it, only the 860 or the 900 could handle 3.356 million a day at 80% (Tr. 35–36). Kalmes calls it "a gross approximation" built on IBM's test suite, "not based on the FLORIDA application" (Tr. 36–37).

In October 1991 the 900, 860 and 820 were not available, and the 720 shipped mainly as an upgrade to a 300J (Tr. 38, 40). So the realistic options were a 720 plus a 600, or delaying district cutovers (Tr. 41–43). HRS got a used 600 (Tr. 41).

Kalmes describes the coupling as two machines sharing DASD and the IMS database under the IRLM lock manager (Tr. 44, 49–50). MSC was ruled out because of the application changes it would have required (Tr. 45).

## 7. The amended complaint, ¶15 (reel p. 637)

Kastner's quote: "By 1991, HRS FLORIDA contract public assistance caseload projections were shown to be mistaken because HRS's actual caseload volumes had already greatly exceeded the RFP's 1993 (plus 20 percent) projected amounts and were continuing to climb."

This is **EDS's allegation**, in the Amended Complaint that begins at reel p. 633 (filing notice at p. 714). The amended complaint was an open records target in the pending log (dated November 9, 1992 there); it is now in hand on the reel.

Kalmes on redirect, questioned by HRS counsel Parton (redirect begins Tr. 83):
- Asked whether in 1991 the number of transactions "certainly weren't at the level of the RFP" (Parton's words), Kalmes answered "In '91?" … "No" (Tr. 84).
- He had no direct knowledge of caseloads against the RFP (Tr. 83–84).

Caseloads and transactions are different units, so the two statements do not contradict each other. Caseloads can exceed the projection while transaction volume lags because districts were still cutting over. Kalmes lists "the speed at which the districts were ramping up" among the causes of the August 1991 shortfall (Tr. 80). Keep the two apart in print.
