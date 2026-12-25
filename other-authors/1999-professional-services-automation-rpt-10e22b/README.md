# Professional Services Automation: Increasing Efficiencies and Profitability in Professional Services Organizations

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 1999-professional-services-automation-rpt-10e22b |
| **Author** | David Hofferberth |
| **Date** | November 1999 |
| **Type** | market-study |
| **Domain** | professional-services-automation |
| **Methodology** | industry-analysis, competitive-profiling, market-data, expert-opinion |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Importance** | high |
| **Relevance** | medium |
| **Prescience** | high |

## Abstract

This Aberdeen Group report defines and maps the emerging Professional Services Automation (PSA) software market in 1999, providing 14 in-depth vendor profiles, market dynamics analysis, and growth projections through 2003. The study positions PSA as the services-sector equivalent of ERP for manufacturing, projecting significant efficiency improvements for IT, engineering, legal, advertising, and other fee-based services organizations. Key vendors profiled include PeopleSoft, SAP AG, Niku, Changepoint, Evolve Software, and a dozen others.

## Data Tables Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study-level metadata with importance/relevance/prescience ratings |
| entities.csv | 16 | Companies and organizations referenced in the study |
| technologies.csv | 6 | Technologies analyzed including lifecycle assessments |
| observations.csv | 22 | Extracted factual claims, predictions, and outcomes |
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

# Show vendor status summary
print(entities.groupby('status')['entity_name'].count())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Methodology Summary

Aberdeen's PSA study combined competitive profiling of 14 vendors with market sizing analysis and expert editorial from David Hofferberth, Research Director for PSA. The study was structured to serve both buyers (selection guide) and vendors (market positioning) in a nascent market segment.

## Citation

> Hofferberth, D. (1999, November). *Professional Services Automation: Increasing Efficiencies and Profitability in Professional Services Organizations*. Aberdeen Group, Inc., Boston, MA. Archived as: 1999-professional-services-automation-rpt-10e22b. License: CC-BY-4.0. DOI: [pending Zenodo assignment].
