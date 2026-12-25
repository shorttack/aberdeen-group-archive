# PLATINUM RiskAdvisor: Insurance Data Warehousing For Intelligent Risk Management

**Archival Data Package** | Aberdeen Group Research Study | v13 Ingest

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | platinum-riskadvisor-ec30de |
| **Title** | PLATINUM RiskAdvisor: Insurance Data Warehousing For Intelligent Risk Management |
| **Author** | Aberdeen Group |
| **Date** | 1997-01-01 |
| **Type** | market-study |
| **Subject Domain** | insurance-data-warehousing |
| **Methodology** | industry-analysis, competitive-profiling, expert-opinion, field-research |
| **Source File** | 1997 PLATINUM RiskAdvisor_ Insurance Data Warehousing For Intelligent Risk Management pr.pdf |
| **License** | CC-BY-4.0 |
| **Wayback Machine URL** | https://web.archive.org/web/19970604113349/http://www.aberdeen.com:80/secure/profiles/platinum/body.htm |

---

## Abstract

Aberdeen Group profiles PLATINUM technology inc.'s RiskAdvisor — a packaged data warehouse application for the insurance industry built on an RDBMS star schema (RDM) with 20+ client-side modules covering premium and loss functions. The study argues that custom-built insurance data warehouses take too long and cost too much, and that RiskAdvisor's pre-built industry-specific data model dramatically accelerates deployment. Early user testimony confirms 90-120 day implementation timelines at large insurers.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | In 1997 packaged vertical data warehouse solutions were at the frontier of BI market development; this profile documents one of the first industry-specific data warehouse products for insurance at a time when custom-built warehouses dominated. |
| **Relevance** | medium | The core argument — packaged industry-specific data models reduce warehouse build time vs. custom — remains highly relevant to modern cloud data warehouse implementations (Snowflake industry editions, Databricks vertical accelerators). |
| **Prescience** | medium | Aberdeen predicted RiskAdvisor would become the prevailing trend; PLATINUM acquired by CA for $3.5B in 1999 and products eventually phased out, but the packaged vertical data warehouse concept proved broadly correct. |

---

## Data Tables Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study-level metadata and assessments |
| entities.csv | 5 | PLATINUM technology, Computer Associates, Aberdeen Group, Insurance 200, Anonymous early adopter |
| technologies.csv | 15 | RiskAdvisor, RDM, Forest & Trees, InfoPump, InfoRefiner, POEMS, star schema, 6 RDBMS platforms, Windows 3.1, VSAM |
| observations.csv | 25 | Extracted analytical observations |
| codes.csv | 21 | Controlled vocabulary definitions |

---

## Key Market Data Points

| Metric | Value |
|--------|-------|
| RiskAdvisor modules | 20+ client-side |
| Desktop views of information | ~300 different views |
| Target insurer range | $100M–$30B annual net premiums |
| Commercial customer risk exposure | $50M–$100M per customer |
| Implementation timeline | 90–120 days to first results |
| PLATINUM consultants | 500 |
| PLATINUM FY1998 revenue | $968M |
| CA acquisition price (1999) | $3.5B |

---

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))

# Show benchmark results and market data
key_obs = observations[observations['observation_type'].isin(['benchmark-result', 'market-data'])]
print(key_obs[['metric_name', 'metric_value', 'confidence']])
```

---

## Frictionless Validation

```bash
pip install frictionless
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group. (1997). *PLATINUM RiskAdvisor: Insurance Data Warehousing For Intelligent Risk Management*. Aberdeen Group Product Profile.
> Archived: https://web.archive.org/web/19970604113349/http://www.aberdeen.com:80/secure/profiles/platinum/body.htm
> Archival package DOI: [PENDING — assign via Zenodo]

---

## Methodology Summary

Aberdeen Group vendor profile using industry analysis, competitive profiling, expert opinion, and field research (direct interview with early adopter). The study includes detailed technical architecture description, target market sizing, benchmark implementation timelines, and anonymous customer testimony. Aberdeen assessed RiskAdvisor against a custom build-your-own approach rather than named competitors, providing a make-vs-buy framing.
