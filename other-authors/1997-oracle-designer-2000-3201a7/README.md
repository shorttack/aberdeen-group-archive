# Oracle Designer/2000

**Archival Dataset — Aberdeen Group Research, 1997**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 1997-oracle-designer-2000-3201a7 |
| **Title** | Oracle Designer/2000 |
| **Author** | Aberdeen Group |
| **Date** | 1997-06-04 |
| **Type** | market-study |
| **Subject Domain** | application-development |
| **Methodology** | industry-analysis, competitive-profiling, expert-opinion |
| **Source File** | 1997 Oracle Designer_2000 pr.pdf |
| **License** | CC-BY-4.0 |
| **Wayback URL** | https://web.archive.org/web/19970604113039/http://www.aberdeen.com:80/secure/profiles/1997/oracle2/body.htm |

---

## Abstract

This 1997 Aberdeen Group profile evaluates Oracle Designer/2000, Oracle's flagship CASE and application modeling tool. Aberdeen finds that the market has shifted from upper-CASE methodology tools toward second-generation Client-server Application Development Environments (CADEs), and positions Designer/2000 as the leading data-focused design toolset due to its deep integration with Developer/2000, support for Internet application generation, and code generation capabilities for multiple target environments.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Aberdeen's assessment of the CASE-to-CADE transition was a pivotal market signal in 1997; this study defined the evaluation framework that IS shops used to select design toolsets during the client-server and early web era. |
| **Relevance** | low | Oracle Designer/2000 reached end of life in April 2018; the client-server application development paradigm it represented has been entirely superseded by web frameworks, cloud-native development, and low-code platforms. |
| **Prescience** | medium | Aberdeen predicted Designer/2000 would help Oracle dominate Internet development tooling—this proved incorrect as Java/J2EE, open source frameworks, and later web frameworks displaced Oracle's proprietary toolchain by the mid-2000s. |

---

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | data/studies.csv | 1 | Study-level metadata with ratings |
| Entities | data/entities.csv | 7 | Companies and organizations |
| Technologies | data/technologies.csv | 8 | Technologies referenced |
| Observations | data/observations.csv | 18 | Analytical observations and predictions |
| Codes | data/codes.csv | 20 | Controlled vocabulary |

---

## Quick Load (Python)

```python
import pandas as pd
studies = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')
print(f"Study: {studies['title'].iloc[0]}")
print(f"Observations: {len(observations)}")
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group. (1997). *Oracle Designer/2000*. Aberdeen Group Research.
> Archived: https://web.archive.org/web/19970604113039/http://www.aberdeen.com:80/secure/profiles/1997/oracle2/body.htm
> Dataset DOI: [pending Zenodo deposit]

---

*Archived by Archival Ingest Skill v13 — 2026-03-15*
