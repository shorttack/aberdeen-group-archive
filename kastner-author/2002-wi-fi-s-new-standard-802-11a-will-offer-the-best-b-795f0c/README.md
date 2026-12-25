# Wi-Fi's New Standard: 802.11a Will Offer the Best Bandwidth for the Buck

**Aberdeen Group Archive — Frictionless Data Package v13**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2002-wi-fi-s-new-standard-802-11a-will-offer-the-best-b-795f0c |
| Title | Wi-Fi's New Standard: 802.11a Will Offer the Best Bandwidth for the Buck |
| Author | Isaac Ro, Peter Kastner |
| Date | January 2002 |
| Type | market-study |
| Domain | wireless-networking |
| Methodology | industry-analysis, technology-assessment, competitive-profiling, expert-opinion |
| License | CC-BY-4.0 |
| Importance | medium |
| Relevance | low |
| Prescience | low |

## Abstract

This InSight advises consumers on the emerging 802.11a Wi-Fi standard as a compelling alternative to 802.11b for wireless home networking, outlining 802.11a's higher bandwidth and cost-performance advantages. The study helps consumers plan for 802.11a adoption and identifies an opportunity for hardware vendors to deliver tomorrow's standard today.

**Historical note:** This study is a notable case of incorrect prescience in the Aberdeen archive. The market chose backward-compatible 802.11g over the bandwidth-superior but incompatible 802.11a. By June 2003, 802.11g was ratified and dominated consumer Wi-Fi sales.

## Data Tables Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study-level metadata with assessment ratings |
| entities.csv | 3 | Named organizations referenced in the study |
| technologies.csv | 5 | Technologies evaluated or mentioned |
| observations.csv | 13 | Structured analytical observations with outcomes |
| codes.csv | 19 | Controlled vocabulary definitions |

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

# Show technology lifecycle transitions
print(technologies[['tech_name', 'lifecycle_at_study', 'lifecycle_current']].to_string())

# Compare predictions vs outcomes
predictions = observations[observations['observation_type'] == 'viability-prediction']
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(f"\nPredictions: {len(predictions)}, Outcomes: {len(outcomes)}")
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Citation

> Ro, I. & Kastner, P.S. (2002). *Wi-Fi's New Standard: 802.11a Will Offer the Best Bandwidth for the Buck*. Aberdeen Group InSight, January 2002.
> Archived: https://web.archive.org/web/20021215194058/http://www.aberdeen.com:80/ab_abstracts/2002/01/01020004.htm
> Dataset DOI: [pending Zenodo registration]
> License: CC-BY-4.0 https://creativecommons.org/licenses/by/4.0/

## Methodology Summary

This Aberdeen InSight employed technology assessment and industry analysis to advise consumers on the 802.11a vs. 802.11b standards choice in early 2002. The study correctly analyzed 802.11a's technical superiority but failed to account for the market power of backward compatibility — which drove the eventual 802.11g victory.
