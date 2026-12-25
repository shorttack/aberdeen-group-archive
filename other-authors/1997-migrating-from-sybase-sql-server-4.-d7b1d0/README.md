# Migrating From Sybase SQL Server 4.9 To Informix: An Attractive Alternative

**Study ID:** 1997-migrating-from-sybase-sql-server-4.-d7b1d0  
**Publisher:** Aberdeen Group, Inc.  
**Date:** 1997  
**Type:** Vendor Profile / Technology Assessment  
**Subject Domain:** Database Management Systems  
**License:** CC-BY-4.0  

## Abstract

Aberdeen Group recommends that Sybase SQL Server 4.9 users consider migrating to Informix as a viable alternative to upgrading to Sybase System 11. The study examines the challenges of the Sybase-to-System-11 upgrade path — including hardware requirements, stored-procedure rewrites, and administrator retraining — versus the Informix upgrade solution, which provides SQL Server 4.9 compatibility shims, a stored-procedure parser, and a DB-Lib converter. Aberdeen highlights Informix-OnLine's SMP scalability, object-relational Universal Server capabilities via DataBlades, row-level locking (enabling SAP support), and VAR relationships as key advantages. The study was sponsored by Informix Software, Inc., and reflects Aberdeen's position as a consultant advocate for migration away from Sybase 4.9.

## Contents

| File | Description |
|------|-------------|
| `data/studies.csv` | Study-level metadata and assessment |
| `data/entities.csv` | Organizations and products referenced |
| `data/technologies.csv` | Technologies assessed |
| `data/observations.csv` | Structured observations from the study |
| `data/codes.csv` | Controlled vocabulary codes |
| `schema/schema_org.json` | Schema.org structured data |
| `source/original_text.md` | Full original document text with metadata appendix |
| `scripts/demo_analysis.py` | Python analysis demonstration |

## Key Findings

- Aberdeen predicts Sybase will end support for version 4.9 within 18 months (from 1997)
- Sybase System 11 lacks row-level locking, preventing SAP support (at time of study)
- Informix provides compatibility tooling: stored-procedure parser, DataBlade API shims, DB-Lib converter
- Informix-OnLine has SMP scalability advantages and Universal Server object-relational capabilities
- Sybase's financial difficulties in 1997 raise long-term viability concerns

## Actual Outcomes (Post-Publication)

- **Informix:** In 1997, Informix was rocked by an accounting fraud scandal; CEO Phillip White later pleaded guilty. Informix sold its database subsidiary to IBM for $1 billion in 2001. The remaining entity became Ascential Software, acquired by IBM in 2005. Today Informix continues as IBM Informix, actively developed by HCLSoftware under a 2017 license agreement.
- **Sybase:** Sybase survived, pivoting to mobile enterprise in the 2000s, and was acquired by SAP for $5.8 billion in 2010. SAP retired the Sybase brand in 2014. Sybase SQL Server 4.9 was long discontinued; System 11 was itself superseded by Adaptive Server Enterprise.
- **Informix's "long-term player" prediction:** Partially correct — Informix survived but not independently; the RDBMS market consolidated to Oracle, Microsoft SQL Server, and IBM DB2 as the dominant players, not Informix.

## Source

Original document archived at: https://web.archive.org/web/19971007155938/http://www.aberdeen.com:80/secure/profiles/1997/informix/body.htm
