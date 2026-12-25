# The Compaq Siebel Global Alliance: An Enterprise Approach to Customer Interaction Software

**Archival Data Package** | Aberdeen Group, 1997 | Archived by Archive-19 Batch 2

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | `1997-the-compaq-siebel-global-alliance-an-e-roach-to-cu-458c35` |
| **Author** | Aberdeen Group |
| **Date** | November 1997 |
| **Type** | Strategy Profile (Abstract) |
| **Domain** | CRM / Enterprise Software |
| **License** | CC-BY-4.0 |
| **Source File** | 1997 The Compaq Siebel Global Alliance_ An E...roach to Customer Interaction Software pra.pdf |
| **Word Count** | 141 (abstract only) |
| **Wayback URL** | https://web.archive.org/web/19981203002103/http://www.aberdeen.com:80/research/abstract/97110216.htm |

## Abstract

Aberdeen Group evaluates the Compaq Siebel Global Alliance, a partnership program targeting the large-scale enterprise Customer Interaction Software (CIS) market. The program bundles pre-sales, post-sales, and implementation support for Siebel Enterprise Applications on Compaq hardware. Aberdeen concludes the alliance provides significant advantages to organizations seeking to reduce the risk, cost, and implementation time of CIS deployments.

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | medium | Vendor alliance profiles were common Aberdeen output in 1997; this abstract captures a pivotal moment for Siebel's hardware-partner strategy at the start of the CRM market's explosive growth. |
| **Relevance** | medium | The Siebel/Compaq alliance illustrates early CRM ecosystem dynamics; relevant to historians of enterprise software partnerships and CRM market consolidation, though both companies no longer exist independently. |
| **Prescience** | high | Aberdeen predicted the alliance would deliver meaningful implementation risk reduction — Siebel grew to 45% CRM market share by 2002 and was acquired by Oracle for $5.85 billion in 2006, validating its enterprise trajectory. |

## Data Tables

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study metadata with ratings |
| entities.csv | 3 | Compaq, Siebel Systems, Aberdeen Group |
| technologies.csv | 3 | Siebel Enterprise Apps, ProLiant, CIS category |
| observations.csv | 9 | Strategy, viability predictions, actual outcomes |
| codes.csv | 23 | Controlled vocabulary |

## Load Example

```python
import pandas as pd
studies = pd.read_csv("data/studies.csv")
obs     = pd.read_csv("data/observations.csv")
print(obs.groupby("observation_type")["obs_id"].count())
```

## Validation

```bash
frictionless validate datapackage.json
```

## Citation

> Aberdeen Group. (1997). *The Compaq Siebel Global Alliance: An Enterprise Approach to Customer Interaction Software*. Aberdeen Group Research. Archived: https://web.archive.org/web/19981203002103/http://www.aberdeen.com:80/research/abstract/97110216.htm. Dataset DOI: [pending Zenodo deposit]

## Notes

This document is an **abstract only** (141 words); the full report text was not publicly accessible in the Wayback Machine capture. Observations are derived from the abstract content plus verified post-publication outcomes.
