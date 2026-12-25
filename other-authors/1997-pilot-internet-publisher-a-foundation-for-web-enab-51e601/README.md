# Pilot Internet Publisher: A Foundation for Web-Enabled OLAP

**Archival Data Package** | Aberdeen Group Research Study | v13 Ingest

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | pilot-internet-publisher-51e601 |
| **Title** | Pilot Internet Publisher: A Foundation for Web-Enabled OLAP |
| **Author** | Aberdeen Group |
| **Date** | 1997-02-01 |
| **Type** | market-study |
| **Subject Domain** | business-intelligence-OLAP |
| **Methodology** | industry-analysis, competitive-profiling, expert-opinion |
| **Source File** | 1997 Pilot Internet Publisher_ A Foundation for Web-Enabled OLAP pr.pdf |
| **License** | CC-BY-4.0 |
| **Wayback Machine URL** | https://web.archive.org/web/19970604113157/http://www.aberdeen.com:80/secure/profiles/1997/pilot/body.htm |

---

## Abstract

Aberdeen Group profiles Pilot Software's web-enabled OLAP product combining the Pilot Internet Publisher (front-end) with the Pilot Analysis Server (multidimensional back-end). The study argues that web-enabled OLAP dramatically reduces costs of deploying business intelligence to large user populations by eliminating fat-client software. Aberdeen endorses Pilot as delivering more analytical functionality than most web-based competitors while achieving Web economics.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | This 1997 study is an early and detailed treatment of web-enabled OLAP architecture at a pivotal moment when enterprises were determining whether to deploy BI via browser or fat client; it captures first-generation technical tradeoffs with specificity in a rapidly consolidating market. |
| **Relevance** | medium | The architectural tradeoffs between server-centric and client-centric BI delivery remain relevant to modern cloud BI deployments; the specific Pilot products are obsolete but the conceptual framework for thin-client analytical access translates directly to modern SaaS BI tools like Tableau Online and Power BI Service. |
| **Prescience** | medium | Aberdeen predicted Pilot would continue as a solid cost-effective OLAP choice; Pilot was sold by Cognizant in 1997 to Platinum Equity then to Accrue Software (2000) and finally acquired by SAP in 2007 — surviving but through multiple ownership changes, not as an independent leader. |

---

## Data Tables Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study-level metadata and assessments |
| entities.csv | 5 | Organizations: Pilot Software, Cognizant, Blue Isle Software, Aberdeen Group, Dun & Bradstreet |
| technologies.csv | 14 | Technologies including Pilot Internet Publisher, Analysis Server, OLAP, Windows NT, ISAPI, ActiveX, Java, HTML, Oracle, Sybase, DB2 |
| observations.csv | 23 | Extracted analytical observations |
| codes.csv | 21 | Controlled vocabulary definitions |

---

## Key Findings

| Finding | Value |
|---------|-------|
| Pilot Internet Publisher price | $10,000/NT Server + $695/user |
| Pilot Analysis Server price (NT) | $20,000/NT Server |
| Pilot Analysis Server price (UNIX) | $30,000/UNIX Server |
| Pilot Software employees | 350 worldwide |
| Cognizant Corp. revenue (1997) | $1.5 billion |
| Pilot final acquirer | SAP AG (February 2007) |

---

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))

# Find all market-data observations
market_data = observations[observations['observation_type'] == 'market-data']
print(market_data[['metric_name', 'metric_value']])
```

---

## Frictionless Validation

```bash
pip install frictionless
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group. (1997). *Pilot Internet Publisher: A Foundation for Web-Enabled OLAP*. Aberdeen Group Product Profile.
> Archived: https://web.archive.org/web/19970604113157/http://www.aberdeen.com:80/secure/profiles/1997/pilot/body.htm
> Archival package DOI: [PENDING — assign via Zenodo]

---

## Methodology Summary

Aberdeen Group vendor profile using industry analysis, competitive profiling, and expert opinion. The study includes detailed technical architecture description, pricing, platform support matrix, and direct user testimony ("more out of the box"). Aberdeen assessed Pilot against unnamed competitors providing context for evaluating web-OLAP market positioning in early 1997.
