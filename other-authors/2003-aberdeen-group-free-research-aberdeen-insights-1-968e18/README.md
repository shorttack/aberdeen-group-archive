# Aberdeen Group Free Research: Aberdeen InSights Catalog (2001-2003)

Aberdeen Group Archive — Frictionless Data Package v13

## Study Metadata

| Field | Value |
|-------|-------|
| study_id | `2003-aberdeen-group-free-research-aberdeen-insights-1-968e18` |
| author | Aberdeen Group (Multiple Authors) |
| date | 2003-02-10 |
| type | publication-catalog |
| subject_domain | enterprise-IT, CRM, storage, wireless, supply-chain, Linux, semiconductors |
| methodology | industry-analysis, expert-opinion, competitive-profiling |
| license | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| importance | high |
| relevance | medium |
| prescience | medium |

## Abstract

This publication catalog from Aberdeen Group's free research portal lists approximately 100 Aberdeen InSight briefs published between February 2001 and February 2003, spanning domains including CRM, storage management, wireless technologies, Linux/open source, enterprise applications, supply chain, semiconductors, and IT spending forecasting. Each entry provides the InSight title, publication date, subject domain, author(s), and a brief abstract, collectively representing Aberdeen's research output across that two-year period.

## Data Tables

| Table | File | Rows |
|-------|------|------|
| studies | data/studies.csv | 1 |
| entities | data/entities.csv | 20 |
| technologies | data/technologies.csv | 15 |
| observations | data/observations.csv | 38 |
| codes | data/codes.csv | 23 |

**Observation types:** actual-outcome: 11, expert-opinion: 9, market-data: 7, strategy-classification: 3, technology-assessment: 5, viability-prediction: 3

## Load with Python

```python
import pandas as pd, pathlib

pkg = pathlib.Path(__file__).parent
studies      = pd.read_csv(pkg / "data/studies.csv")
entities     = pd.read_csv(pkg / "data/entities.csv")
technologies = pd.read_csv(pkg / "data/technologies.csv")
observations = pd.read_csv(pkg / "data/observations.csv")
codes        = pd.read_csv(pkg / "data/codes.csv")

print(f"Observations: {len(observations)}")
print(observations.groupby('observation_type').size())
```

## Frictionless Validation

```bash
pip install frictionless
frictionless validate datapackage.json
```

## Citation

> Aberdeen Group (Multiple Authors) (2003). *Aberdeen Group Free Research: Aberdeen InSights Catalog (2001-2003)*. Aberdeen Group.
> Archived: https://web.archive.org/web/20030210103123/http://www.aberdeen.com:80/ab_company/freeresearch/insights.htm
> Repackaged: Aberdeen Group Archive, CC-BY-4.0. https://creativecommons.org/licenses/by/4.0/
> DOI: [PENDING — assign via Zenodo]

## Assessment Rationale

- **Importance (high):** Provides a comprehensive contemporaneous index of Aberdeen Group's analytical output from 2001-2003, documenting institutional research priorities, author specializations, and coverage domains at a critical juncture in enterprise IT (post-dot-com, pre-cloud).
- **Relevance (medium):** Valuable as a historical map of IT analyst concerns circa 2001-2003; specific technology assessments (802.11, 3G, ASPs) are dated but the catalog structure and domain taxonomy remain useful for researchers tracing the evolution of IT analysis.
- **Prescience (medium):** Several InSights made prescient calls: Linux server dominance (proven correct), WiFi shakeout (correct), CRM ROI evidence emerging (correct), and ASP viability concerns (broadly correct). Mixed results on 3G rollout timelines and Pocket PC vs Palm OS predictions.
