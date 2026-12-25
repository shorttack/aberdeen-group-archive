# Compaq Tru64 Unix and Oracle9i Clusters Combine to Reduce Costs: Can SAP Resist This Fit?

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2001-compaq-tru64-unix-and-oracle9i-clusters-reduce-cos-17b4b2` |
| Author | Robert Dorin |
| Date | 2001-12-01 |
| Type | market-study |
| Domain | enterprise-computing |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source | 2001 Compaq Tru64 Unix and Oracle9i Clusters...Reduce Costs_ Can SAP Resist This Fit_.pdf |

## Abstract

This Aberdeen InSight examines the technology combination of Compaq's TruCluster Server technology with Oracle9i Real Application Clusters, arguing it delivers scalability, availability, manageability, and cost-of-ownership advantages. Oracle and Compaq had announced a joint marketing agreement and Tru64 Unix was selected as the development platform for Oracle9i. The study argues SAP should enthusiastically support Oracle9i and the Compaq/Oracle technology partnership against SAP's competing 'One Database' mySAP.com initiative.

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **MEDIUM** | The study identified a significant technology partnership at a pivotal moment in enterprise computing consolidation. It addressed a real competitive tension between Oracle/Compaq and SAP's database strategy, relevant to enterprise IT decision-makers in 2001. |
| **Relevance** | **LOW** | Both Tru64 Unix and the specific Compaq/Oracle partnership it analyzed are now obsolete; HP discontinued Tru64 in 2012, and Compaq was absorbed by HP in 2002. The specific technology stack is no longer in use. |
| **Prescience** | **LOW** | The study's prediction that SAP should adopt Oracle9i and Compaq/Oracle clustering proved incorrect: the HP-Compaq merger disrupted the Compaq/Oracle partnership, Tru64 was eventually discontinued, and SAP pursued its own HANA database strategy rather than deepening Oracle ties. |

## Data Tables Summary

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | `data/studies.csv` | 1 | Study-level metadata and assessments |
| Entities | `data/entities.csv` | 5 | Organizations and persons referenced |
| Technologies | `data/technologies.csv` | 5 | Technologies mentioned and assessed |
| Observations | `data/observations.csv` | 12 | Analytical observations and predictions |
| Codes | `data/codes.csv` | 24 | Controlled vocabulary |

### Observation Breakdown

| Observation Type | Count |
|-----------------|-------|
| actual-outcome | 2 |
| expert-opinion | 1 |
| market-data | 2 |
| strategy-classification | 1 |
| technology-assessment | 4 |
| viability-prediction | 2 |

## Python Load Example

```python
import pandas as pd
from pathlib import Path

base = Path("2001-compaq-tru64-unix-and-oracle9i-clusters-reduce-cos-17b4b2")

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

> Robert Dorin. *Compaq Tru64 Unix and Oracle9i Clusters Combine to Reduce Costs: Can SAP Resist This Fit?*. Aberdeen Group, 2001-12.
> Archived: <https://web.archive.org/web/2002*/http://www.aberdeen.com/>
> Archive dataset: Aberdeen Group Archive Project, v13. CC-BY-4.0.
> DOI: [pending Zenodo deposit]

## Methodology

industry-analysis, competitive-profiling, expert-opinion

## Directory Structure

```
2001-compaq-tru64-unix-and-oracle9i-clusters-reduce-cos-17b4b2/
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
