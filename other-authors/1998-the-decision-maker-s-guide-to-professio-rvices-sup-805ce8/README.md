# The Decision-Maker's Guide to Professional Services Support for ERP Implementations

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | decision-maker-erp-services-805ce8 |
| **Author** | Aberdeen Group |
| **Date** | 1998 |
| **Type** | Market Study |
| **Domain** | ERP / Professional Services |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Source Archive** | [Wayback Machine](https://web.archive.org/web/19991012112658/http://aberdeen.com:80/ab_company/hottopics/erp/erp.htm) |

## Abstract

This Aberdeen Group report addresses the critical decision of selecting professional services providers for ERP implementations from SAP, Oracle, J.D. Edwards, PeopleSoft, and Baan. The publication profiles 20 ERP services firms and answers key questions about service types, costs, differentiators, and methodologies, while also examining ERP's evolution into supply chain management, its intersection with electronic commerce, and the impact of Microsoft Windows NT. The guide serves as a buyer's reference for IT decision-makers planning mid-to-large enterprise ERP deployments.

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | One of the first comprehensive buyer's guides to ERP professional services, profiling 20 services firms at the peak of the SAP/Oracle/Baan expansion wave. |
| **Relevance** | low | ERP professional services sourcing has been transformed by cloud, SAP S/4HANA programs, and hyperscalers; specific profiles are obsolete. |
| **Prescience** | medium | ERP/SCM convergence prediction proved correct; Windows NT ERP platform impact was partially right (mid-market) but Microsoft never dominated enterprise ERP. |

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | `data/studies.csv` | 1 | Study metadata with assessments |
| Entities | `data/entities.csv` | 8 | Organizations mentioned |
| Technologies | `data/technologies.csv` | 5 | Technologies analyzed |
| Observations | `data/observations.csv` | 20 | Extracted analytical claims |
| Codes | `data/codes.csv` | 18 | Controlled vocabulary |

## Load Example (Python)

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')

print(f"Study: {studies.iloc[0]['title']}")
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

```
Aberdeen Group. (1998). The Decision-Maker's Guide to Professional Services Support for ERP Implementations.
Aberdeen Group, One Boston Place, Boston, MA 02108.
Archived: https://web.archive.org/web/19991012112658/http://aberdeen.com:80/ab_company/hottopics/erp/erp.htm
Dataset DOI: [pending Zenodo deposit]
```

## Methodology

Primary field research via interviews with ERP services firms and IT buyers; competitive profiling of 20 ERP professional services providers; industry analysis of ERP adoption trends in mid-market to enterprise segments.
