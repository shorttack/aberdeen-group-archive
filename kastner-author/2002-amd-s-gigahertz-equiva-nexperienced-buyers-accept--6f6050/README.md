# AMD's Gigahertz Equivalency: Inexperienced Buyers Accept Bad Science

**Aberdeen Group Archive | Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2002-amd-s-gigahertz-equiva-nexperienced-buyers-accept--6f6050` |
| Author | Peter S. Kastner |
| Date | 2002-03-01 |
| Type | white-paper |
| Domain | PC-processors |
| Methodology | benchmarking, industry-analysis, competitive-profiling, expert-opinion |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source | [Wayback Machine](https://web.archive.org/web/20030207192353/http://www.aberdeen.com:80/ab_company/hottopics/amd/default.htm) |

---

## Abstract

This Aberdeen White Paper by Peter S. Kastner, published March 2002, critiques AMD's methodology for naming its Athlon XP processors using Gigahertz Equivalency ratings pegged to Intel Pentium 4 clock speeds. Kastner argues the approach is fundamentally flawed: it assumes an unrealistic application usage model, is platform-specific while ignoring memory type differences, is inconsistent between mobile and desktop processors, and improperly uses system-level I/O benchmarks to measure processor-only performance.

---

## Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **high** | Represents an independent, credentialed analyst critique of AMD's marketing methodology at a pivotal competitive moment in the CPU market; Aberdeen's critique contributed to industry debate about benchmark transparency that still resonates in processor marketing. |
| **Relevance** | **high** | The methodological critique of performance rating systems remains directly relevant: benchmark manipulation and misleading performance claims continue to be debated for modern CPUs, GPUs, and AI accelerators. |
| **Prescience** | **high** | Kastner's prediction that the Gigahertz Equivalency methodology was flawed and unsustainable proved correct: AMD abandoned the PR numbering system with the Athlon 64 launch in 2003, and industry benchmarking practices subsequently moved toward workload-specific testing. |

---

## Data Tables

| Table | Rows | Description |
|-------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with assessments |
| `data/entities.csv` | 4 | Organizations and persons referenced |
| `data/technologies.csv` | 3 | Technologies assessed |
| `data/observations.csv` | 13 | Analytical observations and predictions |
| `data/codes.csv` | 25 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd
from pathlib import Path

base = Path("2002-amd-s-gigahertz-equiva-nexperienced-buyers-accept--6f6050")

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

> Peter S. Kastner. *AMD's Gigahertz Equivalency: Inexperienced Buyers Accept Bad Science*. Aberdeen Group, 2002-03.
> Archived: https://web.archive.org/web/20030207192353/http://www.aberdeen.com:80/ab_company/hottopics/amd/default.htm
> Dataset DOI: [pending Zenodo deposit]
> License: CC-BY-4.0

---

## Methodology

benchmarking, industry-analysis, competitive-profiling, expert-opinion

*This dataset was produced by the Aberdeen Group Archive project using the Archival Ingest Skill v13.*
