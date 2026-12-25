# Performance Breakthroughs: The Benchmarking Fanatics Are Still at It

**Aberdeen Group Perspective | October 2002**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2002-performance-breakthroughs-the-benchmarking-fanatic-6d41fa |
| Author(s) | Robert Dorin |
| Date | 2002-10-01 |
| Type | market-study |
| Domain | server-benchmarking |
| Methodology | benchmarking |
| License | CC-BY-4.0 |
| Importance | medium |
| Relevance | low |
| Prescience | medium |

## Abstract

Several key SAP and TPC benchmarks released in summer 2002 represent high-end server performance breakthroughs for HP, IBM, and Intel (via NEC). Despite a current hardware sales slump, major server suppliers are preparing for a market share battle expected to resume when IT buyers re-engage. The study covers Itanium 2, HP Superdome, IBM, NEC, DB2, SAP, TPC-C and TPC-H results.

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| data/studies.csv | 1 | Study-level metadata with assessments |
| data/entities.csv | 6 | Organizations: HP, IBM, Intel, NEC, SAP, Aberdeen |
| data/technologies.csv | 6 | Technologies: Itanium 2, Superdome, DB2, SAP R/3, TPC-C, TPC-H |
| data/observations.csv | 13 | Benchmark results, predictions, and verified outcomes |
| data/codes.csv | 18 | Controlled vocabulary |

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
entities = pd.read_csv(os.path.join(base, 'data/entities.csv'))
technologies = pd.read_csv(os.path.join(base, 'data/technologies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))
codes = pd.read_csv(os.path.join(base, 'data/codes.csv'))

print(f"Study: {studies['title'].iloc[0]}")
# Check which technologies became obsolete
techs_obsolete = technologies[technologies['lifecycle_current'] == 'obsolete']
print(f"Technologies now obsolete: {len(techs_obsolete)}")
print(techs_obsolete[['tech_name', 'lifecycle_at_study', 'lifecycle_current']])
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Methodology

This Perspective is an abstract/summary of a full Aberdeen report on high-end server benchmarking. The study uses summer 2002 SAP and TPC benchmark results as a proxy for vendor market positioning during the IT spending slump.

## Citation

> Dorin, R. (2002, October). *Performance Breakthroughs: The Benchmarking Fanatics Are Still at It*. Aberdeen Group Perspective. Archived: https://web.archive.org/web/20030214132133/http://www.aberdeen.com:80/ab_abstracts/2002/10/10020007.htm
>
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0 — https://creativecommons.org/licenses/by/4.0/
