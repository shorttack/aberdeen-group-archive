# The Dollars and Sense of the New Electronic Commerce: Business-to-Business Electronic Commerce in Transition

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | dollars-and-sense-b2b-ec-eb8c9d |
| **Author** | Aberdeen Group (David Alschuler) |
| **Date** | 1998 |
| **Type** | Market Study |
| **Domain** | B2B Electronic Commerce |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Source Archive** | [Wayback Machine](https://web.archive.org/web/19991012044956/http://aberdeen.com:80/ab_reports/ecoma.htm) |

## Abstract

This 115-page Aberdeen Group report by analyst David Alschuler examines the transition in B2B electronic commerce from traditional EDI/EFT systems to internet-based commerce platforms. The study profiles 17 supplier organizations within an analytical framework of EC capabilities, covering the full technology spectrum from EDI VANs through emerging internet commerce platforms. It introduced the concept of Infinite Resource Planning as the promise of the new EC.

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Documented the pivotal 1998 EDI-to-internet B2B commerce transition at the inflection point; first comprehensive Aberdeen framework for evaluating nascent internet EC market. |
| **Relevance** | medium | Framework distinguishing traditional EDI from internet-based EC remains historically instructive; directly ancestral to modern EDI/API integration platforms. |
| **Prescience** | high | Internet commerce displaced EDI as predicted; Commerce One went bankrupt (2004); Ariba acquired by SAP (2012); trading partner integration complexity proved to be the central challenge. |

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | `data/studies.csv` | 1 | Study metadata with assessments |
| Entities | `data/entities.csv` | 21 | Organizations mentioned |
| Technologies | `data/technologies.csv` | 8 | Technologies analyzed |
| Observations | `data/observations.csv` | 25 | Extracted analytical claims |
| Codes | `data/codes.csv` | 18 | Controlled vocabulary |

## Load Example (Python)

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')

print(f"Study: {studies.iloc[0]['title']}")
print(f"Prescience: {studies.iloc[0]['prescience']}")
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
Alschuler, D. / Aberdeen Group. (1998). The Dollars and Sense of the New Electronic Commerce:
Business-to-Business Electronic Commerce in Transition. Aberdeen Group, One Boston Place, Boston, MA 02108.
Archived: https://web.archive.org/web/19991012044956/http://aberdeen.com:80/ab_reports/ecoma.htm
Dataset DOI: [pending Zenodo deposit]
```

## Methodology

Four months of primary field research (interviews with 17+ EC suppliers and end-user organizations); competitive profiling of 17 EC automation suppliers; industry analysis of EDI/internet commerce market transition; includes quantitative EDI market sizing (Figure 6, 7, 8).
