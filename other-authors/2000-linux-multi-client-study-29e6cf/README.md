# Linux Multi-Client Study

**Aberdeen Group Archive-24 | Frictionless Data Package v1.0.0**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2000-linux-multi-client-study-29e6cf` |
| Author | Aberdeen Group |
| Date | 2000-03-01 |
| Type | market-study |
| Subject Domain | linux-enterprise-adoption |
| Methodology | field-research, statistical-analysis, industry-analysis |
| Source File | `2000 Linux Multi-Client Study.pdf` |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |

---

## Abstract

Aberdeen Group surveyed nearly 400 Global 2000 firms (each with 5,000+ employees and $100M+ in revenues, approximately 45% US / 55% international) to assess the level of interest and acceptance of Linux in enterprise IT organizations. The study examines Linux deployment patterns, market share against Windows NT and Unix, service/support provisioning, desktop viability, and preferred Linux distributors. Available in three tiers: Complete Summary ($1,000), Major Findings ($4,000), and Full Report ($8,000).

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **high** | One of the earliest and largest independent multi-client enterprise surveys of Linux adoption, covering nearly 400 Global 2000 firms, at the critical inflection point when Linux was transitioning from hobbyist/academic to enterprise credibility. The study's findings directly informed enterprise IT purchasing and vendor strategy. |
| **Relevance** | **high** | Linux's subsequent dominance in servers, cloud, and mobile (Android) makes this 2000 baseline study highly relevant for understanding adoption trajectories. The survey methodology and distributor preference data inform current competitive dynamics among Red Hat, SUSE, Ubuntu, and Debian-derived distributions. |
| **Prescience** | **high** | The study implicitly validated Linux's enterprise trajectory — Linux now holds 44.8% of server OS market share (2024), powers 100% of TOP500 supercomputers, and runs 49% of global cloud workloads. Every trend the study documented accelerated dramatically over the following 25 years. |

---

## Data Tables Summary

| Table | File | Rows |
|-------|------|------|
| Studies | `data/studies.csv` | 1 |
| Entities | `data/entities.csv` | 7 |
| Technologies | `data/technologies.csv` | 4 |
| Observations | `data/observations.csv` | 17 |
| Codes | `data/codes.csv` | 26 |

**Observation types:** actual-outcome: 3; benchmark-result: 1; framework-factor: 3; market-data: 4; technology-assessment: 5; viability-prediction: 1

**Predictions made:** 1 | **Actual outcomes documented:** 3

---

## Entities Referenced (7)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Aberdeen Group | firm | acquired | Spiceworks Ziff Davis (2020) |
| Red Hat, Inc. | company | acquired | IBM (2019) — operates as independent subsidiary |
| SUSE Linux | company | active | — |
| Caldera Systems | company | dissolved | The SCO Group (renamed 2002); SCO bankrupt 2007 |
| TurboLinux | company | dissolved | — |
| Microsoft Corporation | company | active | — |
| IBM | company | active | — |

---

## Technologies Referenced (4)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| Linux | platform | Open Source / Various | emerging | active |
| Windows NT Server | platform | Microsoft | mature | obsolete |
| Unix (Enterprise) | platform | Various (IBM AIX, Sun Solaris, HP-UX) | mature | legacy-supported |
| Linux Kernel 2.2/2.4 | platform | Open Source (Linus Torvalds) | emerging | obsolete |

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
Aberdeen Group (2000). Linux Multi-Client Study.
Aberdeen Group. Archived in Aberdeen Group Archive-24.
Source file: 2000 Linux Multi-Client Study.pdf
License: CC-BY-4.0 https://creativecommons.org/licenses/by/4.0/
Archived: https://web.archive.org/
Dataset DOI: [pending Zenodo registration]
```

---

## Methodology

field-research, statistical-analysis, industry-analysis

*Archival processing performed by Aberdeen Group Archive-24 pipeline (Archival Ingest Skill v13). 
Entity status and prediction outcomes verified via web search as of March 2026.*
