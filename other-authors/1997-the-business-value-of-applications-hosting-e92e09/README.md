# The Business Value of Applications Hosting

**Aberdeen Group Research Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Author | Aberdeen Group |
| Date | September 1997 |
| Type | white-paper (vendor profile) |
| Domain | application-hosting-outsourcing |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source | [Wayback Machine](https://web.archive.org/web/19971007155811/http://www.aberdeen.com:80/secure/profiles/1997/interlia/body.htm) |
| Word Count | 2,261 |

---

## Abstract

Aberdeen Group profiles Interliant, a Lotus Notes Net Service Provider Alliance Partner (NSPAP), articulating the economic and operational case for outsourcing groupware hosting to specialist providers. The study documents how enterprises can eliminate the complexity of wide-area network build-out by delegating Lotus Notes and Domino hosting to Interliant, which managed over 20,000 Notes databases for 2,000+ customers globally. Aberdeen concludes Interliant is best-positioned to manage hosted application infrastructure.

> **Historical significance:** This study is one of the earliest independent analyst assessments of commercial application hosting, predating the term "cloud computing" by a decade. The business case articulated — economies of scale, technology refresh, time-to-market, core competency focus — is identical to the modern SaaS value proposition.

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
| entities | data/entities.csv | 8 | Named organizations with current status |
| technologies | data/technologies.csv | 8 | Technologies with lifecycle status |
| observations | data/observations.csv | 20 | Structured analytical observations |
| codes | data/codes.csv | 18 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
entities = pd.read_csv('data/entities.csv')
observations = pd.read_csv('data/observations.csv')

# Show entity fates
print(entities[['entity_name', 'status', 'successor']].to_string())

# Show predictions vs outcomes
predictions = observations[observations['observation_type'] == 'viability-prediction']
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(f"Predictions: {len(predictions)}, Outcomes: {len(outcomes)}")
```

---

## Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group. (1997, September). *The Business Value of Applications Hosting*. Aberdeen Group Vendor Profile. Archived: https://web.archive.org/web/19971007155811/http://www.aberdeen.com:80/secure/profiles/1997/interlia/body.htm. Packaged by Archival Ingest Skill v13, 2026. DOI: [pending]

---

## Methodology

Field research (enterprise CIO and IT manager interviews), industry analysis, competitive profiling, and expert opinion. Aberdeen documents four core NSP value proposition factors and evaluates Interliant's service capabilities against each. The study presents verbatim customer quotes supporting the outsourcing thesis.
