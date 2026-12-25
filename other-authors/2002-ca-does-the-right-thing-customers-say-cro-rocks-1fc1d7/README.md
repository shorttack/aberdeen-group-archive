# CA Does the Right Thing; Customers Say CRO Rocks

Aberdeen Group InSight | November 2001 | Author: Valerie O'Connell

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 2002-ca-does-the-right-thing-customers-say-cro-rocks-1fc1d7 |
| **Author** | Valerie O'Connell |
| **Date** | November 2001 |
| **Type** | InSight (Aberdeen Impact) |
| **Domain** | Enterprise Software / CRM |
| **Methodology** | Industry Analysis, Field Research |
| **License** | CC-BY-4.0 |
| **Source** | Aberdeen Group Archive |

---

## Abstract

Computer Associates (CA) undertook a major internal reform program beginning in 1999 to address systemic weaknesses in its products, processes, and customer relations. The centerpiece of this transformation was the Client Relations Organization (CRO), a non-quota-carrying service unit focused on achieving customer satisfaction and trust. This Aberdeen InSight documents the CRO initiative with customer testimonials and positions CA as a substantially reformed enterprise software vendor.

---

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata and assessment ratings |
| `data/entities.csv` | 3 | Organizations referenced (CA, Aberdeen Group, CRO) |
| `data/technologies.csv` | 2 | Technologies referenced |
| `data/observations.csv` | 13 | Structured analytical observations |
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

> O'Connell, V. (2001). *CA Does the Right Thing; Customers Say CRO Rocks*. Aberdeen Group InSight, November 2001.
> Archived: https://web.archive.org/web/20021217032631/http://www.aberdeen.com:80/ab_abstracts/2001/11/11010020.htm
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0 — https://creativecommons.org/licenses/by/4.0/

---

## Methodology Summary

This InSight employed industry analysis of CA's internal reform program and field research via customer testimonials to assess the effectiveness of the Client Relations Organization (CRO). The study is notable for documenting the non-quota customer success model as an organizational innovation, anticipating modern Customer Success Management (CSM) practices by over a decade.
