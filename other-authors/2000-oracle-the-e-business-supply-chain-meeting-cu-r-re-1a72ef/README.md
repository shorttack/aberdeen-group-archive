# The e-Business Supply Chain: Meeting Customer Requirements in the Internet Economy

**Aberdeen Group Archive-24 | Frictionless Data Package v1.0.0**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2000-oracle-the-e-business-supply-chain-meeting-cu-r-re-1a72ef` |
| Author | Tim A. Minahan |
| Date | 2000-01-15 |
| Type | white-paper |
| Subject Domain | e-business-supply-chain |
| Methodology | industry-analysis, expert-opinion, document-review |
| Source File | `2000 Oracle The e-Business Supply Chain_ Meeting Cu...r Requirements in the Internet Economy.pdf` |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |

---

## Abstract

This Aberdeen White Paper, sponsored by Oracle Corporation, defines the requirements for a comprehensive e-Business supply chain solution in the emerging Internet economy. Aberdeen Group analysis identifies eight criteria for an effective e-Business supply-chain solution — from Internet computing architecture to modular design — and concludes that Oracle is well-positioned to deliver a comprehensive, integrated Internet-based supply-chain suite.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **medium** | Published in January 2000 at peak dot-com investment in supply-chain digitization, this vendor-sponsored white paper by Aberdeen's supply-chain analyst Tim Minahan articulated an eight-criteria framework that influenced enterprise evaluation of e-procurement and supply-chain platforms. As a vendor-sponsored document, its independence is limited. |
| **Relevance** | **medium** | The eight-criteria framework for e-Business supply chain (Internet architecture, self-service, demand-driven, common data model, analytics, integration, open platform, modularity) maps closely to modern supply chain platform evaluation criteria. Oracle E-Business Suite remains in active use through 2035. |
| **Prescience** | **medium** | Oracle's prediction of supply-chain internet integration has proven directionally correct — Oracle E-Business Suite has been a leading platform for 25 years (extended support through 2035). However, the dot-com-era framing missed the rise of SaaS/cloud ERP (Salesforce, Workday, SAP S/4HANA) that has disrupted on-premise ERP since 2010. |

---

## Data Tables Summary

| Table | File | Rows |
|-------|------|------|
| Studies | `data/studies.csv` | 1 |
| Entities | `data/entities.csv` | 4 |
| Technologies | `data/technologies.csv` | 4 |
| Observations | `data/observations.csv` | 13 |
| Codes | `data/codes.csv` | 26 |

**Observation types:** actual-outcome: 2; expert-opinion: 1; framework-factor: 8; technology-assessment: 1; viability-prediction: 1

**Predictions made:** 1 | **Actual outcomes documented:** 2

---

## Entities Referenced (4)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Oracle Corporation | company | active | — |
| Aberdeen Group | firm | acquired | Spiceworks Ziff Davis (2020) |
| SAP SE | company | active | — |
| Ariba | company | acquired | SAP Ariba (2012) |

---

## Technologies Referenced (4)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| Oracle E-Business Suite | application | Oracle | emerging | legacy-supported |
| Internet-Based ERP Architecture | framework | Various | emerging | obsolete |
| Supply Net (dynamic supply chain) | framework | Concept | emerging | obsolete |
| XML/Internet EDI | protocol | Various | emerging | obsolete |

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
Tim A. Minahan (2000). The e-Business Supply Chain: Meeting Customer Requirements in the Internet Economy.
Aberdeen Group. Archived in Aberdeen Group Archive-24.
Source file: 2000 Oracle The e-Business Supply Chain_ Meeting Cu...r Requirements in the Internet Economy.pdf
License: CC-BY-4.0 https://creativecommons.org/licenses/by/4.0/
Archived: https://web.archive.org/
Dataset DOI: [pending Zenodo registration]
```

---

## Methodology

industry-analysis, expert-opinion, document-review

*Archival processing performed by Aberdeen Group Archive-24 pipeline (Archival Ingest Skill v13). 
Entity status and prediction outcomes verified via web search as of March 2026.*
