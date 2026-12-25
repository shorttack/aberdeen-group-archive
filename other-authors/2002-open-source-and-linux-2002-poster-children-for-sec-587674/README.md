# Open Source and Linux: 2002 Poster Children for Security Problems

**Aberdeen Group Perspective | November 12, 2002**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2002-open-source-and-linux-2002-poster-children-for-sec-587674 |
| Author(s) | Jim Hurley, Eric Hemmendinger |
| Date | 2002-11-12 |
| Type | market-study |
| Domain | cybersecurity |
| Methodology | industry-analysis |
| License | CC-BY-4.0 |
| Importance | high |
| Relevance | medium |
| Prescience | low |

## Abstract

Aberdeen Group analyzed CERT security advisories for the first 10 months of 2002 and found that open source and Linux software accounted for more than half of all advisories, surpassing Microsoft as the leading source of elevated security vulnerabilities. The study argues that the 'poster child' for security glitches had shifted from Microsoft to open source and Linux suppliers, reversing a common perception of that era.

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| data/studies.csv | 1 | Study-level metadata with assessments |
| data/entities.csv | 4 | Organizations: Aberdeen, CERT/CC, Microsoft, Linux Kernel Community |
| data/technologies.csv | 4 | Technologies: Linux, Windows, Unix, Open Source (general) |
| data/observations.csv | 11 | Extracted claims, predictions, and verified outcomes |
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
print(f"Prescience: {studies['prescience'].iloc[0]}")
print(observations.groupby('observation_type').size())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Methodology

This Perspective is an abstract/summary of a full Aberdeen report analyzing CERT/CC security advisory data. The study uses raw advisory count as a proxy for security vulnerability prevalence — a methodology subsequently critiqued as conflating disclosure volume with actual security risk.

## Citation

> Hurley, J., & Hemmendinger, E. (2002, November 12). *Open Source and Linux: 2002 Poster Children for Security Problems*. Aberdeen Group Perspective. Archived: https://web.archive.org/web/20021205115403/http://aberdeen.com:80/ab_abstracts/2002/11/11020005.htm
>
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0 — https://creativecommons.org/licenses/by/4.0/
