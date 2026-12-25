# Managing Customers with Next-Generation Software Applications: 1998 Edition (CIS Report)

**Aberdeen Group Research Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Authors** | Hugh Bishop, Chris Fletcher, Chris Martins, Chris Pavlic |
| **Date** | October 1998 |
| **Type** | Market Study (4th Annual Edition) |
| **Domain** | CRM / Customer Interaction Software |
| **Pages** | 211 |
| **Price at publication** | $895 |
| **License** | CC-BY-4.0 |
| **Archive URL** | https://web.archive.org/web/19981203060038/http://www.aberdeen.com:80/research/reports/cisrpt98.htm |

---

## Abstract

Aberdeen Group's fourth annual Customer Interaction Software (CIS) report surveyed the rapidly consolidating market for front-line business applications including sales force automation, customer service, telemarketing/telesales, and emerging marketing automation. The 1998 edition introduced web-based CIS as the future architecture and documented convergence with enterprise business applications (EBAs), profiling over fifty CIS suppliers across eight application modules.

---

## Document Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | **high** |
| Relevance | **high** |
| Prescience | **high** |

This study is notable for correctly predicting the web-CRM future (validated by Salesforce.com, founded 1999) and the CRM-ERP convergence (validated by Vantive/PeopleSoft 1999 and Siebel/Oracle 2006). The supplier landscape captured here represents the last comprehensive pre-consolidation snapshot of the CRM market.

---

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | data/studies.csv | 1 | Study metadata with ratings |
| Entities | data/entities.csv | 17 | Companies and organizations referenced |
| Technologies | data/technologies.csv | 10 | Technologies assessed |
| Observations | data/observations.csv | 18 | Extracted claims, predictions, and outcomes |
| Codes | data/codes.csv | 18 | Controlled vocabulary definitions |

---

## Quick Load (Python)

```python
import pandas as pd

base = "path/to/1998-cis-report-customer-interaction-software-631068"

studies = pd.read_csv(f"{base}/data/studies.csv")
entities = pd.read_csv(f"{base}/data/entities.csv")
observations = pd.read_csv(f"{base}/data/observations.csv")

# Prediction accuracy check
preds = observations[observations.observation_type == "viability-prediction"]
outcomes = observations[observations.observation_type == "actual-outcome"]
print(f"Predictions: {len(preds)}, Outcomes verified: {len(outcomes)}")
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Bishop, H., Fletcher, C., Martins, C., & Pavlic, C. (1998). *Managing Customers with Next-Generation Software Applications: 1998 Edition*. Aberdeen Group Research. One Boston Place, Boston, MA 02108. Archived at: https://web.archive.org/web/19981203060038/http://www.aberdeen.com:80/research/reports/cisrpt98.htm

**DOI:** [PENDING — assign via Zenodo on first deposit]

---

## Methodology

Fourth annual report; compiled through field research interviews, competitive profiling of 50+ vendors, and market share analysis. Methodology codes: `industry-analysis`, `competitive-profiling`, `field-research`.
