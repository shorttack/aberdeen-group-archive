# Second-Generation PDAs: It's High Time for Wireless

**Aberdeen Group InSight | March 25, 2002**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2002-second-generation-pdas-it-s-high-time-for-wireless-c6563f |
| Author(s) | Isaac Ro |
| Date | 2002-03-25 |
| Type | market-study |
| Domain | mobile-computing |
| Methodology | industry-analysis |
| License | CC-BY-4.0 |
| Importance | high |
| Relevance | high |
| Prescience | high |

## Abstract

Aberdeen Group assessed the PDA market in early 2002 and argued that first-generation devices (focused on personal information management) were insufficient amid the IT spending downturn. The study predicts that 2002 will be the year vendors deliver integrated wireless PIM and e-mail functionality in a secure enterprise manner. Aberdeen reviews wireless PDA devices from Palm, Handspring, and Microsoft and highlights the impending arrival of packaged enterprise mobility solutions.

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| data/studies.csv | 1 | Study-level metadata with assessments |
| data/entities.csv | 5 | Organizations: Palm, Handspring, Motient, Microsoft, Aberdeen |
| data/technologies.csv | 6 | Technologies: Palm OS, Pocket PC, PDA, PIM, Enterprise Mobility, Wireless Email |
| data/observations.csv | 14 | Framework factors, predictions, and verified outcomes |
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

# Entity status breakdown
print(entities[['entity_name', 'status', 'successor']].to_string())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Methodology

This InSight is an abstract/summary of a full Aberdeen report reviewing the wireless PDA market as of March 2002. Methodology is industry analysis covering competitive device landscape, enterprise requirements (ROI, security), and emerging wireless integration capabilities.

## Citation

> Ro, I. (2002, March 25). *Second-Generation PDAs: It's High Time for Wireless*. Aberdeen Group InSight. Archived: https://web.archive.org/web/20030212175221/http://www.aberdeen.com:80/ab_abstracts/2002/03/03020013.htm
>
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0 — https://creativecommons.org/licenses/by/4.0/
