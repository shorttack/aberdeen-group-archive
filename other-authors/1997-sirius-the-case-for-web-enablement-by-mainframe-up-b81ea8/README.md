# Sirius – The Case For Web Enablement By Mainframe Upgrade

**Aberdeen Group Archival Dataset**

| Field | Value |
|-------|-------|
| Author | Wayne Kernochan (Aberdeen Group) |
| Date | 1997 |
| Type | market-study |
| Domain | mainframe-web-enablement |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Study ID | `sirius-web-enablement-b81ea8` |
| Word Count | ~294 (abstract) |

## Abstract

Aberdeen Group argues that the advent of the Internet paradoxically strengthened the mainframe case: rather than forcing migration or rewrite of business-critical applications, enterprises could web-enable in place using tools like Sirius Software's Janus Web Server. Migration and rewriting were found to be riskier and less scalable than expected, while in-place web enablement offered a cost-effective path. The report recommends senior IS managers reconsider mainframe migration in favor of targeted upgrade strategies.

## Document Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | medium |
| Relevance | medium |
| Prescience | **high** |

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with importance/relevance/prescience ratings |
| `data/entities.csv` | 3 | Organizations: Sirius Software, Aberdeen Group, CCA |
| `data/technologies.csv` | 4 | Janus Web Server, Model 204, IBM Mainframe, HTTP/WWW |
| `data/observations.csv` | 12 | Strategy classifications, technology assessments, expert opinions, predictions, outcomes |
| `data/codes.csv` | 20 | Controlled vocabulary for observation types, methodologies, confidence levels |

## Load Example (Python)

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
entities = pd.read_csv('data/entities.csv')
technologies = pd.read_csv('data/technologies.csv')
observations = pd.read_csv('data/observations.csv')
codes = pd.read_csv('data/codes.csv')

print(studies[['title', 'importance', 'prescience']].to_string())
print(f"\nObservations by type:\n{observations['observation_type'].value_counts()}")
```

## Validation

```bash
frictionless validate datapackage.json
```

## Demo Analysis

```bash
python scripts/demo_analysis.py
```

## Citation

> Kernochan, Wayne. (1997). *Sirius – The Case For Web Enablement By Mainframe Upgrade*. Aberdeen Group.
> Archived dataset DOI: [pending Zenodo deposit]
> Archival Ingest: v13 | Processed: 2026-03-15

## Methodology

This study uses industry analysis and expert opinion to evaluate three mainframe Internet strategies. The analyst
(Wayne Kernochan) assessed the risks and costs of each approach and examined the emerging ecosystem of
mainframe web-enablement tools, specifically Sirius Software's Janus Web Server for Model 204.
