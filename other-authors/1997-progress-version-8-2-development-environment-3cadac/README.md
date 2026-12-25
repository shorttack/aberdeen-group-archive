# Progress Version 8.2 Development Environment

**Archival Dataset — Aberdeen Group Research Study (1997)**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | progress-version-8-2-development-environment-3cadac |
| **Author** | Aberdeen Group (Karen D. Moser) |
| **Date** | September 1997 |
| **Type** | Market Study / Product Profile |
| **Domain** | Application Development Environments |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Source** | [Wayback Machine](https://web.archive.org/web/19981206130756/http://www.aberdeen.com:80/research/abstract/97090159.htm) |
| **Word Count** | ~235 (abstract only) |

---

## Abstract

Aberdeen Group evaluates Progress Software's Version 8.2 application development environment (ADE) and relational database engine against key IS buyer criteria including scalability, flexibility, legacy integration, and multi-tier architecture. The study concludes that Progress 8.2 delivers meaningful performance and scalability improvements enabling enterprise-scale deployment while simultaneously supporting emerging Java and Web platforms. Aberdeen positions Progress 8.2 as meeting the core requirements of serious ADE buyers in 1997.

---

## Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | medium |
| Relevance | low |
| Prescience | medium |

---

## Data Tables

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 2 |
| Technologies | data/technologies.csv | 4 |
| Observations | data/observations.csv | 15 |
| Codes | data/codes.csv | 18 |

---

## Quick Load (Python)

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
entities = pd.read_csv('data/entities.csv')
technologies = pd.read_csv('data/technologies.csv')
observations = pd.read_csv('data/observations.csv')
codes = pd.read_csv('data/codes.csv')

print(studies[['title', 'author', 'date', 'importance', 'relevance', 'prescience']])
print(f"\nObservations by type:\n{observations['observation_type'].value_counts()}")
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group (Karen D. Moser). *Progress Version 8.2 Development Environment*. Aberdeen Group, September 1997. Archived: https://web.archive.org/web/19981206130756/http://www.aberdeen.com:80/research/abstract/97090159.htm. Archival dataset DOI: [PENDING — assign via Zenodo].

---

## Methodology

This study uses **industry analysis** methodology. Aberdeen Group evaluated the Progress Version 8.2 ADE against a framework of IS buyer criteria including scalability, flexibility, performance, legacy integration, multi-tier architecture support, and OLTP capability. The study is a product profile/vendor assessment rather than an independent benchmark.
