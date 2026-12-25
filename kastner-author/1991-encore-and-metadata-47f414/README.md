# Encore Computer Series 91 & 93: Proposed 1991-1993 Market Strategy

**Archival Ingest Skill v13 — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **study_id** | `1991-encore-and-metadata-47f414` |
| **Title** | Encore Computer Series 91 & 93: Proposed 1991-1993 Market Strategy for Financial and Information Services Industries |
| **Author** | Peter S. Kastner / Aberdeen Group |
| **Date** | 1991 |
| **Type** | market-study |
| **Domain** | parallel-computing-strategy |
| **Methodology** | industry-analysis, competitive-profiling, field-research, expert-opinion |
| **Source File** | `1991 Encore and metadata.pdf` |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |

---

## Abstract

Aberdeen Group advises Encore Computer Corporation on how to market its Series 91 and 93 parallel computing systems to financial services and information services organizations by positioning the architecture as "Adaptive Computing." The report sizes the worldwide financial and information services midrange/mainframe market at $11.3 billion (1990) with 19% projected annual growth, recommends a direct-sales rifle-shot strategy targeting niche segments, and provides a detailed competitive analysis against IBM S/390, Tandem, DEC VAXcluster, Teradata, and Sequent. The study makes bold predictions about Encore's potential to displace mainframe incumbents with superior price/performance clustering technology.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | First detailed market-entry strategy for a parallel computing company targeting financial services; reflects the critical 1991 inflection point when downsizing from mainframes was accelerating and Aberdeen was the leading analyst advising on the transition. |
| **Relevance** | medium | The competitive analysis frameworks, buy-criteria prioritization, and market segmentation methodology remain applicable to any technology vendor entering entrenched enterprise markets; however, the specific hardware and companies are entirely superseded. |
| **Prescience** | low | Encore never penetrated financial services markets as projected, faced perpetual financial difficulties, sold its storage division to Sun in 1997 for $185M, and ceased commercial operations in 1999; the Adaptive Computing positioning failed to gain market traction. |

---

## Data Tables

| Table | File | Rows |
|-------|------|------|
| Studies | `data/studies.csv` | 1 |
| Entities | `data/entities.csv` | 15 |
| Technologies | `data/technologies.csv` | 13 |
| Observations | `data/observations.csv` | 35 |
| Codes | `data/codes.csv` | 19 |

---

## Observation Breakdown

| Type | Count |
|------|-------|
| strategy-classification | 5 |
| market-data | 8 |
| framework-factor | 7 |
| competitive-profiling | 5 |
| viability-prediction | 2 |
| actual-outcome | 5 |
| technology-assessment | 2 |
| benchmark-result | 1 |

---

## Load Example (Python/pandas)

```python
import pandas as pd

base = "output/kastner-author/1991-encore-and-metadata-47f414"
studies = pd.read_csv(f"{base}/data/studies.csv")
entities = pd.read_csv(f"{base}/data/entities.csv")
technologies = pd.read_csv(f"{base}/data/technologies.csv")
observations = pd.read_csv(f"{base}/data/observations.csv")
codes = pd.read_csv(f"{base}/data/codes.csv")

print(observations.groupby("observation_type").size())
```

---

## Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Kastner, Peter S. / Aberdeen Group. (1991). *Encore Computer Series 91 & 93: Proposed 1991-1993 Market Strategy for Financial and Information Services Industries*. Aberdeen Group. Archived as dataset `1991-encore-and-metadata-47f414`. DOI: [pending Zenodo deposit]. License: CC-BY-4.0.

---

## Methodology Summary

Aberdeen Group conducted primary field research via approximately 25 monthly user interviews with enterprise IT buyers. The methodology combined structured industry analysis (market sizing, segmentation, TPS requirements by vertical), competitive profiling (side-by-side assessment of IBM S/390, Tandem, DEC, Teradata, Sequent against six buyer criteria), and expert opinion informed by extensive discussions with Encore executives. Market size projections used forward-looking rather than historical methodology due to structural industry transformation (post-1987 financial market cost pressures, rise of open systems, downsizing trend).

*Processed by Archival Ingest Skill v13 — 2026-03-15*
