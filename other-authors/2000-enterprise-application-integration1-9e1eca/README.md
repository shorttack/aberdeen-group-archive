# Enterprise Application Integration: Evolving to Meet e-Business Demands

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 2000-enterprise-application-integration1-9e1eca |
| **Author** | Tom Dwyer |
| **Date** | February 2000 |
| **Type** | market-study |
| **Domain** | enterprise-application-integration |
| **Methodology** | industry-analysis, competitive-profiling, market-data |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Importance** | high |
| **Relevance** | medium |
| **Prescience** | high |
| **Source note** | Brief executive summary / promotional page (2,002 chars). Full 203-page report not captured. |

## Abstract

This Aberdeen Group report (Third Edition) examines the Enterprise Application Integration (EAI) market as it evolves to meet e-Business demands in early 2000. The report argues that EAI and e-Commerce are the two most important CIO initiatives in the Global 2000 for 2000, analyzes the convergence of e-Business Integration (eBI) with traditional EAI, and profiles 50 EAI suppliers (up from 19 in the prior edition). The report reviews 1998 predictions for 1999 outcomes and makes new predictions for 2000.

## Data Tables Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study-level metadata with importance/relevance/prescience ratings |
| entities.csv | 9 | Companies and organizations referenced |
| technologies.csv | 5 | Technologies analyzed including lifecycle assessments |
| observations.csv | 10 | Extracted claims and outcomes (limited by brief source text) |
| codes.csv | 19 | Controlled vocabulary |

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(base, 'data')

observations = pd.read_csv(os.path.join(data_dir, 'observations.csv'))
print(observations[['observation_type', 'metric_name', 'metric_value']].to_string())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Citation

> Dwyer, T. (2000, February). *Enterprise Application Integration: Evolving to Meet e-Business Demands* (3rd ed.). Aberdeen Group, Inc., Boston, MA. Archived as: 2000-enterprise-application-integration1-9e1eca. License: CC-BY-4.0. DOI: [pending Zenodo assignment].
