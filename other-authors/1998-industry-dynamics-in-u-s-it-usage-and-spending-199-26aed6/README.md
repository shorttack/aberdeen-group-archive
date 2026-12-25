# Industry Dynamics in U.S. IT Usage and Spending, 1998

**Frictionless Data Package** | Archival Ingest v13 | Archive-21 Batch 2

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Author** | Aberdeen Group |
| **Date** | December 1998 |
| **Type** | Market Study |
| **Domain** | IT Spending Analysis |
| **License** | CC-BY-4.0 |
| **Source** | https://web.archive.org/web/19991004043403/http://aberdeen.com:80/ab_company/hottopics/itusage/itusage.htm |
| **Study ID** | `1998-industry-dynamics-in-u-s-it-usage-and-spending-199-26aed6` |

## Abstract

Aberdeen Group's 106-page study analyzes information technology spending and usage patterns across eleven U.S. vertical industries in 1998, combining primary survey data with secondary sources. The report introduces proprietary Aberdeen barometers tracking Internet adoption, mainframe usage, and outsourcing trends across financial services, manufacturing, retail, healthcare, and other commercial sectors. It presents IT spending as a proportion of revenue by industry and benchmarks enterprise size effects on IT investment patterns.

## Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | **high** |
| Relevance | **medium** |
| Prescience | **high** |

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study record with 16 metadata fields |
| `data/entities.csv` | 11 | Organizations and industry sectors referenced |
| `data/technologies.csv` | 6 | Technologies and platforms analyzed |
| `data/observations.csv` | 28 | Factual claims, predictions, and verified outcomes |
| `data/codes.csv` | 23 | Controlled vocabulary definitions |

## Quick Load (Python)

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(f"{base}/data/studies.csv")
entities = pd.read_csv(f"{base}/data/entities.csv")
technologies = pd.read_csv(f"{base}/data/technologies.csv")
observations = pd.read_csv(f"{base}/data/observations.csv")
codes = pd.read_csv(f"{base}/data/codes.csv")

print(observations.groupby('observation_type').size())
```

## Validation

```bash
frictionless validate datapackage.json
```

## Citation

```
Aberdeen Group. (1998). Industry Dynamics in U.S. IT Usage and Spending, 1998.
Aberdeen Group, One Boston Place, Boston, MA 02108.
Archived: https://web.archive.org/web/19991004043403/http://aberdeen.com:80/ab_company/hottopics/itusage/itusage.htm
Dataset DOI: [pending Zenodo registration]
```

## Methodology

This dataset was compiled using Aberdeen's combined primary and secondary research methodology: a special phone, fax, and Internet survey administered in autumn 1998, combined with secondary industry data. Aberdeen's proprietary barometer framework tracks Internet adoption, mainframe usage, and outsourcing across 11 U.S. vertical industries. Coverage year: 1998 with reference data from 1997.
