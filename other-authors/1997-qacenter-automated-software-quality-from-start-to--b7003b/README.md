# QACenter: Automated Software Quality From Start to Finish

**Archival Dataset — Aberdeen Group Research Study (1997)**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | qacenter-automated-software-quality-from-start-to--b7003b |
| **Author** | Aberdeen Group |
| **Date** | January 1997 |
| **Type** | Market Study / Product Profile |
| **Domain** | Automated Software Testing |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Source** | [Wayback Machine](https://web.archive.org/web/19970604113125/http://www.aberdeen.com:80/secure/profiles/1997/cqa/body.htm) |
| **Word Count** | ~3,911 |

---

## Abstract

Aberdeen Group profiles Compuware's QACenter, a comprehensive automated software testing suite spanning client-server and mainframe platforms. The study documents QACenter's component tools (QARun, QAStress, QALoad, QADirector, QATrack, QAHiperstation, QAPlayback), evaluates competitive position against Mercury Interactive and SQA/Segue, and presents Aberdeen research showing automated testing can reduce testing cycles and costs by 50-75%.

---

## Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | high |
| Relevance | medium |
| Prescience | medium |

---

## Data Tables

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 6 |
| Technologies | data/technologies.csv | 15 |
| Observations | data/observations.csv | 25 |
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

> Aberdeen Group. *QACenter: Automated Software Quality From Start to Finish*. Aberdeen Group, January 1997. Archived: https://web.archive.org/web/19970604113125/http://www.aberdeen.com:80/secure/profiles/1997/cqa/body.htm. Archival dataset DOI: [PENDING — assign via Zenodo].

---

## Methodology

This study uses **industry analysis** and **competitive profiling** methodology. Aberdeen Group evaluated Compuware QACenter against a framework of automated testing criteria and compared it against Mercury Interactive, SQA, and Segue. Study includes quantified Aberdeen research findings (50-75% cost reduction, 1/3 of development budget for testing).
