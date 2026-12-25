# Does Intel's Decision Not To Manufacture InfiniBand Silicon Damage the Initiative?

Aberdeen Group InSight | August 2002 | Authors: Russ Craig, Peter S. Kastner

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 2002-does-intel-s-decision-not-to-manufactur-iniband-si-0bd64b |
| **Authors** | Russ Craig, Peter S. Kastner |
| **Date** | August 2002 |
| **Type** | InSight |
| **Domain** | Data Center Networking / Interconnects |
| **Methodology** | Industry Analysis, Competitive Profiling, Expert Opinion |
| **License** | CC-BY-4.0 |
| **Prescience** | high |

---

## Abstract

InfiniBand faced a major challenge when strong backer Intel canceled plans to supply silicon for InfiniBand interface adapters in 2002. Aberdeen argued contrarily that Intel's withdrawal was rational for Intel and beneficial for the InfiniBand ecosystem, enabling specialized silicon vendors to fill the gap. This prediction proved highly accurate: Mellanox Technologies dominated the IB market and was acquired by NVIDIA for $7 billion in 2020.

---

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with high prescience rating |
| `data/entities.csv` | 5 | Intel, IBTA, Mellanox, Aberdeen Group, NVIDIA |
| `data/technologies.csv` | 3 | InfiniBand, PCIe, InfiniBand HCA |
| `data/observations.csv` | 13 | Structured analytical observations |
| `data/codes.csv` | 19 | Controlled vocabulary definitions |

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

> Craig, R. & Kastner, P.S. (2002). *Does Intel's Decision Not To Manufacture InfiniBand Silicon Damage the Initiative?* Aberdeen Group InSight, August 2002.
> Archived: https://web.archive.org/web/20021016033217/http://www.aberdeen.com:80/ab_abstracts/2002/08/08020008.htm
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0 — https://creativecommons.org/licenses/by/4.0/

---

## Methodology Summary

Aberdeen took a contrarian position against industry consensus, arguing that Intel's exit from InfiniBand silicon manufacturing would ultimately benefit the ecosystem by opening the market to specialized vendors. This analytical approach — evaluating vendor exits as ecosystem opportunities rather than setbacks — proved prescient and remains a valuable framework for analyzing modern semiconductor and AI accelerator market dynamics.
