# Transitions in Network Integration Services

**Aberdeen Group Archival Dataset**

| Field | Value |
|-------|-------|
| Author | Amy Sachrison, Aberdeen Group |
| Date | 1998 |
| Type | market-study |
| Domain | network-integration-services |
| Original price | $895 |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Archive | https://web.archive.org/web/19981207073617/http://www.aberdeen.com:80/research/reports/nis.htm |

## Abstract

Aberdeen Group analyst Amy Sachrison's report examines the evolving market for Network Integration Services as enterprises transition from private leased-line TDM networks to public packet services (X.25, Frame Relay, ATM). The report provides a PDIM framework, four end-user case studies (AT&T Solutions/Textron, Lucent NetCare/Commercial Financial Services, SSDS/Wake County Schools, BANI/Atlantic City Convention Center), and profiles 21 network integrator vendors.

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| data/studies.csv | 1 | Study-level metadata with importance/relevance/prescience ratings |
| data/entities.csv | 24 | 21 profiled vendors + Aberdeen + Amy Sachrison + 1 case study client |
| data/technologies.csv | 8 | Network protocols and frameworks (Frame Relay, ATM, X.25, TCP/IP, SNA, MPLS) |
| data/observations.csv | 22 | Technology assessments, case studies, entity outcomes, framework factors |
| data/codes.csv | 18 | Controlled vocabulary |

## Notable Vendor Outcomes (post-1998)

| Vendor | Event | Year |
|--------|-------|------|
| Vanstar | Acquired by Inacom (~$465M) | 1998 |
| Digital Equipment Corp | Acquired by Compaq | 1998 |
| MCI Systemhouse | Acquired by EDS ($1.65B) | 1999 |
| Wang Global | Acquired by Getronics | 1999 |
| International Network Services | Acquired by Lucent | 1999 |
| Entex | Acquired by Siemens (~$105M) | 2000 |
| Lucent NetCare | Became Avaya | 2000 |
| WorldCom | Filed for bankruptcy ($11B fraud) | 2002 |
| Nortel Networks | Filed for bankruptcy | 2009 |

## Quick Load (Python)

```python
import pandas as pd

entities = pd.read_csv('data/entities.csv')
observations = pd.read_csv('data/observations.csv')

# Show all vendor fates
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(outcomes[['entity_id', 'metric_value', 'year_observed']].to_string())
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

> Sachrison, A. (1998). *Transitions in Network Integration Services*. Aberdeen Group, Inc. Archived at https://web.archive.org/web/19981207073617/http://www.aberdeen.com:80/research/reports/nis.htm. Packaged as Frictionless Data Package, Archive-22 Batch 1, 2026. DOI: [pending]
