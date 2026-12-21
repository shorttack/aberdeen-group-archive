# Sweep sheet: IBM relative capacity and workload units (PENDING rows 176–185)

*Applied December 20, 2026 (sweep): rows 176–179, 181, 182 and 184 applied and moved to PENDING-CHANGES § 5; rows 180 and 185 partly applied (the IEEE Annals draft remains); row 183 applied earlier the same day. This sheet is kept as the record of what the sweep was asked to do.*

*December 21, 2026: a new section at the end lists the four quotation errors in PENDING row 189 for the next sweep. They are not yet applied.*

December 20, 2026. One-page digest of `IBM-RELATIVE-CAPACITY-FINDINGS.md` and the 40-entry table `_working/IBM-RELATIVE-CAPACITY-EVIDENCE_v1.md`. Every page cited was image-checked by Kastner on December 20, 2026. The rows in PENDING-CHANGES.md are canonical; this sheet only orders the work.

## What the record shows

1. **IBM's own table.** "Additional Capacity Options, FLORIDA Project, 08/15/91" (Reel 2573 pp. 1317–1320) rates thirteen machines against the 3090-300J. The 720 and the 600J are each 1.832: 2.20 million transactions a day at 80 percent, 2.75 at 100. It states the need as 3.7 million long term and 5 million temporarily. It is the document behind Wewerka's letter of Aug. 16, 1991 to IBM's Robert Poston (Exh. H-129). Broadbent called it "a list of potential options".
2. **What IBM offered.** Across IBM's ten two-machine options, every used machine is "not available at this time" except the 400S and 600E interim rentals. At 80 percent those pairs give 3.56 and 3.47 million, short of 3.7. Singly, only the 860 and the 900 meet 3.7. The 720 is in no scenario.
3. **IBM's ratios are standard ratios.** They are within about 5 percent of IBM's LSPR mix and up to 9 percent above LSPR IMS; the 600E is the exception. They are not FLORIDA measurements.
4. **The 4.4 and 5.5 million are HRS's sums.** No source rates the 720 + 600J as a pair, and nothing is taken off for IRLM coupling. The March 13, 1992 benchmark measured 3.69 million, 16 percent below the summed 4.4. The Final Report says "the IRLM required about 20 percent of the system's capacity to operate" (FR 27).
5. **Departures from IBM's table:**
   - EDS's bid promised "over 100 percent performance growth"; that holds only for the 600S.
   - EDS in court called the 600J "approximately double" the 300J and the upgrade "approximately a fourfold increase"; IBM's table gives 1.83 and 3.66.
   - The Final Report's "at least an 820" is contradicted: the 820 gives 3.24 million at 80 percent.
   - The Final Report's 35 percent margin is figured against 5.1 million; against the requirement it is 52 percent.

## Sweep actions

| Row | P | Target | Action |
|---|---|---|---|
| 176 | P1 | Main report § 6 | Replace "IBM rated the 720 and 600 together at 4.4 … 5.5 million" with IBM's single-machine figures (2.2 / 2.75 each). Attribute the sums to HRS. Say what the error was in the revision note |
| 177 | P2 | Main report § 6 | Delete caution 1 (8.8 percent; Kastner: rounding) and renumber the cautions |
| 178 | P2 | Main report § 6 | Add a caution on the 35 percent base (52 percent against 3.356), with FR 26 n. 11's "the 35 percent figure was negotiated" |
| 179 | P3 | Main report § 6 | Add: the benchmark came in 16 percent below the summed 4.4, consistent with FR 27's IRLM finding |
| 180 | P2 | Main report §§ 3, 4a; Annals; row 82 | Add IBM's August 15, 1991 options as documentary fact (items 1–2 above) |
| 181 | P3 | Main report § 4a | Add EDS's "over 100 percent" growth claim against IBM's ratios |
| 182 | P3 | Main report Appendix A, row 7 | Add IBM's 30–60 percent assessment of the 300J over the 300E (Reel 2573 p. 1336) |
| 183 | P2 | COLLECTION-PLAN § 1.6; SOURCES; row 88 | **Applied December 20, 2026** (Kastner's ruling). Single-machine ratios may be printed from IBM's period figures, with LSPR as corroboration. Coupled totals stay out of print in the archive's own voice; a party's total is quoted with attribution |
| 184 | P3 | Main report § 6 | Optional: the "820" and "fourfold" readings |
| 185 | P2 | Main report §§ 4a, 6; capacity brief; Kalmes findings § 2; *One Model*; Annals | Restate transaction volumes under the unit rule (COLLECTION-PLAN § 1.6 item 6): internal transactions, screens in parentheses at half; replace the Kalmes "size of the gap" remainder with the reconciliation (`_working/FLORIDA-LOAD-RECONCILIATION_v1.md`) |

Also row 165 (not a paper edit): correct the 1988 memo citation. It is Jerry D. Pace, June 30, 1988, Exh. H-11, Bates 10000700–10000702, and the 3081-D's figure is 3.44.

## Before you start

- Row 183 is applied. Its rule (COLLECTION-PLAN § 1.6 item 6) governs every capacity figure the sweep prints: single-machine ratios from IBM's figures, with the workload named, and no coupled total in the archive's own voice.
- § 3 item 10 stays open: did HRS see IBM's options before the MOU? Broadbent says he did not share them with HRS; FR 24 says IBM gave the information to both.
- Edit § 6 in one pass (rows 176–179 and 184 all touch the same benchmark paragraph).

## Next sweep: quotation errors (PENDING row 189, added December 21, 2026)

These were found by the quotation check in `FLORIDA/sources/mirrors/MIRROR-REGISTER.md`. Each quotation in print was compared with the retention copy of its source; capture IDs refer to `FLORIDA/PDFs/mirrors/`. Pages are given both ways: the printed page number, then the page of the PDF file. The printed numbers were read from the PDF text layer. GAO's p. 3 was confirmed from the page image, because the text layer reads it as "8." These sources are born-digital or have a clean text layer, so the archive's OCR image-check rule does not apply. Edit the target lines in one pass, by paper.

| Row | P | Target (file, line) | Printed now | What the source says, exact cite | Action |
|---|---|---|---|---|---|
| 189(a) | P2 | *The Empty Center*, line 147 (state table, Ohio row) | auditor: designed "to meet federal guidelines with little concern for the needs of the end users" | Ohio Auditor of State, *Successful Implementation of the Support Enforcement Tracking System Faces Serious Challenges*, AOS/FWAP-99-007R (May 1999), printed p. 4 (PDF p. 13): "the design and development of SETS has primarily revolved around meeting federal mandates with a seemingly lessor concern for whether the system fully met all functional requirements for conducting child support enforcement business." Capture M78 (Internet Archive copy; live URL not answering) | Replace the quotation with the auditor's words, keeping "lessor" with [sic], or paraphrase without quotation marks. Cite p. 4 |
| 189(b) | P2 | *The Empty Center*, line 145 (state table, California row) | auditor found a "flawed computer system that failed testing" | California State Auditor, Report 97116, *Lockheed Martin Information Management Systems Failed To Deliver and the State Poorly Managed the Statewide Automated Child Support System* (March 1998). The phrase appears nowhere in the report or in the *Los Angeles Times*, Nov. 21, 1997 (press P06). The nearest finding, printed p. 95 (PDF p. 104), is headed "Social Services proceeded with the project despite problems with system testing." Capture M61 | Replace with the p. 95 finding heading, quoted and cited, or paraphrase without quotation marks. The source of the printed phrase is unknown; do not keep it |
| 189(c) | P2 | *Addendum: The Webster Report…*, line 81 | GAO found HHS and USDA "generally do not provide effective oversight or monitoring, resulting in costly automated system problems" | GAO/IMTEC-92-29, *Welfare Programs: Ineffective Federal Oversight Permits Costly Automated System Problems* (May 27, 1992), Executive Summary, Results in Brief, printed p. 3 (PDF p. 5): "Although required to do so by law and regulations, HHS and USDA are not effectively monitoring states' efforts to develop automated systems." The same finding is on printed p. 22 (PDF p. 25), Chapter 4. The phrase is not on the GAO product page either. Capture M38 (`report_original.pdf`) | Replace with the p. 3 sentence, quoted and cited. The report's title can carry "costly automated system problems." Cite p. 3 |
| 189(d) | P3 | *One Bad RFP Away*, line 37; *One Model*, line 172 (ledger row C15) | ETA "did not evaluate the capability of state UI IT systems to successfully administer benefits" | DOL OIG, memorandum report 19-23-008-03-315 (Sept. 19, 2023), printed p. 3 (PDF p. 3 of 4): "historically, ETA did not evaluate the capability of SWAs' UI IT systems to successfully administer UI benefits." Capture M67 | Quote exactly, or bracket the changes: "did not evaluate the capability of [state workforce agencies'] UI IT systems to successfully administer UI benefits." Make the same edit in both papers. Cite p. 3 |

Also pending from row 188, outside this sheet: the LA Times (Apr. 19, 1995) and WFTV misquotes in *One Bad RFP Away* line 68 and *One Model* lines 170 and 219, and the SOURCES.md "mirrored:" links, which should point to the two new registers.
