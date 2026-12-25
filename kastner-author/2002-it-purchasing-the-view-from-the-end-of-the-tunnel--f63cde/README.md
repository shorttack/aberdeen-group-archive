# IT Purchasing: The View From the End of the Tunnel

Aberdeen Group InSight | August 2002 | Author: Peter S. Kastner

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 2002-it-purchasing-the-view-from-the-end-of-the-tunnel--f63cde |
| **Author** | Peter S. Kastner |
| **Date** | August 2002 |
| **Type** | InSight |
| **Domain** | IT Spending / IT Management |
| **Methodology** | Industry Analysis, Statistical Analysis |
| **License** | CC-BY-4.0 |
| **Prescience** | high |

---

## Abstract

An analysis of Top 20 IT company revenues in August 2002 suggests the IT spending recession may be at or near its trough. Aberdeen identifies significant directional changes in IT management priorities — specifically EAI, Security, and CRM — that will become evident when spending recovers. IT organizations and suppliers that ignore these structural changes will miss opportunities and lose market share.

---

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with high prescience rating |
| `data/entities.csv` | 4 | Aberdeen Group, Top 20 IT companies, IT organizations, IT suppliers |
| `data/technologies.csv` | 4 | EAI, IT Security, CRM, IT Infrastructure |
| `data/observations.csv` | 13 | Structured analytical observations |
| `data/codes.csv` | 18 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))

print(f"Study: {studies['title'].iloc[0]}")
print(f"Prescience: {studies['prescience'].iloc[0]}")
tech_obs = observations[observations['tech_id'].notna() & (observations['tech_id'] != '')]
print("Technology observations:")
print(tech_obs[['tech_id', 'observation_type', 'metric_value']].to_string())
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Kastner, P.S. (2002). *IT Purchasing: The View From the End of the Tunnel*. Aberdeen Group InSight, August 2002.
> Archived: https://web.archive.org/web/20021016033811/http://www.aberdeen.com:80/ab_abstracts/2002/08/08020013.htm
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0 — https://creativecommons.org/licenses/by/4.0/

---

## Methodology Summary

This InSight used Top 20 IT company Q2 2002 revenue data as a leading indicator to assess whether the IT recession had bottomed out. Aberdeen combined this statistical analysis with industry analysis to identify structural shifts in IT management priorities (EAI, Security, CRM) that would shape the recovery. The study's trough-timing call and technology priority identification both proved highly accurate: IT spending grew 9% in 2003, and all three named technologies saw increased investment as the recovery materialized.
