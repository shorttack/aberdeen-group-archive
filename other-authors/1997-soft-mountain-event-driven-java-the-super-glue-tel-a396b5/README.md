# Soft Mountain -- Event Driven Java: The Super-Glue Telecoms Require

**Aberdeen Group Archival Dataset**

| Field | Value |
|-------|-------|
| Author | Traver H. Kennedy (Aberdeen Group) |
| Date | 1997 |
| Type | market-study |
| Domain | telecom-middleware |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Study ID | `soft-mountain-java-a396b5` |
| Word Count | ~150 (abstract) |

## Abstract

Aberdeen Group profiles Soft Mountain's real-time event-driven Java software platform designed to help telecommunications carriers and ISPs integrate heterogeneous network elements into a cohesive service delivery infrastructure. The solution addresses the challenge of provisioning new services across decentralized non-homogeneous networks while integrating with legacy billing and management systems.

## Document Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | low |
| Relevance | low |
| Prescience | **medium** |

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata with ratings |
| `data/entities.csv` | 2 | Soft Mountain, Aberdeen Group |
| `data/technologies.csv` | 3 | Java, Soft Mountain platform, Telecom OSS/BSS |
| `data/observations.csv` | 9 | Technology assessments, expert opinions, predictions, outcomes |
| `data/codes.csv` | 20 | Controlled vocabulary |

## Load Example (Python)

```python
import pandas as pd

studies      = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')
print(studies[['title', 'importance', 'prescience']].to_string())
print(f"\nObservations by type:\n{observations['observation_type'].value_counts()}")
```

## Validation

```bash
frictionless validate datapackage.json
```

## Demo Analysis

```bash
python scripts/demo_analysis.py
```

## Citation

> Kennedy, Traver H. (1997). *Soft Mountain -- Event Driven Java: The Super-Glue Telecoms Require*. Aberdeen Group.
> Archived dataset DOI: [pending Zenodo deposit]
> Source URL: https://web.archive.org/web/19981201074009/http://www.aberdeen.com:80/research/abstract/97100188.htm
> Archival Ingest: v13 | Processed: 2026-03-15

## Methodology

Short vendor profile abstract. Aberdeen analyst Traver H. Kennedy identifies the telecom network integration problem and profiles Soft Mountain's Java-based event-driven solution. No quantitative data presented; methodology is qualitative expert opinion and industry analysis.
