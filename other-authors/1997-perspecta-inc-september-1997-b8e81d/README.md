# Perspecta Inc. — September 1997

**Archival Data Package** | Aberdeen Group Research Study | v13 Ingest

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | perspecta-inc-september-1997-b8e81d |
| **Title** | Perspecta Inc. — September 1997 |
| **Author** | Aberdeen Group (Matt Nerney) |
| **Date** | 1997-09-01 |
| **Type** | market-study |
| **Subject Domain** | information-retrieval-software |
| **Methodology** | industry-analysis, expert-opinion |
| **Source File** | 1997 Perspecta, Inc. — September 1997 pr.pdf |
| **License** | CC-BY-4.0 |
| **Wayback Machine URL** | https://web.archive.org/web/19981205164833/http://www.aberdeen.com:80/research/abstract/97090171.htm |

---

## Abstract

Aberdeen Group profiles Perspecta Inc., a San Francisco startup that developed OLAP-I (OLAP for Information) — a server-based technology applying OLAP-style analytics to non-numeric content. The SmartContent system dynamically reorganizes information in real-time based on user behavior. Aberdeen endorsed Perspecta as a strong candidate for applications requiring more effective information navigation interfaces.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | medium | Aberdeen's endorsement of an early non-numeric OLAP startup was noteworthy in 1997 when the intersection of OLAP analytics and unstructured content was novel; the study identified a real market gap but covered only a single small vendor. |
| **Relevance** | low | Perspecta Inc. was a small startup that did not achieve commercial scale; the specific OLAP-I concept was superseded by XML, semantic search, and modern AI-driven content discovery, limiting ongoing applicability. |
| **Prescience** | low | Perspecta raised funding and persisted through at least 2002 (adding XML support) but never achieved mainstream success; Aberdeen's implicit prediction of viability was only partially borne out. |

---

## Data Tables Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study-level metadata and assessments |
| entities.csv | 2 | Organizations referenced (Perspecta Inc., Aberdeen Group) |
| technologies.csv | 4 | Technologies referenced (OLAP-I, SmartContent, Java, Internet) |
| observations.csv | 8 | Extracted analytical observations |
| codes.csv | 21 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
entities = pd.read_csv(os.path.join(base, 'data/entities.csv'))
technologies = pd.read_csv(os.path.join(base, 'data/technologies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))
codes = pd.read_csv(os.path.join(base, 'data/codes.csv'))

print(f"Observations: {len(observations)}")
print(observations['observation_type'].value_counts())
```

---

## Frictionless Validation

```bash
pip install frictionless
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group. (1997). *Perspecta Inc. — September 1997*. Aberdeen Group Research Profile.
> Archived: https://web.archive.org/web/19981205164833/http://www.aberdeen.com:80/research/abstract/97090171.htm
> Archival package DOI: [PENDING — assign via Zenodo]

---

## Methodology Summary

This study is a vendor product profile authored by Aberdeen Group analyst Matt Nerney. The methodology consists of industry analysis and expert opinion — Aberdeen's standard approach for single-vendor product profiles in 1997. No primary survey data or quantitative benchmarks are included; the study is an abstract-length endorsement based on Aberdeen's analyst assessment of Perspecta's technology and market positioning.

> **Note:** This study is very short (258 words — abstract only). The full document text is preserved in `source/original_text.md`.
