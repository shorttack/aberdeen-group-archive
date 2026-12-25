# The Dash to Digital Cash: Enabling Internet Commerce Microtransactions

**Aberdeen Group Archive — Frictionless Data Package**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `1999-digitalcash-the-dash-to-digital-cash-enabling-inte-23732b` |
| Author | Aberdeen Group (revised from Worldscape Strategies) |
| Date | 1999-10-01 |
| Type | market-study |
| Domain | digital-payments-and-micropayments |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Importance | **high** |
| Relevance | **high** |
| Prescience | **medium** |

## Abstract

This Aberdeen Group market review and competitive analysis examines the emerging digital cash and micropayment market of October 1999, identifying 21 vendors offering diverse payment approaches — including credit-card aggregation, ISP/telco billing, smart cards, hardware-embedded chips, and electronic wallets. The report provides a SWOT analysis and competitive positioning map, profiles vendors such as CyberGold, eCash Technologies, Qpass, MasterCard/Mondex, Microsoft, and Visa, and predicts that well-funded players with large global installed bases will most likely succeed while underfunded pure-play digital cash vendors will struggle.

## Data Tables Summary

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata and assessments |
| `data/entities.csv` | 23 | Organizations referenced (21 vendors + Aberdeen + Worldscape) |
| `data/technologies.csv` | 11 | Payment technologies and digital cash approaches |
| `data/observations.csv` | 32 | Structured analytical observations |
| `data/codes.csv` | 19 | Controlled vocabulary definitions |

## Load Example (Python)

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))
studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))

# Show prediction vs outcome pairs
predictions = observations[observations['observation_type'] == 'viability-prediction']
actuals = observations[observations['observation_type'] == 'actual-outcome']
print(f"Predictions: {len(predictions)}, Verified outcomes: {len(actuals)}")
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Methodology

Based on competitive analysis of 21 vendors, SWOT analysis framework, market segmentation, and competitive positioning map. Original report by Worldscape Strategies; revised edition by Aberdeen Group (October 1999). Aberdeen's analytical framework covered funding mechanisms, target markets, merchant network challenges, and content distribution models.

## Citation

> Aberdeen Group (1999). *The Dash to Digital Cash: Enabling Internet Commerce Microtransactions*. Original © 1999 Worldscape Strategies. Revised Ed. © 1999 Aberdeen Group, Inc., Boston, Massachusetts. Structured dataset: Aberdeen Group Archive, study ID `1999-digitalcash-the-dash-to-digital-cash-enabling-inte-23732b`. License: CC-BY-4.0.

**DOI:** [PENDING — assign via Zenodo]
