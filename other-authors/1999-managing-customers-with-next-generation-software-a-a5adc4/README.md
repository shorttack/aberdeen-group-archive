# Managing Customers with Next-Generation Software Applications: 1999 Edition

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 1999-managing-customers-with-next-generation-software-a-a5adc4 |
| **Author** | Aberdeen Group |
| **Date** | September 1999 |
| **Type** | market-study |
| **Domain** | CRM-software |
| **Methodology** | industry-analysis, competitive-profiling, market-data, expert-opinion |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Importance** | high |
| **Relevance** | medium |
| **Prescience** | high |

## Abstract

This fifth-annual Aberdeen Group study surveys the CRM software market in 1999, providing market size and growth forecasts through 2002, detailed segment analysis (sales force automation, marketing automation, customer service, field service, help desk), and profiles of over 60 vendors. The report identifies the convergence of CRM with e-business as the dominant industry force, forecasts continued consolidation at the enterprise tier, and highlights the ASP delivery model and mid-market growth as key opportunities. Aberdeen positioned Siebel Systems as the dominant enterprise CRM vendor while warning that web-architected startups would challenge client-server incumbents.

## Data Tables Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study-level metadata with importance/relevance/prescience ratings |
| entities.csv | 24 | Companies and organizations referenced in the study |
| technologies.csv | 9 | Technologies analyzed including lifecycle assessments |
| observations.csv | 30 | Extracted factual claims, predictions, and outcomes |
| codes.csv | 19 | Controlled vocabulary for observation types and methodology codes |

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(base, 'data')

studies = pd.read_csv(os.path.join(data_dir, 'studies.csv'))
entities = pd.read_csv(os.path.join(data_dir, 'entities.csv'))
technologies = pd.read_csv(os.path.join(data_dir, 'technologies.csv'))
observations = pd.read_csv(os.path.join(data_dir, 'observations.csv'))
codes = pd.read_csv(os.path.join(data_dir, 'codes.csv'))

# Show predictions vs outcomes
preds = observations[observations['observation_type'] == 'viability-prediction']
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(f"Predictions: {len(preds)}, Verified outcomes: {len(outcomes)}")
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Methodology Summary

Aberdeen Group's CRM research combined quantitative market sizing (ISV revenue surveys), competitive profiling (60+ vendor assessments), and expert editorial analysis. The 1999 edition introduced the Internet Applications Architecture (IAA) framework and was the first Aberdeen CRM report to seriously analyze the ASP delivery model.

## Citation

> Aberdeen Group. (1999, September). *Managing Customers with Next-Generation Software Applications: 1999 Edition*. Aberdeen Group, Inc., Boston, MA. Archived as: 1999-managing-customers-with-next-generation-software-a-a5adc4. License: CC-BY-4.0. DOI: [pending Zenodo assignment].
