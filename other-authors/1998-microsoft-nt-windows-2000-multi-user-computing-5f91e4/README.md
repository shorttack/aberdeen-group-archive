# Microsoft NT/Windows 2000 Multi-User Computing

**Aberdeen Group Archival Dataset**

| Field | Value |
|-------|-------|
| Author | Aberdeen Group |
| Date | April 1998 (report published April 1999) |
| Type | market-study |
| Domain | thin-client-computing |
| Pages | 90 |
| Original price | $895 |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Archive | https://web.archive.org/web/19991005025733/http://aberdeen.com:80/ab_company/hottopics/win2000multi/win2000multi.htm |

## Abstract

Aberdeen Group's 1998/1999 report examines the emerging market for thin-client/server-centric multi-user architectures built on Microsoft NT and Windows 2000. The report argues that technological improvements in late 1997 and 1998 have made multi-user architectures viable competitive weapons for enterprise IS managers. It surveys IS managers already evaluating NT multi-user computing and profiles vendors supplying components for Windows 2000-based multi-user environments.

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| data/studies.csv | 1 | Study-level metadata with importance/relevance/prescience ratings |
| data/entities.csv | 3 | Organizations referenced (Aberdeen Group, Microsoft, Citrix) |
| data/technologies.csv | 6 | Technologies covered (Windows NT, Win2000, Terminal Services, thin clients) |
| data/observations.csv | 15 | Analytical observations: strategy, predictions, outcomes, assessments |
| data/codes.csv | 18 | Controlled vocabulary for observation types, methodologies, confidence |

## Quick Load (Python)

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
entities = pd.read_csv('data/entities.csv')
technologies = pd.read_csv('data/technologies.csv')
observations = pd.read_csv('data/observations.csv')
codes = pd.read_csv('data/codes.csv')

print(f"Observations: {len(observations)}")
print(observations['observation_type'].value_counts())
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

> Aberdeen Group. (1998). *Microsoft NT/Windows 2000 Multi-User Computing*. Aberdeen Group, Inc., Boston, MA. Archived at https://web.archive.org/web/19991005025733/http://aberdeen.com:80/ab_company/hottopics/win2000multi/win2000multi.htm. Packaged as Frictionless Data Package, Archive-22 Batch 1, 2026. DOI: [pending]

## Methodology

This study used industry analysis, competitive profiling, and field research (surveys of dozens of IS managers evaluating NT multi-user computing). The 90-page full report (not fully preserved in this text extract) profiled specific vendors and provided detailed evaluation matrices.
