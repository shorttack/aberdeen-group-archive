# Linux Is on the Move - Up!

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2001-linux-is-on-the-move-up-6bf089` |
| Author | Bill Claybrook |
| Date | 2001-07-01 |
| Type | market-study |
| Domain | enterprise-operating-systems |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source | 2001 Linux Is on the Move - Up!.pdf |

## Abstract

This Aberdeen InSight argues that Linux development is moving faster than any other commercial operating system and will leapfrog Windows to replace Unix on the high end within seven to eight years. With major contributors including Compaq, HP, IBM, and numerous smaller companies, Aberdeen predicts Linux will join IBM z/OS and Microsoft Windows as a primary server OS before the end of the decade. The study positions Linux as the third pillar of enterprise server computing.

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **MEDIUM** | Published in July 2001 before Linux's enterprise breakthrough was fully established, this study served as an early mainstream analyst endorsement of Linux as an enterprise server OS contender, lending Aberdeen's credibility to the Linux adoption narrative. |
| **Relevance** | **MEDIUM** | Linux has more than validated this prediction, making the study primarily of historical interest as a record of early analyst consensus. The specific competitive dynamics (Unix displacement) are now settled but the trajectory analysis methodology remains instructive. |
| **Prescience** | **HIGH** | The core prediction — Linux joining z/OS and Windows as a primary server OS before decade's end — proved accurate. Linux achieved 28.3% server market share by 2004 and became the dominant server platform by the early 2010s. The seven-to-eight year Unix leapfrog prediction was broadly correct. |

## Data Tables Summary

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | `data/studies.csv` | 1 | Study-level metadata and assessments |
| Entities | `data/entities.csv` | 6 | Organizations and persons referenced |
| Technologies | `data/technologies.csv` | 4 | Technologies mentioned and assessed |
| Observations | `data/observations.csv` | 10 | Analytical observations and predictions |
| Codes | `data/codes.csv` | 24 | Controlled vocabulary |

### Observation Breakdown

| Observation Type | Count |
|-----------------|-------|
| actual-outcome | 2 |
| market-data | 3 |
| strategy-classification | 1 |
| technology-assessment | 1 |
| viability-prediction | 3 |

## Python Load Example

```python
import pandas as pd
from pathlib import Path

base = Path("2001-linux-is-on-the-move-up-6bf089")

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

> Bill Claybrook. *Linux Is on the Move - Up!*. Aberdeen Group, 2001-07.
> Archived: <https://web.archive.org/web/2002*/http://www.aberdeen.com/>
> Archive dataset: Aberdeen Group Archive Project, v13. CC-BY-4.0.
> DOI: [pending Zenodo deposit]

## Methodology

industry-analysis, competitive-profiling, expert-opinion

## Directory Structure

```
2001-linux-is-on-the-move-up-6bf089/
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
