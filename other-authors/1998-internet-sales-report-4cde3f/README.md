# Internet Sales: Virtual Corporations, Real Profit

**Frictionless Data Package** | Archival Ingest v13 | Archive-21 Batch 2

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Author** | Chris Stevens (Aberdeen Group) |
| **Date** | 1998 |
| **Type** | Market Study |
| **Domain** | Internet Commerce Strategy |
| **License** | CC-BY-4.0 |
| **Study ID** | `1998-internet-sales-report-4cde3f` |

## Abstract

Aberdeen Group's 170-page report by Chris Stevens advises managers and executives on opening an Internet sales channel, covering market potential assessment, commerce application platform selection, and emerging online marketing strategies. The study reviews the state of Internet business in 1997, covers mainstream consumer adoption patterns, digital payment systems, and Commerce Application Platforms (CAPs), and identifies key technology trends including bandwidth constraints and security imperatives. It specifically excludes EDI and private financial networks, positioning itself as a companion to Aberdeen's supply-side electronic commerce report.

## Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | **high** |
| Relevance | **medium** |
| Prescience | **medium** |

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study record with 16 metadata fields |
| `data/entities.csv` | 10 | Organizations including Amazon, eBay, Yahoo, AOL, Netscape, Viaweb |
| `data/technologies.csv` | 7 | E-commerce technologies including CAPs, SSL, broadband |
| `data/observations.csv` | 22 | Market data, predictions, strategy classifications, verified outcomes |
| `data/codes.csv` | 23 | Controlled vocabulary definitions |

## Quick Load (Python)

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(f"{base}/data/studies.csv")
entities = pd.read_csv(f"{base}/data/entities.csv")
technologies = pd.read_csv(f"{base}/data/technologies.csv")
observations = pd.read_csv(f"{base}/data/observations.csv")
codes = pd.read_csv(f"{base}/data/codes.csv")

# Show prediction vs outcome pairs
preds = observations[observations['observation_type'] == 'viability-prediction']
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(f"Predictions: {len(preds)}, Verified outcomes: {len(outcomes)}")
print(entities[['entity_name', 'status', 'successor']])
```

## Validation

```bash
frictionless validate datapackage.json
```

## Citation

```
Stevens, Chris. (1998). Internet Sales: Virtual Corporations, Real Profit.
Aberdeen Group, Boston, MA.
Dataset DOI: [pending Zenodo registration]
```

## Methodology

Industry analysis combining competitive profiling of early e-commerce vendors, consumer demand research (Internet market sizing), and technology trend assessment (CAP evaluation framework, bandwidth analysis, digital payment systems). The report explicitly benchmarks Commerce Application Platforms and provides a vendor selection framework for corporate Internet channel strategy. Coverage: 1997 data with 1998 forward-looking analysis.
