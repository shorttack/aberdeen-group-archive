# Utilities Transformed: The Role of IT in Reshaping the Energy Business, 1998 Edition

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | utilities-transformed-it-696ffb |
| **Author** | Aberdeen Group (Barton Taylor) |
| **Date** | 1998 |
| **Type** | Market Study |
| **Domain** | Energy / Utilities IT |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Source Archive** | [Wayback Machine](https://web.archive.org/web/19991008010359/http://aberdeen.com:80/ab_reports/utilities.htm) |

## Abstract

This 102-page Aberdeen Group report by analyst Barton Taylor examines the role of information technology in the deregulating U.S. utility industry, covering electricity and natural gas markets. The study analyzes IT applications across generation, transmission, distribution, and power marketing segments, with particular focus on OASIS, SCADA/EMS, AMR networks, and the internet as a platform for competitive energy markets. Profiles 19 vendor organizations and predicts that ultimate winners in energy will be companies that leverage IT as a competitive weapon.

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Published at the inception of U.S. electricity deregulation; one of the first comprehensive analyses of IT's role in reshaping competitive energy markets; Aberdeen's OASIS, AMR, and internet-based energy services findings proved prescient. |
| **Relevance** | high | AMR/AMI, SCADA, and internet-based energy services are directly relevant to current grid modernization, energy transition, and smart grid initiatives; the framework of IT-enabled competition in energy remains a live issue in 2026. |
| **Prescience** | high | AMR predicted to evolve into internet-accessible meter data — confirmed as AMI/smart meters by 2020; IT-leveraging companies vs. low-cost producers prediction validated; energy data-only business models Aberdeen described emerged commercially. |

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | `data/studies.csv` | 1 | Study metadata with assessments |
| Entities | `data/entities.csv` | 21 | Organizations mentioned |
| Technologies | `data/technologies.csv` | 11 | Technologies analyzed |
| Observations | `data/observations.csv` | 30 | Extracted analytical claims |
| Codes | `data/codes.csv` | 18 | Controlled vocabulary |

## Load Example (Python)

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')

print(f"Study: {studies.iloc[0]['title']}")
print(f"Prescience: {studies.iloc[0]['prescience']}")
print(observations['observation_type'].value_counts())

# Filter predictions and outcomes
predictions = observations[observations['observation_type'] == 'viability-prediction']
print(f"\nPredictions: {len(predictions)}")
```

## Validation

```bash
frictionless validate datapackage.json
```

## Run Demo Analysis

```bash
python scripts/demo_analysis.py
```

## Citation

```
Taylor, B. / Aberdeen Group. (1998). Utilities Transformed: The Role of IT in Reshaping
the Energy Business, 1998 Edition. Aberdeen Group, One Boston Place, Boston, MA 02108.
Archived: https://web.archive.org/web/19991008010359/http://aberdeen.com:80/ab_reports/utilities.htm
Dataset DOI: [pending Zenodo deposit]
```

## Methodology

Primary field research via interviews with utility IT decision-makers and 19 vendor organizations; industry analysis of deregulating electricity and natural gas markets; competitive profiling of energy software and services vendors; structural analysis of utility industry segments (GENCos, TRANSCos, DISCos, power marketers).
