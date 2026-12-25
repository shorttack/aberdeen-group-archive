# Solving the Needs of Integrated Contact Centers with Hewlett-Packard Smart Contact

**Aberdeen Group Archival Dataset**

| Field | Value |
|-------|-------|
| Author | Hugh Bishop (Aberdeen Group) |
| Date | 1997 |
| Type | market-study |
| Domain | contact-center-technology |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Study ID | `hp-smart-contact-b3c359` |
| Word Count | ~229 (abstract) |

## Abstract

Aberdeen Group profiles HP's Smart Contact solution for integrated contact centers, assessing its position in a nascent but strategically important market. HP Smart Contact combined advanced Customer Contact Middleware (CCM) with professional services, hardware, networking, and a partner ecosystem to deliver a complete contact center solution. Aberdeen's Hugh Bishop argues HP's collaborative best-of-breed approach and ability to provide a single point of contact for deploying Customer Interaction Solutions (CIS) differentiated it from point-product competitors.

## Document Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | medium |
| Relevance | low |
| Prescience | **low** |

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with ratings |
| `data/entities.csv` | 3 | HP, HP Electronic Business Software Organization, Aberdeen Group |
| `data/technologies.csv` | 3 | HP Smart Contact, HP CCM, Contact Center Platform (generic) |
| `data/observations.csv` | 10 | Strategy classifications, tech assessments, expert opinions, predictions, outcomes |
| `data/codes.csv` | 20 | Controlled vocabulary |

## Load Example (Python)

```python
import pandas as pd

studies      = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')
print(studies[['title', 'importance', 'prescience']].to_string())
print(f"\nObservations by type:\n{observations['observation_type'].value_counts()}")
```

## Validation

```bash
frictionless validate datapackage.json
```

## Demo Analysis

```bash
python scripts/demo_analysis.py
```

## Citation

> Bishop, Hugh. (1997). *Solving the Needs of Integrated Contact Centers with Hewlett-Packard Smart Contact*. Aberdeen Group.
> Archived dataset DOI: [pending Zenodo deposit]
> Source URL: https://web.archive.org/web/19981205232413/http://www.aberdeen.com:80/research/abstract/97100193.htm
> Archival Ingest: v13 | Processed: 2026-03-15

## Methodology

Vendor profile abstract. Aberdeen analyst Hugh Bishop assesses HP's Smart Contact integrated contact center solution against the market requirement for comprehensive customer interaction infrastructure. The study uses expert opinion, industry analysis, and competitive profiling to position HP in the emerging contact center market. No quantitative benchmarks are presented.
