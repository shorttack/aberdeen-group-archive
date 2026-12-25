# PeopleSoft Works The Internet: Information Access By Anybody, Anytime, Any Place

**Archival Dataset — Aberdeen Group Research, 1997**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 1997-peoplesoft-works-the-internet-452445 |
| **Title** | PeopleSoft Works The Internet: Information Access By Anybody, Anytime, Any Place |
| **Author** | Aberdeen Group |
| **Date** | 1997-06-04 |
| **Type** | market-study |
| **Subject Domain** | enterprise-business-applications |
| **Methodology** | industry-analysis, competitive-profiling, expert-opinion |
| **Source File** | 1997 PeopleSoft Works The Internet strat pr.pdf |
| **License** | CC-BY-4.0 |
| **Wayback URL** | https://web.archive.org/web/19970604112939/http://www.aberdeen.com:80/secure/profiles/1997/psoft/body.htm |

---

## Abstract

This 1997 Aberdeen Group strategy profile evaluates PeopleSoft's Internet strategy, branded as "Interprise" (Internet + Enterprise). Aberdeen finds PeopleSoft differentiated by a people-centric, roles-based approach to Internet enablement focused on bringing occasional users — employees, suppliers, customers — into enterprise applications via simple Java-based Universal Applications and an Application Navigator framework. The study covers 15 pilot self-service modules, Supply Chain Collaborator, and partnerships with Internet-enabling technology vendors.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | In 1997 PeopleSoft was the leading independent HR/ERP vendor; this strategy assessment defined the roles-based, people-centric model for enterprise Internet applications that became the dominant UX paradigm for HR self-service systems over the next decade. |
| **Relevance** | high | The roles-based, self-service portal model PeopleSoft pioneered here is now the standard architecture for modern HCM platforms (Workday, SAP SuccessFactors, Oracle HCM Cloud); PeopleSoft's Universal Applications concept directly maps to today's employee self-service modules. |
| **Prescience** | high | Aberdeen predicted PeopleSoft would succeed in making enterprise applications accessible to occasional users via Web browser; PeopleSoft's self-service model became widely adopted before Oracle acquired the company for $10.3B in 2005. |

---

## Data Tables

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 8 |
| Technologies | data/technologies.csv | 9 |
| Observations | data/observations.csv | 20 |
| Codes | data/codes.csv | 20 |

---

## Quick Load (Python)

```python
import pandas as pd
studies = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')
predictions = observations[observations['observation_type'] == 'viability-prediction']
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(f"Predictions: {len(predictions)}, Outcomes verified: {len(outcomes)}")
```

---

## Citation

> Aberdeen Group. (1997). *PeopleSoft Works The Internet: Information Access By Anybody, Anytime, Any Place*. Aberdeen Group Research.
> Archived: https://web.archive.org/web/19970604112939/http://www.aberdeen.com:80/secure/profiles/1997/psoft/body.htm
> Dataset DOI: [pending Zenodo deposit]

---

*Archived by Archival Ingest Skill v13 — 2026-03-15*
