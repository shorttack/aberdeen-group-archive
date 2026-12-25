# Blades: An Evolution in Server Density

**Aberdeen Group InSight | November 2001**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2001-aberdeen-group-blades-an-evolution-in-server-densi-b56557` |
| Author | Tom Manter |
| Date | 2001-11-01 |
| Type | market-study |
| Domain | server-hardware |
| Methodology | industry-analysis, expert-opinion |
| License | CC-BY-4.0 |
| Importance | **high** |
| Relevance | **medium** |
| Prescience | **high** |

## Abstract

This Aberdeen InSight examines blade servers as an emerging form factor offering 30-50% cost savings over conventional rack designs when deployed as edge solutions. The study evaluates the blade server paradigm and asserts that long-term success will depend on how effectively suppliers and IS buyers design blade-server and back-end storage architectures. Published November 2001, it is among the earliest analyst assessments of the blade server category.

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata and assessments |
| `data/entities.csv` | 6 | Companies and organizations referenced |
| `data/technologies.csv` | 5 | Technologies discussed |
| `data/observations.csv` | 10 | Analytical observations, predictions, outcomes |
| `data/codes.csv` | 18 | Controlled vocabulary definitions |

## Load Example (Python)

```python
import pandas as pd

studies = pd.read_csv("data/studies.csv")
entities = pd.read_csv("data/entities.csv")
technologies = pd.read_csv("data/technologies.csv")
observations = pd.read_csv("data/observations.csv")
codes = pd.read_csv("data/codes.csv")

print(f"Study: {studies['title'].iloc[0]}")
print(f"Observations: {len(observations)}")
print(observations['observation_type'].value_counts())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Demo Analysis

```bash
python scripts/demo_analysis.py
```

## Citation

> Manter, Tom. "Blades: An Evolution in Server Density." Aberdeen Group InSight, November 2001.
> Archived: https://web.archive.org/web/20021205134842/http://www.aberdeen.com:80/ab_company/hottopics/blades/blades2.htm
> Dataset archived by Aberdeen Group Archive project, 2026. License: CC-BY-4.0.
> DOI: [pending Zenodo deposit]

## Methodology

This Aberdeen InSight used industry analysis and expert opinion to evaluate first-generation blade server technology at the time of its commercial introduction. The study assessed cost savings potential, architectural requirements, and long-term adoption factors. Aberdeen employed its InSight format — a concise (~1,500 word) topical analysis — for rapid market commentary.
