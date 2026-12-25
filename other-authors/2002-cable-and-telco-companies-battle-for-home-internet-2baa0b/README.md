# Cable and Telco Companies Battle for Home Internet Gateway and Network

Aberdeen Group InSight | June 13, 2002 | Authors: Russ Craig, Peter Kastner

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 2002-cable-and-telco-companies-battle-for-home-internet-2baa0b |
| **Authors** | Russ Craig, Peter Kastner |
| **Date** | June 13, 2002 |
| **Type** | InSight |
| **Domain** | Broadband / Home Networking |
| **Methodology** | Industry Analysis, Competitive Profiling |
| **License** | CC-BY-4.0 |
| **Prescience** | high |

---

## Abstract

Cable and telco providers are competing to capture high-margin home networking and gateway services atop their broadband infrastructure investments in 2002. Aberdeen analyzes how leading hardware vendors are enabling shared gateway services and predicts a long-term convergence battle between cable and telco over broadband delivery, home networking, personal computing, consumer electronics, and video services.

---

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata and assessment ratings |
| `data/entities.csv` | 5 | Organizations referenced |
| `data/technologies.csv` | 6 | Technologies referenced (cable modem, DSL, WiFi, VoIP, etc.) |
| `data/observations.csv` | 14 | Structured analytical observations |
| `data/codes.csv` | 18 | Controlled vocabulary definitions |

---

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
print(observations['observation_type'].value_counts())
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Craig, R. & Kastner, P. (2002). *Cable and Telco Companies Battle for Home Internet Gateway and Network*. Aberdeen Group InSight, June 13, 2002.
> Archived: https://web.archive.org/web/20030212180847/http://www.aberdeen.com:80/ab_abstracts/2002/06/06020013.htm
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0 — https://creativecommons.org/licenses/by/4.0/

---

## Methodology Summary

This InSight employed industry analysis and competitive profiling of cable MSOs and telco providers at the critical 2002 inflection point of mass-market broadband adoption. Aberdeen identified the home gateway as the key battleground and predicted a long-term convergence of broadband, home networking, PC, consumer electronics, and video — a prediction that proved highly accurate over the following decade.
