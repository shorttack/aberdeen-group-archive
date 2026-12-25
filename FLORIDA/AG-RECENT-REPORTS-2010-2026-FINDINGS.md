# Auditor General reports, 2010–2026: what the newer record says about the FLORIDA System

**Written by the AI agent (Perplexity Computer), December 24, 2026, at Kastner's direction: "Look for FL auditor reports more recent than what we have and download and analyze any you find."** Logged as PENDING-CHANGES rows 201–205. No paper edited.

All quotations come from the Auditor General's born-digital PDFs (publisher text layer, not OCR). Page numbers are PDF pages of the local copies in `PDFs/auditor-general/`.

## 1. What was found and downloaded

The archive held the dedicated FLORIDA System IT audits 2011-141, 2013-005, 2014-196, 2017-009 and 2019-022 (September 2018), the data-center audits 2011-082 and 2013-182, and 2016-046. A search of flauditor.gov on December 24, 2026 found **no dedicated FLORIDA System IT operational audit after 2019-022.** Since then the FLORIDA System has been audited each year inside the statewide Single Audit (federal awards), and DCF answers each finding in the State's Summary Schedule of Prior Audit Findings (SSPAF) and Corrective Action Plan (CAP).

Downloaded December 24, 2026 to `PDFs/auditor-general/` (30 files, all from `https://flauditor.gov/pages/pdf_files/`):

| Local file | Report | Issued | Why it matters |
|---|---|---|---|
| `AG-2010-066.pdf` | 2010-066, DCFS, FLORIDA System, IT operational audit | Jan 2010 | Missing from the series. Finding 12, capacity monitoring (§ 4) |
| `AG-2016-007.pdf` | 2016-007, DCF, FLORIDA System and AMS, IT operational audit | Aug 2015 | Missing from the series; the system "housed and operated at the Northwood Shared Resource Center" (p. 4) |
| `AG-2020-090.pdf` | 2020-090, DCF, Office of Public Benefits Integrity | Jan 2020 | ACCESS Integrity Online (AIO) controls; adjacent |
| `AG-2020-149.pdf` | 2020-149, DMS, State Data Center operations | Mar 2020 | Mainframe security at the SDC |
| `AG-2020-054.pdf` | 2020-054, FSU, Northwest Regional Data Center | Nov 2019 | The data center that took over the FLORIDA mainframe in 2020 |
| `AG-2022-179.pdf` | 2022-179, DMS, State Data Center operations | Mar 2022 | Successor to 2011-082/2013-182; mainframe DR and security |
| `AG-2027-003.pdf` | 2027-003, DCF, Medicaid eligibility determinations | Jul 2026 | Newest DCF audit; FLORIDA System logic and audit delays (§ 5) |
| `AG-2019-186-report.pdf` … `AG-2026-155-report.pdf` | Statewide Single Audits, FYE 2018 – FYE 2025 (8 reports) | Mar 2019 – Mar 2026 | Annual FLORIDA System findings |
| `AG-2020-170-sspaf.pdf` … `AG-2026-155-sspaf.pdf`, `-cap.pdf` (14 files) | SSPAF and CAP, FYE 2019 – FYE 2025 | 2020 – 2026 | DCF's own statements on the mainframe and modernization |

Not found online: 2008-197 (the FLORIDA System audit 2010-066 follows up), HTTP 404 on December 24, 2026.

## 2. Where the system runs

| Period | Host | Source |
|---|---|---|
| to 2015 at least | Northwood Shared Resource Center | 2016-007 p. 4 |
| 2019 | State Data Center (Agency for State Technology, then DMS) | 2020-149 p. 2 |
| from July 1, 2020 | SDC "contracted with the Northwest Regional Data Center (NWRDC) to provide management services for all their mainframes, including ACCESS FLORIDA mainframes. The NWRDC has contracted ACCESS FLORIDA mainframe services to the private vendor, Ensono, LP." | DCF response, 2021-182 report p. 96; CAP p. 10 |
| from July 2022 | "management of the operations of the SDC was transferred to FSU (Northwest Regional Data Center)" | 2024-174 report p. 66 |

So the FLORIDA mainframe has been operated by a private mainframe vendor (Ensono) under a university-hosted state data center since 2020. The State Data Center audits describe the mainframe estate in terms of RACF, ACF2 and CA Top Secret logical partitions (2020-149; 2022-179 pp. 15–16), without naming which partitions are DCF's.

## 3. The mainframe as the constraint, in DCF's words

- "Due to the age of the mainframe system the Department has chosen to accept the risk of increasing password complexity" (2021-182 SSPAF p. 36).
- "The current legacy security controls on the mainframe limit the ability to meet requirements for complex passwords. For a long-term solution, planned migration to a modernized system will eliminate the need for users to access or login to the mainframe and will fully address this finding" (2023-174 SSPAF, finding 2020-036).
- "ongoing six (6) year modernization initiatives" (2024-174 report p. 75); authentication to be fixed "in phase six of the modernization initiative, State Fiscal Year (SFY) 2027-2028" (2024-174 SSPAF p. 17; 2025-162 CAP p. 6).
- "The worker portal is on schedule for development in State Fiscal Year 2024-2025, with FLORIDA being one of the next components scheduled to be modernized" (2025-162 CAP p. 7).
- March 2026: the ACCESS team "is in year four of a multi-year modernization initiative. Through this effort, FLORIDA (mainframe) front-end functionality is being migrated to the ACCESS Management Portal … By the end of 2027, all FLORIDA front-end functionality is expected to be available through the ACCESS Management Portal, and staff will no longer have direct access to the FLORIDA mainframe" (2026-155 report pp. 60–61; CAP p. 8). Same report: "The modernization of the FLORIDA legacy eligibility system started development in State Fiscal Year 2025-2026" (p. 68; CAP p. 10).
- The SSPAF filed February 23, 2026 still says "phase two of a multi-year modernization initiative," with authentication controls "during the latter phases," anticipated "SFY 2028" (2026-155 SSPAF p. 12). Year four and phase two are both DCF's words; they are not in conflict.

**Reading.** Through March 2026 the plan the State has put in writing moves the *front end* off the mainframe by the end of 2027. Development of the legacy eligibility system's replacement began only in SFY 2025–26. No report gives a date for retiring the mainframe core. This supports row E2 of *One Model, Forty Years* as it stands.

## 4. Capacity: the one capacity finding in the newer series

2010-066 Finding 12: "The Mainframe Technical Support (MTS) group within the OITS Production Services group was responsible for FLORIDA System hardware performance and capacity management. MTS performed daily monitoring of the FLORIDA System for response time and capacity-related issues and produced a monthly summary report of system performance. Our audit disclosed, however, that FLORIDA System hardware performance and capacity monitoring policies and procedures were not documented in writing" (pp. 11–12).

That is the only capacity or response-time finding in any post-2000 report the archive now holds. It says monitoring existed in 2009 (daily, with monthly summaries) and names the records to ask for: MTS monthly performance summaries.

## 5. The newest DCF audit, July 2026 (2027-003)

- Finding 1, "Excessive Delays on Audit": DCF "significantly delayed our access to certain Department records and information" (p. 3).
- The FLORIDA System's own logic shows in the findings: cases "excluded from an auto-closure process in the FLORIDA system"; an "auto extension process in the FLORIDA system did not consider outstanding PARIS match information."
- On notices: "the applicable State laws are integrated into the logic of the FLORIDA system that produces the Notices of Case Action and changes would have required coding modification."

The last point is a direct 2026 statement that policy is still coded into the 1990s application, the theme of *One Model, Forty Years*.

## 6. Scale, as the Single Audits report it

| Fiscal year | Medicaid paid on FLORIDA-determined eligibility | TANF cash benefits | FLORIDA user accounts | Source |
|---|---|---|---|---|
| 2021–22 | — | $91.7 million | 4,250 employee accounts (June 10, 2022) | 2023-174 |
| 2022–23 | $14.4 billion, 6.1 million clients | $117.4 million | 4,663 active accounts, 4,278 employees (June 1, 2023) | 2024-174 |
| 2023–24 | $26.8 billion, 6.2 million clients | $105.4 million | — | 2025-162 |
| 2024–25 | $19.8 billion, 4.7 million clients | $80.8 million | 6,872 active accounts (May 19, 2025) | 2026-155 pp. 62, 68, 82 |

The Medicaid figures are FAHCA payments on behalf of clients whose eligibility DCF determines on the FLORIDA System; the 2023–24 sentence does not repeat "whose eligibility was determined by the FDCF". The account counts are not defined identically across years.

Access control after separation: in FY 2022–23, 73 accounts of former employees "were used to access the FLORIDA system 1 and 286 days (an average of 80 days)" after separation (2024-174, PDF p. 74, printed p. 67).

## 7. The data-exchange backlog, 2008–2025

Untimely review of income and eligibility verification (IEVS) data-exchange responses is the one finding present in every FLORIDA System audit since 2008-197. It is the modern form of the alert backlog the 1990s audits counted (2.6 million undeleted alerts by July 1992; 1.4 million on January 14, 1995).

| Measure | Untimely responses | Source |
|---|---|---|
| Overdue as of November 29, 2017 (snapshot) | 650,131 (523,331 verified upon receipt) | 2019-022 |
| Three monthly reports, Aug 2018, Nov 2018, May 2019 (sum) | 767,591, 143 to 379 days late | 2020-170 |
| FY 2019–20 (three reports) | 2,664 | 2021-182 |
| FY 2020–21, TANF | 18,814 | 2022-189; 2023-174 SSPAF |
| FY 2021–22, TANF | 8,851 | 2023-174 |
| FY 2022–23, TANF | 9,921 of 17,271 received | 2024-174 |
| FY 2023–24, TANF | 11,446 of 20,438 | 2025-162 |
| FY 2024–25, TANF | 8,819 of 18,715 (47 percent) | 2026-155 p. 68 |

**Not a like-for-like series.** Through 2019 the counts are snapshots or sums of monthly reports across programs; from FY 2020–21 they are annual TANF IEVS counts. The drop from 767,591 to 2,664 reflects the change of measure at least as much as any change in performance. Since FY 2020–21, on a consistent measure, about half of all responses each year are processed late, and DCF gives the same cause every year: staff prioritize processing applications (2026-155 p. 68). DCF says the fix belongs to the modernization: "FDCF continues analysis to determine the incorporation of data exchange enhancements into the modernization of the FLORIDA system module" (2026-155 SSPAF p. 13).

## 8. Cautions

- Single Audit findings are written for federal-compliance purposes. They do not describe hardware, capacity or software beyond what a control finding needs.
- DCF's modernization statements are management's plans, not audited results.
- The archive's MANIFEST note applies here too: nothing is citable until the passage has been read in context. The passages quoted above were read in context; the rest of each report was not read in full.
