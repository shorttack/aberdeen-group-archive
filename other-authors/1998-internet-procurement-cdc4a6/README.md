# Internet Procurement

**Frictionless Data Package** | Archival Ingest v13 | Archive-21 Batch 2

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Author** | Aberdeen Group |
| **Date** | November 1998 (research); February–April 1999 (publications) |
| **Type** | White Paper |
| **Domain** | Internet Procurement Automation |
| **License** | CC-BY-4.0 |
| **Source** | https://web.archive.org/web/19991012152819/http://aberdeen.com:80/ab_company/hottopics/netprocure/netprocure.htm |
| **Study ID** | `1998-internet-procurement-cdc4a6` |

## Abstract

Aberdeen Group's summary overview presents findings from two companion publications on Internet-based procurement automation for non-production goods and services. Based on a November 1998 survey of early adopters, Aberdeen concludes that Internet procurement has the potential to dramatically redesign corporate purchasing processes and deliver measurable cost and process improvements. The study identifies leading vendors Ariba, Commerce One, and SAP as primary players and argues supply chain management — not retail e-commerce — will be the highest-value application of Internet technology for corporations.

## Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | **high** |
| Relevance | **medium** |
| Prescience | **high** |

> **Note on word count:** This study is the shortest in the batch at 326 words; the archived source is a web landing page summary for two companion publications (a 12-page Viewpoint and a 14-page White Paper). The brief length reflects the nature of the archived artifact, not the underlying research depth.

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study record with 16 metadata fields |
| `data/entities.csv` | 7 | Organizations including Ariba, Commerce One, SAP, Oracle, PeopleSoft |
| `data/technologies.csv` | 6 | Procurement technologies and platforms |
| `data/observations.csv` | 15 | Expert opinions, predictions, and verified outcomes |
| `data/codes.csv` | 23 | Controlled vocabulary definitions |

## Quick Load (Python)

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(f"{base}/data/studies.csv")
entities = pd.read_csv(f"{base}/data/entities.csv")
observations = pd.read_csv(f"{base}/data/observations.csv")

# Show entities by status
print(entities[['entity_name', 'status', 'successor']])
```

## Validation

```bash
frictionless validate datapackage.json
```

## Citation

```
Aberdeen Group. (1999). Internet Procurement Automation Looks Like a Winner;
Making Sense of the Internet Procurement Market. Aberdeen Group, Boston, MA.
Research conducted November 1998.
Archived: https://web.archive.org/web/19991012152819/http://aberdeen.com:80/ab_company/hottopics/netprocure/netprocure.htm
Dataset DOI: [pending Zenodo registration]
```

## Methodology

Early-adopter survey conducted November 1998, collecting data on product selection and realized benefits from organizations that had implemented Internet procurement automation. Companion white paper adds vendor landscape analysis and market framework. Survey scope: non-production goods and services procurement (indirect/MRO spend category).
