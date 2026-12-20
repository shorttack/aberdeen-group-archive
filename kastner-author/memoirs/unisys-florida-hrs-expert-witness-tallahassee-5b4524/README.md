# Unisys vs. Florida HRS — Expert Witness Memoir (Senate Chamber Tallahassee, c.1988-1989)

> **Correction, December 16, 2026 (PENDING-CHANGES row 120, approved by Kastner).** Earlier versions dated the Tallahassee testimony to "c.1990-1991" and "the early 1990s". The Unisys protests ran from the June 1988 specification protest (DOAH 88-2942BID) to the award protest decided by recommended order in March 1989 (89-0003BID), so the testimony fell between December 1988 and early 1989. The source text in `source/` is left as recorded.

> **Correction, October 28, 2026 (PENDING-CHANGES row 49, Kastner, 2026-09-07).** Earlier versions of this package described the IBM/EDS proposal and the as-built FLORIDA system as "DB2 on mainframe." The as-built and production database was IMS (IMS DB and IMS/TM), as the as-built review in Auditor General Report 13287 (pp. 15–16) establishes. DB2 has been replaced by IMS throughout where the text describes that system; the `ibm-db2` technology association was replaced by `ibm-ims`.
>
> **Correction, December 20, 2026 (PENDING-CHANGES row 170, Kastner).** The October 28 note said "no contemporaneous proposal document establishes DB2." One does. IBM's June 30, 1988 capacity memorandum, from Jerry D. Pace to Tom Ward, gives the hardware chosen as "a 3090-300E running MVS/ESA, CICS, and DB/2 at a central site in Tallahassee" (Leon County Reel 2574 p. 1423), and EDS's August 28, 1988 SNAP/SHOT sizing run carries a DB2 component, DB2FILE (Reel 2573 pp. 1280–1281). DB2 is therefore part of the 1988 bid record, as the FLORIDA archive README § 5 records; IMS remains the as-built database. An `ibm-db2` association for the bid-era DB2 was added the same day, beside `ibm-ims` (row 170).

| Field | Value |
|-------|-------|
| Author | Peter S. Kastner (memoir); Perplexity AI (research context) |
| Date | 2026-01-12 |
| Type | memoir |
| Domain | IT-litigation; government-procurement; mainframe-vs-distributed-architecture |
| License | CC-BY-4.0 |

## Abstract

Peter S. Kastner recalls his expert-witness role in the Florida Department of Health and Rehabilitative Services (HRS) bid protest — Unisys vs. IBM/EDS — between December 1988 and early 1989 (corrected December 16, 2026; earlier versions said the early 1990s). Kastner went through a box of computer paper to find the single IBM performance estimate sheet that proved the proposed mainframe plus IMS architecture could not support the required terminal counts and average response time, and testified in the Florida Senate Chamber in Tallahassee. Although Unisys lost the bid, the IBM/EDS implementation failed catastrophically — a $200 million fiasco involving system crashes during food stamp distribution, national records for error rates, and EDS suing for $46 million in unpaid bills. The fallout helped motivate Congress to pass two pieces of Senator William Cohen's IT-procurement reform legislation — the Information Technology Management Reform Act and the Federal Acquisition Reform Act (jointly the Clinger-Cohen Act of 1996) — which remain in force today. era: 1990s; mood: reflective; trigger: Perplexity research session January 2026 on government IT procurement disasters

## Data Tables

| Table | Rows |
|-------|------|
| studies.csv | 1 |
| entities.csv | 17 |
| technologies.csv | 11 |
| observations.csv | 40 |
| codes.csv | 24 |

## Load with Python

```python
import pandas as pd
studies = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')
```

## Validate

```bash
frictionless validate datapackage.json
```

## Citation

Peter S. Kastner (memoir); Perplexity AI (research context) (2026). Unisys vs. Florida HRS — Expert Witness Memoir (Senate Chamber Tallahassee, c.1988-1989).
Archived in Kastner Research Archive. DOI: [pending]

## Methodology

oral-history, archival-research
