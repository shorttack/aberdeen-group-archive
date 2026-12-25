# Winning the Enterprise: Pocket PC Will Be the Pervasive Handheld Platform by 2005

**Aberdeen Group Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 2001-winning-the-enterprise-pocket-pc-will-he-pervasive-7686b2 |
| **Author** | Isaac Ro; David Wright; Christopher Fletcher |
| **Date** | September 2001 |
| **Type** | Market Study (InSight) |
| **Domain** | Mobile Computing / Enterprise Handheld |
| **License** | CC-BY-4.0 |
| **Source** | Aberdeen Group |
| **Wayback URL** | https://web.archive.org/web/20021017192552/http://www.aberdeen.com:80/ab_abstracts/2001/09/09010011.htm |

---

## Abstract

In September 2001, Aberdeen Group analyzed enterprise PDA adoption trends and made the definitive prediction that Pocket PC would eclipse Palm OS as the leading handheld platform by 2005. The study argues that enterprise adoption rates — not consumer market share — would drive the outcome, and that Pocket PC's Microsoft heritage gave it a structural enterprise advantage. This prediction proved incorrect: the iPhone launched in 2007 made both platforms irrelevant.

---

## Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | One of the most cited early-2000s technology predictions; its failure is historically significant. |
| **Relevance** | medium | Methodologically instructive cautionary case study in platform disruption blindness. |
| **Prescience** | **low** | The iPhone (2007) disrupted the entire handheld category before the 2005 target; neither Pocket PC nor Palm OS won. |

> **Note:** This study is a canonical example of accurate near-term analysis (enterprise vs consumer adoption) combined with catastrophic failure to anticipate disruptive innovation. Pocket PC did show higher enterprise adoption rates than Palm OS in 2001-2004, but the iPhone's 2007 launch made both platforms obsolete.

---

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with ratings |
| `data/entities.csv` | 5 | Palm, Microsoft, Compaq, Apple, Aberdeen |
| `data/technologies.csv` | 5 | Pocket PC, Palm OS, Windows CE, iOS, Android |
| `data/observations.csv` | 12 | Structured analytical observations |
| `data/codes.csv` | 18 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd

base = "path/to/2001-winning-the-enterprise-pocket-pc-will-he-pervasive-7686b2"
observations = pd.read_csv(f"{base}/data/observations.csv")

# Prediction vs actual
preds = observations[observations.observation_type == "viability-prediction"]
actuals = observations[observations.observation_type == "actual-outcome"]
print("PREDICTIONS:")
print(preds[["metric_name","metric_value","confidence"]])
print("\nACTUAL OUTCOMES:")
print(actuals[["metric_name","metric_value","confidence"]])
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Ro, Isaac; Wright, David; Fletcher, Christopher. *Winning the Enterprise: Pocket PC Will Be the Pervasive Handheld Platform by 2005*. Aberdeen Group InSight, September 2001. Archived: https://web.archive.org/web/20021017192552/http://www.aberdeen.com:80/ab_abstracts/2001/09/09010011.htm. Re-packaged under CC-BY-4.0 by the Aberdeen Group Archive project, 2026. DOI: [pending]
