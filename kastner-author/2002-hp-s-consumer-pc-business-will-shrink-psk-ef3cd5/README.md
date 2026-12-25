# HP's Consumer PC Business Will Shrink

Aberdeen Group InSight | March 29, 2002 | Author: Peter S. Kastner

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 2002-hp-s-consumer-pc-business-will-shrink-psk-ef3cd5 |
| **Author** | Peter S. Kastner |
| **Date** | March 29, 2002 |
| **Type** | InSight |
| **Domain** | PC Market / Consumer Electronics |
| **Methodology** | Industry Analysis, Competitive Profiling |
| **License** | CC-BY-4.0 |
| **Prescience** | medium |

---

## Abstract

Following the HP-Compaq merger rationale that combined volume would yield better PC margins, Aberdeen challenges this assumption: post-merger HP's unit volumes will actually be less than the sum of separate Compaq and HP levels. This InSight examines how HP is likely to fare in business and retail/consumer PC markets, predicting consumer PC business contraction rather than the expansion promised by HP management.

---

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata |
| `data/entities.csv` | 6 | HP, Compaq, Dell, Intel, Aberdeen Group, HP Inc. |
| `data/technologies.csv` | 3 | Consumer PC, Business PC, Intel x86 |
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

# Show prediction vs outcomes
preds = observations[observations['observation_type'] == 'viability-prediction']
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(f"Predictions: {len(preds)}, Outcomes: {len(outcomes)}")
print(f"Prescience: {studies['prescience'].iloc[0]}")
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Kastner, P.S. (2002). *HP's Consumer PC Business Will Shrink*. Aberdeen Group InSight, March 29, 2002.
> Archived: https://web.archive.org/web/20021215192902/http://www.aberdeen.com:80/ab_abstracts/2002/04/04020002.htm
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0 — https://creativecommons.org/licenses/by/4.0/

---

## Methodology Summary

This InSight applied industry analysis and competitive profiling to challenge HP's stated merger rationale at the time of the HP-Compaq closing. Kastner's analysis correctly identified near-term consumer PC volume headwinds (Dell overtook HP in 2003) but HP ultimately recovered PC market leadership by 2004, making the prediction partially correct. The study illustrates Aberdeen's willingness to take contrarian positions on high-profile industry events.
