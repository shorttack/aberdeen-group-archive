# Unisys 'Benchmark Gorilla' Sets New SAP Standard on Windows- and Intel-based ES7000 Database Server

**Aberdeen Group Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 2001-unisys-benchmark-gorilla-sets-new-sap-and-intel-ba-19cf5a |
| **Author** | Robert Dorin |
| **Date** | November 2001 |
| **Type** | Market Study (Impact) |
| **Domain** | Enterprise Servers |
| **License** | CC-BY-4.0 |
| **Source** | Aberdeen Group |
| **Wayback URL** | https://web.archive.org/web/20021217034337/http://www.aberdeen.com:80/ab_abstracts/2001/11/11012758.htm |

---

## Abstract

In November 2001, Aberdeen Group profiled Unisys Corporation's achievement of 24,000 SD concurrent users on a 32-processor ES7000 Windows/Intel server running SAP. The study positions Unisys as the 'benchmark gorilla' for Windows-based enterprise scalability and argues that the ES7000 offers compelling price-performance advantages over Unix-based systems for high-end applications.

---

## Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | medium | Milestone benchmark result for Windows/Intel at a time when the platform's enterprise credibility was contested. |
| **Relevance** | low | Specific hardware architecture is superseded; modern SAP HANA runs on in-memory Linux infrastructure. |
| **Prescience** | medium | Unisys maintained relevance but ultimately exited hardware; Windows/Intel didn't fully displace Unix/RISC at the highest end. |

---

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with ratings |
| `data/entities.csv` | 5 | Organizations: Unisys, SAP, Microsoft, Intel, Aberdeen |
| `data/technologies.csv` | 5 | ES7000, Datacenter 2000, SQL Server 2000, SAP SD, Xeon |
| `data/observations.csv` | 11 | Structured analytical observations |
| `data/codes.csv` | 18 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd

base = "path/to/2001-unisys-benchmark-gorilla-sets-new-sap-and-intel-ba-19cf5a"
observations = pd.read_csv(f"{base}/data/observations.csv")

# Filter to benchmark results
benchmarks = observations[observations.observation_type == "benchmark-result"]
print(benchmarks[["metric_name", "metric_value"]])
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Dorin, Robert. *Unisys 'Benchmark Gorilla' Sets New SAP Standard on Windows- and Intel-based ES7000 Database Server*. Aberdeen Group Impact, November 2001. Archived: https://web.archive.org/web/20021217034337/http://www.aberdeen.com:80/ab_abstracts/2001/11/11012758.htm. Re-packaged under CC-BY-4.0 by the Aberdeen Group Archive project, 2026. DOI: [pending]
