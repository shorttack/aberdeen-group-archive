# SOURCES — The FLORIDA System Archive

Every external source cited in the analytical papers of this archive, grouped by kind, with the state of each link as of **July 28, 2026**.

*Updated December 15, 2026 (sweep): adds the IBM SRM-constants table and the capacity brief that uses it, with the condition that no capacity ratio is printed until period LSPR tables are in hand; the complaint entry now notes that Exhibit B is the acquired MOU. Logged in `PENDING-CHANGES.md` § 5.*

*Updated December 20, 2026 (row 183): Kastner's ruling on capacity ratios is added to the IBM SRM-constants entry: single-machine ratios for the 3090-E/J and 9021 machines may be printed from IBM's period figures, with LSPR as corroboration; coupled totals stay out of print. No entries or counts changed. Logged in `PENDING-CHANGES.md` (row 183, § 5).*

*Updated December 20, 2026: adds IBM's LSPR table "OS/390 V1 R1 LSPR ITR ratios for IBM processors" (ibm.com, current as of March 16, 2001; Internet Archive copy), the first IBM ITR table in this archive covering the 3090-E models, the 9021-520 and the 900, with IMS ratios for the 3090-300E and 3090-600J; and IBM Announcement Letter 194-084 (April 6, 1994), source of the 900 → 9X2 ITR ratio of 1.9–2.1. Technical and scholarly count 15 → 18 and total 148 → 151: the two additions, plus one entry the count had missed (the section held 16 entries against a stated 15 before this update). Logged in `PENDING-CHANGES.md` (row 175, § 5).*

*Updated December 19, 2026: adds IBM Announcement Letter 190-125 (Sept. 5, 1990), whose ITR Ratio Chart is the first period IBM ITR table in this archive, and the May 1987 IBM 3090 brochure G320-9705-01. Technical and scholarly count 13 → 15; total 145 → 147. Logged in `PENDING-CHANGES.md` (LSPR precondition row).*

This file exists because the archive's central claim about itself is that it is traceable. A reader who wants to check any statement in any paper should be able to find the underlying document without reading fifteen files. It also exists because link rot is the standing threat to work of this kind: the events described here are thirty-eight years old, several of the newspapers that covered them have changed platforms twice, and one primary procurement document went off the web during the research.

## Mirroring pass, August 19, 2026

**Update, December 21, 2026.** The mirror files this pass describes were never committed to the archive. The 82 non-press sources among them were re-captured on December 21, 2026; each entry below now points to its retention capture (M01–M82) in [`sources/mirrors/MIRROR-REGISTER.md`](sources/mirrors/MIRROR-REGISTER.md), which gives retrieval date, capture status, Wayback copy and checksums. The full captures are held in a private repository, available on request.

**Update, December 21, 2026 (sweep, rows 172 and 188(c)).** The 17 press entries among the never-committed mirrors now point to their retention captures (P01–P27) in [`sources/press/PRESS-REGISTER.md`](sources/press/PRESS-REGISTER.md); the two DOAH recommended orders were held all along under longer file names in `PDFs/`, and their links now point there.

Of the 140 sources listed below, 105 were classified as load-bearing (directly supporting a specific quote, figure, or claim reproduced in an archive paper, as opposed to general background). Of those 105, **99 now have a full-text local mirror** saved under `sources/` and linked inline ("— mirrored: ...") next to the original URL. Coverage:

- **95** mirrored via automated fetch during this pass (5 batches of ~20 URLs each).
- **3** LA Times articles mirrored directly (see "press articles starting with LA," below).
- **1** additional recovery: the CourtListener opinion in *State, DHRS v. EDS Federal Corp.* returned an empty HTTP 202 body to every automated retrieval attempt (a bot-challenge holding page, not link rot — the citation itself is correct and the case is real); the full opinion text was instead recovered from a CaseMine mirror and saved.
- **2 already-mirrored primary documents** (the two DOAH recommended orders) predate this pass.
- **1 genuine gap remains**: the IBM CICS TS documentation glossary page (LSPR terminology) blocked automated retrieval across 4 URL variants and was not force-mirrored, since it is a generic glossary definition already corroborated by other mirrored IBM LSPR documents in this table.
- **3** Wayback Machine capture URLs (already-archived-equivalent by definition) were left as-is, not separately re-mirrored.
- The 35 sources classified as "context" (not load-bearing — CFR index pages, docket/portal homepages, FOIA portals, and similar) were left unmirrored per the scope agreed for this pass; they can be added later if the archive's traceability standard is extended to cover them too.
- One citation discrepancy was discovered and documented in both this file and the citing paper: a govregs.com URL slug for "§ 205.38" actually reads "section205.50" in its address, though the underlying prose citation in `FLORIDA-system-addendum-sources.md` was already correct.

All mirror files follow a standard header (source, URL, title, retrieval date, citing files, and the specific load-bearing quote/figure) followed by the full retrieved text.

## How to read the status column

| Status | Meaning |
|---|---|
| OK | Returned HTTP 200 or 202 to an automated request on July 28, 2026 |
| Live; blocks automated checks | Returned 403 or timed out to an automated request, but the page loads in a browser. Common for newspaper sites with bot protection — the *Tampa Bay Times*, *Los Angeles Times*, *Washington Post*, and *Miami Herald* archives all behave this way |
| Archived | The original address is dead; the citation points to an Internet Archive capture, with the capture timestamp in the URL |

## Repairs made in this pass

Six links in the published papers were dead and have been repaired:

| Was | Now | Notes |
|---|---|---|
| `casetext.com/case/state-dhrs-v-eds-federal-corp` (HTTP 410) | [CourtListener opinion 1895493](https://www.courtlistener.com/opinion/1895493/state-dhrs-v-eds-federal-corp/) | *State, DHRS v. EDS Federal Corp.*, 631 So. 2d 353 (Fla. 1st DCA 1994). This was the most-cited link in the archive — it appeared in nine papers — and Casetext retired it. CourtListener is a non-profit with a durability commitment, which Casetext, now owned by Thomson Reuters, does not have |
| USDA OIG report `27004-3-AT.pdf` (404) | [`27004-3-At.pdf`](https://usdaoig.oversight.gov/sites/default/files/reports/2023-07/27004-3-At.pdf) | Case-sensitive filename. The file never moved |
| `vm.ibm.com/events/2006-L79.PDF` (404) | [Internet Archive capture, Oct. 19, 2022](https://web.archive.org/web/20221019025134/http://www.vm.ibm.com/events/2006-L79.PDF) | The Miami-Dade SNA topology document, load-bearing for the era-plausibility argument in the topology paper |
| Industry Insider Florida, DCF budget request (404) | [Internet Archive capture, Oct. 10, 2025](https://web.archive.org/web/20251010101725/https://insider.govtech.com/florida/news/department-of-children-and-families-asks-for-74m-for-it) | |
| DCF MyACCESS modernization press release (404) | [Internet Archive capture, Oct. 30, 2025](https://web.archive.org/web/20251030231755/https://www.myflfamilies.com/news-events/newsroom/press-release/department-children-and-families-announces-modernized-myaccess) | |
| UK CPR Heflin & Mueser discussion paper (404) | [Internet Archive capture, Aug. 9, 2025](https://web.archive.org/web/20250809092014/https://cpr.uky.edu/sites/ukcpr/files/research-pdfs/DP2010-01_heflin_mueser.pdf) | |

## One source that could not be repaired

**Florida Department of Children and Families, *ACCESS Florida System Replacement*, Invitation to Negotiate 03F12GC1, June 22, 2012.**

This document is the source of the IMS database inventory — 88 OSAM and 206 VSAM databases, 1.17 TB of production data — the imaging-store volumes, and the list of twenty-two satellite systems, all of which appear in the topology paper and one of which appears in the Annals manuscript. It was retrieved during research from the Florida Vendor Bid System at `myflorida.com/apps/vbs/adoc/F4863_20120622DCF10ACCESSFloridaReplacementITNv1.0.pdf`.

That address now returns HTTP 404. The Vendor Bid System purges advertisements after a retention interval, and the Internet Archive has no capture — the CDX index returns nothing for the path prefix, and a save request cannot capture a page that is already gone. The citation has therefore been converted in both papers from a hyperlink to a full bibliographic reference with an availability note, which is the correct scholarly treatment of a document that exists but is not online.

**Update, November 22, 2026: recovered.** DCF produced the ITN, with its addenda and Q&A, under records request P257878-072926 (see the Florida state records table below). The produced file has the same name as the dead Vendor Bid System path. The born-digital text confirms the three figures the papers cite. PDF p. 76 (ITN p. 72) reads "88 osam databases and 206 vsam databases" and "Total production PA space is 1170G or 1.17TB" (430 GB archive plus 740 GB active). PDF p. 8 (§ 1.4, Definitions) lists FLORIDA and twenty-two other applications and subsystems as the ACCESS Florida System; the repeated definition at ITN p. 43 omits the Quality Control System and lists twenty-one. Converting the citations in the topology paper and the Annals manuscript back from an availability note to the recovered document is logged as PENDING-CHANGES row 112. It is not yet applied. The paragraphs below record the state of affairs before recovery.

It remains a public record under Chapter 119, Florida Statutes. A request for it has been added to the records-request set. **When a copy is obtained it should be committed to this repository**, so that the archive's most detailed description of the as-built system stops depending on a state webserver's retention policy.

The general lesson is worth stating because it applies to roughly a dozen other state-hosted PDFs in the tables below: a link to a government document is not preservation. Anything genuinely load-bearing should be mirrored into the repository, and that is now a standing item in the README's future-work list.

## Counts

| Category | Sources |
|---|---|
| Administrative, judicial, and statutory record | 36 |
| Federal oversight, policy, and program documents | 22 |
| Florida state records and official publications | 15 |
| Technical and scholarly literature | 18 |
| Contemporaneous and later press | 10 |
| Other press, trade, and secondary sources | 50 |
| **Total** | **151** |

Counts recounted November 22, 2026 from the tables below; the administrative count had not been updated for four entries added in September–October 2026 (Auditor General reports, Leon grand jury presentment, EDS v. HRS complaint, State v. Mitchell). The link-status survey of July 28, 2026 covered the original 140. December 20, 2026: one entry added for the Auditor General's August 11, 2026 delivery (Reports 12581, 13043, 12583, 12656, 12886, 13287), which had no entry before. December 20, 2026: two technical entries added (IBM LSPR OS/390 V1R1 table; IBM letter 194-084), and the technical count recounted from the table (it had read 15 against 16 entries).

The `research-*.md` files carry a further 180-odd URLs. Those are raw retrieval notes rather than published analysis, and they are not link-checked here.

## Short names used in the "Cited in" column

`main` = FLORIDA-system-EDS-IBM-HRS-analysis · `protest` = kastner-unisys-protest-analysis · `topology` = FLORIDA-as-built-topology · `capacity` = FLORIDA-capacity-modeling-tools · `cost` = FLORIDA-cost-reconciliation · `operating` = FLORIDA-operating-conditions · `remediation` = FLORIDA-throughput-remediation-table · `post-2000` = FLORIDA-post2000-analysis · `federal-86` = federal-policy-arc-1986-1999 · `federal-96` = federal-arc-1996-to-present · `annals` = FLORIDA-annals-manuscript · `addendum` = FLORIDA-system-addendum-sources · `requests` = FLORIDA-records-requests-drafts · `carlton` = carlton-fields-records-request

---

## Administrative, judicial, and statutory record

| Source | Cited in | Link status |
|---|---|---|
| [40 U.S.C. 11312](https://www.govinfo.gov/content/pkg/USCODE-2010-title40/pdf/USCODE-2010-title40-subtitleIII-chap113-subchapII-sec11312.pdf) — retention capture [M01](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [42 CFR §433.112(b)](https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-C/part-433/subpart-C) — retention capture [M02](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | OK |
| [45 CFR 1355.52, CCWIS](https://www.ecfr.gov/current/title-45/subtitle-B/chapter-XIII/subchapter-G/part-1355/section-1355.52) — retention capture [M03](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | OK |
| [45 CFR 205.37](https://www.govinfo.gov/content/pkg/CFR-2012-title45-vol2/pdf/CFR-2012-title45-vol2-sec205-37.pdf) — retention capture [M04](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [45 CFR 205.37 (LII)](https://www.law.cornell.edu/cfr/text/45/205.37) — retention capture [M05](sources/mirrors/MIRROR-REGISTER.md) (private copy) | addendum, federal-86, main, protest, remediation, requests | OK |
| [45 CFR 307.10](https://www.law.cornell.edu/cfr/text/45/307.10) — retention capture [M06](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [45 CFR Part 95 Subpart F](https://www.law.cornell.edu/cfr/text/45/part-95/subpart-F) | federal-86 | OK |
| [45 CFR Part 95 Subpart F, current](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-A/part-95/subpart-F) — retention capture [M07](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | OK |
| [59 FR 94-14326 (June 15, 1994)](https://www.govinfo.gov/content/pkg/FR-1994-06-15/html/94-14326.htm) — retention capture [M08](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [63 FR 98-7714 (Mar. 25, 1998)](https://www.govinfo.gov/content/pkg/FR-1998-03-25/html/98-7714.htm) | federal-86 | OK |
| [7 CFR 277.18, 1999 annual edition](https://www.govinfo.gov/content/pkg/CFR-1999-title7-vol4/pdf/CFR-1999-title7-vol4-sec277-18.pdf) — retention capture [M09](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86, federal-96 | OK |
| [7 CFR 277.18, current](https://www.ecfr.gov/current/title-7/subtitle-B/chapter-II/subchapter-C/part-277/section-277.18) — retention capture [M10](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | OK |
| [7 CFR 277.18, current](https://www.law.cornell.edu/cfr/text/7/277.18) — retention capture [M11](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [Child Support Enforcement Amendments of 1984, P.L. 98-378](https://www.congress.gov/98/statute/STATUTE-98/STATUTE-98-Pg1305.pdf) — retention capture [M12](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [CSPIA 1998, P.L. 105-200](https://www.govinfo.gov/content/pkg/PLAW-105publ200/html/PLAW-105publ200.htm) — retention capture [M13](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [DOAH Case 88-2942BID, Recommended Order](https://www.doah.state.fl.us/ROS/1988/88002942.PDF) — held: [`PDFs/Unisys v. HRS — DOAH Case 88-2942BID Recommended Order (specifications protest, 1988) (2).pdf`](<PDFs/Unisys v. HRS — DOAH Case 88-2942BID Recommended Order (specifications protest, 1988) (2).pdf>) | README, annals, capacity, cost, federal-86, federal-96, main, operating, post-2000, protest, remediation, requests, topology | OK |
| [DOAH Case 89-0003BID Recommended Order](https://www.doah.state.fl.us/ROS/1989/89000003.PDF) — held: [`PDFs/Unisys v. HRS — DOAH Case 89-0003BID Recommended Order (Mar. 14, 1989).pdf`](<PDFs/Unisys v. HRS — DOAH Case 89-0003BID Recommended Order (Mar. 14, 1989).pdf>) | README, annals, capacity, cost, federal-86, main, operating, post-2000, protest, requests, topology | OK |
| [Doe v. Chiles](https://law.justia.com/cases/federal/appellate-courts/F3/136/709/553690/) | operating | Live; blocks automated checks |
| [Family Support Act of 1988, P.L. 100-485](https://www.congress.gov/100/statute/STATUTE-102/STATUTE-102-Pg2343.pdf) — retention capture [M14](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [Federal Acquisition Streamlining Act of 1994](https://www.congress.gov/bill/103rd-congress/senate-bill/1587) — retention capture [M15](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | Live; blocks automated checks |
| [Florida Division of Administrative Hearings](https://www.doah.state.fl.us/) | README | OK |
| Leon County Grand Jury, Fall Term 1992, *Presentment*, In re Grand Jury Investigation of the Florida Department of Health and Rehabilitative Services, Management Systems, the FLORIDA System, and Other Projects and Matters, Circuit Court, Second Judicial Circuit, filed Aug. 18, 1993 (63 pp.). Produced by the Leon County Clerk under P022996-082026, Oct. 26, 2026. Mirrored: `Leon-County-Grand-Jury-Presentment-1993-08-18.pdf`; OCR: [`sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md`](sources/courts/leon-grand-jury-presentment-1993-08-18-ocr.md). Original scan as produced by the Clerk (PaperStream fi-8170, 63 pp., 103.6 MB): `PDFs/courts/Leon-County-Grand-Jury-Presentment-1993-08-18-original-scan.pdf` (git-ignored, kept locally; filed Dec. 20, 2026); the mirrored PDF named above is a 15 MB copy. Note: this is a county grand jury, not the statewide grand jury the archive assumed before October 2026 | primary; findings from uncross-examined testimony | held locally |
| HRS Technology Centre, *Capacity Review of the FLORIDA System*, December 1992 (footer date December 19, 1992), with a Cutler/Williams cover letter to Lucy D. Hadi signed by John O. Ethridge; modelling by Ethridge and John Morais. Leon County Clerk microfilm Reel 2573, pp. 904–927, case 92-3618. Cover page image-checked; pp. 904 and 909–927 read from the images by Kastner, December 9, 2026; the rest is archive OCR. Findings: `REEL-2573-EDS-v-HRS-FINDINGS.md` § 3 | primary (consultant study); capacity brief | local; not online |
| *E.D.S. Federal Corp. v. State of Florida, DHRS, and Gerald A. Lewis, as Comptroller*, Circuit Court, Second Judicial Circuit, Leon County, Case No. 1992 CA 003618 — original complaint with Exhibits A–E, dated and filed Aug. 21, 1992 (79 pp.). Exhibits include the standard contract (LU009), the Oct. 4, 1991 MOU (**acquired** here, Exh. B pp. 44–49; earlier archive files listed it as a records target) with the Wewerka benchmark-parameter letter and Amendment One (Oct. 18, 1991), HRS letter H1894, the IBM installment sale contract, and RFP 88-74-BC §§ 7.30–7.32. Scan: `PDFs/courts/EDS-v-HRS-1992CA003618-complaint-1992-08-21.pdf` (SHA-256 88e1b42d…f6b7; git-ignored, kept locally); OCR: [`sources/courts/eds-v-hrs-1992CA003618-complaint-1992-08-21-ocr.md`](sources/courts/eds-v-hrs-1992CA003618-complaint-1992-08-21-ocr.md), run_20261121t161910Z_prod, TECHNICAL_PASS, **citation verification not performed**. Findings: `EDS-v-HRS-1992-COMPLAINT-FINDINGS.md`. The pleading is EDS's allegations; the exhibits are documentary | primary (pleading = interested-party allegations); PENDING rows 90–107 | local; not online |
| [State v. Mitchell (Fla. 1st DCA, Jan. 4, 1996)](https://www.courtlistener.com/opinion/7756441/state-v-mitchell/) — affirming judgment of acquittal on two misdemeanor false-statement counts arising from the FLORIDA System; Miner, J., dissenting. mirrored: [`sources/courts/state-v-mitchell-1st-dca-1996.md`](sources/courts/state-v-mitchell-1st-dca-1996.md) | primary | live Oct. 27, 2026 |
| Florida Auditor General Reports No. 11178 (Mar. 1, 1989), 11619 (Apr. 23, 1991), 12061 (May 4, 1993), 13256 (May 29, 1998) — supplied by the Auditor General Sept. 4, 2026; OCR'd locally. 11178 and 11619 are not systems audits. The office's original scans are filed at `PDFs/auditor-general/originals/` (git-ignored, kept locally; filed Dec. 20, 2026); the `PDFs/auditor-general/AG-*.pdf` files are their OCR copies, with the same page counts | primary | held locally |
| Florida Auditor General Reports No. 12581 (systems review of the FLORIDA System, Oct. 1994–Feb. 1995), 13043 (financial settlement of the EDS contract), 12583, 12656 and 12886 (HRS operational and inspector-general audits, 1995–1997) and 13287 (systems review of the FLORIDA System, Sept. 1997–Jan. 1998) — supplied by the Auditor General Aug. 11, 2026; not online. 12581 and 13043: `PDFs/auditor-general/AG-12581.pdf`, `PDFs/auditor-general/AG-13043.pdf`. 12583, 12656, 12886 and 13287: searchable PDFs `PDFs/auditor-general/AG-12583_ocr.pdf`, `PDFs/auditor-general/AG-12656_ocr.pdf`, `PDFs/auditor-general/AG-12886_ocr.pdf`, `PDFs/auditor-general/AG-13287_ocr.pdf` and OCR text `sources/auditor-general/12583.md`, `sources/auditor-general/12656.md`, `sources/auditor-general/12886.md`, `sources/auditor-general/13287.md` (git-ignored, kept locally; filed Dec. 20, 2026; until then held only outside the archive). Findings: `AG-12581-13043-FINDINGS.md`, `AG-1998-SYSTEMS-REVIEW-FINDINGS.md` | primary | held locally |
| [Florida Supreme Court statewide grand jury page](https://supremecourt.flcourts.gov/News-Media/Statewide-Grand-Jury) — retention capture [M16](sources/mirrors/MIRROR-REGISTER.md) (private copy) | requests | OK |
| [GAO/AIMD-94-115](https://www.govinfo.gov/content/pkg/GAOREPORTS-AIMD-94-115/html/GAOREPORTS-AIMD-94-115.htm) | federal-86 | OK |
| [GAO/AIMD-94-52FS](https://www.govinfo.gov/content/pkg/GAOREPORTS-AIMD-94-52FS/html/GAOREPORTS-AIMD-94-52FS.htm) — retention capture [M17](sources/mirrors/MIRROR-REGISTER.md) (private copy) | addendum, annals, cost, federal-86, main, operating, remediation, topology | OK |
| [GAO/HEHS-00-48](https://www.govinfo.gov/content/pkg/GAOREPORTS-HEHS-00-48/pdf/GAOREPORTS-HEHS-00-48.pdf) | post-2000 | OK |
| [Gonzalez v. Pingree](https://law.justia.com/cases/federal/appellate-courts/F2/821/1526/255811/) | operating | Live; blocks automated checks |
| [Government Performance and Results Act of 1993](https://www.congress.gov/103/bills/s20/BILLS-103s20enr.pdf) — retention capture [M18](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [H. Rept. 104-250 (P.L. 104-35)](https://www.congress.gov/committee-report/104th-congress/house-report/250/1) — retention capture [M19](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | Live; blocks automated checks |
| [Michigan MiDAS](https://law.justia.com/cases/federal/appellate-courts/ca6/18-1296/18-1296-2019-01-03.html) — retention capture [M20](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | Live; blocks automated checks |
| [PRWORA, P.L. 104-193](https://www.congress.gov/104/plaws/publ193/PLAW-104publ193.pdf) — retention capture [M21](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [State, Dep't of HRS v. E.D.S. Federal Corp., 631 So. 2d 353](https://www.courtlistener.com/opinion/1895493/state-dhrs-v-eds-federal-corp/) — retention capture [M22](sources/mirrors/MIRROR-REGISTER.md) (private copy) | addendum, annals, cost, federal-86, federal-96, main, post-2000, protest, remediation | OK |

## Florida state records and official publications

| Source | Cited in | Link status |
|---|---|---|
| [ITN 03F12GC1 Negotiation Team Recommendation (Historic Procurement Document v3.0), Mar. 5, 2013](https://web.archive.org/web/20190214230018/http://dcf.state.fl.us/admin/contracts/floridareplacement/docs/Negotiation%20Team%20Recommendation/20130305_ITN%2003F12GC1_Historic%20Procurement%20Document%20v%203.pdf) — Internet Archive copy of Feb. 14, 2019; held: [`PDFs/dcf-floridareplacement-2013/20130305_ITN_03F12GC1_Historic_Procurement_Document_v3.pdf`](PDFs/dcf-floridareplacement-2013/20130305_ITN_03F12GC1_Historic_Procurement_Document_v3.pdf) (SHA-256 8c275af0…f97); text [`sources/dcf/itn-03f12gc1-negotiation-team-recommendation-2013-03-05.md`](sources/dcf/itn-03f12gc1-negotiation-team-recommendation-2013-03-05.md). The team voted 4–3 to recommend Accenture; the Deputy Secretary posted intent to award to Deloitte on March 8, 2013 (pp. 33) | PENDING row 191 | OK (archived copy) |
| [AG Report 2010-066](https://www.flauditor.gov/pages/pdf_files/2010-066.pdf) — retention capture [M23](sources/mirrors/MIRROR-REGISTER.md) (private copy) | topology | OK |
| [Auditor General Report 2013-005](https://flauditor.gov/pages/pdf_files/2013-005.pdf) — retention capture [M24](sources/mirrors/MIRROR-REGISTER.md) (private copy) | post-2000, topology | OK |
| [Auditor General Report 2019-022](https://flauditor.gov/pages/pdf_files/2019-022.pdf) — retention capture [M25](sources/mirrors/MIRROR-REGISTER.md) (private copy) | annals, post-2000, topology | OK |
| [Auditor General Report 2025-162](https://flauditor.gov/pages/pdf_files/2025-162%20sspaf.pdf) — retention capture [M26](sources/mirrors/MIRROR-REGISTER.md) (private copy) | annals, post-2000, topology | OK |
| [Florida Auditor General FY1995-96 listing](https://flauditor.gov/pages/list9596page.htm) — retention capture [M27](sources/mirrors/MIRROR-REGISTER.md) (private copy) | addendum, annals, main, protest, remediation, requests, topology | OK |
| [Florida Auditor General FY1997-98 listing](https://flauditor.gov/pages/list9798page.htm) — retention capture [M28](sources/mirrors/MIRROR-REGISTER.md) (private copy) | addendum, annals, cost, main, protest, remediation, requests, topology | OK |
| [Florida Auditor General Report 2019-183](https://flauditor.gov/pages/pdf_files/2019-183.pdf) | federal-96 | OK |
| [Florida Auditor General report request page](https://flauditor.gov/pages/report_request.html) | requests | OK |
| [Florida DCF](https://web.archive.org/web/20251030231755/https://www.myflfamilies.com/news-events/newsroom/press-release/department-children-and-families-announces-modernized-myaccess) | post-2000 | OK |
| Florida Department of Children and Families, procurement file for **ITN 03F12GC1, *ACCESS Florida System Replacement*** (June 22, 2012 – Mar. 8, 2013), 22 PDFs, 207 pp., born-digital. Produced by DCF under public-records request **P257878-072926** (sent July 28, acknowledged July 29, 2026); received and run through digital-text intake November 21–22, 2026. Contents: the ITN v1.0 (`F4863_20120622DCF10ACCESSFloridaReplacementITNv1.0.pdf`, 147 pp., SHA-256 a2617288…98e8d3; the same file name as the dead Vendor Bid System link, see "One source that could not be repaired" above); the Response to Inquiries (F26854); Addenda 1–15 (two issued versions each of Addenda 7 and 8); the reply-opening notice (F31660); the shortlist of Accenture, Deloitte and Xerox (F13332); and a Vendor Bid System advertisement printout dated 9/20/2019 recording the **Mar. 8, 2013 notice of intent to award to Deloitte Consulting LLP** (SHA-256 ddde5069…41743b). Repository copy: `PDFs/records-requests/DCF-P257878-072926/source/` (not yet committed); backed-up working copy: `/Users/scott/Desktop/Memoirs/FLORIDA-documents/DCS P257878-072926/`; intake run, summary and analysis: `run_20261122t020853Z_dcs/_digital-intake/` (DIGITAL-SUMMARY.md, DCS-ANALYSIS.md). Text status: the born-digital text layer was kept verbatim (whitespace-only differences, no OCR); that is a technical pass, not citation verification. The page 89 org chart is an image, and its labels are transcribed in DCS-ANALYSIS.md § 2a | primary; topology, annals, post-2000 (pending, rows 111–113) | held locally |
| [FY 1996-97](https://flauditor.gov/pages/list9697page.htm) | addendum | OK |
| [FY 1998-99](https://flauditor.gov/pages/list9899page.htm) | addendum | OK |
| [Gartner AHCA study](https://www.leg.state.fl.us/Data/Committees/Joint/JLBC/Meetings/Packets/AHCA%20-%20Integrated%20Eligibility%20System%20Modernization%20Feasibility%20Study.pdf) — retention capture [M29](sources/mirrors/MIRROR-REGISTER.md) (private copy) | topology | OK |
| [Gartner, AHCA Integrated Eligibility System Modernization Feasibility Study](http://www.leg.state.fl.us/Data/Committees/Joint/JLBC/Meetings/Packets/AHCA%20-%20Integrated%20Eligibility%20System%20Modernization%20Feasibility%20Study.pdf) — retention capture [M30](sources/mirrors/MIRROR-REGISTER.md) (private copy) | annals, post-2000 | OK |
| [Gartner, Report to the Joint Legislative Budget Commission](http://www.leg.state.fl.us/Data/Committees/Joint/JLBC/Meetings/Packets/Gartner%20Study.pdf) — retention capture [M31](sources/mirrors/MIRROR-REGISTER.md) (private copy) | annals, post-2000, topology | OK |

## Federal oversight, policy, and program documents

| Source | Cited in | Link status |
|---|---|---|
| [GAO-23-105478](https://www.gao.gov/assets/gao-23-105478.pdf) — retention capture [M32](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | Live; blocks automated checks |
| [GAO/AIMD-10.1.13](https://www.gao.gov/assets/aimd-10.1.13.pdf) | federal-86 | Live; blocks automated checks |
| [GAO/AIMD-97-72](https://www.gao.gov/products/aimd-97-72) — retention capture [M33](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | Live; blocks automated checks |
| [GAO/AIMD-98-134](https://www.gao.gov/assets/aimd-98-134.pdf) — retention capture [M34](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | Live; blocks automated checks |
| [GAO/HR-95-1](https://www.gao.gov/assets/hr-95-1.pdf) — retention capture [M35](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | Live; blocks automated checks |
| [GAO/HR-97-9](https://www.gao.gov/assets/hr-97-9.pdf) — retention capture [M36](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | Live; blocks automated checks |
| [GAO/HRD-81-119](https://www.gao.gov/products/hrd-81-119) — retention capture [M37](sources/mirrors/MIRROR-REGISTER.md) (private copy) | addendum, federal-86, protest, requests | Live; blocks automated checks |
| [GAO/IMTEC-92-29](https://www.gao.gov/products/imtec-92-29) — retention capture [M38](sources/mirrors/MIRROR-REGISTER.md) (private copy) | addendum, federal-86, federal-96, protest, requests | Live; blocks automated checks |
| [GAO/IMTEC-92-46](https://www.gao.gov/assets/imtec-92-46.pdf) — retention capture [M39](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | Live; blocks automated checks |
| [HHS DAB No. 1520 (1995)](https://www.hhs.gov/sites/default/files/static/dab/decisions/board-decisions/1995/dab1520.html) — retention capture [M40](sources/mirrors/MIRROR-REGISTER.md) (private copy) | operating | Live; blocks automated checks |
| [HHS OIG OEI-04-96-00010](https://oig.hhs.gov/oei/reports/oei-04-96-00010.pdf) — retention capture [M41](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [HHS OIG, AFDC/SSI coordination (Oct. 1995)](https://oig.hhs.gov/reports/all/1995/florida-department-of-health-and-rehabilitative-services-procedures-for-coordinating-afdc-and-ssi-benefits/) — retention capture [M42](sources/mirrors/MIRROR-REGISTER.md) (private copy) | operating | OK |
| [HHS/ASPE historical AFDC quality-control data](https://aspe.hhs.gov/sites/default/files/migrated_legacy_files//155481/08tanf.txt) — retention capture [M43](sources/mirrors/MIRROR-REGISTER.md) (private copy) | annals, operating | OK |
| [Memorandum M-97-02, the "Raines Rules," issued October 25, 1996](https://trumpwhitehouse.archives.gov/wp-content/uploads/2017/11/1997-M-97-02-Funding-Information-Systems-Investments.pdf) — retention capture [M44](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [National Archives](https://www.archives.gov) — retention capture [M45](sources/mirrors/MIRROR-REGISTER.md) (private copy) | requests | OK |
| [National Performance Review's information-technology report](https://clintonwhitehouse6.archives.gov/1993/09/1993-09-01-npr-on-reengineering-through-information-technology-part.html) | federal-86 | OK |
| [OTA, *Informing the Nation*](https://ota.fas.org/reports/8812.pdf) | federal-86 | OK |
| [OTA, *Making Government Work*](https://ota.fas.org/reports/9333.pdf) | federal-86 | OK |
| [USDA FNS, "Modernization of the Food Stamp Program in Florida," Feb. 2008](https://fns-prod.azureedge.us/sites/default/files/FloridaModern.pdf) — retention capture [M46](sources/mirrors/MIRROR-REGISTER.md) (private copy) | capacity, post-2000, topology | OK |
| [USDA FOIA Division listing](https://www.usda.gov/about-usda/general-information/staff-offices/office-general-counsel/office-information-affairs/freedom-information-act-division) | requests | Live; blocks automated checks |
| [USDA OIG Audit 27004-3-AT (Nov. 2001)](https://usdaoig.oversight.gov/sites/default/files/reports/2023-07/27004-3-At.pdf) — retention capture [M47](sources/mirrors/MIRROR-REGISTER.md) (private copy) | annals, federal-86, operating, post-2000 | OK |
| [USDA Public Access Link](https://efoia-pal.usda.gov) | requests | OK |

## Contemporaneous and later press

| Source | Cited in | Link status |
|---|---|---|
| [*Los Angeles Times*, May 2, 1993](https://www.latimes.com/archives/la-xpm-1993-05-02-mn-30237-story.html) — retention capture [P04](sources/press/PRESS-REGISTER.md) (private copy) | addendum, annals, capacity, cost, federal-86, main, operating, protest, remediation, requests, topology | OK |
| [LA Times, Apr. 19, 1995](https://www.latimes.com/archives/la-xpm-1995-04-19-mn-56404-story.html) — retention capture [P05](sources/press/PRESS-REGISTER.md) (private copy) | federal-96 | OK |
| [LA Times, Nov. 21, 1997](https://www.latimes.com/archives/la-xpm-1997-nov-21-mn-56038-story.html) — retention capture [P06](sources/press/PRESS-REGISTER.md) (private copy) | federal-86 | OK |
| [Maryland](https://www.washingtonpost.com/local/md-politics/noridian-to-pay-45m-to-state-us-government-for-flawed-md-exchange/2015/07/21/cb9b7028-2fd5-11e5-8353-1215475949f4_story.html) — retention capture [P24](sources/press/PRESS-REGISTER.md) (private copy) | federal-96 | Live; blocks automated checks |
| [Miami Herald](https://www.miamiherald.com/news/politics-government/state-politics/article249702448.html) | federal-96 | Live; blocks automated checks |
| [St. Petersburg Times account of September 15, 1995](https://www.tampabay.com/archive/1995/09/15/hrs-supercomputer-can-t-hack-it-report-says/) — retention capture [P18](sources/press/PRESS-REGISTER.md) (private copy) | addendum, annals, capacity, cost, federal-86, main, operating, protest, remediation, topology | OK |
| [St. Petersburg Times, Aug. 3, 1992](https://www.tampabay.com/archive/1992/08/03/state-faces-fine-of-5-million-for-food-stamp-errors/) — retention capture [P12](sources/press/PRESS-REGISTER.md) (private copy) | annals, cost, main, operating, protest, remediation, requests | OK |
| [Tampa Bay Times, Apr. 28, 1993](https://www.tampabay.com/archive/1993/04/28/eds-wins-another-computer-contract/) — retention capture [P13](sources/press/PRESS-REGISTER.md) (private copy) | cost, main, protest, remediation | OK |
| [Tampa Bay Times, Aug. 16, 1995 account](https://www.tampabay.com/archive/1995/08/16/faulty-computer-could-cost-state-more/) — retention capture [P17](sources/press/PRESS-REGISTER.md) (private copy) | addendum, annals, capacity, cost, federal-86, main, operating, protest, remediation, requests | OK |
| [Tampa Bay Times, Mar. 9, 2021](https://www.tampabay.com/news/florida-politics/2021/03/09/dont-blame-us-for-unemployment-failures-deloitte-tells-florida-senators/) — retention capture [P19](sources/press/PRESS-REGISTER.md) (private copy) | federal-96 | OK |

## Technical and scholarly literature

| Source | Cited in | Link status |
|---|---|---|
| [*ACM Computing Surveys*](https://dl.acm.org/doi/pdf/10.1145/356733.356738) — retention capture [M48](sources/mirrors/MIRROR-REGISTER.md) (private copy) | capacity | Live; blocks automated checks |
| [bitsavers.org](https://bitsavers.org/pdf/ibm/IBM_Systems_Journal/183/ibmsj1803C.pdf) — retention capture [M49](sources/mirrors/MIRROR-REGISTER.md) (private copy) | annals | OK |
| [IBM Communication Controller Migration Guide](https://www.redbooks.ibm.com/redbooks/pdfs/sg246298.pdf) — retention capture [M50](sources/mirrors/MIRROR-REGISTER.md) (private copy) | capacity | OK |
| [IBM GDDM documentation](https://www.ibm.com/docs/en/gddm?topic=gddm-distributed-function-terminals-3179-3192-3472-3472) — retention capture [M51](sources/mirrors/MIRROR-REGISTER.md) (private copy) | capacity | OK |
| [IBM IMS documentation](https://www.ibm.com/docs/en/ims/15.4.0?topic=eto-overview-extended-terminal-option) — retention capture [M52](sources/mirrors/MIRROR-REGISTER.md) (private copy) | annals, operating | OK |
| [IBM program directory](https://publibfp.dhe.ibm.com/epubs/pdf/i1085472.pdf) — retention capture [M53](sources/mirrors/MIRROR-REGISTER.md) (private copy) | operating | OK |
| [IBM zEXPO 2006, "CCL Customer Experiences"](https://web.archive.org/web/20221019025134/http://www.vm.ibm.com/events/2006-L79.PDF) | topology | OK |
| [IBM, Processor version codes and SRM constants](https://www.ibm.com/support/pages/processor-version-codes-and-srm-constants) — service units per CPU-second per engine, used in `CAPACITY-OVER-TIME-BRIEF-2026-10-29.md` (the archive's working brief on processor capacity, 1988–1998) as a **relative proxy, labeled "not MIPS."** Precondition: no capacity ratio or "× bid" multiple goes into a paper until period IBM LSPR (ITR) tables for the 3090-E/J and 9021 lines replace or corroborate this proxy (the two already differ: SRM puts the 900 at 2.0× the 600J; IBM's marketing claim was 1.7–1.9×), and the 9672-R83 and R44 generations are confirmed. **Ruled December 20, 2026 (Kastner):** met for the 3090-E/J and 9021 machines; single-machine ratios may be printed from IBM's period figures with LSPR as corroboration, and coupled totals stay out of print (rule in COLLECTION-PLAN § 1.6 item 6). For these machines cite IBM's ratios, not this SRM proxy; the R83/R44 condition still stands | capacity brief | IBM reference; not mirrored |
| [IBM Announcement Letter 190-125, Sept. 5, 1990](https://www.ibm.com/docs/en/announcements/archive/ENUS190-125) — new ES/9000 and ES/3090-9000T water-cooled models. Its "Performance Comparison by Model (ITR Ratio Chart)" gives IBM's ITR ratios relative to the 3090-180J (= 1.0) under MVS/ESA 3.1.3, VM/XA SP 2.1 and two NIC (scalar, vector) workloads, for the 3090 J and T models and the 9021-330 through 720. MVS/ESA column: 3090-600J 4.6–5.3; 9021-720 4.6–5.3. No chart row for the 820 or 900 ("will be available prior to general availability"); the letter's text gives the 900 as 1.7–1.9 times the 600J internal throughput rate in batch and interactive commercial work. IBM's basis: "measurements and projections made in a controlled environment." Covers neither the 3090-E models nor the 9021-520. Further detail is referred to the Washington Systems Center LSPR/PC. PDF: `PDFs/IBM-ENUS190-125-ES9000-announcement-1990-09-05.pdf` — IBM's published web text, assembled as a PDF by the Perplexity agent on Dec. 19, 2026; not a scan of the 1990 paper letter. Mirrored: [`sources/ibm-enus190-125-es9000-announcement-1990-09-05.txt`](sources/ibm-enus190-125-es9000-announcement-1990-09-05.txt) | capacity brief (not yet cited) | OK |
| [IBM, "OS/390 V1 R1 LSPR ITR ratios for IBM processors"](https://web.archive.org/web/20010608193855/http://www-1.ibm.com/servers/eserver/zseries/lspr/os390t1.html) — IBM Large Systems Performance Reference table published on ibm.com at `http://www-1.ibm.com/servers/eserver/zseries/lspr/os390t1.html` ("Information presented in this table is current as of March 16, 2001"); the original URL is no longer served, and the link is the Internet Archive capture of June 8, 2001. ITR ratios relative to the IBM 9672-R15 (= 1.00) for the LSPR workloads TSO, CICS, DB2, IMS (column headed "IMSDS"), CB84, CBW2 and FPC1, plus IBM's default mix, for the 3090 E, S, J and T models, the 9021 340-, 520- and 711-based models and later lines. IMS column: 3090-300E 0.75; 3090-300J 1.08; 3090-600J 1.90; 9021-720 1.90; 9021-520 0.78; 9021-900 3.79. The first IBM ITR table in this archive covering the 3090-E models, the 9021-520 and the 900. Caveats: IBM's assessment at the OS/390 V1R1 level (1996), not the MVS/ESA tables IBM issued in 1988–92; the IMS workload is IBM's benchmark (described in IBM's LSPR document SC28-1187 as "OLTP-T (formerly IMS)"), not the CRIS-E workload. Mirrored: [`sources/ibm-lspr-os390v1r1-itr-ratios-2001-03-16.html`](sources/ibm-lspr-os390v1r1-itr-ratios-2001-03-16.html) (the page as captured) and [`sources/ibm-lspr-os390v1r1-itr-ratios-2001-03-16.md`](sources/ibm-lspr-os390v1r1-itr-ratios-2001-03-16.md) (scripted transcription of all 188 rows), retrieved Dec. 20, 2026 | not yet cited (PENDING-CHANGES row 88) | Original URL gone; archived copy OK |
| [IBM Announcement Letter 194-084, April 6, 1994](https://www.ibm.com/docs/en/announcements/archive/ENUS194-084) — "IBM ES/9000 Water-Cooled Processor Enhancements: New Ten-Way Processor, Parallel Sysplex Capability, and Additional Functions": the 9021-9X2 and Parallel Sysplex coupling for the 711-based models. Its table "Upgrades from 520-based Processors -- ITR Ratios" gives 900 → 9X2 as 1.9–2.1 under MVS/ESA SP V4 R3.0 (1.7–2.1 under VM/ESA V1 R2.2); the text claims "up to 22% more processor performance over the Model 982 and up to 100% more processor performance over the Model 900 in an MVS/ESA 4.3 commercial environment." IBM's basis: "Internal Throughput Rate Ratio (ITRR) based on measurements and projections using standard IBM benchmarks in a controlled environment." Gives no ratio against the 3090 models. Mirrored: [`sources/ibm-enus194-084-es9000-9x2-announcement-1994-04-06.txt`](sources/ibm-enus194-084-es9000-9x2-announcement-1994-04-06.txt) — IBM's published web text, retrieved by the Perplexity agent Dec. 20, 2026; not a scan of the 1994 paper letter | not yet cited (PENDING-CHANGES row 88) | OK |
| [IBM, *The IBM 3090*, G320-9705-01, May 1987](http://bitsavers.org/pdf/ibm/3090/G320-9705-01_The_IBM_3090_May87.pdf) — 13-page marketing brochure (bitsavers.org copy, supplied by Kastner Dec. 19, 2026). Base and E models; no ITR tables. Its one performance claim: "Up to three times improvement in performance (IERR) is offered over the largest 308X processor." Confirms the 3090-600E as the largest single-image system and the existence of the 300E. Not a substitute for LSPR tables. PDF: `PDFs/G320-9705-01_The_IBM_3090_May87.pdf` | not yet cited | OK |
| [IBM, CICS TS documentation, LSPR terminology](https://www.ibm.com/docs/en/cics-ts/6.x?topic=terminology-large-systems-performance-reference) — **NOT mirrored**: blocked automated retrieval on Aug. 19, 2026 across 4 attempted URL variants (`missing_corpus` / client-error responses from ibm.com's docs platform to both `fetch_url` and direct `curl`). Page content is a standard glossary definition of "LSPR" corroborated by IBM's own LSPR reference documents already mirrored elsewhere in this table (see `ibm-lspr-large-systems-performance-reference.txt`); not re-attempted further as low marginal value. | capacity | Live; blocks automated checks |
| [IMS migration guide](https://publibfp.dhe.ibm.com/epubs/pdf/dfsmigg5.pdf) — retention capture [M54](sources/mirrors/MIRROR-REGISTER.md) (private copy) | annals, operating | OK |
| [IMS System Definition manual](https://publibfp.dhe.ibm.com/epubs/pdf/dfssdgi5.pdf) — retention capture [M55](sources/mirrors/MIRROR-REGISTER.md) (private copy) | annals, operating | OK |
| [Montealegre & Keil, MIS Quarterly 24(3), 2000](https://dl.acm.org/doi/10.2307/3250968) | post-2000 | Live; blocks automated checks |
| [own description](https://www.ibm.com/support/pages/system/files/inline-files/SC28118726.pdf) — retention capture [M56](sources/mirrors/MIRROR-REGISTER.md) (private copy) | capacity | OK |
| [System z Mean Time to Recovery Best Practices](https://www.redbooks.ibm.com/redbooks/pdfs/sg247816.pdf) | operating | OK |

## Other press, trade, and secondary sources

| Source | Cited in | Link status |
|---|---|---|
| ["Large Project Software Scare"](https://www.govtech.com/magazines/gt/large-project-software-scare.html) — retention capture [P03](sources/press/PRESS-REGISTER.md) (private copy) | post-2000 | OK |
| [*Chianne D.* proposed findings, M.D. Fla. 3:23-cv-00985](https://affordablecareactlitigation.com/wp-content/uploads/2024/10/chianne-d-def-proposed-ffcl-9-18-24.pdf) — retention capture [M57](sources/mirrors/MIRROR-REGISTER.md) (private copy) | annals, topology | OK |
| [*IBM Systems Journal*, vol. 18, no. 3 (1979), pp. 356–373](http://bitsavers.informatik.uni-stuttgart.de/pdf/ibm/IBM_Systems_Journal/183/ibmsj1803C.pdf) — retention capture [M58](sources/mirrors/MIRROR-REGISTER.md) (private copy) | README, capacity | OK |
| [1,600 percent surge in claims](https://www.nj.com/coronavirus/2020/04/nj-unemployment-claims-are-processed-by-a-40-year-old-computer-system-as-demand-soars.html) — retention capture [P11](sources/press/PRESS-REGISTER.md) (private copy) | federal-96 | Live; blocks automated checks |
| [3.1 million busy signals out of 3.5 million calls on April 7, 2020](https://www.texastribune.org/2020/05/19/texas-unemployment-benefits-coronavirus/) — retention capture [P22](sources/press/PRESS-REGISTER.md) (private copy) | federal-96 | OK |
| [acf.gov/foia](https://acf.gov/foia) | requests | OK |
| [Advanced Systems Design, Inc. v. Strawn, Fla. 1st DCA 1997](https://caselaw.findlaw.com/court/fl-district-court-of-appeal/1203645.html) — retention capture [M59](sources/mirrors/MIRROR-REGISTER.md) (private copy) | cost, main, protest, remediation | Live; blocks automated checks |
| [announced February 15, 1988 for 3090 E models](https://en.wikipedia.org/wiki/IBM_3090) — retention capture [M60](sources/mirrors/MIRROR-REGISTER.md) (private copy) | capacity | OK |
| [CA State Auditor 97116](https://information.auditor.ca.gov/pdfs/reports/97116.pdf) — retention capture [M61](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [California CWS-CARES](https://lao.ca.gov/Publications/Report/5006) — retention capture [M62](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | OK |
| [Carlton Fields Tallahassee attorney guide](https://www.carltonfields.com/files/upload/AttyMediaGuideTallahassee.pdf) | carlton | OK |
| [CaseMine full text](https://www.casemine.com/judgement/us/591485a5add7b049344c93d0/amp) — retention capture [M63](sources/mirrors/MIRROR-REGISTER.md) (private copy) | main | OK |
| [Citron, Technological Due Process (2008)](https://scholarship.law.bu.edu/faculty_scholarship/615/) | post-2000 | OK |
| [Clinger-Cohen Act of 1996](https://home.treasury.gov/system/files/236/Clinger-Cohen_Act_of_1996.pdf) — retention capture [M64](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [Cover Oregon](https://www.doj.state.or.us/wp-content/uploads/2017/06/FINAL_Complaint_8_22_14.pdf) — retention capture [M65](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | OK |
| [Daytona Beach News-Journal](https://www.news-journalonline.com/story/news/2021/03/09/consulting-firm-deloitte-defends-firms-work-floridas-much-maligned-unemployment-system/6922197002/) — retention capture [P10](sources/press/PRESS-REGISTER.md) (private copy) | federal-96 | Live; blocks automated checks |
| [DOAH Case 05-003144BID](http://flrules.elaws.us/doahcase/05-003144bid) | main, protest | OK |
| [DOL OIG press release, Apr. 27, 2026](https://oig.dol.gov/public/Press%20Releases/OIG-Press-Release-042726.htm) — retention capture [M66](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | OK |
| [DOL OIG Report 19-23-008-03-315](https://www.oig.dol.gov/public/reports/oa/2023/19-23-008-03-315.pdf) — retention capture [M67](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | OK |
| [Dwivedi et al., "IS/IT Project Failures: A Review of the Extant Literature for Deriving a Taxonomy of Failure Factors" (2013)](https://inria.hal.science/hal-01467815v1/document) | post-2000 | OK |
| [ERIC ED407606](https://files.eric.ed.gov/fulltext/ED407606.pdf) — retention capture [M68](sources/mirrors/MIRROR-REGISTER.md) (private copy) | annals, topology | OK |
| [Florida Fiscal Portal](https://floridafiscalportal.state.fl.us/Document.aspx?ID=6166&DocType=PDF) — retention capture [M69](sources/mirrors/MIRROR-REGISTER.md) (private copy) | topology | OK |
| [Florida Legislature, 1992 Summary of General Legislation](http://library.law.fsu.edu/Digital-Collections/FLSumGenLeg/FlSumGenLeg1992.pdf) — retention capture [M70](sources/mirrors/MIRROR-REGISTER.md) (private copy) | topology | OK |
| [Florida Politics on the CIG findings](https://floridapolitics.com/archives/409408-connect-investigation-first-findings-deloitte-ran-insufficient-stress-testing/) | federal-96 | Live; blocks automated checks |
| [Florida TaxWatch, "It's Time to Reform Florida's Information Technology Procurement and Oversight" (January 2024)](https://thecapitolist.com/wp-content/uploads/2024/01/Its-Time-to-Reform-Floridas-Information-Technology-Procurement-and-Oversight.pdf) | annals, post-2000 | OK |
| [FOIA.gov](https://www.foia.gov) | requests | OK |
| [Guide for States](https://acf.gov/css/training-technical-assistance/automated-systems-child-support-enforcement-guide-states) | federal-86 | OK |
| [Heflin & Mueser (2010)](https://web.archive.org/web/20250809092014/https://cpr.uky.edu/sites/ukcpr/files/research-pdfs/DP2010-01_heflin_mueser.pdf) | post-2000 | OK |
| [House Ways & Means hearing, 1997](https://commdocs.house.gov/committees/ways/hwmw105-21.000/hwmw105-21_0.HTM) — retention capture [M71](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [IBM Network Control Program](https://en.wikipedia.org/wiki/IBM_Network_Control_Program) — retention capture [M72](sources/mirrors/MIRROR-REGISTER.md) (private copy) | capacity | OK |
| [IMS release history](https://www.edm2.com/index.php/IBM_Information_Management_System) | operating | OK |
| [In the Public Interest](https://www.inthepublicinterest.org/wp-content/uploads/flchild.pdf) — retention capture [M73](sources/mirrors/MIRROR-REGISTER.md) (private copy) | post-2000 | OK |
| [Indiana v. IBM](https://caseclips.courts.in.gov/2016/03/24/state-v-ibm/) — retention capture [M74](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | OK |
| [Industry Insider Florida on DCF's FY2025-26 LBR](https://web.archive.org/web/20251010101725/https://insider.govtech.com/florida/news/department-of-children-and-families-asks-for-74m-for-it) | annals, post-2000, topology | OK |
| [Leon County Clerk records page](https://leonclerk.com/helpful-resources/records/court-records/) | requests | OK |
| [Massachusetts](https://www.masslive.com/politics/2014/06/massachusetts_health_connector_3.html) — retention capture [P07](sources/press/PRESS-REGISTER.md) (private copy) | federal-96 | Live; blocks automated checks |
| [Massachusetts State Auditor](https://www.mass.gov/doc/department-of-transitional-assistance-0/download) — retention capture [M75](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | Live; blocks automated checks |
| [Michigan OAG 4359505](https://audgen.michigan.gov/finalpdfs/05_06/r4359505.pdf) — retention capture [M76](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [Michigan Senate Fiscal Agency, 2003](https://sfa.senate.michigan.gov/Publications/Notes/2003Notes/NotesNovDec03cc.pdf) — retention capture [M77](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [office page](https://www.carltonfields.com/offices/tallahassee) | carlton | OK |
| [Ohio AOS Clermont County, 2001](https://ohioauditor.gov/auditsearch/Reports/2001/clermont_child_support_enforcement_agency_performance_01-clermont.pdf) | federal-86 | OK |
| [Ohio AOS SETS, 1999](https://ohioauditor.gov/auditsearch/Reports/1999/statewide_setsimplementation_finalrpt.pdf) — retention capture [M78](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-86 | OK |
| [OPPAGA 08-13 (2008)](https://oppaga.fl.gov/Documents/Reports/08-13.pdf) — retention capture [M79](sources/mirrors/MIRROR-REGISTER.md) (private copy) | post-2000 | OK |
| [records request page](https://leonclerk.com/helpful-resources/records/records-request/) | addendum | OK |
| [Rhode Island's UHIP](http://www.transparency.ri.gov/uhip/documents/assessments/UHIP%2030-day%20assessment.pdf) — retention capture [M80](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | OK |
| [Tennessee TEDS](https://healthlaw.org/wp-content/uploads/2024/09/AMC-Case-Explainer.pdf) — retention capture [M81](sources/mirrors/MIRROR-REGISTER.md) (private copy) | federal-96 | OK |
| [WFSU](https://news.wfsu.org/state-news/2021-03-08/inspector-general-report-injected-into-lawsuit-over-floridas-unemployment-system) — retention capture [P09](sources/press/PRESS-REGISTER.md) (private copy) | federal-96 | OK |
| [WFTV 9 Investigates (2025)](https://www.wftv.com/news/9investigates/records-show-florida-knew-about-defects-application-portal-dcf-benefits/KYWKBCEGLBCXZOUIAN4F3U4SGM/) — retention capture [P26](sources/press/PRESS-REGISTER.md) (private copy) | post-2000 | OK |
| [WUSF, June 26, 2026](https://www.wusf.org/politics-issues/2026-06-26/usda-releases-florida-snap-error-rate-comes-with-penalty) — retention capture [P27](sources/press/PRESS-REGISTER.md) (private copy) | main | OK |
| [§ 205.38](https://www.govregs.com/regulations/expand/title45_chapterII_part205_section205.50) — retention capture [M82](sources/mirrors/MIRROR-REGISTER.md) (private copy). **Citation note (found during mirroring, Aug. 19, 2026):** the URL slug reads "section205.50," but § 205.50 covers information safeguarding and is unrelated to the quoted implementation-plan language. That text is verbatim from **45 CFR § 205.37(a)(7)**, and the FFP match-rate structure this row is actually citing is set out in **§ 205.38** — both captured in full in the mirrored file. `FLORIDA-system-addendum-sources.md` should cite § 205.37(a)(7)/§ 205.38 directly rather than this govregs.com slug. | addendum | OK |

---

## Method

URLs were extracted from the fifteen published markdown files by pattern match, deduplicated, and checked with an automated HEAD request falling back to GET, using a desktop browser user-agent and a thirty-second timeout. Codes 403 and connection timeouts were treated as inconclusive rather than dead, because every such host in this set is a newspaper with bot protection and every one of them was confirmed reachable interactively during research. Only 404, 410, and 5xx responses were treated as failures, and each was investigated individually rather than swept into an archive link by default — two of the six turned out not to need an archive at all, one being a case-sensitivity error and one a publisher migration.

Link checking establishes that an address responds. It does not establish that the content at that address is the content that was cited. For the six repairs above the substituted documents were opened and confirmed to be the intended ones.
