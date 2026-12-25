# Oracle v. PeopleSoft: Don't Wait Until the Bout is Over

**Aberdeen Group Archive — Frictionless Data Package v13**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2003-oracle-v-peoplesoft-don-t-wait-until-the-bout-is-o-4da869 |
| Author | David Alschuler and Tim Minahan |
| Date | 2003-08-20 |
| Type | market-study |
| Domain | ERP-software |
| Methodology | industry-analysis, expert-opinion, competitive-profiling |
| License | CC-BY-4.0 |
| Importance | **high** |
| Relevance | **medium** |
| Prescience | **high** |

## Abstract

Aberdeen Group examines Oracle's hostile takeover pursuit of PeopleSoft in its third month as of August 2003, framing it as a competitive prizefight with both parties absorbing damage. The study advises PeopleSoft customers and prospects not to wait for the battle's resolution, implying a strategic posture for ERP acquisition decisions amid uncertainty. It poses the core question of whether PeopleSoft can survive as an independent software vendor.

## Data Tables Summary

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 4 |
| Technologies | data/technologies.csv | 3 |
| Observations | data/observations.csv | 14 |
| Codes | data/codes.csv | 18 |

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
entities = pd.read_csv(os.path.join(base, 'data/entities.csv'))
technologies = pd.read_csv(os.path.join(base, 'data/technologies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))
codes = pd.read_csv(os.path.join(base, 'data/codes.csv'))

print(f"Study: {studies['title'].iloc[0]}")
print(f"Observations: {len(observations)}")
print(observations['observation_type'].value_counts())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Citation

> Alschuler, David and Minahan, Tim. "Oracle v. PeopleSoft: Don't Wait Until the Bout is Over." Aberdeen Group InSight, August 20, 2003. Archived: https://web.archive.org/web/20040411184157/http://www.aberdeen.com:80/ab_abstracts/2003/08/08030019.htm. Packaged under CC-BY-4.0. DOI: [pending Zenodo deposit]

## Context Note

This study was published during the live hostile takeover battle. Oracle ultimately acquired PeopleSoft in December 2004 for $10.3 billion ($26.50/share), validating Aberdeen's implicit warning about PeopleSoft's independence. The PeopleSoft and JDE product lines continued under Oracle and remain in use today.
