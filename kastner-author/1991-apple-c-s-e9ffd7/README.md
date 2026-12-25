# Front-Ends and Apple Computer in the 1990s

**Study ID:** `1991-apple-c-s-e9ffd7`  
**Author:** Peter S. Kastner / Aberdeen Group  
**Date:** 1991-01-09  
**Type:** consulting-report  
**Domain:** client-server-computing,enterprise-PC-strategy  
**Methodology:** user-interviews,expert-opinion,market-sizing,competitive-analysis  
**Source File:** 1991 Apple C-S.pdf  
**License:** [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)

---

## Abstract

This January 1991 Aberdeen Group report for Apple Computer USA surveys eleven major mainframe sites on frontware and client-server computing, finding >80% MIS commitment to IBM PC, frontware market under $50M (1990), and recommending Apple pursue aggressive direct enterprise marketing with combined frontware/client-server messaging.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Rare primary-source verbatim enterprise MIS interviews at Fortune 500 sites including Merrill Lynch, Delta, USAA, and Prudential-Bache. |
| **Relevance** | high | Apple enterprise competitive dynamics and polarized buyer pattern documented in 1991 remain structurally relevant in 2026. |
| **Prescience** | high | Accurately predicted client-server maturity mid-1990s, Windows dominance, and Apple's sub-15% enterprise market share. |

---

## Data Tables Summary

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 20 |
| Technologies | data/technologies.csv | 15 |
| Observations | data/observations.csv | 25 |
| Codes | data/codes.csv | 19 |

---

## Quick Load (Python / pandas)

```python
import pandas as pd
from pathlib import Path

base = Path("1991-apple-c-s-e9ffd7")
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
Peter S. Kastner / Aberdeen Group (1991). Front-Ends and Apple Computer in the 1990s.
Archival dataset processed under Archival Ingest Skill v13.
License: CC-BY-4.0. DOI: [pending Zenodo deposit]
Source: 1991 Apple C-S.pdf
```

---

## Methodology

user-interviews, expert-opinion, market-sizing, competitive-analysis

---

*Processed by Archival Ingest Skill v13 on 2026-03-15*
