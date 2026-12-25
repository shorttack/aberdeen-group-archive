# PDAs in the Enterprise: Analyzing Supplier Viability

**Aberdeen Group Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 2001-pdas-in-the-enterprise-analyzing-supplier-viabilit-b2c1d0 |
| **Author** | Isaac Ro; David Wright; Christopher Fletcher |
| **Date** | September 2001 |
| **Type** | Market Study (InSight) |
| **Domain** | Mobile Computing |
| **License** | CC-BY-4.0 |
| **Source** | Aberdeen Group |
| **Wayback URL** | https://web.archive.org/web/20021003110621/http://www.aberdeen.com:80/ab_abstracts/2001/09/09010010.htm |

---

## Abstract

In September 2001, Aberdeen Group evaluated leading PDA vendors using its Market Positioning Pyramid (MPP) framework to assess both product quality and supplier viability. The study argues that brand awareness and market share alone do not determine PDA market leadership. The analysis covers Palm, Microsoft/Pocket PC, Compaq, Handspring, HP, Symbol Technologies, Sony, Toshiba, Casio, Sharp, NEC, Psion, and emerging players.

---

## Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Provided a rigorous multi-vendor viability framework at a time when enterprises faced real risk from supplier consolidation. |
| **Relevance** | medium | MPP framework methodology transfers to modern platform evaluation; specific vendor rankings are historical. |
| **Prescience** | low | iPhone 2007 disrupted the entire PDA category before any vendor could achieve the predicted enterprise dominance. |

---

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with ratings |
| `data/entities.csv` | 16 | Organizations mentioned in the study |
| `data/technologies.csv` | 5 | Technologies and platforms assessed |
| `data/observations.csv` | 17 | Structured analytical observations |
| `data/codes.csv` | 18 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd

base = "path/to/2001-pdas-in-the-enterprise-analyzing-supplier-viabilit-b2c1d0"
studies = pd.read_csv(f"{base}/data/studies.csv")
entities = pd.read_csv(f"{base}/data/entities.csv")
technologies = pd.read_csv(f"{base}/data/technologies.csv")
observations = pd.read_csv(f"{base}/data/observations.csv")
codes = pd.read_csv(f"{base}/data/codes.csv")

print(observations.groupby("observation_type").size())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Ro, Isaac; Wright, David; Fletcher, Christopher. *PDAs in the Enterprise: Analyzing Supplier Viability*. Aberdeen Group InSight, September 2001. Archived: https://web.archive.org/web/20021003110621/http://www.aberdeen.com:80/ab_abstracts/2001/09/09010010.htm. Re-packaged under CC-BY-4.0 by the Aberdeen Group Archive project, 2026. DOI: [pending]
