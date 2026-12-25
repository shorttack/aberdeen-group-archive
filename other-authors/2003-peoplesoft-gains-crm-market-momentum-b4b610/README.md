# PeopleSoft Gains CRM Market Momentum

**Aberdeen Group Archive — Frictionless Data Package v13**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2003-peoplesoft-gains-crm-market-momentum-b4b610 |
| Author | Karen E. Smith |
| Date | 2003-09-30 |
| Type | market-study |
| Domain | CRM-software |
| Methodology | industry-analysis, competitive-profiling, expert-opinion |
| License | CC-BY-4.0 |
| Importance | **high** |
| Relevance | **medium** |
| Prescience | **low** |

## Abstract

Aberdeen Group profiles PeopleSoft's CRM market ambitions following the completion of its $1.75B acquisition of J.D. Edwards, which made PeopleSoft the second-largest enterprise software company with $2.9B in annual revenue and 11,900 customers across 25 industries. The study examines whether the newly enlarged PeopleSoft arrived too late — or just in time — to capture a leadership position in an increasingly competitive CRM market dominated by Siebel, SAP, and Oracle.

## Data Tables Summary

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 6 |
| Technologies | data/technologies.csv | 5 |
| Observations | data/observations.csv | 15 |
| Codes | data/codes.csv | 18 |

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
entities = pd.read_csv(os.path.join(base, 'data/entities.csv'))
technologies = pd.read_csv(os.path.join(base, 'data/technologies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))
codes = pd.read_csv(os.path.join(base, 'data/codes.csv'))

print(f"Study: {studies['title'].iloc[0]}")
print(f"Observations: {len(observations)}")
print(observations['observation_type'].value_counts())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Citation

> Smith, Karen E. "PeopleSoft Gains CRM Market Momentum." Aberdeen Group InSight, September 30, 2003. Archived: https://web.archive.org/web/20040409203231/http://www.aberdeen.com:80/ab_abstracts/2003/09/09030019.htm. Packaged under CC-BY-4.0. DOI: [pending Zenodo deposit]

## Context Note

This study was published just before Oracle's hostile takeover battle with PeopleSoft would intensify. Oracle ultimately acquired PeopleSoft in December 2004 for $10.3B, then acquired CRM leader Siebel in September 2005 for $5.85B — consolidating the entire enterprise software landscape Aberdeen analyzed here. PeopleSoft never achieved the CRM leadership Aberdeen was assessing.
