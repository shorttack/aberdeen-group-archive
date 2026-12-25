# A Guide to Customer Relationship Management Professional Services: 1999 Edition

**Aberdeen Group Archive — Frictionless Data Package**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `1999-crm-professional-services-rpt-96bf13` |
| Author | Aberdeen Group |
| Date | 1999-01-01 |
| Type | market-study |
| Domain | CRM-professional-services |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Importance | **high** |
| Relevance | **high** |
| Prescience | **medium** |

## Abstract

This Aberdeen Group market study examines the rapidly expanding CRM professional services market of 1999, analyzing how major consulting firms, systems integrators, and pure-play CRM vendors are responding to enterprise demand for integrated customer interaction strategies. The report profiles 14 services suppliers — including Andersen Consulting, Cambridge Technology Partners, Cap Gemini, and EDS — against a multi-dimensional framework. Aberdeen projects the CRM services market growing at approximately 40% annually, driven by front-office/back-office integration and CRM/e-commerce convergence.

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata and assessments |
| `data/entities.csv` | 15 | Organizations referenced in the study |
| `data/technologies.csv` | 9 | Technologies assessed or discussed |
| `data/observations.csv` | 30 | Structured analytical observations |
| `data/codes.csv` | 19 | Controlled vocabulary definitions |

## Load Example (Python)

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))
studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))

print(f"Study: {studies.iloc[0]['title']}")
print(f"Observations: {len(observations)}")
print(observations['observation_type'].value_counts())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Methodology

Based on Aberdeen's field research including IS manager interviews, competitive profiling of 14 CRM services suppliers, and analysis of market dynamics. Supplier profiles were developed through direct engagement and public information analysis.

## Citation

> Aberdeen Group (1999). *A Guide to Customer Relationship Management Professional Services: 1999 Edition*. Aberdeen Group. Structured dataset: Aberdeen Group Archive, study ID `1999-crm-professional-services-rpt-96bf13`. License: CC-BY-4.0.

**DOI:** [PENDING — assign via Zenodo]
