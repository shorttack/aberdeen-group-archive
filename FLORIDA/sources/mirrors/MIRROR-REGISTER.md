# FLORIDA non-press sources: retention register (the missing "mirrored" files)

SOURCES.md says that its August 19, 2026 mirroring pass saved a full-text copy of 99 sources under `FLORIDA/sources/`. None of those files is in the repository (PENDING-CHANGES row 188(c)). The 17 press sources among them are covered by `FLORIDA/sources/press/PRESS-REGISTER.md`. This register covers the other 82, captured December 21, 2026 with the same method by these scripts:

- `scripts/archive_florida_mirrors_v1.py` made the captures, the Internet Archive fallbacks and the throttled Wayback save requests.
- `scripts/archive_florida_mirrors_pass2_v2.py` set the status, wrote the article text and ran the quotation check.
- `scripts/build_florida_mirror_register_v2.py` built this file.

## What is kept, and where

The full captures are in the private repository `shorttack/kastner-restricted-sources` (folder `florida/mirror-captures/<id>/`; access by request to Pete Kastner). Locally, `FLORIDA/PDFs/mirrors/` is a git-ignored symlink to that folder. Each `<id>/` holds:

- `original.pdf`, or `raw.html` with `headers.txt`.
- `rendered.html` and `page.pdf` for web pages.
- `wayback.html` or `wayback.pdf` where the Internet Archive copy was used.
- `report_original.pdf` where SOURCES.md links a GAO summary page, so the full report is kept as well.
- `article_cloudfetch.txt` where both the site and the Archive refused the Mac.
- `article.txt`, the retention text. Its header gives the source URL, the mirror path SOURCES.md intended, the SOURCES.md entry and the retrieval details.

Most of these are U.S. or state government works and could be published; the scholarly and commercial items cannot. All captures are kept off GitHub for now; publishing the government ones is a separate decision.

This folder holds:

- `MIRROR-CAPTURES-MANIFEST_v3.csv`: URL, HTTP status, retrieval time, status, text source, word count, Wayback links, SHA-256 and size of every file.
- `MIRROR-CAPTURES-MANIFEST_v1.csv`: the run log, with the Wayback save responses.
- `MIRROR-QUOTES-CHECK_v3.csv`: the quotation check.

## Coverage

| Retention text from | Count |
|---|---|
| Original PDF as served | 37 |
| Live page (curl, or headless Chrome where the site refused curl) | 32 |
| Live page, short by nature (portal homepage) | 1 |
| Internet Archive copy (live site blocked, gone or timed out) | 10 |
| Perplexity cloud fetch, text only (site and Archive both refused) | 2 |
| Not captured | 0 |

### Link rot found

- **Michigan Senate Fiscal Agency, 2003 (M77):** the live URL returns 404. The text is from the Internet Archive.
- **Florida Fiscal Portal, NSRC long-range plan (M69):** from the Mac, the host's security certificate no longer matches its name. The only Archive copy, June 9, 2023, is cut off at 1 MiB. The text is from a cloud fetch.
- **Ohio Auditor of State, SETS 1999 (M78):** the live server did not answer. The text is from the Internet Archive.

### Blocked to the Mac but recovered

GAO, Congress.gov, Justia, FindLaw, IBM Docs, HHS and mass.gov refuse plain downloads, and most load in headless Chrome. GAO PDFs download with browser-style request headers. The Archive rate-limited this session several times.

| ID | Source (SOURCES.md entry) | Intended mirror | Retention text | Wayback | Cites | Same-sentence quotes matched |
|---|---|---|---|---|---|---|
| M01 | [40 U.S.C. 11312](https://www.govinfo.gov/content/pkg/USCODE-2010-title40/pdf/USCODE-2010-title40-subtitleIII-chap113-subchapII-sec11312.pdf) | `40-usc-11312-capital-planning.txt` | Original PDF, 807 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140049/https://www.govinfo.gov/content/pkg/USCODE-2010-title40/pdf/USCODE-2010-title40-subtitleIII-chap113-subchapII-sec11312.pdf) | 4 | 1/1 |
| M02 | [42 CFR §433.112(b)](https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-C/part-433/subpart-C) | `42-cfr-433-112-medicaid-mmis-ffp.txt` | Live page, 4,755 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140117/https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-C/part-433/subpart-C) | 5 | 1/1 |
| M03 | [45 CFR 1355.52, CCWIS](https://www.ecfr.gov/current/title-45/subtitle-B/chapter-XIII/subchapter-G/part-1355/section-1355.52) | `45-cfr-1355-52-ccwis-requirements.txt` | Live page, 2,187 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140154/https://www.ecfr.gov/current/title-45/subtitle-B/chapter-XIII/subchapter-G/part-1355/section-1355.52) | 3 | — |
| M04 | [45 CFR 205.37](https://www.govinfo.gov/content/pkg/CFR-2012-title45-vol2/pdf/CFR-2012-title45-vol2-sec205-37.pdf) | `45-cfr-205-37-acf-responsibilities-govinfo.txt` | Original PDF, 1,371 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140230/https://www.govinfo.gov/content/pkg/CFR-2012-title45-vol2/pdf/CFR-2012-title45-vol2-sec205-37.pdf) | 4 | 2/2 |
| M05 | [45 CFR 205.37 (LII)](https://www.law.cornell.edu/cfr/text/45/205.37) | `45-cfr-205-37-acf-responsibilities-cornell-lii.txt` | Live page, 732 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140259/https://www.law.cornell.edu/cfr/text/45/205.37) | 7 | 2/2 |
| M06 | [45 CFR 307.10](https://www.law.cornell.edu/cfr/text/45/307.10) | `45-cfr-307-10-functional-requirements-child-support.txt` | Internet Archive copy, 763 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140338/https://www.law.cornell.edu/cfr/text/45/307.10) | 3 | — |
| M07 | [45 CFR Part 95 Subpart F, current](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-A/part-95/subpart-F) | `45-cfr-95-subpart-f-adp-conditions-ffp.txt` | Live page, 9,524 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140416/https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-A/part-95/subpart-F) | 4 | 1/1 |
| M08 | [59 FR 94-14326 (June 15, 1994)](https://www.govinfo.gov/content/pkg/FR-1994-06-15/html/94-14326.htm) | `fr-1994-famis-enhanced-funding-elimination.txt` | Live page, 1,832 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140454/https://www.govinfo.gov/content/pkg/FR-1994-06-15/html/94-14326.htm) | 3 | — |
| M09 | [7 CFR 277.18, 1999 annual edition](https://www.govinfo.gov/content/pkg/CFR-1999-title7-vol4/pdf/CFR-1999-title7-vol4-sec277-18.pdf) | `7-cfr-277-18-1999-annual-edition-adp.txt` | Original PDF, 8,120 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140530/https://www.govinfo.gov/content/pkg/CFR-1999-title7-vol4/pdf/CFR-1999-title7-vol4-sec277-18.pdf) | 5 | — |
| M10 | [7 CFR 277.18, current](https://www.ecfr.gov/current/title-7/subtitle-B/chapter-II/subchapter-C/part-277/section-277.18) | `7-cfr-277-18-current-ecfr-full.txt` | Live page, 5,871 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140600/https://www.ecfr.gov/current/title-7/subtitle-B/chapter-II/subchapter-C/part-277/section-277.18) | 5 | 2/2 |
| M11 | [7 CFR 277.18, current](https://www.law.cornell.edu/cfr/text/7/277.18) | `7-cfr-277-18-current-snap-is-apd.txt` | Live page, 5,079 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140638/https://www.law.cornell.edu/cfr/text/7/277.18) | 3 | 2/2 |
| M12 | [Child Support Enforcement Amendments of 1984, P.L. 98-378](https://www.congress.gov/98/statute/STATUTE-98/STATUTE-98-Pg1305.pdf) | `pl-98-378-child-support-enforcement-amendments-1984.txt` | Original PDF, 14,116 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140713/https://www.congress.gov/98/statute/STATUTE-98/STATUTE-98-Pg1305.pdf) | 4 | — |
| M13 | [CSPIA 1998, P.L. 105-200](https://www.govinfo.gov/content/pkg/PLAW-105publ200/html/PLAW-105publ200.htm) | `pl-105-200-cspia-1998.txt` | Live page, 12,024 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140742/https://www.govinfo.gov/content/pkg/PLAW-105publ200/html/PLAW-105publ200.htm) | 4 | — |
| M14 | [Family Support Act of 1988, P.L. 100-485](https://www.congress.gov/100/statute/STATUTE-102/STATUTE-102-Pg2343.pdf) | `pl-100-485-family-support-act-1988.txt` | Original PDF, 43,025 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140818/https://www.congress.gov/100/statute/STATUTE-102/STATUTE-102-Pg2343.pdf) | 4 | — |
| M15 | [Federal Acquisition Streamlining Act of 1994](https://www.congress.gov/bill/103rd-congress/senate-bill/1587) | `federal-acquisition-streamlining-act-1994-s1587.txt` | Live page, 5,791 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140846/https://www.congress.gov/bill/103rd-congress/senate-bill/1587) | 3 | — |
| M16 | [Florida Supreme Court statewide grand jury page](https://supremecourt.flcourts.gov/News-Media/Statewide-Grand-Jury) | `florida-supreme-court-statewide-grand-jury.txt` | Live page, 589 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140914/https://supremecourt.flcourts.gov/media/statewide-grand-jury) | 3 | 1/1 |
| M17 | [GAO/AIMD-94-52FS](https://www.govinfo.gov/content/pkg/GAOREPORTS-AIMD-94-52FS/html/GAOREPORTS-AIMD-94-52FS.htm) | `gao-aimd-94-52fs-automated-welfare-systems.txt` | Live page, 12,522 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221140952/https://www.govinfo.gov/content/pkg/GAOREPORTS-AIMD-94-52FS/html/GAOREPORTS-AIMD-94-52FS.htm) | 10 | — |
| M18 | [Government Performance and Results Act of 1993](https://www.congress.gov/103/bills/s20/BILLS-103s20enr.pdf) | `gpra-1993-pl-103-62-s20.txt` | Original PDF, 4,840 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141028/https://www.congress.gov/103/bills/s20/BILLS-103s20enr.pdf) | 3 | — |
| M19 | [H. Rept. 104-250 (P.L. 104-35)](https://www.congress.gov/committee-report/104th-congress/house-report/250/1) | `h-rept-104-250-automation-deadline-extension.txt` | Live page, 3,019 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141054/https://www.congress.gov/committee-report/104th-congress/house-report/250/1) | 4 | — |
| M20 | [Michigan MiDAS](https://law.justia.com/cases/federal/appellate-courts/ca6/18-1296/18-1296-2019-01-03.html) | `cahoo-v-sas-analytics-michigan-midas-6th-circuit-2019.txt` | Live page, 9,960 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141120/https://law.justia.com/cases/federal/appellate-courts/ca6/18-1296/18-1296-2019-01-03.html) | 2 | — |
| M21 | [PRWORA, P.L. 104-193](https://www.congress.gov/104/plaws/publ193/PLAW-104publ193.pdf) | `prwora-pl-104-193.txt` | Original PDF, 110,499 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141147/https://www.congress.gov/104/plaws/publ193/PLAW-104publ193.pdf) | 3 | — |
| M22 | [State, Dep't of HRS v. E.D.S. Federal Corp., 631 So. 2d 353](https://www.courtlistener.com/opinion/1895493/state-dhrs-v-eds-federal-corp/) | `state-dhrs-v-eds-federal-corp-631so2d353.txt` | Live page, 2,575 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141215/https://www.courtlistener.com/opinion/1895493/state-dhrs-v-eds-federal-corp/) | 23 | — |
| M23 | [AG Report 2010-066](https://www.flauditor.gov/pages/pdf_files/2010-066.pdf) | `florida-auditor-general-2010-066.txt` | Original PDF, 6,948 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141252/https://www.flauditor.gov/pages/pdf_files/2010-066.pdf) | 1 | — |
| M24 | [Auditor General Report 2013-005](https://flauditor.gov/pages/pdf_files/2013-005.pdf) | `florida-auditor-general-2013-005.txt` | Original PDF, 4,114 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141319/https://flauditor.gov/pages/pdf_files/2013-005.pdf) | 1 | — |
| M25 | [Auditor General Report 2019-022](https://flauditor.gov/pages/pdf_files/2019-022.pdf) | `florida-auditor-general-2019-022.txt` | Original PDF, 5,018 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141345/https://flauditor.gov/pages/pdf_files/2019-022.pdf) | 1 | — |
| M26 | [Auditor General Report 2025-162](https://flauditor.gov/pages/pdf_files/2025-162%20sspaf.pdf) | `florida-auditor-general-2025-162.txt` | Original PDF, 14,443 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141411/https://flauditor.gov/pages/pdf_files/2025-162%20sspaf.pdf) | 3 | 0/1 |
| M27 | [Florida Auditor General FY1995-96 listing](https://flauditor.gov/pages/list9596page.htm) | `florida-auditor-general-fy1995-96-listing.txt` | Live page, 2,116 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141440/https://flauditor.gov/pages/list9596page.htm) | 7 | 1/1 |
| M28 | [Florida Auditor General FY1997-98 listing](https://flauditor.gov/pages/list9798page.htm) | `florida-auditor-general-fy1997-98-listing.txt` | Live page, 2,593 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141524/https://flauditor.gov/pages/list9798page.htm) | 12 | 3/3 |
| M29 | [Gartner AHCA study](https://www.leg.state.fl.us/Data/Committees/Joint/JLBC/Meetings/Packets/AHCA%20-%20Integrated%20Eligibility%20System%20Modernization%20Feasibility%20Study.pdf) | `gartner-ahca-feasibility-study.txt` | Original PDF, 15,156 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141601/https://www.leg.state.fl.us/Data/Committees/Joint/JLBC/Meetings/Packets/AHCA%20-%20Integrated%20Eligibility%20System%20Modernization%20Feasibility%20Study.pdf) | 2 | — |
| M30 | [Gartner, AHCA Integrated Eligibility System Modernization Feasibility Study](http://www.leg.state.fl.us/Data/Committees/Joint/JLBC/Meetings/Packets/AHCA%20-%20Integrated%20Eligibility%20System%20Modernization%20Feasibility%20Study.pdf) | `gartner-ahca-feasibility-study-annals.txt` | Original PDF, 15,156 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141601/https://www.leg.state.fl.us/Data/Committees/Joint/JLBC/Meetings/Packets/AHCA%20-%20Integrated%20Eligibility%20System%20Modernization%20Feasibility%20Study.pdf) | 1 | — |
| M31 | [Gartner, Report to the Joint Legislative Budget Commission](http://www.leg.state.fl.us/Data/Committees/Joint/JLBC/Meetings/Packets/Gartner%20Study.pdf) | `gartner-report-jlbc-2012.txt` | Original PDF, 2,508 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141654/https://www.leg.state.fl.us/Data/Committees/Joint/JLBC/Meetings/Packets/Gartner%20Study.pdf) | 1 | — |
| M32 | [GAO-23-105478](https://www.gao.gov/assets/gao-23-105478.pdf) | `gao-23-105478.txt` | Internet Archive copy, 26,820 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141721/https://www.gao.gov/assets/gao-23-105478.pdf) | 4 | — |
| M33 | [GAO/AIMD-97-72](https://www.gao.gov/products/aimd-97-72) | `gao-aimd-97-72.txt` | Live page + full report, 23,546 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141750/https://www.gao.gov/products/aimd-97-72) | 3 | 2/2 |
| M34 | [GAO/AIMD-98-134](https://www.gao.gov/assets/aimd-98-134.pdf) | `gao-aimd-98-134.txt` | Internet Archive copy, 6,448 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141825/https://www.gao.gov/assets/aimd-98-134.pdf) | 3 | — |
| M35 | [GAO/HR-95-1](https://www.gao.gov/assets/hr-95-1.pdf) | `gao-hr-95-1.txt` | Internet Archive copy, 12,559 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141851/https://www.gao.gov/assets/hr-95-1.pdf) | 3 | — |
| M36 | [GAO/HR-97-9](https://www.gao.gov/assets/hr-97-9.pdf) | `gao-hr-97-9.txt` | Original PDF, 10,489 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141918/https://www.gao.gov/assets/hr-97-9.pdf) | 3 | 0/2 |
| M37 | [GAO/HRD-81-119](https://www.gao.gov/products/hrd-81-119) | `gao-hrd-81-119.txt` | Live page + full report, 6,609 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221141947/https://www.gao.gov/products/hrd-81-119) | 9 | 3/3 |
| M38 | [GAO/IMTEC-92-29](https://www.gao.gov/products/imtec-92-29) | `gao-imtec-92-29.txt` | Live page + full report, 17,629 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142025/https://www.gao.gov/products/imtec-92-29) | 10 | 0/3 |
| M39 | [GAO/IMTEC-92-46](https://www.gao.gov/assets/imtec-92-46.pdf) | `gao-imtec-92-46.txt` | Internet Archive copy, 8,550 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142101/https://www.gao.gov/assets/imtec-92-46.pdf) | 3 | 1/1 |
| M40 | [HHS DAB No. 1520 (1995)](https://www.hhs.gov/sites/default/files/static/dab/decisions/board-decisions/1995/dab1520.html) | `hhs-dab-1520-1995.txt` | Live page, 4,694 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142130/https://www.hhs.gov/sites/default/files/static/dab/decisions/board-decisions/1995/dab1520.html) | 1 | — |
| M41 | [HHS OIG OEI-04-96-00010](https://oig.hhs.gov/oei/reports/oei-04-96-00010.pdf) | `hhs-oig-child-support-certified-data-systems-1997.txt` | Internet Archive copy, 6,201 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142206/https://oig.hhs.gov/reports/all/1997/implementation-of-state-child-support-certified-data-systems/) | 4 | — |
| M42 | [HHS OIG, AFDC/SSI coordination (Oct. 1995)](https://oig.hhs.gov/reports/all/1995/florida-department-of-health-and-rehabilitative-services-procedures-for-coordinating-afdc-and-ssi-benefits/) | `hhs-oig-florida-afdc-ssi-coordination-1995.txt` | Live page, 389 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142235/https://oig.hhs.gov/reports/all/1995/florida-department-of-health-and-rehabilitative-services-procedures-for-coordinating-afdc-and-ssi-benefits/) | 1 | — |
| M43 | [HHS/ASPE historical AFDC quality-control data](https://aspe.hhs.gov/sites/default/files/migrated_legacy_files//155481/08tanf.txt) | `aspe-hhs-afdc-quality-control-historical-data.txt` | Live page, 51,703 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142310/https://aspe.hhs.gov/sites/default/files/migrated_legacy_files//155481/08tanf.txt) | 1 | — |
| M44 | [Memorandum M-97-02, the "Raines Rules," issued October 25, 1996](https://trumpwhitehouse.archives.gov/wp-content/uploads/2017/11/1997-M-97-02-Funding-Information-Systems-Investments.pdf) | `omb-memorandum-m-97-02-raines-rules-1996.txt` | Original PDF, 911 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142337/https://trumpwhitehouse.archives.gov/wp-content/uploads/2017/11/1997-M-97-02-Funding-Information-Systems-Investments.pdf) | 4 | 0/2 |
| M45 | [National Archives](https://www.archives.gov) | `national-archives-nara-homepage.txt` | Live page (portal homepage), 60 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142406/https://www.archives.gov/) | 2 | — |
| M46 | [USDA FNS, "Modernization of the Food Stamp Program in Florida," Feb. 2008](https://fns-prod.azureedge.us/sites/default/files/FloridaModern.pdf) | `usda-fns-modernization-food-stamp-program-florida-2008.txt` | Original PDF, 103,530 words | save refused | 2 | — |
| M47 | [USDA OIG Audit 27004-3-AT (Nov. 2001)](https://usdaoig.oversight.gov/sites/default/files/reports/2023-07/27004-3-At.pdf) | `usda-oig-audit-27004-3-at-florida-food-stamp-2001.txt` | Original PDF, 13,813 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142520/https://www.oig.usda.gov/sites/default/files/reports/2023-07/27004-3-At.pdf) | 4 | — |
| M48 | [*ACM Computing Surveys*](https://dl.acm.org/doi/pdf/10.1145/356733.356738) | `acm-computing-surveys-best1-queueing-model.txt` | Internet Archive copy, 7,652 words | save refused | 1 | — |
| M49 | [bitsavers.org](https://bitsavers.org/pdf/ibm/IBM_Systems_Journal/183/ibmsj1803C.pdf) | `bitsavers-ibm-systems-journal-1979-stewart.txt` | Original PDF, 5,344 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142657/https://bitsavers.org/pdf/ibm/IBM_Systems_Journal/183/ibmsj1803C.pdf) | 1 | — |
| M50 | [IBM Communication Controller Migration Guide](https://www.redbooks.ibm.com/redbooks/pdfs/sg246298.pdf) | `ibm-redbook-communication-controller-migration.txt` | Original PDF, 117,983 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142723/https://www.redbooks.ibm.com/redbooks/pdfs/sg246298.pdf) | 1 | — |
| M51 | [IBM GDDM documentation](https://www.ibm.com/docs/en/gddm?topic=gddm-distributed-function-terminals-3179-3192-3472-3472) | `ibm-gddm-distributed-function-terminals.txt` | Live page, 1,426 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142752/https://www.ibm.com/docs/en/gddm?topic=gddm-distributed-function-terminals-3179-3192-3472-3472) | 1 | — |
| M52 | [IBM IMS documentation](https://www.ibm.com/docs/en/ims/15.4.0?topic=eto-overview-extended-terminal-option) | `ibm-ims-extended-terminal-option.txt` | Live page, 1,131 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142830/https://www.ibm.com/docs/en/ims/15.4.0?topic=eto-overview-extended-terminal-option) | 1 | — |
| M53 | [IBM program directory](https://publibfp.dhe.ibm.com/epubs/pdf/i1085472.pdf) | `ibm-program-directory-eto.txt` | Original PDF, 9,634 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142913/https://publibfp.dhe.ibm.com/epubs/pdf/i1085472.pdf) | 1 | — |
| M54 | [IMS migration guide](https://publibfp.dhe.ibm.com/epubs/pdf/dfsmigg5.pdf) | `ims-migration-guide-glossary.txt` | Original PDF, 160,802 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221142939/https://publibfp.dhe.ibm.com/epubs/pdf/dfsmigg5.pdf) | 1 | — |
| M55 | [IMS System Definition manual](https://publibfp.dhe.ibm.com/epubs/pdf/dfssdgi5.pdf) | `ims-system-definition-manual.txt` | Original PDF, 324,920 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143011/https://publibfp.dhe.ibm.com/epubs/pdf/dfssdgi5.pdf) | 1 | — |
| M56 | [own description](https://www.ibm.com/support/pages/system/files/inline-files/SC28118726.pdf) | `ibm-lspr-large-systems-performance-reference.txt` | Original PDF, 21,042 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143038/https://www.ibm.com/support/pages/system/files/inline-files/SC28118726.pdf) | 2 | 2/2 |
| M57 | [*Chianne D.* proposed findings, M.D. Fla. 3:23-cv-00985](https://affordablecareactlitigation.com/wp-content/uploads/2024/10/chianne-d-def-proposed-ffcl-9-18-24.pdf) | `chianne-d-defendants-proposed-findings.txt` | Original PDF, 43,779 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143103/https://affordablecareactlitigation.com/wp-content/uploads/2024/10/chianne-d-def-proposed-ffcl-9-18-24.pdf) | 3 | — |
| M58 | [*IBM Systems Journal*, vol. 18, no. 3 (1979), pp. 356–373](http://bitsavers.informatik.uni-stuttgart.de/pdf/ibm/IBM_Systems_Journal/183/ibmsj1803C.pdf) | `ibm-systems-journal-1979-stewart-snapshot.txt` | Original PDF, 5,344 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143132/http://bitsavers.informatik.uni-stuttgart.de/pdf/ibm/IBM_Systems_Journal/183/ibmsj1803C.pdf) | 2 | 0/3 |
| M59 | [Advanced Systems Design, Inc. v. Strawn, Fla. 1st DCA 1997](https://caselaw.findlaw.com/court/fl-district-court-of-appeal/1203645.html) | `advanced-systems-design-v-strawn-1997.txt` | Live page, 1,486 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143157/https://caselaw.findlaw.com/court/fl-district-court-of-appeal/1203645.html) | 14 | — |
| M60 | [announced February 15, 1988 for 3090 E models](https://en.wikipedia.org/wiki/IBM_3090) | `wikipedia-ibm-3090.txt` | Live page, 1,347 words | save refused | 1 | — |
| M61 | [CA State Auditor 97116](https://information.auditor.ca.gov/pdfs/reports/97116.pdf) | `ca-state-auditor-97116-sacss-lockheed.txt` | Original PDF, 28,116 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143247/https://information.auditor.ca.gov/pdfs/reports/97116.pdf) | 3 | 0/1 |
| M62 | [California CWS-CARES](https://lao.ca.gov/Publications/Report/5006) | `lao-2025-26-budget-cws-cares.txt` | Live page, 7,442 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143316/https://lao.ca.gov/Publications/Report/5006) | 2 | — |
| M63 | [CaseMine full text](https://www.casemine.com/judgement/us/591485a5add7b049344c93d0/amp) | `casemine-eds-v-hrs-florida-dispute-resolution.txt` | Cloud fetch (text only), 2,417 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143355/https://www.casemine.com/judgement/us/591485a5add7b049344c93d0/amp) | 2 | — |
| M64 | [Clinger-Cohen Act of 1996](https://home.treasury.gov/system/files/236/Clinger-Cohen_Act_of_1996.pdf) | `clinger-cohen-act-1996.txt` | Original PDF, 18,743 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143431/https://home.treasury.gov/system/files/236/Clinger-Cohen_Act_of_1996.pdf) | 3 | — |
| M65 | [Cover Oregon](https://www.doj.state.or.us/wp-content/uploads/2017/06/FINAL_Complaint_8_22_14.pdf) | `cover-oregon-doj-complaint-oracle.txt` | Original PDF, 41,374 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143458/https://www.doj.state.or.us/wp-content/uploads/2017/06/FINAL_Complaint_8_22_14.pdf) | 2 | — |
| M66 | [DOL OIG press release, Apr. 27, 2026](https://oig.dol.gov/public/Press%20Releases/OIG-Press-Release-042726.htm) | `dol-oig-press-release-042726.txt` | Live page, 808 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143529/https://oig.dol.gov/public/Press%20Releases/OIG-Press-Release-042726.htm) | 3 | 0/2 |
| M67 | [DOL OIG Report 19-23-008-03-315](https://www.oig.dol.gov/public/reports/oa/2023/19-23-008-03-315.pdf) | `dol-oig-report-19-23-008-03-315.txt` | Original PDF, 1,491 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143605/https://www.oig.dol.gov/public/reports/oa/2023/19-23-008-03-315.pdf) | 4 | 1/1 |
| M68 | [ERIC ED407606](https://files.eric.ed.gov/fulltext/ED407606.pdf) | `eric-ed407606-family-transition-program.txt` | Original PDF, 68,519 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143630/https://files.eric.ed.gov/fulltext/ED407606.pdf) | 1 | — |
| M69 | [Florida Fiscal Portal](https://floridafiscalportal.state.fl.us/Document.aspx?ID=6166&DocType=PDF) | `florida-fiscal-portal-nsrc-long-range-plan.txt` | Cloud fetch (text only), 23,264 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143706/https://floridafiscalportal.laspbs.state.fl.us/Document.aspx) | 1 | — |
| M70 | [Florida Legislature, 1992 Summary of General Legislation](http://library.law.fsu.edu/Digital-Collections/FLSumGenLeg/FlSumGenLeg1992.pdf) | `florida-legislature-1992-summary-general-legislation.txt` | Original PDF, 134,031 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143742/http://library.law.fsu.edu/Digital-Collections/FLSumGenLeg/FlSumGenLeg1992.pdf) | 1 | — |
| M71 | [House Ways & Means hearing, 1997](https://commdocs.house.gov/committees/ways/hwmw105-21.000/hwmw105-21_0.HTM) | `house-ways-means-child-support-1997.txt` | Live page, 59,721 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221143928/https://commdocs.house.gov/committees/ways/hwmw105-21.000/hwmw105-21_0.HTM) | 3 | — |
| M72 | [IBM Network Control Program](https://en.wikipedia.org/wiki/IBM_Network_Control_Program) | `ibm-network-control-program-wikipedia.txt` | Live page, 1,180 words | save refused | 1 | — |
| M73 | [In the Public Interest](https://www.inthepublicinterest.org/wp-content/uploads/flchild.pdf) | `in-the-public-interest-florida-child-welfare-privatization.txt` | Original PDF, 7,670 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221144025/https://www.inthepublicinterest.org/wp-content/uploads/flchild.pdf) | 1 | — |
| M74 | [Indiana v. IBM](https://caseclips.courts.in.gov/2016/03/24/state-v-ibm/) | `indiana-v-ibm-supreme-court-2016.txt` | Live page, 1,339 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221144054/https://caseclips.courts.in.gov/2016/03/24/state-v-ibm/) | 2 | — |
| M75 | [Massachusetts State Auditor](https://www.mass.gov/doc/department-of-transitional-assistance-0/download) | `massachusetts-state-auditor-2005-beacon-dta.txt` | Internet Archive copy, 17,682 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221144139/https://www.mass.gov/doc/department-of-transitional-assistance-0/download) | 3 | — |
| M76 | [Michigan OAG 4359505](https://audgen.michigan.gov/finalpdfs/05_06/r4359505.pdf) | `michigan-oag-micses-performance-audit-2006.txt` | Original PDF, 4,732 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221144203/https://audgen.michigan.gov/finalpdfs/05_06/r4359505.pdf) | 3 | — |
| M77 | [Michigan Senate Fiscal Agency, 2003](https://sfa.senate.michigan.gov/Publications/Notes/2003Notes/NotesNovDec03cc.pdf) | `michigan-senate-fiscal-agency-micses-2003.txt` | Internet Archive copy, 1,346 words | [2025-06-01](https://web.archive.org/web/20250601073708/https://sfa.senate.michigan.gov/Publications/Notes/2003Notes/NotesNovDec03cc.pdf) | 3 | — |
| M78 | [Ohio AOS SETS, 1999](https://ohioauditor.gov/auditsearch/Reports/1999/statewide_setsimplementation_finalrpt.pdf) | `ohio-aos-sets-implementation-1999.txt` | Internet Archive copy, 16,846 words | [2017-02-20](https://web.archive.org/web/20170220200052/https://ohioauditor.gov/auditsearch/Reports/1999/statewide_setsimplementation_finalrpt.pdf) | 3 | 0/1 |
| M79 | [OPPAGA 08-13 (2008)](https://oppaga.fl.gov/Documents/Reports/08-13.pdf) | `oppaga-08-13-access-2008.txt` | Original PDF, 8,353 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221144414/https://oppaga.fl.gov/Documents/Reports/08-13.pdf) | 1 | — |
| M80 | [Rhode Island's UHIP](http://www.transparency.ri.gov/uhip/documents/assessments/UHIP%2030-day%20assessment.pdf) | `rhode-island-uhip-30-day-assessment-2017.txt` | Original PDF, 7,750 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221144442/https://transparency.ri.gov/uhip/documents/assessments/UHIP%2030-day%20assessment.pdf) | 2 | — |
| M81 | [Tennessee TEDS](https://healthlaw.org/wp-content/uploads/2024/09/AMC-Case-Explainer.pdf) | `tennessee-teds-amc-v-smith-case-explainer-2024.txt` | Original PDF, 1,108 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221144507/https://healthlaw.org/wp-content/uploads/2024/09/AMC-Case-Explainer.pdf) | 2 | — |
| M82 | [§ 205.38](https://www.govregs.com/regulations/expand/title45_chapterII_part205_section205.50) | `45-cfr-205-govregs-adp-planning.txt` | Live page, 5,306 words | [new, Dec. 21, 2026](https://web.archive.org/web/20261221144536/https://www.govregs.com/regulations/expand/title45_chapterII_part205_section205.50) | 2 | — |

### Added after the December 21 pass

Captured by hand, not by the scripts above. A rerun of `build_florida_mirror_register_v2.py` will drop this section, and `MIRROR-CAPTURES-MANIFEST_v3.csv` has no row for these captures.

| ID | Source | Why kept | Retention text | Wayback | Files (SHA-256) |
|---|---|---|---|---|---|
| M83 | [DCF, *ACCESS Community Partner Resource Guide* (cover March 2008, footers July 2008, PDF created Oct. 15, 2008)](http://cdsgvl.org/manual/links_publ/res_guide/CommunityPartnerResourceGuide.pdf) | Not cited in SOURCES.md. Lead from PENDING-CHANGES row 207. Pp. 5–6 define FLORIDA's drivers (ASIS for applications, ASRE for redeterminations), IMS and AMS. | Original PDF, 121 pp., 19,748 words (text layer via PyMuPDF). Retrieved Dec. 25, 2026. | [new, Dec. 25, 2026](https://web.archive.org/web/20261225153151/http://cdsgvl.org/manual/links_publ/res_guide/CommunityPartnerResourceGuide.pdf) | `original.pdf` `751b1755…18dde16`; `article.txt` `d54cde64…036110a0`; `headers.txt` `ce6bad10…c6b0` |

OPPAGA 08-13, the other row 207 lead, was already captured as M79 on December 21. A fresh download on December 25, 2026 was byte-identical (`17e27154…fe72fb83`).

## Quotation check

The check took every quotation in the same paragraph as each source link and compared it with all the captured text for that source. The match is exact, or near when at least 85 percent of the words match.

- **Totals:** 101 quotations were checked; 40 sit in the same sentence as the link.
- **Same-sentence non-matches, false alarms:** most belong to a neighboring source in the same sentence or table cell:
  - the SB 1758 analysis;
  - AIMD-97-72, not HR-97-9;
  - HRD-81-119, not IMTEC-92-29;
  - the DOAH hearing officer, not the IBM Systems Journal;
  - the DOL OIG report, not its press release.
- **"Raines Rules":** this is the memo's nickname, not a quotation from it.

Four are real problems:

1. **Ohio Auditor of State, SETS, 1999 (M78).** The Empty Center (line 147) quotes the auditor as saying SETS was designed "to meet federal guidelines with little concern for the needs of the end users." The report says SETS "primarily revolved around meeting federal mandates with a seemingly lessor concern for whether the system fully met all functional requirements" ("lessor" sic). This is a paraphrase printed as a quotation.
2. **California State Auditor 97116 (M61).** The Empty Center (line 145) quotes the auditor's "flawed computer system that failed testing." The phrase is in neither the report nor the LA Times article cited beside it (press P06). The report has a finding headed "Social Services proceeded with the project despite problems with system testing."
3. **GAO IMTEC-92-29 (M38).** The Addendum (line 81) quotes GAO as finding that HHS and USDA "generally do not provide effective oversight or monitoring, resulting in costly automated system problems." The phrase is in neither the report nor its GAO summary page. The report says the agencies "are not effectively monitoring states' efforts to develop automated systems," and its title is "Ineffective Federal Oversight Permits Costly Automated System Problems."
4. **DOL OIG Report 19-23-008-03-315 (M67).** One Bad RFP Away (line 37) and One Model (line 172) quote "did not evaluate the capability of state UI IT systems to successfully administer benefits." The report reads "ETA did not evaluate the capability of SWAs' UI IT systems to successfully administer UI benefits." The words were changed without brackets.

The paragraph-level non-matches trace to other captures (13) or to court and audit text in the archive (5). The other 14 are either quotations from the DOAH orders and the Final Report, or archive text that sits between unrelated quotation marks. All four problems are logged for the next sweep as PENDING-CHANGES row 189. No paper was edited.

## Re-running

```bash
cd ~/Desktop/Archive/aberdeen-group-archive
/usr/local/bin/python3 scripts/archive_florida_mirrors_v1.py                  # dry run: the list
/usr/local/bin/python3 scripts/archive_florida_mirrors_v1.py --commit
/usr/local/bin/python3 scripts/archive_florida_mirrors_pass2_v2.py --commit
/usr/local/bin/python3 scripts/archive_florida_mirrors_v1.py --wayback-save    # slow, throttled
/usr/local/bin/python3 scripts/build_florida_mirror_register_v2.py
```
