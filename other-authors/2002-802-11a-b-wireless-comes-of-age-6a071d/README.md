# 802.11a,b Wireless Comes of Age

**Aberdeen Group Archive | Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2002-802-11a-b-wireless-comes-of-age-6a071d` |
| Author | Russ Craig |
| Date | 2002-10-04 |
| Type | market-study |
| Domain | wireless-networking |
| Methodology | industry-analysis, competitive-profiling, expert-opinion |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source | [Wayback Machine](https://web.archive.org/web/20021201095525/http://www.aberdeen.com:80/ab_abstracts/2002/10/10020008.htm) |

---

## Abstract

This Aberdeen InSight, published October 2002, assesses the 802.11a,b wireless chipset market following Atheros Communications' launch of its dual-band AR5001X chip set, which positioned the company as the leading vendor. The piece predicts competitive shakeout, warning that many vendors would not survive in the market a year from the publication date.

---

## Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **high** | Published at the inflection point when 802.11 Wi-Fi was transitioning from niche to mainstream; Atheros's dual-band chipset directly catalyzed the consumer Wi-Fi boom and Aberdeen's call was timely and market-shaping. |
| **Relevance** | **medium** | The competitive-shakeout framework remains instructive for analysts studying semiconductor market consolidation, though specific chips and vendors are now historical; Wi-Fi itself is ubiquitous. |
| **Prescience** | **high** | The prediction that many vendors would exit the market proved accurate: Intersil sold its WLAN unit to GlobespanVirata in 2003, and the market consolidated around a handful of survivors led by Atheros (acquired by Qualcomm 2011). |

---

## Data Tables

| Table | Rows | Description |
|-------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with assessments |
| `data/entities.csv` | 4 | Organizations and persons referenced |
| `data/technologies.csv` | 3 | Technologies assessed |
| `data/observations.csv` | 12 | Analytical observations and predictions |
| `data/codes.csv` | 25 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd
from pathlib import Path

base = Path("2002-802-11a-b-wireless-comes-of-age-6a071d")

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

> Russ Craig. *802.11a,b Wireless Comes of Age*. Aberdeen Group, 2002-10.
> Archived: https://web.archive.org/web/20021201095525/http://www.aberdeen.com:80/ab_abstracts/2002/10/10020008.htm
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0

---

## Methodology

industry-analysis, competitive-profiling, expert-opinion

*This dataset was produced by the Aberdeen Group Archive project using the Archival Ingest Skill v13.*
