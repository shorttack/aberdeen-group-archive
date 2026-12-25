# Is Linux Domination of the High-Performance-Computing (HPC) Marketplace Imminent?

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2001-is-linux-domination-of-the-high-perform-computing--0d06ef` |
| Author | Bill Claybrook |
| Date | 2001-10-01 |
| Type | market-study |
| Domain | high-performance-computing |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source | 2001 Is Linux Domination of the High-Perform...-Computing (HPC) Marketplace Imminent_.pdf |

## Abstract

This Aberdeen InSight examines the price/performance advantages of Linux clusters over competing HPC computer systems and argues that Linux is positioned to dominate high-performance computing within three years. The study outlines multiple reasons why Linux will successfully replace proprietary systems in HPC environments, citing Linux's rapid development pace and cost advantages.

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **MEDIUM** | Published in October 2001, this study captured a pivotal early-adoption moment in HPC Linux history when the Top500 list was beginning to show Linux cluster growth. Aberdeen's analyst assessment helped validate Linux as a serious HPC platform for enterprise decision-makers. |
| **Relevance** | **MEDIUM** | The Linux-for-HPC transition it predicted is now complete and well-documented, making the study valuable as historical record of the analytic consensus at that time. The methodological frameworks for evaluating OS price/performance in HPC remain transferable. |
| **Prescience** | **HIGH** | The prediction that Linux would dominate HPC within three years proved substantially accurate: by 2004 Linux-based clusters had become the dominant HPC platform on the Top500 list, and by 2017 Linux ran 100% of Top500 systems. The three-year timeframe was slightly optimistic but directionally correct. |

## Data Tables Summary

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | `data/studies.csv` | 1 | Study-level metadata and assessments |
| Entities | `data/entities.csv` | 3 | Organizations and persons referenced |
| Technologies | `data/technologies.csv` | 4 | Technologies mentioned and assessed |
| Observations | `data/observations.csv` | 10 | Analytical observations and predictions |
| Codes | `data/codes.csv` | 24 | Controlled vocabulary |

### Observation Breakdown

| Observation Type | Count |
|-----------------|-------|
| actual-outcome | 3 |
| expert-opinion | 1 |
| market-data | 2 |
| technology-assessment | 3 |
| viability-prediction | 1 |

## Python Load Example

```python
import pandas as pd
from pathlib import Path

base = Path("2001-is-linux-domination-of-the-high-perform-computing--0d06ef")

studies = pd.read_csv(base / "data/studies.csv")
entities = pd.read_csv(base / "data/entities.csv")
technologies = pd.read_csv(base / "data/technologies.csv")
observations = pd.read_csv(base / "data/observations.csv")
codes = pd.read_csv(base / "data/codes.csv")

# Show all predictions and their outcomes
predictions = observations[observations["observation_type"] == "viability-prediction"]
outcomes = observations[observations["observation_type"] == "actual-outcome"]
print(f"Predictions made: {len(predictions)}")
print(f"Outcomes recorded: {len(outcomes)}")

# Filter by entity
print(observations.groupby("observation_type").size())
```

## Frictionless Validation

```bash
pip install frictionless
frictionless validate datapackage.json
```

## Running Demo Analysis

```bash
python scripts/demo_analysis.py
```

## Citation

> Bill Claybrook. *Is Linux Domination of the High-Performance-Computing (HPC) Marketplace Imminent?*. Aberdeen Group, 2001-10.
> Archived: <https://web.archive.org/web/2002*/http://www.aberdeen.com/>
> Archive dataset: Aberdeen Group Archive Project, v13. CC-BY-4.0.
> DOI: [pending Zenodo deposit]

## Methodology

industry-analysis, competitive-profiling, expert-opinion

## Directory Structure

```
2001-is-linux-domination-of-the-high-perform-computing--0d06ef/
  README.md               ← This file
  datapackage.json        ← Frictionless Data Package descriptor
  data/
    studies.csv           ← Study metadata
    entities.csv          ← Organizations and persons
    technologies.csv      ← Technologies referenced
    observations.csv      ← Analytical observations
    codes.csv             ← Controlled vocabulary
  schema/
    schema_org.json       ← Schema.org/Dataset JSON-LD
  source/
    original_text.md      ← Full original text + archival metadata
  scripts/
    demo_analysis.py      ← Standalone validation script
```
