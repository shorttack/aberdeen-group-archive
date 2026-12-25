# Aberdeen Group Recommendation: HP 9000 Series 800 for SAP R3 at Hercules, Inc. (1993)

**Archival Ingest Skill v13 — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **study_id** | `1993-hercules-sap-28344a` |
| **Title** | Aberdeen Group Recommendation: HP 9000 Series 800 for SAP R3 Implementation at Hercules, Inc. |
| **Author** | Peter S. Kastner / Aberdeen Group (signed by John R. Logan, VP) |
| **Date** | 1993-06-16 |
| **Type** | consulting-report |
| **Domain** | ERP-implementation, RISC-Unix-platform-selection |
| **Methodology** | field-research, competitive-profiling, industry-analysis, benchmarking |
| **Source File** | `1993 Hercules SAP.pdf` |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |

---

## Abstract

Aberdeen Group evaluates three RISC/Unix platform suppliers — Digital Equipment Corporation (DEC), IBM, and Hewlett-Packard — for Hercules Inc.'s planned SAP R3 implementation and recommends HP 9000 Series 800 as the sole supplier based on five criteria: breadth of product line, supplier experience, Unix stability, upgradeable RISC processor, and ISV support. The report advises against Hercules' planned two-tier architecture and recommends a three-tier-plus topology for distributed enterprise computing. Aberdeen also warns that the platform decision will be "winner-take-all" for 3-5 years, making the selection consequential.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Rare pre-SAP-dominance consulting artifact documenting the hardware platform selection process for a major Fortune 500 chemical company's ERP implementation; reflects the critical 1993 juncture when SAP R3 was first gaining traction on Unix and displacing mainframes. |
| **Relevance** | high | The vendor selection methodology — five-criteria comparative analysis with winner-take-all commitment logic — remains directly applicable to enterprise platform evaluations; SAP R3's evolution to S/4HANA makes the original hardware context instructive for migration historians. |
| **Prescience** | high | HP won and dominated commercial RISC/Unix market through the 1990s as predicted; DEC was acquired by Compaq in 1998 (confirming Aberdeen's concerns); IBM RS/6000 AIX instability was later resolved; SAP R3 became the dominant ERP worldwide. |

---

## Data Tables

| Table | File | Rows |
|-------|------|------|
| Studies | `data/studies.csv` | 1 |
| Entities | `data/entities.csv` | 12 |
| Technologies | `data/technologies.csv` | 12 |
| Observations | `data/observations.csv` | 28 |
| Codes | `data/codes.csv` | 18 |

---

## Observation Breakdown

| Type | Count |
|------|-------|
| framework-factor | 5 |
| technology-assessment | 6 |
| strategy-classification | 5 |
| actual-outcome | 4 |
| market-data | 3 |
| benchmark-result | 2 |
| viability-prediction | 1 |
| expert-opinion | 2 |

---

## Load Example (Python/pandas)

```python
import pandas as pd
base = "output/kastner-author/1993-hercules-sap-28344a"
obs = pd.read_csv(f"{base}/data/observations.csv")
print(obs[obs["entity_id"] == "hewlett-packard"][["observation_type", "metric_name", "metric_value"]])
```

---

## Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Kastner, Peter S. / Aberdeen Group. (1993-06-16). *Aberdeen Group Recommendation: HP 9000 Series 800 for SAP R3 Implementation at Hercules, Inc.* Aberdeen Group. Archived as dataset `1993-hercules-sap-28344a`. DOI: [pending Zenodo deposit]. License: CC-BY-4.0.

---

## Methodology Summary

Aberdeen Group applied a structured five-criterion evaluation framework to compare DEC, IBM, and HP for Hercules' SAP R3 RISC/Unix platform selection. Primary data from interviews with Hercules IS executives (requirements gathering). Secondary data from Aberdeen's continuous RISC/Unix market monitoring since 1990 and multiple SAP research meetings over two years. Competitive profiles assembled using Aberdeen's standard criteria applied to vendor documentation, ISV interviews, and TPC-A benchmark results. The report also leveraged a companion 48-page report "Risc, Unix, and the Major Multiuser Commercial Suppliers" (June 11, 1993) prepared for the initial Wilmington meeting.

*Processed by Archival Ingest Skill v13 — 2026-03-15*
