# Beyond Windows 8-Way Servers: Why Businesses Are Deploying the Unisys ES7000

**Aberdeen Group Archive | Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2002-beyond-windows-8-way-servers-why-businesses-are-de-6828b2` |
| Author | Peter Kastner |
| Date | 2002-07-01 |
| Type | white-paper |
| Domain | enterprise-servers |
| Methodology | industry-analysis, benchmarking, competitive-profiling, expert-opinion |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source | [Wayback Machine](https://web.archive.org/web/20021016032357/http://www.aberdeen.com:80/ab_abstracts/2002/07/07022561.htm) |

---

## Abstract

This Aberdeen Executive White Paper by Peter Kastner, published July 2002, examines the business case for server re-centralization onto large, reliable systems, with specific focus on the Unisys ES7000 32-way CMP server running Windows 2000 Datacenter Server. The paper argues that proliferating underutilized small servers create management complexity that drives enterprises to consolidate onto fewer, larger machines, and positions the ES7000 as the leading platform for Windows-based consolidation.

---

## Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **medium** | Sponsored white paper promoting Unisys ES7000; valuable as a primary source documenting the server re-centralization thesis and the Windows-on-NUMA architecture era, though the vendor sponsorship limits its independence. |
| **Relevance** | **medium** | The server consolidation and re-centralization thesis directly anticipates cloud computing's economics; the architectural arguments transfer to modern hyperscale and private cloud infrastructure decisions. |
| **Prescience** | **high** | The re-centralization thesis proved highly accurate: x86 server consolidation accelerated through the 2000s and culminated in cloud computing; Unisys ES7000 remained a viable platform through the decade and Unisys continues as an active enterprise IT company. |

---

## Data Tables

| Table | Rows | Description |
|-------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with assessments |
| `data/entities.csv` | 5 | Organizations and persons referenced |
| `data/technologies.csv` | 4 | Technologies assessed |
| `data/observations.csv` | 14 | Analytical observations and predictions |
| `data/codes.csv` | 25 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd
from pathlib import Path

base = Path("2002-beyond-windows-8-way-servers-why-businesses-are-de-6828b2")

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

> Peter Kastner. *Beyond Windows 8-Way Servers: Why Businesses Are Deploying the Unisys ES7000*. Aberdeen Group, 2002-07.
> Archived: https://web.archive.org/web/20021016032357/http://www.aberdeen.com:80/ab_abstracts/2002/07/07022561.htm
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0

---

## Methodology

industry-analysis, benchmarking, competitive-profiling, expert-opinion

*This dataset was produced by the Aberdeen Group Archive project using the Archival Ingest Skill v13.*
