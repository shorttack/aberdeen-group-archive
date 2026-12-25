# Microsoft Windows NT 5.0: A Planning Guide

**Aberdeen Group Archival Dataset**

| Field | Value |
|-------|-------|
| Author | Aberdeen Group (Wayne Kernochan, lead; 11 contributing analysts) |
| Date | October 1998 |
| Type | market-study |
| Domain | enterprise-operating-systems |
| Pages | 40 |
| Original price | $295 |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Archive | https://web.archive.org/web/20000325033248/http://aberdeen.com:80/ab_company/hottopics/nt5/nt5.htm |

## Abstract

This comprehensive multi-disciplinary Aberdeen Group report — compiled by 12 analysts — analyzes Microsoft Windows NT 5.0 (renamed Windows 2000) across ten dimensions including scalability, reliability, development, administration, security, directory services, the Internet, desktop, and storage management. Published October 1998, it predicts NT 5.0 will ship late 1999, warns of uneven benefits and slow arrival, and counsels careful enterprise planning before deployment.

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| data/studies.csv | 1 | Study-level metadata with importance/relevance/prescience ratings |
| data/entities.csv | 4 | Organizations/persons referenced (Aberdeen, Microsoft, Intel, Kernochan) |
| data/technologies.csv | 12 | Technologies covered (NT 5.0, Active Directory, ZAW, IA-64, MMC, etc.) |
| data/observations.csv | 25 | Analytical observations across 9 planning dimensions |
| data/codes.csv | 19 | Controlled vocabulary |

## Key Findings

- Aberdeen predicted NT 5.0 release in late 1999 → **Verified** (RTM Dec 15, 1999)
- Predicted benefits would be slow and uneven → **Verified** (superseded by XP within 3 years)
- Warned IA-64 Merced conditional on mass market → **Verified** (Itanium never achieved mass market; discontinued 2021)
- 9-dimension planning framework remains a transferable OS migration methodology

## Quick Load (Python)

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')

# Show framework factors (the 9-dimension planning guide)
factors = observations[observations['observation_type'] == 'framework-factor']
print(factors[['metric_name', 'metric_value']].to_string())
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

> Aberdeen Group. (1998). *Microsoft Windows NT 5.0: A Planning Guide*. Aberdeen Group, Inc., Boston, MA. Archived at https://web.archive.org/web/20000325033248/http://aberdeen.com:80/ab_company/hottopics/nt5/nt5.htm. Packaged as Frictionless Data Package, Archive-22 Batch 1, 2026. DOI: [pending]

## Methodology

This study used multi-disciplinary expert analysis across 11 domains, supplemented by Microsoft briefings, NT 5.0 beta code review, and discussions with NT stakeholder users and suppliers. It represents one of the most rigorous independent pre-release analyses of a major OS upgrade published by a research firm in the 1990s.
