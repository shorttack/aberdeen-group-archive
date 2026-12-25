# The New HP Stands Up to be Counted

**Aberdeen Group Archive-24 | Frictionless Data Package v1.0.0**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2002-the-new-hp-stands-up-to-be-counted-psk-35453a` |
| Author | Peter S. Kastner |
| Date | 2002-11-15 |
| Type | market-study |
| Subject Domain | enterprise-computing-vendor-strategy |
| Methodology | industry-analysis, expert-opinion, competitive-profiling |
| Source File | `2000 The New HP Stands Up to be Counted PSK.pdf` |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |

---

## Abstract

This Aberdeen InSight by Peter S. Kastner, published November 15, 2002 — the same day Michael Capellas resigned as HP president — argues that the market's 11% HPQ selloff on Capellas' departure was an overreaction. Kastner asserts that despite upcoming disappointing quarterly results, the merged HP/Compaq entity has a stronger long-term trajectory than at merger announcement 14 months prior, and outlines the strategic pillars supporting a bullish HP outlook: StorageWorks, Zero Latency Enterprise (ZLE), Itanium, Bluestone middleware, OpenView management, iPaq, and printer dominance.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **high** | Written by Aberdeen's leading IT infrastructure analyst (and PSK file-name author Peter Kastner) on the day of a major HP management crisis, this InSight provided rare independent bullish analysis against prevailing market pessimism about the HP-Compaq merger — at a moment when institutional investors were re-evaluating HP positions. |
| **Relevance** | **medium** | The specific HP strategic pillars analyzed (Itanium, Bluestone, ZLE) are now historically resolved, but the analytical framework for evaluating post-merger IT vendor viability remains applicable. HP's subsequent split into HPE and HP Inc. (2015) provides a long-arc outcome benchmark for the study's thesis. |
| **Prescience** | **medium** | Kastner's bullish long-term HP view was partially correct — HP did survive and execute the merger, and HPQ stock recovered from post-Capellas lows. However, Itanium ultimately failed commercially, HP's PC/printer business declined, and the company split in 2015. His dismissal of the 11% selloff as an overreaction proved correct short-term but the long-term merger value creation thesis was mixed. |

---

## Data Tables Summary

| Table | File | Rows |
|-------|------|------|
| Studies | `data/studies.csv` | 1 |
| Entities | `data/entities.csv` | 8 |
| Technologies | `data/technologies.csv` | 6 |
| Observations | `data/observations.csv` | 16 |
| Codes | `data/codes.csv` | 26 |

**Observation types:** actual-outcome: 3; competitive-analysis: 2; expert-opinion: 1; market-data: 1; strategy-classification: 1; technology-assessment: 6; viability-prediction: 2

**Predictions made:** 2 | **Actual outcomes documented:** 3

---

## Entities Referenced (8)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Hewlett-Packard Company (Post-Merger) | company | dissolved | HP Inc. (HPQ) + Hewlett Packard Enterprise (HPE) — split Nov 2015 |
| Compaq Computer Corporation | company | acquired | Hewlett-Packard (May 2002) |
| Michael Capellas | person | active | — |
| Carly Fiorina | person | active | — |
| Dell Computer Corporation | company | active | Dell Technologies (2016) |
| Sun Microsystems | company | acquired | Oracle Corporation (2010) |
| Aberdeen Group | firm | acquired | Spiceworks Ziff Davis (2020) |
| WorldCom / MCI | company | acquired | Verizon (2006) |

---

## Technologies Referenced (6)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| Intel Itanium | platform | Intel/HP | emerging | obsolete |
| HP StorageWorks | platform | HP | mature | legacy-supported |
| HP OpenView | application | HP | mature | obsolete |
| Bluestone Software (Totale middleware) | application | HP (acquired Bluestone 2001) | emerging | obsolete |
| HP iPaq | platform | HP (from Compaq) | emerging | obsolete |
| Zero Latency Enterprise (ZLE) | framework | HP/Aberdeen | emerging | obsolete |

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
Peter S. Kastner (2002). The New HP Stands Up to be Counted.
Aberdeen Group. Archived in Aberdeen Group Archive-24.
Source file: 2000 The New HP Stands Up to be Counted PSK.pdf
License: CC-BY-4.0 https://creativecommons.org/licenses/by/4.0/
Archived: https://web.archive.org/
Dataset DOI: [pending Zenodo registration]
```

---

## Methodology

industry-analysis, expert-opinion, competitive-profiling

*Archival processing performed by Aberdeen Group Archive-24 pipeline (Archival Ingest Skill v13). 
Entity status and prediction outcomes verified via web search as of March 2026.*
