# IBM AS/400 vs. HP 3000 Marketplace Analysis for Stanley-Vidmar

**Study ID:** `1989-vidmar-as400-hp3000-and-metadata-a32d04`  
**Author:** Peter S. Kastner / Aberdeen Group  
**Date:** 1989-01-01  
**Type:** consulting-report  
**Domain:** midrange-computing-platform-selection  
**Methodology:** benchmarking,competitive-analysis,user-interviews,expert-opinion  
**Source File:** 1989 Vidmar AS400 HP3000 and metadata.pdf  
**License:** [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)

---

## Abstract

This 1989 Aberdeen Group consulting report advises Stanley-Vidmar on HP 3000 vs. IBM AS/400 upgrade path, recommending HP Precision Architecture Model 950 based on normalized DebitCredit benchmark analysis.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | First independent cross-vendor OLTP benchmark comparison for manufacturing user. |
| **Relevance** | medium | Platform selection framework applicable to legacy migration decisions. |
| **Prescience** | high | Correctly predicted AS/400 maturity problems; HP 3000 outlasted AS/400 original product line. |

---

## Data Tables Summary

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 10 |
| Technologies | data/technologies.csv | 10 |
| Observations | data/observations.csv | 20 |
| Codes | data/codes.csv | 19 |

---

## Quick Load (Python / pandas)

```python
import pandas as pd
from pathlib import Path

base = Path("1989-vidmar-as400-hp3000-and-metadata-a32d04")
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
Peter S. Kastner / Aberdeen Group (1989). IBM AS/400 vs. HP 3000 Marketplace Analysis for Stanley-Vidmar.
Archival dataset processed under Archival Ingest Skill v13.
License: CC-BY-4.0. DOI: [pending Zenodo deposit]
Source: 1989 Vidmar AS400 HP3000 and metadata.pdf
```

---

## Methodology

benchmarking, competitive-analysis, user-interviews, expert-opinion

---

*Processed by Archival Ingest Skill v13 on 2026-03-15*
