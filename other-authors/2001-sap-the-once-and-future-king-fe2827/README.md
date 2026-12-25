# SAP: The Once and Future King

**Aberdeen Group Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 2001-sap-the-once-and-future-king-fe2827 |
| **Author** | David Alschuler; Bill Brandel; Chris Fletcher; Tim Minahan |
| **Date** | July 2001 |
| **Type** | Market Study (InSight) |
| **Domain** | Enterprise Software (ERP) |
| **License** | CC-BY-4.0 |
| **Source** | Aberdeen Group |
| **Wayback URL** | https://web.archive.org/web/20021003104908/http://www.aberdeen.com:80/ab_abstracts/2001/07/07010001.htm |

---

## Abstract

Based on observations at SAP's 2001 SAPPHIRE conference in Orlando, this Aberdeen InSight argues that SAP's three-year transformation effort has yielded a mature and genuinely integrated product family. The study contends that SAP's mySAP.com suite — including Portals, CRM, and Exchanges — has moved from immaturity to market leadership, and predicts that SAP will retain ERP hegemony against narrower competitors.

---

## Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Captured SAP at a critical inflection point between defensive uncertainty and confident ERP leadership. |
| **Relevance** | high | SAP remains dominant ERP vendor in 2026; integrated suite vs. point-solution analysis still applies. |
| **Prescience** | high | SAP did retain hegemony; component applications competed effectively; S/4HANA validates the prediction. |

---

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with ratings |
| `data/entities.csv` | 8 | Organizations mentioned in the study |
| `data/technologies.csv` | 7 | SAP suite components and competitors assessed |
| `data/observations.csv` | 15 | Structured analytical observations |
| `data/codes.csv` | 18 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd

base = "path/to/2001-sap-the-once-and-future-king-fe2827"
studies = pd.read_csv(f"{base}/data/studies.csv")
entities = pd.read_csv(f"{base}/data/entities.csv")
technologies = pd.read_csv(f"{base}/data/technologies.csv")
observations = pd.read_csv(f"{base}/data/observations.csv")
codes = pd.read_csv(f"{base}/data/codes.csv")

# Show prediction vs actual outcome pairs
preds = observations[observations.observation_type == "viability-prediction"]
actuals = observations[observations.observation_type == "actual-outcome"]
print(preds[["metric_name","metric_value"]])
print(actuals[["metric_name","metric_value"]])
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Alschuler, David; Brandel, Bill; Fletcher, Chris; Minahan, Tim. *SAP: The Once and Future King*. Aberdeen Group InSight, July 2001. Archived: https://web.archive.org/web/20021003104908/http://www.aberdeen.com:80/ab_abstracts/2001/07/07010001.htm. Re-packaged under CC-BY-4.0 by the Aberdeen Group Archive project, 2026. DOI: [pending]
