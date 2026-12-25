# OLTP Market Transaction Processing Needs: A Vertical Market Analysis for Encore Computer

**Study ID:** `1988-encore-oltp-market-tps-needs-deee45`  
**Author:** Peter S. Kastner / Aberdeen Group  
**Date:** 1988-01-01  
**Type:** market-study  
**Domain:** OLTP-transaction-processing  
**Methodology:** industry-analysis,vertical-market-research,expert-opinion,benchmarking  
**Source File:** 1988 Encore OLTP market tps needs.pdf  
**License:** [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)

---

## Abstract

This 1988 Aberdeen Group report for Encore Computer analyzes OLTP market TPS requirements across ten industry verticals and sizes the high-end OLTP market at $1.4B (>25 TPS) and $630M (>100 TPS) in 1989-1990.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | First systematic sizing of high-end OLTP by vertical segment. |
| **Relevance** | medium | Historical baseline; TPS benchmarking framework still applicable. |
| **Prescience** | medium | Correctly identified growth verticals; Encore failed commercially. |

---

## Data Tables Summary

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 12 |
| Technologies | data/technologies.csv | 8 |
| Observations | data/observations.csv | 20 |
| Codes | data/codes.csv | 19 |

---

## Quick Load (Python / pandas)

```python
import pandas as pd
from pathlib import Path

base = Path("1988-encore-oltp-market-tps-needs-deee45")
studies = pd.read_csv(base / "data/studies.csv")
entities = pd.read_csv(base / "data/entities.csv")
technologies = pd.read_csv(base / "data/technologies.csv")
observations = pd.read_csv(base / "data/observations.csv")
codes = pd.read_csv(base / "data/codes.csv")

print(f"Observations: {len(observations)}")
print(observations.groupby("observation_type").size())
```

---

## Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

```
Peter S. Kastner / Aberdeen Group (1988). OLTP Market Transaction Processing Needs: A Vertical Market Analysis for Encore Computer.
Archival dataset processed under Archival Ingest Skill v13.
License: CC-BY-4.0. DOI: [pending Zenodo deposit]
Source: 1988 Encore OLTP market tps needs.pdf
```

---

## Methodology

industry-analysis, vertical-market-research, expert-opinion, benchmarking

---

*Processed by Archival Ingest Skill v13 on 2026-03-15*
