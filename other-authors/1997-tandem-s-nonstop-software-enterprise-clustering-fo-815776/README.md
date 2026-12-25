# Tandem's NonStop Software: Enterprise Clustering For NT, Too

**Aberdeen Group Research Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Author | Aberdeen Group |
| Date | May 14, 1997 |
| Type | white-paper (announcement profile) |
| Domain | high-availability-clustering |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source | [Wayback Machine](https://web.archive.org/web/19970604112756/http://www.aberdeen.com:80/secure/profiles/1997/tandem1/body.htm) |
| Word Count | 2,952 |

---

## Abstract

Aberdeen Group evaluates Tandem's announcement of NonStop Software for Clustered Computing, which brings Tandem's 22-year fault-tolerant computing expertise to Windows NT server clusters. The study compares NonStop SQL/MX, NonStop Tuxedo, and NonStop Services against Microsoft's Wolfpack clustering, concluding that Wolfpack alone is insufficient for mission-critical applications and that Tandem's approach enables 16-node NT clusters with dramatically reduced downtime. Aberdeen predicts Tandem will become the clustering leader for business-critical NT computing.

---

## Document Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | high |
| Relevance | medium |
| Prescience | high |

---

## Key Benchmark: Relative Downtime Comparison

| Configuration | Relative Downtime | Nodes |
|---------------|-------------------|-------|
| NonStop Himalaya | 1X (baseline) | N/A |
| NonStop Software on NT | 6X | up to 16 |
| NT Server + Wolfpack Phase 1 | 20X | 2 |
| Plain NT Server | 50X | 1 |

*Source: Tandem Computers model, May 1997*

---

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| studies | data/studies.csv | 1 | Study-level metadata with ratings |
| entities | data/entities.csv | 7 | Named organizations with current status |
| technologies | data/technologies.csv | 9 | Technologies with lifecycle status |
| observations | data/observations.csv | 20 | Structured analytical observations |
| codes | data/codes.csv | 18 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')

# Show benchmark results
benchmarks = observations[observations['observation_type'] == 'benchmark-result']
print(benchmarks[['metric_name', 'metric_value']].to_string())
```

---

## Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group. (1997, May 14). *Tandem's NonStop Software: Enterprise Clustering For NT, Too*. Aberdeen Group Announcement Profile. Archived: https://web.archive.org/web/19970604112756/http://www.aberdeen.com:80/secure/profiles/1997/tandem1/body.htm. Packaged by Archival Ingest Skill v13, 2026. DOI: [pending]

---

## Methodology

Industry analysis, competitive profiling (NonStop vs Wolfpack), benchmarking (TPC-C scalability; relative downtime model), and expert opinion. This announcement profile evaluates a specific product announcement (May 14, 1997) and includes quantitative performance comparisons and architectural analysis of three NonStop Software components.
