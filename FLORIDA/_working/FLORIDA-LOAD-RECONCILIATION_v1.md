# FLORIDA workload reconciliation: the contract load, the CRIS-E load and IBM's capacity figures (v1)

Working note, December 20, 2026, at Kastner's direction ("map those MTPD back to FLORIDA MTPD requirements … Reconcile the two loads with the new capacity evidence we have from IBM"). Logged as PENDING-CHANGES row 185. No paper edited. Agent arithmetic and inference are labeled; quotations rest on pages Kastner image-checked on December 20, 2026 unless marked otherwise.

## 1. Two units, one workload

The record counts the same work in two units:

- **Screens (HRS's unit).** A worker's screen, the unit in which HRS and EDS's 1988–1990 models thought. The models assumed one internal transaction per screen: HRS "relied on EDS's original capacity modeling assumption that there was a one-to-one relationship between screens and internal transactions" (Final Report p. 34, Reel 2574 p. 1712; quoted from REEL-2574-EDS-v-HRS-FINDINGS.md, page not re-checked December 20).
- **CRIS-E internal transactions (the machine's unit).** What the running system processed and logged. "CRIS-E was generating two internal transactions, not one, for every screen called up by the end user" (FR 24, Reel 2574 p. 1702). One screen = 2 internal transactions.

**Every million-transactions-a-day (MTPD) figure from 1991 on is in CRIS-E internal transactions.**

- *The contract load.* The December 1991 translation of the contract load was made "based on the characteristics of actual work performed on FLORIDA in the pilot district": 3.356 million a day (FR 27, Reel 2574 p. 1705).
- *HRS's own estimate.* HRS's 5.1 million meant "'total' internal transactions, not just primary transactions" (FR 26 n. 10).
- *The benchmark-day counts.* The SLR reports count "the total number of transactions running on the P2 region by hour", that is, IMS transactions by region (Kalmes Tr. 51, Reel 2573 p. 1933). The reports themselves (Kalmes Exh. 2) are not on either reel; only Kalmes's reading of them is. He read a P2 total of "2,572,000 plus" (Tr. 51, p. 1933 ‡) and a P1 total of "1,242,000" (Tr. 52, p. 1935 ‡); he spoke of "3.8 million transactions running" of any given day, not of March 13 by name (Tr. 60, p. 1941 ‡), so about 3.8 million for the benchmark day is the sum of his two totals (computed). The agent read these pages from the images on December 20, 2026; Kastner's check is pending. (Transcript pages here do not follow reel − 1881: Tr. 50 is p. 1934, Tr. 51 p. 1933, Tr. 52 p. 1935.)
- *IBM's machine figures (inference).* The measured pair, 3.69 million, is 84 percent of IBM's two ratings added together, consistent with the Final Report's "about 20 percent" for IRLM (FR 27). Had IBM's figures been screens, the pair would have run at 42 percent of rating. The per-machine counts support this more weakly. Which region ran on which machine is Kalmes's inference from the totals: "that would have been accomplished on the 720. So I would conclude that P2 ran on the 720" (Tr. 51). A page earlier he had said "I believe P1 was on the 720" (Tr. 50, p. 1934). Either way, neither count exceeds IBM's 100 percent rating for either machine (2.75 million), so the inference holds under both assignments. But the counts cannot test IBM's 80 percent figures machine by machine. IBM's page does not name its unit, and "Like HRS, IBM was unaware" of the 2:1 (FR 25).

The 1988–1990 SNAP/SHOT rates are in screens, the unit they modeled at 1:1.

## 2. The loads, in both units

Converted at 2 internal transactions per screen. Daily totals from SNAP/SHOT rates use the record's convention: peak = 1.2 × average over an 11.5-hour day (Kalmes Tr. 31–32; KALMES-DEPOSITION-1995-FINDINGS § 2).

| Load | Source | CRIS-E internal (M/day) | Screens (M/day) |
|---|---|---|---|
| 1988 bid model, "NORMAL 1993 LOAD" on the 300E, 36.27/s at peak | Kalmes Exh. 1; Reel 2573 p. 1280 (36.16/s) | 2.50 (if the 2:1 had been known) | 1.25 (agent) |
| The same, plus 20 percent | agent | 3.00 | 1.50 |
| **Contract: 1993 caseload plus 20 percent, translated Dec. 1991** | FR 27 | **3.356** | **1.678** |
| Benchmark day, March 13, 1992 (a count) | SLR reports (Kalmes Exh. 2, not on the reels), as read by Kalmes, Tr. 51, 52, 60 (Reel 2573 pp. 1933, 1935, 1941; agent image read, Kastner check pending) | about 3.8 (2.572 + 1.242) | about 1.9 |
| IBM's "long term" need, Aug. 15, 1991 | IBM table, Reel 2573 p. 1317 | 3.7 | 1.85 |
| IBM's "temporary" need | same | 5.0 | 2.5 |
| HRS's August 1991 estimate (caseload 1,013,535 against the RFP's 690,463, then plus 20 percent) | FR 26 n. 10 | 5.1 | 2.55 |
| FLORIDA "at peak," late 1992 | HRS capacity analysis, Reel 2573 p. 866 | 5.5 | 2.75 |

Per case: the contract translation is 4.05 internal transactions a day per case (3.356 million ÷ 828,556 cases, the RFP's 690,463 plus 20 percent). HRS's estimate is 4.34 (4.4 million ÷ 1,013,535). The 1988 model is 1.81 screens per case, which is 3.62 internal (agent arithmetic, assuming the model's load is the RFP's 690,463 cases; the page does not say). At the contract's own rate, HRS's caseload plus 20 percent gives 4.93 million, not 5.1.

## 3. IBM's machines against the contract load

IBM's August 1991 single-machine ratings at 80 percent utilization (Reel 2573 p. 1317), in CRIS-E units (inference, § 1), with the 300E derived from IBM's ratios. Coupled totals are not stated in the archive's voice (COLLECTION-PLAN § 1.6 item 6); the measured pair is a measurement.

| Machine | CRIS-E internal (M/day) | Screens (M/day) | Share of contract load |
|---|---|---|---|
| 3090-300E, the bid machine (300J ÷ 1.44, IBM LSPR IMS; IBM's 1989 range 1.3–1.6 gives 0.75–0.92) | 0.83 | 0.42 | 25 percent (22–28) |
| 3090-300J | 1.20 | 0.60 | 36 percent |
| 3090-400J | 1.55 | 0.78 | 46 percent |
| 3090-600J or 9021-720 | 2.20 | 1.10 | 66 percent |
| 9021-820 | 3.24 | 1.62 | 97 percent |
| 9021-860 | 3.88 | 1.94 | 116 percent |
| 9021-900 | 4.40 | 2.20 | 131 percent |
| 720 + 600J, measured March 13, 1992 with IRLM | 3.69 | 1.85 | 110 percent |

The share column is the same in either unit. Once load and capacity are in one unit, the 2:1 drops out of the comparison; it matters only when a screen count is set against a capacity in internal transactions, which is what the 1988–1990 models did.

## 4. What this shows

1. **The contract load was understood about right in screens.** The 1988 model's 1993-plus-20-percent load, 1.50 million screens a day, is 12 percent below the 1.678 million the production translation implies (agent arithmetic, on the 11.5-hour convention; a shorter assumed day would widen the gap, a longer one narrow it). On that convention the error was not mainly in the caseload.
2. **The bid machine could carry about a quarter of the contract load.** In its own terms the 1988 model had the 300E carrying 1993 plus 20 percent with 9 percent to spare (60.92 percent busy at the normal 1993 load, scaled to 80 percent). On IBM's figures the 300E carries 25 percent of the contract load. The model overstated the bid machine about 4.4 times (agent arithmetic). The 2:1 accounts for a factor of 2. The remaining 2.2 is independent of the day-length convention: about 1.1 from more screens per case than modeled and about 2.0 from capacity per internal transaction. How that 2.2 splits depends on the convention, and the record read so far does not explain the capacity part (inference).
3. **The 300J was about a third of the need, not half.** The Final Report says EDS "had overestimated the amount of cases that the CPU could process by approximately one-half" (FR 24). EDS's Amendment 3 model had the 300J at about 80 percent at peak on 1993 plus 20 percent (Reel 2573 p. 1336). On IBM's own 300J figures, the 300J carries 36 percent of the contract load at 80 percent and 45 percent at 100 percent (agent arithmetic). "One-half" fits only at full utilization.
4. **Only an 860 or a 900 met the contract load singly.** This is the same conclusion Kalmes, Wewerka and Broadbent reached from IBM's table, and the units check confirms it. The measured pair met it with 10 percent to spare. IBM's own "long term" figure of 3.7 million is the 3.356 million plus 10 percent (inference; the page does not say where 3.7 came from).
5. **HRS's 5.1 million is the re-estimated caseload in the same units.** HRS's August 1991 caseload, at the contract's per-case rate and plus 20 percent, gives 4.93 million; HRS's 5.1 is within 4 percent. It is the 3.356 million rescaled by a caseload 47 percent above the RFP's (agent arithmetic), not a different unit.
6. **By late 1992 the load had passed the contract figure by two-thirds.** HRS's capacity analysis says the system "at peak, is now generating 5.5 million transactions per day" (p. 866), 1.64 times the contract load. IBM rated the 900 at 4.40 at 80 percent and 5.49 at 100. That fits the 72–78 percent, later about 95 percent, recorded on the 900 if the 5.5 is a peak rather than an average (inference).

## 5. How to say it in the papers (decided December 20, 2026)

State every load and capacity in CRIS-E internal transactions, the unit of every measurement and of IBM's figures, with screens in parentheses at half. Suggested form: "3.356 million internal transactions a day (about 1.68 million worker screens, at CRIS-E's two internal transactions per screen)." Never set a screen figure against an internal-transaction figure. Give shares of the contract load, which are the same in either unit. The rule as decided, with three additions (model figures labeled as screens; the source's word kept in quotations, with the unit added in brackets; a once-per-paper note that IBM's unit is inferred), is in COLLECTION-PLAN § 1.6 item 6.

## Open

- IBM's unit is inferred, not stated. A page from IBM or MAXIMUS naming the unit of the 1.2 million 300J base would settle it.
- The source of IBM's 3.7 million long-term figure is not on the pages read.
- The 2.2 remainder beyond the 2:1 (§ 4, item 2) needs the 1988 model's per-transaction CPU assumptions (Kalmes Exh. 1, Bates E0871479) read against the 1991 production measurements.
- The late-1992 5.5 million: peak hour scaled to a day, or a peak day? The page does not say.
