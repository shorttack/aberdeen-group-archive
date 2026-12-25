# The New AS/400e series: Breaking Current Enterprise Scalability Barriers And Historic Perceptions

**Archival Data Package** | Aberdeen Group, August 19, 1997 | Archived by Archive-19 Batch 2

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | `1997-the-new-as-400e-series-aa9cac` |
| **Author** | Aberdeen Group |
| **Date** | August 19, 1997 (day of IBM announcement) |
| **Type** | Announcement Profile |
| **Domain** | IBM Midrange Computing / Enterprise Server |
| **License** | CC-BY-4.0 |
| **Source File** | 1997 The New AS_400e series apr.pdf |
| **Word Count** | 3,843 |
| **Wayback URL** | https://web.archive.org/web/19971007155904/http://www.aberdeen.com:80/secure/profiles/1997/ibm/body.htm |

## Abstract

Aberdeen Group provides a day-of-announcement analysis of IBM's new AS/400e series, evaluating its breakthrough 12-way PowerPC SMP architecture, OS/400 V4.1, and benchmark results showing over 25,000 TPC-C tpm — exceeding the Sun UltraEnterprise 6000 (16-CPU) at 23,000 tpm. Aberdeen concludes the AS/400e series has fixed the platform's most glaring limitation and positions IBM to re-ignite AS/400 revenue growth at 20%+ annually, with compelling cases for e-business, Y2K replacement, and SAP R/3 deployments.

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Published on IBM announcement day, this is the primary independent analytical record of the AS/400e transition — the moment IBM broke the 4-CPU scalability ceiling with detailed benchmark data unavailable in IBM marketing materials. |
| **Relevance** | high | The architectural decisions (64-bit PowerPC, SMP scalability, TIMI portability) documented here underpin the IBM i/Power Systems platform still in active production today with IBM i 7.5 (2022). |
| **Prescience** | high | Aberdeen's prediction of AS/400 revenue re-ignition proved correct — the platform survived through multiple rebrands to IBM i (active 2026); the 70% end-1998 performance improvement claim was consistent with IBM's subsequent roadmap. |

## Data Tables

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study metadata with ratings |
| entities.csv | 11 | IBM, Sun, HP, SGI, DEC, Netscape, SAP, J.D. Edwards, SSA, Lotus, Aberdeen |
| technologies.csv | 11 | AS/400e, OS/400 V4R1, PowerPC AS, SAP R/3, Domino, Java, TPC-C, DB2/400, etc. |
| observations.csv | 26 | Benchmarks, predictions, framework factors, actual outcomes |
| codes.csv | 23 | Controlled vocabulary |

## Key Benchmarks

| Metric | AS/400e 650 (12-way) | Sun UltraEnterprise 6000 (16-CPU) |
|--------|---------------------|-----------------------------------|
| TPC-C tpm | >25,000 | ~23,000 |
| SAP R/3 SD users | 2,400 | Comparable |
| Memory max | 20 GB | 2-4 GB (32-bit limit) |

## Load Example

```python
import pandas as pd
obs = pd.read_csv("data/observations.csv")
benchmarks = obs[obs["observation_type"] == "benchmark-result"]
print(benchmarks[["metric_name","metric_value","year_observed"]])
```

## Citation

> Aberdeen Group. (1997, August 19). *The New AS/400e series: Breaking Current Enterprise Scalability Barriers And Historic Perceptions*. Aberdeen Group Research. Archived: https://web.archive.org/web/19971007155904/http://www.aberdeen.com:80/secure/profiles/1997/ibm/body.htm. Dataset DOI: [pending Zenodo deposit]
