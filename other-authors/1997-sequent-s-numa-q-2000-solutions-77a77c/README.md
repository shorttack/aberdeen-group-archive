# Sequent's NUMA-Q 2000 Solutions: RAS Plus Technology Investment Protection

**Archival Dataset — Aberdeen Group Research Study (April 30, 1997)**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | sequent-s-numa-q-2000-solutions-77a77c |
| **Author** | Aberdeen Group |
| **Date** | April 30, 1997 (Vol. 10 / No. 5) |
| **Type** | Product Viewpoint / Market Study |
| **Domain** | Enterprise Server Architectures |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Source** | [Wayback Machine](https://web.archive.org/web/19970604112217/http://www.aberdeen.com:80/secure/viewpnts/1997/v10n5/body.htm) |
| **Word Count** | ~2,968 |

---

## Abstract

Aberdeen Group evaluates Sequent Computer Systems' NUMA-Q 2000 server architecture — a fusion of SMP/MPP technologies using Intel Pentium Pro quads connected by the 1 GB/sec IQ-Link interconnect, scalable to 252 processors. Reports order-of-magnitude performance improvements over prior Symmetry systems and up to 10,000 concurrent user sessions. Predicts all hardware suppliers will adopt fusion/NUMA technology within 2-5 years. Sequent was acquired by IBM in 1999 for $810M.

---

## Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | high |
| Relevance | low |
| Prescience | medium |

---

## Key Performance Data

| Metric | Value |
|--------|-------|
| Max processors (NUMA-Q 2000) | 252 (63 quads) |
| Performance vs Symmetry | ~10x improvement |
| Internet session capacity | 10,000 sessions @ 35% CPU |
| Backup throughput | 500 GB/hour |
| Max RAM | 64 GB |
| Max storage | 100 terabytes |

---

## Data Tables

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 13 |
| Technologies | data/technologies.csv | 12 |
| Observations | data/observations.csv | 23 |
| Codes | data/codes.csv | 18 |

---

## Quick Load (Python)

```python
import pandas as pd

observations = pd.read_csv('data/observations.csv')
predictions = observations[observations['observation_type'].isin(['viability-prediction', 'actual-outcome'])]
print(predictions[['obs_id', 'metric_name', 'metric_value', 'confidence']])
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group. *Sequent's NUMA-Q 2000 Solutions: Reliability, Availability, Scalability Plus Technology Investment Protection*. Aberdeen Group Vol. 10/No. 5, April 30, 1997. Archived: https://web.archive.org/web/19970604112217/http://www.aberdeen.com:80/secure/viewpnts/1997/v10n5/body.htm. Archival dataset DOI: [PENDING — assign via Zenodo].
