# Aberdeen Group Recent Publications — Peter S. Kastner Edition (2001)

**Aberdeen Group Publication Catalog | June–December 2001**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2001-aberdeen-group-recent-publications-psk-2be54d` |
| Author | Peter S. Kastner (compiler); multiple Aberdeen Group analysts |
| Date | 2001-12-01 |
| Type | publication-catalog |
| Domain | IT-research-multi-domain |
| Methodology | industry-analysis, competitive-profiling, document-review |
| License | CC-BY-4.0 |
| Importance | **high** |
| Relevance | **medium** |
| Prescience | **high** |

## Abstract

A Wayback Machine archive of multiple Aberdeen Group "Recent Publications" index pages from 2001, compiled under Peter S. Kastner's research portfolio. The catalog lists approximately 80 Aberdeen InSights, Profiles, Impacts, and White Papers spanning June–December 2001 across domains including ASPs, blade servers, Linux, Windows XP, enterprise applications, storage, CRM, supply chain, e-business, and information security. Several entries are authored by Kastner himself, including two InSights on Windows XP and one co-authored Profile on BizWorks/CA interBiz.

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata and assessments |
| `data/entities.csv` | 35 | Companies and organizations referenced |
| `data/technologies.csv` | 15 | Technologies discussed |
| `data/observations.csv` | 44 | Analytical observations, predictions, outcomes |
| `data/codes.csv` | 18 | Controlled vocabulary definitions |

## Key Predictions and Outcomes

| Prediction (2001) | Outcome | Result |
|-------------------|---------|--------|
| Linux will become a primary server OS by decade end | Linux dominates HPC TOP500; runs most internet servers | ✓ Correct |
| Most ASPs will fail or need additional funding | Commerce One bankrupt 2004; AppShop dissolved; ASP → SaaS | ✓ Correct |
| Windows XP: almost all users will enjoy it | XP became most deployed OS; supported until 2014 | ✓ Correct |
| Pocket PC will eclipse Palm OS by 2005 | Pocket PC gained enterprise share; both disrupted by iPhone 2007 | ✓ Partly correct |
| Microsoft CRM is biggest threat/opportunity | Microsoft Dynamics became #2 CRM globally | ✓ Correct |
| SAP remains "Once and Future King" | SAP remains #1 ERP vendor with >400K customers in 2025 | ✓ Correct |
| Blade servers need storage architecture pairing | HP dominated 50% blade market with full SAN integration | ✓ Correct |

## Load Example (Python)

```python
import pandas as pd

studies = pd.read_csv("data/studies.csv")
entities = pd.read_csv("data/entities.csv")
technologies = pd.read_csv("data/technologies.csv")
observations = pd.read_csv("data/observations.csv")
codes = pd.read_csv("data/codes.csv")

# Show prediction accuracy
preds = observations[observations['observation_type'] == 'viability-prediction']
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(f"Predictions: {len(preds)}, Verified outcomes: {len(outcomes)}")

# Entity status breakdown
print(entities['status'].value_counts())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Demo Analysis

```bash
python scripts/demo_analysis.py
```

## Notable PSK-Authored Publications in Catalog

1. **"Living with Windows XP Media Player and Wireless Support"** (Oct 2001) — InSight predicting broad XP user satisfaction
2. **"Upgrading to Windows XP: A Long and Winding Road"** (Oct 2001) — InSight analyzing XP launch
3. **"BizWorks' eBusiness Process Management Suite"** (Jul 2001) — Profile co-authored with Valerie O'Connell on CA interBiz

## Citation

> Kastner, Peter S. (compiler). "Aberdeen Group Recent Publications — PSK Edition." Aberdeen Group, June–December 2001.
> Archived: https://web.archive.org/web/20021012024905/http://www.aberdeen.com:80/ab_company/freeresearch/092501.htm
> Dataset archived by Aberdeen Group Archive project, 2026. License: CC-BY-4.0.
> DOI: [pending Zenodo deposit]

## Methodology

This catalog was compiled from multiple Wayback Machine snapshots of Aberdeen Group's "Recent Publications" index pages (freeresearch/ subdirectory). The pages list Aberdeen InSight (brief analysis), Profile (vendor spotlight), Impact (specific product analysis), and White Paper (extended analysis) publications. Peter Kastner was a principal analyst at Aberdeen Group specializing in Windows platforms, enterprise applications, and CA/interBiz integration.
