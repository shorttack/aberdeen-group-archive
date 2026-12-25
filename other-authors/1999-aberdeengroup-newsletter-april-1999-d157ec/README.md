# AberdeenGroup Newsletter Volume 1 Number 2 — April 1999

**Aberdeen Group Archive — Frictionless Data Package**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `1999-aberdeengroup-newsletter-april-1999-d157ec` |
| Author | Aberdeen Group |
| Date | 1999-04-01 |
| Type | newsletter |
| Domain | enterprise-networking-and-IT-services |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Importance | **medium** |
| Relevance | **medium** |
| Prescience | **high** |

## Abstract

The April 1999 Aberdeen Group newsletter (Volume 1, Number 2) surveys the firm's research agenda across six network-technology practice areas: Network Operating Systems, Linux enterprise adoption, Middleware and Messaging, Enterprise Management, Directory Services, and Internet Infrastructure. The issue also introduces Aberdeen's Rapid Accurate Market Positioning (RAMP) methodology for uncovering implicit buyer requirements, announces the opening of the firm's West Coast office in Palo Alto, and previews two forthcoming research reports.

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata and assessments |
| `data/entities.csv` | 10 | Organizations referenced in the study |
| `data/technologies.csv` | 15 | Technologies assessed or discussed |
| `data/observations.csv` | 30 | Structured analytical observations |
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

This newsletter synthesizes Aberdeen's ongoing market research programs across six practice areas. Aberdeen's methodology includes IS manager interviews, supplier briefings, and ongoing competitive analysis. The RAMP methodology described (Rapid Accurate Market Positioning) is a face-to-face interview-based approach with 60-day turnaround.

## Citation

> Aberdeen Group (1999). *AberdeenGroup Newsletter, Volume 1, Number 2, April 1999*. Aberdeen Group. Archived: https://web.archive.org/web/20000118120839/http://aberdeen.com:80/ab_company/newsletters/04-99_news.htm. Structured dataset: Aberdeen Group Archive, study ID `1999-aberdeengroup-newsletter-april-1999-d157ec`. License: CC-BY-4.0.

**DOI:** [PENDING — assign via Zenodo]
