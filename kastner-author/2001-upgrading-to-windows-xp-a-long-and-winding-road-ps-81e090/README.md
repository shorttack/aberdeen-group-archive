# Upgrading to Windows XP: A Long and Winding Road

**Aberdeen Group Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 2001-upgrading-to-windows-xp-a-long-and-winding-road-ps-81e090 |
| **Author** | Peter S. Kastner |
| **Date** | November 2001 |
| **Type** | Market Study (InSight) |
| **Domain** | Desktop Computing / SOHO |
| **License** | CC-BY-4.0 |
| **Source** | Aberdeen Group |
| **Wayback URL** | https://web.archive.org/web/20020916034156/http://aberdeen.com:80/ab_abstracts/2001/11/11010013.htm |

---

## Abstract

Published at the launch of Windows XP in November 2001, this Aberdeen InSight documents Peter Kastner's firsthand experience upgrading PCs to Windows XP. The study concludes that upgrading existing machines is advisable only for skilled technicians, and recommends that most consumers and small businesses obtain Windows XP pre-installed on a new PC at approximately $1,000. The study is notable for evaluating XP's wireless networking support (Agere/ORiNOCO), media capabilities, and SOHO applicability.

---

## Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Independent field-test at Windows XP launch; provided cautious guidance against the $200M Microsoft marketing push. |
| **Relevance** | medium | XP reached EOL April 2014; specific guidance obsolete but field-test methodology for OS upgrades transfers well. |
| **Prescience** | high | New-hardware-first recommendation proved correct; XP peaked at ~76% desktop share on factory-installed PCs. |

---

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with ratings |
| `data/entities.csv` | 10 | Organizations: Microsoft, PC makers, wireless vendors |
| `data/technologies.csv` | 5 | Windows XP, Win2000, WEP, ORiNOCO, Windows Media Player |
| `data/observations.csv` | 12 | Structured analytical observations |
| `data/codes.csv` | 18 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd

base = "path/to/2001-upgrading-to-windows-xp-a-long-and-winding-road-ps-81e090"
observations = pd.read_csv(f"{base}/data/observations.csv")

# Predictions vs outcomes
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

> Kastner, Peter S. *Upgrading to Windows XP: A Long and Winding Road*. Aberdeen Group InSight, November 2001. Archived: https://web.archive.org/web/20020916034156/http://aberdeen.com:80/ab_abstracts/2001/11/11010013.htm. Re-packaged under CC-BY-4.0 by the Aberdeen Group Archive project, 2026. DOI: [pending]
