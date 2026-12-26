# A six-step recipe for adopting ILM over time (file copy headed Waiting for ILM?)

| Field | Value |
|-------|-------|
| Author | Peter S. Kastner |
| Date | 2004-08-18 |
| Type | expert-report |
| Domain | Enterprise Storage / Information Lifecycle Management |
| License | CC-BY-4.0 |

## Abstract

Published by Computerworld on August 18, 2004 as A six-step recipe for adopting ILM over time (record a-six-step-recipe-for-adopting-ilm-over-8cb71a). This is the author's file copy, headed Waiting for ILM? and dated July 29, 2004. The column argues that integrated cross-application ILM software is 4-5 years away from maturity but that enterprises should begin evolving toward ILM now using a six-step recipe: (1) centralize storage into SANs/NAS, (2) classify data across three axes (type/access/pool), (3) create lifecycle policies, (4) populate new applications on appropriate pools, (5) drive economies of scale via virtualization, (6) implement intelligent ILM circa 2008-2010. The article introduces the four-pool storage model (online FC/SCSI, midline, nearline, offline tape) and projects 45% annual storage growth driving a swing toward midline disk for reference data.

## Data Tables

| Table | Rows |
|-------|------|
| studies.csv | 1 |
| entities.csv | 3 |
| technologies.csv | 9 |
| observations.csv | 16 |
| codes.csv | 33 |

## Load with Python

```python
import pandas as pd
studies = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')
```

## Validate

```bash
frictionless validate datapackage.json
```

## Citation

Peter S. Kastner (2004). A six-step recipe for adopting ILM over time (file copy headed Waiting for ILM?).
Archived in Kastner Research Archive. DOI: [pending]

## Methodology

Practitioner advisory; prescriptive six-step framework based on industry observation
