# SAP R/3 on Wintel Servers: To NT or Not to NT...That is the Question

**Archival Dataset — Aberdeen Group Research Study (1997)**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | sap-r-3-on-wintel-servers-712986 |
| **Author** | Aberdeen Group |
| **Date** | March 1997 |
| **Type** | Performance Benchmark / Market Study |
| **Domain** | Enterprise Resource Planning (ERP) |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Source** | [Wayback Machine](https://web.archive.org/web/19970604113025/http://www.aberdeen.com:80/secure/profiles/1997/sap/sap.htm) |
| **Word Count** | ~2,958 |

---

## Abstract

Aberdeen Group analyzes SAP R/3 SD benchmark results on Windows NT/Intel servers. Reviews three SAP-certified benchmarks from HP and Data General (900+ users; 4,717 SAPS peak), assesses NT readiness for 250-500 user deployments, compares Wintel against Unix price-performance, and predicts NT will challenge Unix across all performance tiers within 12-18 months.

---

## Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | high |
| Relevance | medium |
| Prescience | high |

---

## Key Benchmark Data

| System | Users | SAPS | DB | OS |
|--------|-------|------|----|----|
| Data General Avion 4900 (4-way PP200) | 936 | 4,717 | Oracle 7.2.2.4 | WinNT 3.51 |
| HP NetServer LX Pro (4-way PP200) | 900 | 4,544 | Oracle 7.2 | WinNT 3.51 |
| HP NetServer LX Pro (4-way PP200) | 774 | 3,900 | SQL Server 6.5 | WinNT 4.0 |
| Sun UltraE6000 (20-way UltraSPARC) | 1,800 | ~9,000+ | Oracle 7 | Solaris |

---

## Data Tables

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 13 |
| Technologies | data/technologies.csv | 10 |
| Observations | data/observations.csv | 23 |
| Codes | data/codes.csv | 18 |

---

## Quick Load (Python)

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')

benchmarks = observations[observations['observation_type'] == 'benchmark-result']
print(benchmarks[['metric_name', 'metric_value']].to_string())
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group. *SAP R/3 on Wintel Servers: To NT or Not to NT...That is the Question*. Aberdeen Group, March 1997. Archived: https://web.archive.org/web/19970604113025/http://www.aberdeen.com:80/secure/profiles/1997/sap/sap.htm. Archival dataset DOI: [PENDING — assign via Zenodo].
