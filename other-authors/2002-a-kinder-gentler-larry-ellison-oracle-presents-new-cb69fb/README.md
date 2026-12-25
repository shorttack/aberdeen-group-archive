# A Kinder, Gentler Larry Ellison? Oracle Presents New Face to Its User Community

**Aberdeen Group Archive | Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2002-a-kinder-gentler-larry-ellison-oracle-presents-new-cb69fb` |
| Author | Katherine Jones |
| Date | 2002-05-01 |
| Type | market-study |
| Domain | enterprise-software |
| Methodology | industry-analysis, expert-opinion, document-review |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source | [Wayback Machine](https://web.archive.org/web/20030210050340/http://www.aberdeen.com:80/ab_abstracts/2002/05/05020009.htm) |

---

## Abstract

This Aberdeen InSight, published May 2002, reviews the Oracle Apps World conference held in San Diego. The study observes a notable shift in Oracle's posture toward its installed base: fewer new product announcements, heightened emphasis on customer satisfaction, and a strategic focus on migrating customers to the web-based e-Business Suite (Oracle 11i). The piece contextualizes this shift within the stark realities of the post-dot-com enterprise software market.

---

## Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **medium** | Documents Oracle's strategic pivot to installed-base retention at a critical post-dot-com moment; reflects broader ERP industry dynamics that shaped vendor strategies for a decade. |
| **Relevance** | **medium** | Oracle's recurring challenge of migrating customers from legacy versions to newer platforms is perennially relevant; the installed-base monetization strategy described here remains a core SaaS/ERP industry dynamic. |
| **Prescience** | **high** | The prediction that Oracle would focus on installed-base upgrades as its primary revenue opportunity proved correct; Oracle 11i support extended through 2013+ and the company successfully transitioned to cloud ERP (Oracle Fusion) over the subsequent decade. |

---

## Data Tables

| Table | Rows | Description |
|-------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with assessments |
| `data/entities.csv` | 4 | Organizations and persons referenced |
| `data/technologies.csv` | 2 | Technologies assessed |
| `data/observations.csv` | 11 | Analytical observations and predictions |
| `data/codes.csv` | 25 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd
from pathlib import Path

base = Path("2002-a-kinder-gentler-larry-ellison-oracle-presents-new-cb69fb")

studies = pd.read_csv(base / "data/studies.csv")
entities = pd.read_csv(base / "data/entities.csv")
technologies = pd.read_csv(base / "data/technologies.csv")
observations = pd.read_csv(base / "data/observations.csv")
codes = pd.read_csv(base / "data/codes.csv")

# Show predictions vs. outcomes
preds = observations[observations.observation_type == "viability-prediction"]
outcomes = observations[observations.observation_type == "actual-outcome"]
print(f"Predictions: {len(preds)}, Outcomes: {len(outcomes)}")
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Katherine Jones. *A Kinder, Gentler Larry Ellison? Oracle Presents New Face to Its User Community*. Aberdeen Group, 2002-05.
> Archived: https://web.archive.org/web/20030210050340/http://www.aberdeen.com:80/ab_abstracts/2002/05/05020009.htm
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0

---

## Methodology

industry-analysis, expert-opinion, document-review

*This dataset was produced by the Aberdeen Group Archive project using the Archival Ingest Skill v13.*
