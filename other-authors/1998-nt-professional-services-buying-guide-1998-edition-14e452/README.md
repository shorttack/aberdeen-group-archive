# NT Professional Services Buying Guide: 1998 Edition

**Aberdeen Group Archival Dataset**

| Field | Value |
|-------|-------|
| Author | Joe Clabby, Aberdeen Group |
| Date | 1998 |
| Type | market-study |
| Domain | IT-professional-services |
| Pages | 116 |
| Original price | $1,495 |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Archive | https://web.archive.org/web/19991007201419/http://aberdeen.com:80/ab_reports/ntprof.htm |

## Abstract

Aberdeen Group analyst Joe Clabby's 116-page guide examines the NT Professional Services market in 1998, defining service categories (design/integration, project management, lifecycle management, training), profiling 18 major suppliers including OEMs, ISVs, IPSPs, and resellers, and providing IS executives with comparative evaluation criteria for selecting an NT services partner.

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| data/studies.csv | 1 | Study-level metadata with importance/relevance/prescience ratings |
| data/entities.csv | 20 | 18 profiled vendors + Aberdeen + Joe Clabby |
| data/technologies.csv | 6 | NT, SAP R/3, Unix, ERP, Internet/Intranet, AS/400 |
| data/observations.csv | 22 | Framework factors, actual M&A outcomes, buyer criteria |
| data/codes.csv | 18 | Controlled vocabulary |

## Notable Entity Outcomes (post-1998)

| Entity | Event | Year |
|--------|-------|------|
| Digital Equipment Corp | Acquired by Compaq | 1998 |
| Coopers & Lybrand | Merged → PricewaterhouseCoopers | 1998 |
| Tandem Computer | Acquired by Compaq (already noted in report) | 1997 |
| Data General | Acquired by EMC ($1.1B) | 1999 |
| Entex Information Services | Acquired by Siemens (~$105M) | 2000 |
| MicroAge Inc. | Filed for bankruptcy | 2000 |
| Cambridge Technology Partners | Acquired by Novell (~$266M) | 2001 |

## Quick Load (Python)

```python
import pandas as pd

entities = pd.read_csv('data/entities.csv')
observations = pd.read_csv('data/observations.csv')

# Show all post-1998 actual outcomes
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(outcomes[['entity_id', 'metric_name', 'metric_value']].to_string())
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

> Clabby, J. (1998). *NT Professional Services Buying Guide: 1998 Edition*. Aberdeen Group, Inc., Boston, MA. Archived at https://web.archive.org/web/19991007201419/http://aberdeen.com:80/ab_reports/ntprof.htm. Packaged as Frictionless Data Package, Archive-22 Batch 1, 2026. DOI: [pending]

## Methodology

Primary research via IS buyer interviews and surveys; competitive profiling via vendor briefings and secondary research; market sizing via Aberdeen proprietary methodology. The NT Professional Services Comparative Matrix (Chapter 5) compared 18 vendors across standardized service dimensions.
