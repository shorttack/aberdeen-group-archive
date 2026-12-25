# IT Spending Shows Encouraging Signs

**Aberdeen Group InSight | November 14, 2002**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2002-it-spending-shows-encouraging-signs-0d61cd |
| Author(s) | Hugh Bishop, James Tsai |
| Date | 2002-11-14 |
| Type | market-study |
| Domain | IT-spending |
| Methodology | industry-analysis |
| License | CC-BY-4.0 |
| Importance | medium |
| Relevance | medium |
| Prescience | high |

## Abstract

Aberdeen Group analyzed Q3 2002 financial results for the top 20 IT suppliers and found revenues 3.4% higher than Q3 2001, suggesting the IT spending contraction was ending. The study identifies Microsoft, HP/Compaq, and security/EAI/CRM segments as early growth indicators. Aberdeen expressed cautious optimism that modest IT purchasing growth was forthcoming.

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| data/studies.csv | 1 | Study-level metadata with assessments |
| data/entities.csv | 3 | Organizations referenced: Aberdeen Group, Microsoft, HP/Compaq |
| data/technologies.csv | 3 | Technology categories: EAI, CRM, Security software |
| data/observations.csv | 12 | Extracted claims, predictions, and verified outcomes |
| data/codes.csv | 18 | Controlled vocabulary for observation types and methodology |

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
print(observations.groupby('observation_type').size())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Methodology

This InSight is an abstract/summary of a full Aberdeen Group report. The methodology is industry analysis based on Q3 2002 quarterly financial results from a benchmark group of the top 20 IT suppliers. The specific revenue figure (3.4% year-over-year growth) is presented as a preliminary finding pending all supplier reports.

## Citation

> Bishop, H., & Tsai, J. (2002, November 14). *IT Spending Shows Encouraging Signs*. Aberdeen Group InSight. Archived: https://web.archive.org/web/20021205151936/http://aberdeen.com:80/ab_abstracts/2002/11/11020007.htm
> 
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0 — https://creativecommons.org/licenses/by/4.0/
