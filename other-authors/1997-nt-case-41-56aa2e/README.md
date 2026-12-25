# NT Case 41: Migration Migraines

**Study ID:** 1997-nt-case-41-56aa2e  
**Publisher:** Aberdeen Group, Inc.  
**Date:** 1997  
**Type:** Case Study  
**Subject Domain:** Enterprise Operating Systems / IT Migration  
**License:** CC-BY-4.0  

## Abstract

An Aberdeen Group OnSite case study documenting a Fortune 100 company's large-scale migration from IBM OS/2 to Windows NT across its call center operations. The company (anonymized) had ~12,000 OS/2-based call center clients running stably before a 1995 executive business decision mandated a full Microsoft shop. The migration, begun in Spring 1996, missed its mid-1997 deadline with 70% completion and the remaining 30% considered extremely difficult. Results included a one-third decrease in performance, a 50% increase in management costs, multiple SQL Server crashes, daily workstation reboots, and an exodus of skilled IS engineers. Aberdeen concludes that top-down business-only IT mandates — bypassing IS expertise — are a critical governance failure pattern.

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

- Fortune 100 company with 35,000 desktops and 12,000 call center OS/2 clients migrating to NT
- 1995 business mandate (not IS decision) drove the migration
- One-third decrease in performance + 50% increase in management costs post-migration
- NT Workstations required 2-3 reboots per day minimum
- SQL Server suffered database crashes, corruption, poor scalability vs. competing DBMS
- IS staff exodus created a "death spiral" of skill degradation
- Aberdeen frames this as a governance failure: business executives dictating technology implementation details

## Actual Outcomes (Post-Publication)

Windows NT continued to grow in enterprise adoption despite problems like those described. Microsoft issued NT 4.0 Service Packs addressing stability issues; Windows 2000 (2000) and subsequent versions (Server 2003, 2008) substantially improved enterprise reliability. The OS/2 platform was eventually discontinued by IBM. The IT governance insight — that business executives should define requirements while IS executives implement — became a widely-accepted principle (COBIT, ITIL frameworks). The company in this study is not identified; its outcome is unknown.

## Source

Original document archived at: https://web.archive.org/web/19971210211438/http://www.aberdeen.com:80/secure/onsite/case1/body.htm
