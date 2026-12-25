# The Top 10 Security Suppliers

**Aberdeen Group Archive — Frictionless Data Package v13**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2003-the-top-10-security-suppliers-fc2b1b |
| Author | Jim Hurley |
| Date | 2003-07-01 |
| Type | market-study |
| Domain | IT-security |
| Methodology | industry-analysis, competitive-profiling, statistical-analysis |
| License | CC-BY-4.0 |
| Importance | **high** |
| Relevance | **medium** |
| Prescience | **medium** |

## Abstract

Aberdeen Group analyst Jim Hurley quantifies the IT security market landscape in 2002, finding that the top 10 security suppliers earned 54% of total spending ($16.3 billion) while 60 additional suppliers captured 36% and over 350 privately held suppliers shared the remaining 10%. The study notes the era of 16% uniform growth across all solution sectors has ended, and projects that future supplier growth will come from combinations of solutions, geographies, channels, industries, and channels-to-market.

## Data Tables Summary

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 9 |
| Technologies | data/technologies.csv | 4 |
| Observations | data/observations.csv | 15 |
| Codes | data/codes.csv | 18 |

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))
entities = pd.read_csv(os.path.join(base, 'data/entities.csv'))

print(f"Study: {studies['title'].iloc[0]}")
market = observations[observations['observation_type'] == 'market-data']
print(f"\nMarket data points:\n{market[['metric_name','metric_value']].to_string()}")
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Citation

> Hurley, Jim. "The Top 10 Security Suppliers." Aberdeen Group InSight, July 2003. Archived: https://web.archive.org/web/20040409200900/http://www.aberdeen.com:80/ab_abstracts/2003/07/07030020.htm. Packaged under CC-BY-4.0. DOI: [pending Zenodo deposit]

## Key Market Facts (2002 Baseline)

- Total IT security market: **$16.3 billion** (products + services)
- Top 10 suppliers: **54%** of spend
- Next 60 suppliers: **36%** of spend
- 350+ private suppliers: **10%** of spend
- Prior growth era: 16% across all sectors (ended)
- Network security appliance market grew **30%** in 2004 to $3.7B, validating Hurley's high-growth-sector prediction
