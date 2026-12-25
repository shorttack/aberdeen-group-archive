# Microsoft Business Solutions - The New Wave at Stampede

**Aberdeen Group InSight | October 2002**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2002-microsoft-business-solutions-the-new-wave-at-stamp-532ae4 |
| Author(s) | Katherine Jones |
| Date | 2002-10-01 |
| Type | market-study |
| Domain | ERP-SME |
| Methodology | industry-analysis |
| License | CC-BY-4.0 |
| Importance | high |
| Relevance | high |
| Prescience | high |

## Abstract

At the Stampede partner conference Microsoft Business Solutions (MBS) unveiled a roadmap for business solutions infrastructure targeting small to midsize enterprises (SMEs). The study examines MBS's 'surround' strategy placing business-specific applications atop the business platform, and covers CRM, professional services automation (PSA), and manufacturing applications under Great Plains, Navision, and Salomon product lines. Aberdeen identifies the challenge of owning the full business 'stack' against established ISVs and competing ERP vendors.

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| data/studies.csv | 1 | Study-level metadata with assessments |
| data/entities.csv | 6 | Organizations: MBS, Great Plains, Navision, Salomon, Microsoft, Aberdeen |
| data/technologies.csv | 6 | Tech: .NET, Dynamics GP, Navision ERP, MBS CRM, Small Business Manager, bCentral |
| data/observations.csv | 14 | Strategy classifications, framework factors, predictions, and verified outcomes |
| data/codes.csv | 18 | Controlled vocabulary |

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

This InSight is an abstract/summary based on coverage of the Microsoft Stampede partner conference (October 2002). The methodology is industry analysis of MBS's product strategy, channel approach, and competitive positioning in the SME ERP market.

## Citation

> Jones, K. (2002, October). *Microsoft Business Solutions — The New Wave at Stampede*. Aberdeen Group InSight. Archived: https://web.archive.org/web/20021215195251/http://www.aberdeen.com:80/ab_abstracts/2002/10/10020022.htm
>
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0 — https://creativecommons.org/licenses/by/4.0/
