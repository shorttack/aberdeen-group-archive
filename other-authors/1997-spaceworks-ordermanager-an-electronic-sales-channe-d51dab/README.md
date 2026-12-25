# SpaceWorks OrderManager: An Electronic Sales Channel for Wholesale Distributors

**Aberdeen Group Archival Dataset**

| Field | Value |
|-------|-------|
| Author | David Alschuler (Aberdeen Group) |
| Date | 1997 |
| Type | market-study |
| Domain | B2B-electronic-commerce |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Study ID | `spaceworks-ordermanager-d51dab` |
| Word Count | ~165 (abstract) |

## Abstract

Aberdeen Group profiles SpaceWorks OrderManager, an Internet-enabled B2B electronic commerce platform targeting wholesale distributors in computer products, food and beverage, pharmaceutical, and industrial supplies sectors. The product provided real-time transaction processing between a web-based sales channel and legacy systems, with positioning for hosted Commerce Service Provider (CSP) environments.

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
| `data/entities.csv` | 3 | SpaceWorks, Aberdeen Group, Merisel Inc. |
| `data/technologies.csv` | 4 | OrderManager, B2B platform, EDI, web commerce server |
| `data/observations.csv` | 10 | Strategy classifications, tech assessments, predictions, verified outcomes |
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

> Alschuler, David. (1997). *SpaceWorks OrderManager: An Electronic Sales Channel for Wholesale Distributors*. Aberdeen Group.
> Archived dataset DOI: [pending Zenodo deposit]
> Source URL: https://web.archive.org/web/19981201045502/http://www.aberdeen.com:80/research/abstract/97100191.htm
> Archival Ingest: v13 | Processed: 2026-03-15

## Methodology

Vendor profile abstract. Aberdeen analyst David Alschuler profiles SpaceWorks OrderManager's product capabilities, target verticals, and deployment model using expert opinion and industry analysis. No quantitative benchmarks presented; product positioning is qualitative.

## Historical Note

SpaceWorks (founded 1993) ceased operations in May 2001 after a fifth round of financing failed to close. The company released Version 6.2 of its Web BusinessManager Suite the month before closing. Source: [Computerworld, May 9, 2001](https://www.computerworld.com/article/1417638/e-commerce-software-maker-spaceworks-folds.html).
