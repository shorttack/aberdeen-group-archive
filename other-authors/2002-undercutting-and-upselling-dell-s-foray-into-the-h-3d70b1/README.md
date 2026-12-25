# Undercutting and Upselling: Dell's Foray into the Handheld Market

**Aberdeen Group Archive — Frictionless Data Package v13**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2002-undercutting-and-upselling-dell-s-foray-into-the-h-3d70b1 |
| Title | Undercutting and Upselling: Dell's Foray into the Handheld Market |
| Author | Isaac Ro, Peter Kastner |
| Date | August 2002 |
| Type | market-study |
| Domain | handheld-computing |
| Methodology | industry-analysis, competitive-profiling, expert-opinion |
| License | CC-BY-4.0 |
| Importance | medium |
| Relevance | low |
| Prescience | medium |

## Abstract

This InSight profiles Dell Computer Corp.'s anticipated entry into the PDA market with a competitively priced Pocket PC device and analyzes the likely winners and losers in the enterprise handheld segment. The study examines Dell's probable pricing strategy, business model, and competitive implications for incumbent vendors including Palm, Handspring, and Sony.

## Data Tables Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study-level metadata with assessment ratings |
| entities.csv | 6 | Named organizations referenced in the study |
| technologies.csv | 5 | Technologies evaluated or mentioned |
| observations.csv | 17 | Structured analytical observations with outcomes |
| codes.csv | 18 | Controlled vocabulary definitions |

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
entities = pd.read_csv(os.path.join(base, 'data/entities.csv'))
technologies = pd.read_csv(os.path.join(base, 'data/technologies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))
codes = pd.read_csv(os.path.join(base, 'data/codes.csv'))

# Show prediction accuracy
predictions = observations[observations['observation_type'] == 'viability-prediction']
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(f"Predictions: {len(predictions)}, Verified outcomes: {len(outcomes)}")
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Citation

> Ro, I. & Kastner, P.S. (2002). *Undercutting and Upselling: Dell's Foray into the Handheld Market*. Aberdeen Group InSight, August 2002.
> Archived: https://web.archive.org/web/20021003104352/http://www.aberdeen.com:80/ab_abstracts/2002/08/08020006.htm
> Dataset DOI: [pending Zenodo registration]
> License: CC-BY-4.0 https://creativecommons.org/licenses/by/4.0/

## Methodology Summary

This Aberdeen InSight employed competitive profiling and industry analysis to evaluate Dell's likely PDA market entry strategy, predict its device specifications, pricing model, and impact on incumbent vendors Palm, Handspring, and Sony. The study relied on expert opinion and industry pattern analysis rather than primary survey data.
