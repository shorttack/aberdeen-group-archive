# CA's IT Resource Management Solutions: Running IT Operations as a Business Entity

**Aberdeen Group Impact | November 2001**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2001-ca-s-it-resource-management-solutions-p-ing-it-ope-0855b8` |
| Author | Valerie O'Connell |
| Date | 2001-11-01 |
| Type | market-study |
| Domain | IT-operations-management |
| Methodology | competitive-profiling, expert-opinion |
| License | CC-BY-4.0 |
| Importance | **medium** |
| Relevance | **low** |
| Prescience | **medium** |

## Abstract

This Aberdeen Impact examines Computer Associates' IT Resource Management (ITRM) solution set, which provides an integrated but modular platform for managing IT as a cohesive business entity. The study argues that running IT as a unified business — sharing information and automating processes across functions — requires bridging the diversity of objectives across IT operations, Help Desk, and Accounting. Author Valerie O'Connell positions CA ITRM as the solution to this organizational challenge.

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata and assessments |
| `data/entities.csv` | 2 | Companies and organizations referenced |
| `data/technologies.csv` | 4 | Technologies discussed |
| `data/observations.csv` | 12 | Analytical observations, predictions, outcomes |
| `data/codes.csv` | 18 | Controlled vocabulary definitions |

## Load Example (Python)

```python
import pandas as pd

studies = pd.read_csv("data/studies.csv")
observations = pd.read_csv("data/observations.csv")
print(f"Study: {studies['title'].iloc[0]}")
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

> O'Connell, Valerie. "CA's IT Resource Management Solutions Provide a Basis for Running IT Operations as a Business Entity." Aberdeen Group Impact, November 2001.
> Archived: https://web.archive.org/web/20021011180454/http://www.aberdeen.com:80/ab_abstracts/2001/11/11010021.htm
> Dataset archived by Aberdeen Group Archive project, 2026. License: CC-BY-4.0.
> DOI: [pending Zenodo deposit]

## Context Note

This is a short Aberdeen Impact (abstract-only archive; full text behind registration wall). The study is one of two CA-focused Impacts by O'Connell in November 2001, alongside "CA Does the Right Thing; Customers Say CRO Rocks." CA was acquired by Broadcom in 2018 for $18.9B.
