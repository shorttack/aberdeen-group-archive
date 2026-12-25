# Creating a Successful dot.com: The Devil Is in the Details

**Aberdeen Group Archive-24 | Frictionless Data Package v1.0.0**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2000-kpmg-creating-a-successful-dot-com-the-devil-is-in-9dea24` |
| Author | Stephen Lane |
| Date | 2000-02-15 |
| Type | white-paper |
| Subject Domain | e-business-strategy |
| Methodology | industry-analysis, expert-opinion, document-review |
| Source File | `2000 KPMG Creating a Successful dot.com_ The Devil Is in the Details.pdf` |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |

---

## Abstract

This Aberdeen White Paper, sponsored by KPMG Consulting LLC, examines the critical success factors for e-business adoption in February 2000 — the peak of dot-com euphoria. It addresses challenges facing brick-and-mortar firms transitioning online, Internet startups, and first-mover dot-coms, and contextualizes how professional services firms — specifically KPMG's new Microsoft Dot.com Practice — were realigning to serve the emerging Internet economy.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **medium** | Published at the height of dot-com mania in February 2000 (two months before the NASDAQ peak), this vendor-sponsored white paper is representative of the era's consulting-driven e-business enthusiasm. It is primarily a KPMG marketing document rather than independent research, limiting its analytical weight. |
| **Relevance** | **low** | The specific dot-com transition challenges described are historically resolved — the Internet economy matured and the 'brick-and-mortar vs. dot-com' framing is obsolete. The document retains value primarily as a primary source artifact documenting peak dot-com era consulting narratives. |
| **Prescience** | **low** | The paper's implicit assumption that the dot-com boom would continue and that brick-and-mortar firms faced existential urgency proved partially wrong — the NASDAQ crashed in April 2000, two months after publication, and most dot-com startups described as first-movers failed within 18 months. |

---

## Data Tables Summary

| Table | File | Rows |
|-------|------|------|
| Studies | `data/studies.csv` | 1 |
| Entities | `data/entities.csv` | 4 |
| Technologies | `data/technologies.csv` | 3 |
| Observations | `data/observations.csv` | 10 |
| Codes | `data/codes.csv` | 26 |

**Observation types:** actual-outcome: 2; expert-opinion: 1; framework-factor: 3; market-data: 1; strategy-classification: 2; viability-prediction: 1

**Predictions made:** 1 | **Actual outcomes documented:** 2

---

## Entities Referenced (4)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| KPMG Consulting LLC | firm | dissolved | BearingPoint (2002) → BearingPoint Inc. bankrupt 2009; European MBO survives as BearingPoint |
| Microsoft Corporation | company | active | — |
| KPMG LLP | firm | active | — |
| Aberdeen Group | firm | acquired | Spiceworks Ziff Davis (2020) |

---

## Technologies Referenced (3)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| Windows 2000 | platform | Microsoft | emerging | obsolete |
| Internet Commerce Platform (generic) | application | Various | emerging | obsolete |
| ERP-Internet Integration | framework | Various | emerging | obsolete |

---

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(os.path.join(base, "data/studies.csv"))
entities = pd.read_csv(os.path.join(base, "data/entities.csv"))
technologies = pd.read_csv(os.path.join(base, "data/technologies.csv"))
observations = pd.read_csv(os.path.join(base, "data/observations.csv"))
codes = pd.read_csv(os.path.join(base, "data/codes.csv"))

print(f"Study: {studies.iloc[0]['title']}")
print(f"Observations: {len(observations)}")
print(f"Entities: {len(entities)}")
print(f"Technologies: {len(technologies)}")

# Filter viability predictions
predictions = observations[observations['observation_type'] == 'viability-prediction']
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(f"Predictions: {len(predictions)} | Outcomes documented: {len(outcomes)}")
```

---

## Frictionless Validation

```bash
pip install frictionless
frictionless validate datapackage.json
```

---

## Run Demo Analysis

```bash
python scripts/demo_analysis.py
```

---

## Citation

```
Stephen Lane (2000). Creating a Successful dot.com: The Devil Is in the Details.
Aberdeen Group. Archived in Aberdeen Group Archive-24.
Source file: 2000 KPMG Creating a Successful dot.com_ The Devil Is in the Details.pdf
License: CC-BY-4.0 https://creativecommons.org/licenses/by/4.0/
Archived: https://web.archive.org/
Dataset DOI: [pending Zenodo registration]
```

---

## Methodology

industry-analysis, expert-opinion, document-review

*Archival processing performed by Aberdeen Group Archive-24 pipeline (Archival Ingest Skill v13). 
Entity status and prediction outcomes verified via web search as of March 2026.*
