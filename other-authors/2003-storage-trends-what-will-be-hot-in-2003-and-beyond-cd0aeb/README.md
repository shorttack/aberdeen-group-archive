# Storage Trends: What Will Be Hot in 2003 — And Beyond

**Aberdeen Group Archive — Frictionless Data Package v13**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2003-storage-trends-what-will-be-hot-in-2003-and-beyond-cd0aeb |
| Author | David Hill |
| Date | 2002-12-31 |
| Type | market-study |
| Domain | storage-infrastructure |
| Methodology | industry-analysis, expert-opinion, competitive-profiling |
| License | CC-BY-4.0 |
| Importance | **high** |
| Relevance | **high** |
| Prescience | **high** |

## Abstract

Aberdeen Group analyst David Hill forecasts the storage infrastructure landscape for 2003 and beyond, identifying a long-term transformation of the data center through storage automation, resource pooling, provisioning, and policy-driven management. In the short term, Hill predicts buyers will focus on storage staples (SAN, NAS, iSCSI, backup/restore, tape automation, disk arrays). The study introduces the "IT utility" and "storage utility" concept, anticipating cloud storage by several years.

## Data Tables Summary

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 7 |
| Technologies | data/technologies.csv | 9 |
| Observations | data/observations.csv | 15 |
| Codes | data/codes.csv | 18 |

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))

print(f"Study: {studies['title'].iloc[0]}")
print(f"Prescience: {studies['prescience'].iloc[0]}")
print(f"\nObservation types:\n{observations['observation_type'].value_counts()}")
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Citation

> Hill, David. "Storage Trends: What Will Be Hot in 2003 — And Beyond." Aberdeen Group InSight, December 31, 2002. Archived: https://web.archive.org/web/20040206172509/http://www.aberdeen.com:80/ab_abstracts/2002/12/12020008.htm. Packaged under CC-BY-4.0. DOI: [pending Zenodo deposit]

## Prescience Note

This study received a HIGH prescience rating. Hill's 2002 predictions about storage automation, the IT utility model, iSCSI adoption, and data center re-architecture all proved correct. The "IT utility" concept directly prefigured cloud storage (AWS S3 launched 2006). The worldwide external disk storage market grew 6% to $12.89B in 2003 and accelerated to 7.9% growth in 2004, consistent with Hill's optimistic near-term outlook.
