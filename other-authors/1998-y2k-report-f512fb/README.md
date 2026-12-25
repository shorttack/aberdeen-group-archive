# Y2K Software Tools Providers 1998

**Aberdeen Group Archive — Frictionless Data Package**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `1998-y2k-report-f512fb` |
| Author | Andrew Bochman; Management Support Technology, Inc. |
| Date | 1998-07-01 |
| Type | market-study |
| Domain | Y2K-remediation |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Importance | **high** |
| Relevance | **low** |
| Prescience | **medium** |

## Abstract

This 57-page Aberdeen Group market report evaluates Year 2000 remediation tools and providers as enterprises face the looming Y2K deadline. Drawing on hundreds of supplier interviews and BA&A service experience, the report profiles 13 tools vendors with proven track records across preparation, impact analysis, conversion, and testing phases. Aberdeen warns that enterprises delaying remediation — particularly those in Europe and Asia planning to begin in 1999 — risk certain IT failures as early as late 1998.

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata and assessments |
| `data/entities.csv` | 15 | Organizations referenced in the study |
| `data/technologies.csv` | 8 | Technologies assessed or discussed |
| `data/observations.csv` | 28 | Structured analytical observations |
| `data/codes.csv` | 19 | Controlled vocabulary definitions |

## Load Example (Python)

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))
studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
entities = pd.read_csv(os.path.join(base, 'data/entities.csv'))
technologies = pd.read_csv(os.path.join(base, 'data/technologies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))
codes = pd.read_csv(os.path.join(base, 'data/codes.csv'))

print(f"Study: {studies.iloc[0]['title']}")
print(f"Observations: {len(observations)}")
print(observations['observation_type'].value_counts())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Methodology

The original report was based on:
- Hundreds of supplier interviews (Aberdeen BA&A services)
- Customer responses from Senior IS managers with hands-on product experience
- Aberdeen's multi-year experience publishing on Year 2000 tools and services

## Citation

> Bochman, Andrew; Management Support Technology, Inc. (1998). *Y2K Software Tools Providers, 1998 Report*. Aberdeen Group. Archived: https://web.archive.org/web/19981205011651/http://www.aberdeen.com:80/research/reports/year2krpt.htm. Structured dataset: Aberdeen Group Archive, study ID `1998-y2k-report-f512fb`. License: CC-BY-4.0.

**DOI:** [PENDING — assign via Zenodo]
