# NCR: Bringing Highly-Available NT to Transaction-Intensive Production Environments

**Aberdeen Group (James Gruener) | October 1997 | Vendor Profile Abstract**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `ncr-bringing-highly-available-nt-ecb055` |
| Author | Aberdeen Group (James Gruener) |
| Date | October 1997 |
| Type | Vendor Profile (Abstract) |
| Domain | Enterprise Server Platforms |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source Archive | [Wayback Machine](https://web.archive.org/web/19981205105514/http://www.aberdeen.com:80/research/abstract/97100189.htm) |
| Word Count | 252 (abstract only; full profile was a paid publication) |

---

## Abstract

This Aberdeen Group vendor profile abstract documents findings from in-depth interviews with IS managers comparing NCR's NT server platform against Compaq, Hewlett-Packard, and IBM. Aberdeen concludes NCR's NT products are distinguishable in processing power, applications focus, and service/support availability, recommending evaluation for High Availability Transaction Processing (HATP) needs.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **low** | Routine vendor-sponsored profile abstract; 252-word summary endorsement rather than original research or framework. |
| **Relevance** | **low** | NT server competitive landscape (NCR vs. Compaq vs. HP vs. IBM) entirely obsolete. Historical archival interest only. |
| **Prescience** | **not-applicable** | No explicit forward-looking predictions with measurable timeframes in this abstract. |

---

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| studies | `data/studies.csv` | 1 | Study metadata with ratings |
| entities | `data/entities.csv` | 7 | Organizations (NCR, Compaq, HP, IBM, Aberdeen, Gruener, Microsoft) |
| technologies | `data/technologies.csv` | 5 | NT server platforms from four vendors |
| observations | `data/observations.csv` | 10 | Factual claims and verified outcomes |
| codes | `data/codes.csv` | 24 | Controlled vocabulary |

*Note: 10 observations reflects the full extractable content from this 252-word abstract.*

---

## Quick Load (Python)

```python
import pandas as pd
from pathlib import Path

base = Path(__file__).parent / "data"
observations = pd.read_csv(base / "observations.csv")
entities = pd.read_csv(base / "entities.csv")
print(f"Entities: {len(entities)}, Observations: {len(observations)}")
print(entities[["entity_name", "status", "successor"]])
```

---

## Validation

```bash
frictionless validate datapackage.json
python scripts/demo_analysis.py
```

---

## Citation

> Aberdeen Group (Gruener, J.). (1997, October). *NCR: Bringing Highly-Available NT to Transaction-Intensive Production Environments* [Abstract]. Aberdeen Group, Inc. Boston, Massachusetts. Archived at https://web.archive.org/web/19981205105514/http://www.aberdeen.com:80/research/abstract/97100189.htm. Accessed via Archive-20 dataset (DOI: [PENDING]).

---

## Files

```
1997-ncr-bringing-highly-available-nt-to-tr-tion-intens-ecb055/
├── README.md
├── datapackage.json
├── data/
│   ├── studies.csv          (1 row)
│   ├── entities.csv         (7 rows)
│   ├── technologies.csv     (5 rows)
│   ├── observations.csv     (10 rows)
│   └── codes.csv            (24 rows)
├── schema/
│   └── schema_org.json
├── source/
│   └── original_text.md
└── scripts/
    └── demo_analysis.py
```
