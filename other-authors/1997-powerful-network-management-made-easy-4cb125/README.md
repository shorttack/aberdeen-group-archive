# Powerful Network Management Made Easy

**Archival Data Package** | Aberdeen Group Research Study | v13 Ingest

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | powerful-network-management-4cb125 |
| **Title** | Powerful Network Management Made Easy |
| **Author** | Aberdeen Group |
| **Date** | 1997-10-10 |
| **Publication** | Aberdeen Viewpoint, Volume 10 / Number 17 |
| **Type** | market-study |
| **Subject Domain** | network-systems-management |
| **Methodology** | competitive-profiling, benchmarking, expert-opinion |
| **Source File** | 1997 Powerful Network Management Made Easy pvp.pdf |
| **License** | CC-BY-4.0 |
| **Wayback Machine URL** | https://web.archive.org/web/19980131053927/http://www.aberdeen.com:80/research/comp/viewpnts/1997/v10n17/97100195.htm |

---

## Abstract

Aberdeen Group compares Tivoli's TME 10 NetView 5.0 (on NT) against Hewlett-Packard's OpenView Network Node Manager (NNM) 5.0 for managing networks from NT servers. Aberdeen evaluates both products across four criteria: ease of use, ability to drill down to problems quickly, cost-effective management, and IP address management. Aberdeen strongly recommends Tivoli's TME 10 NetView for branch-office and distributed NT environments, citing its superior Windows-native GUI, Mid-Level Manager agent architecture, DHCP support, and SmartSets capability.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | This Viewpoint documents Aberdeen's direct head-to-head competitive assessment of the two dominant NT network management platforms at the height of the Windows NT Server adoption wave; pivotal moment when network management migrated from Unix-centric to platform-independent. |
| **Relevance** | low | Both products are obsolete; the specific product comparison is dated but the four-factor evaluation framework (ease of use / drill-down speed / cost / IP management) remains applicable to modern network monitoring tool evaluations. |
| **Prescience** | high | Aberdeen predicted Tivoli TME 10 NetView would lead while HP NNM would fall further behind unless HP changed course; IBM/Tivoli became dominant in enterprise network management through 2000s; HP eventually sold its software division to MicroFocus (2017) then OpenText (2022). |

---

## Data Tables Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study-level metadata and assessments |
| entities.csv | 8 | Tivoli, IBM, HP, Computer Associates, Sun, Uniprise, Aberdeen Group, Dell |
| technologies.csv | 14 | TME 10 NetView, HP NNM, TME Framework, Windows NT, IIS, DHCP, SNMP, Java, HTML, MS Office, AIX, Solaris, HP-UX, Digital UNIX |
| observations.csv | 27 | Extracted analytical observations |
| codes.csv | 21 | Controlled vocabulary definitions |

---

## Four-Factor Evaluation Framework

Aberdeen structured its comparison around four criteria, all favoring Tivoli:

| Criterion | Tivoli TME 10 NetView | HP NNM |
|-----------|----------------------|--------|
| Ease of use | Windows-native GUI, Office-parallel menus, drag-and-drop | Text-based, requires multiple window navigation |
| Drill-down speed | Single-click prebuilt reports, SmartSets, dynamic updates | Manual refresh required, exports to Excel for custom queries |
| Cost-effective management | Regional NetView small footprint, Mid-Level Managers | Full implementation required at each site |
| IP address management | First to adopt DHCP; distinguishes off vs. broken | Higher false alarm rate without DHCP |

---

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))

# Framework factors
framework = observations[observations['observation_type'] == 'framework-factor']
print(framework[['metric_name', 'metric_value']])

# Predictions vs outcomes
preds = observations[observations['observation_type'] == 'viability-prediction']
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(f"\nPredictions: {len(preds)} | Outcomes: {len(outcomes)}")
```

---

## Frictionless Validation

```bash
pip install frictionless
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group. (1997, October 10). *Powerful Network Management Made Easy*. Aberdeen Viewpoint, 10(17).
> Archived: https://web.archive.org/web/19980131053927/http://www.aberdeen.com:80/research/comp/viewpnts/1997/v10n17/97100195.htm
> Archival package DOI: [PENDING — assign via Zenodo]

---

## Methodology Summary

Aberdeen Viewpoint format: structured competitive product comparison with four named evaluation criteria. Primary methodology is competitive profiling and benchmarking based on Aberdeen's direct product evaluation and expert opinion. No customer survey data is reported; the assessment relies on Aberdeen's analyst judgment of product capabilities and market dynamics.
