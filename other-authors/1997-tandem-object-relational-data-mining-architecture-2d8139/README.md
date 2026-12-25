# Tandem Object Relational Data Mining Architecture: Making The Data Mining Promise A Reality

**Aberdeen Group Research Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Author | Aberdeen Group |
| Date | February 11, 1997 |
| Type | white-paper (vendor profile) |
| Domain | data-mining-architecture |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source | [Wayback Machine](https://web.archive.org/web/19970604113207/http://www.aberdeen.com:80/secure/profiles/1997/tandem/body.htm) |
| Word Count | 2,911 |

---

## Abstract

Aberdeen Group profiles Tandem Computers' Object Relational Data Mining architecture, which integrates data mining algorithms directly into the RDBMS to eliminate the need for separate flat-file extracts. The study evaluates Tandem's partnerships with five data mining vendors (Angoss, Data Distilleries, Magnify, NeoVista, Syllogic) and its Directional Consulting services, concluding that the architecture offers an enterprise-grade end-to-end solution particularly suited to large datasets in finance, retail, insurance, and telecommunications. Aberdeen assesses the initiative as potentially establishing a de facto standard SQL interface between data mining tools and relational databases.

---

## Document Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | high |
| Relevance | high |
| Prescience | medium |

---

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| studies | data/studies.csv | 1 | Study-level metadata with ratings |
| entities | data/entities.csv | 13 | Named organizations with current status |
| technologies | data/technologies.csv | 9 | Technologies with lifecycle status |
| observations | data/observations.csv | 21 | Structured analytical observations |
| codes | data/codes.csv | 18 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
entities = pd.read_csv('data/entities.csv')
technologies = pd.read_csv('data/technologies.csv')
observations = pd.read_csv('data/observations.csv')
codes = pd.read_csv('data/codes.csv')

# Show observations by type
print(observations['observation_type'].value_counts())

# Show entity fate
print(entities[['entity_name','status','successor']].to_string())
```

---

## Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group. (1997, February 11). *Tandem Object Relational Data Mining Architecture: Making The Data Mining Promise A Reality*. Aberdeen Group Vendor Profile. Archived: https://web.archive.org/web/19970604113207/http://www.aberdeen.com:80/secure/profiles/1997/tandem/body.htm. Packaged by Archival Ingest Skill v13, 2026. DOI: [pending]

---

## Methodology

Field research (IS executive and data mining practitioner interviews), industry analysis, and competitive profiling. Aberdeen documents a four-phase data mining life-cycle framework and evaluates Tandem's ORDM architecture against each phase. The study is noteworthy for anticipating in-database analytics by nearly two decades.
