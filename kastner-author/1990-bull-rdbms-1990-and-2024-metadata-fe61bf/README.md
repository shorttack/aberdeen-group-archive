# Ingres/Sybase Customer Satisfaction Survey for Bull Corporate Strategy & Marketing

**Study ID:** `1990-bull-rdbms-1990-and-2024-metadata-fe61bf`  
**Author:** Peter S. Kastner / Aberdeen Group  
**Date:** 1990-03-28  
**Type:** survey-report  
**Domain:** RDBMS-customer-satisfaction  
**Methodology:** user-interviews,comparative-analysis,expert-opinion,industry-analysis  
**Source File:** 1990 Bull RDBMS 1990 and 2024 Metadata.pdf  
**License:** [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)

---

## Abstract

This March 1990 Aberdeen Group survey for Bull Corporate Strategy & Marketing evaluates ten leading-edge Ingres and Sybase users, finding Ingres substantially more satisfactory and recommending Ingres 6.3 plus an Application Implementation Business Center for Bull.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Rare primary-source survey during critical 1990 RDBMS competitive period. |
| **Relevance** | medium | Historical baseline for RDBMS competitive dynamics before Oracle dominance. |
| **Prescience** | high | Correctly identified Sybase platform limits and Oracle OLTP weakness; Sybase acquired by SAP 2010. |

---

## Data Tables Summary

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 15 |
| Technologies | data/technologies.csv | 8 |
| Observations | data/observations.csv | 20 |
| Codes | data/codes.csv | 19 |

---

## Quick Load (Python / pandas)

```python
import pandas as pd
from pathlib import Path

base = Path("1990-bull-rdbms-1990-and-2024-metadata-fe61bf")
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
Peter S. Kastner / Aberdeen Group (1990). Ingres/Sybase Customer Satisfaction Survey for Bull Corporate Strategy & Marketing.
Archival dataset processed under Archival Ingest Skill v13.
License: CC-BY-4.0. DOI: [pending Zenodo deposit]
Source: 1990 Bull RDBMS 1990 and 2024 Metadata.pdf
```

---

## Methodology

user-interviews, comparative-analysis, expert-opinion, industry-analysis

---

*Processed by Archival Ingest Skill v13 on 2026-03-15*
