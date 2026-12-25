# Oracle8: The Database For Network Computing

**Archival Dataset — Aberdeen Group Research, 1997**
**Author: Peter S. Kastner (PSK)**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 1997-oracle8-the-database-for-network-computing-674c9d |
| **Title** | Oracle8: The Database For Network Computing |
| **Author** | Peter S. Kastner (Aberdeen Group) |
| **Date** | 1997-12-10 |
| **Type** | market-study |
| **Subject Domain** | database-technology |
| **Methodology** | industry-analysis, competitive-profiling, expert-opinion, benchmarking |
| **Source File** | 1997 Oracle8_ The Database For Network Computing PSK pr.pdf |
| **License** | CC-BY-4.0 |
| **Wayback URL** | https://web.archive.org/web/19971210211635/http://www.aberdeen.com:80/secure/profiles/1997/oracle8/body.htm |

---

## Abstract

This 1997 Aberdeen Group profile authored by Peter S. Kastner evaluates Oracle8 at its June 1997 GA release. Kastner argues that Oracle8 defines a new standard for network computing databases with a three-dimensional design framework: scalability (10,000+ users per node, hundreds of terabytes, order-of-magnitude query performance gains), flexibility (object-relational technology, data cartridges, extensible types), and manageability (partition-based backup/recovery, automated failover, incremental backup). The study positions Oracle8 as the database server component of Oracle's Network Computing Architecture and predicts continued object-relational evolution over 1-2 years.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | PSK's Oracle8 assessment was one of the first independent analyst evaluations of the object-relational database model at commercial scale; influential in enterprise database procurement decisions of 1997-1999. |
| **Relevance** | high | The scalability/flexibility/manageability framework articulated here remains the dominant lens for evaluating modern cloud databases; Oracle8's object-relational innovations evolved directly into modern Oracle Database and influenced PostgreSQL. |
| **Prescience** | high | PSK predicted Oracle would add further object-relational features and improve object access performance over 1-2 years; Oracle8i (1998) delivered Java VM and XML, Oracle9i (2001) added RAC—confirming the prediction. |

---

## Data Tables

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 5 |
| Technologies | data/technologies.csv | 9 |
| Observations | data/observations.csv | 22 |
| Codes | data/codes.csv | 20 |

---

## Quick Load (Python)

```python
import pandas as pd
studies = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')
benchmarks = observations[observations['observation_type'] == 'benchmark-result']
print(f"Benchmarks: {len(benchmarks)}")
```

---

## Citation

> Kastner, Peter S. (1997). *Oracle8: The Database For Network Computing*. Aberdeen Group Research.
> Archived: https://web.archive.org/web/19971210211635/http://www.aberdeen.com:80/secure/profiles/1997/oracle8/body.htm
> Dataset DOI: [pending Zenodo deposit]

---

*Archived by Archival Ingest Skill v13 — 2026-03-15*
