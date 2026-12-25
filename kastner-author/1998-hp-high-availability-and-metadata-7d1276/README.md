# Archival Ingest: Aberdeen Group Flash Report on HP High Availability (1998)

**Study ID:** `1998-hp-high-availability-and-metadata-7d1276`

**Ingest version:** Archival Ingest Skill v13

**Generated:** 2026-03-15

## Overview

This package contains a structured, machine-readable archival dataset extracted from an October 1998 Aberdeen Group advisory report to Hewlett-Packard on high availability (HA) marketing strategy. The report documented field research findings, competitive assessments, and strategic recommendations for HP's enterprise server HA positioning across Unix and Windows NT platforms.

## Source Document

- **Title:** Aberdeen Group Flash Report: High Availability Marketing Messages
- **Date:** October 28, 1998
- **Authors:** Peter Kastner, Thomas Willmott, John Logan (Aberdeen Group, Inc.)
- **HP Participants:** Jim Murphy, Grant Dodson, Jody Stiely, Gary Price, Bonnie Rogers, Wesley Sawyer, John Atwell, Jennifer Carr
- **Original file:** `1998 HP high availability and metadata.pdf`

## Package Contents

```
.
├── README.md                  # This file
├── datapackage.json           # Frictionless Data Package descriptor
├── data/
│   ├── studies.csv            # Study metadata (1 row, 16 fields)
│   ├── entities.csv           # Organizations and people (17 entities)
│   ├── technologies.csv       # Technologies discussed (11 technologies)
│   ├── observations.csv       # Extracted observations (35 observations)
│   └── codes.csv              # Code definitions for observation types,
│                              #   methodology codes, and lifecycle stages
├── schema/
│   └── schema_org.json        # Schema.org JSON-LD metadata
├── source/
│   └── original_text.md       # Full original text with appended metadata
└── scripts/
    └── demo_analysis.py       # Validation and analysis script
```

## Data Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies | 1 | Study-level metadata with importance, relevance, and prescience scores |
| entities | 17 | Organizations (HP, IBM, Sun, Compaq, etc.) and key individuals |
| technologies | 11 | Technologies discussed (MC/ServiceGuard, Windows NT, HP-UX, clustering, etc.) |
| observations | 35 | Market research findings, competitive assessments, predictions, and actual outcomes |
| codes | 28 | Definitions for methodology, observation type, entity status, and lifecycle codes |

## Scoring

| Dimension | Score | Summary |
|-----------|-------|---------|
| Importance | 0.72 | Captures a pivotal moment in enterprise HA strategy during the Unix-to-NT transition |
| Relevance | 0.55 | End-to-end availability thinking prefigured cloud-native resilience; services-over-boxes anticipated SRE |
| Prescience | 0.68 | Correctly predicted NT HA improvements, end-to-end dominance, Sun/Compaq trajectories, and messaging shifts |

## Key Themes

1. **End-to-end vs. box-level HA:** The report argued HP should differentiate by promoting holistic, stack-wide availability rather than single-server uptime -- a concept that became foundational in modern distributed systems.

2. **Platform convergence:** The tension between Unix (strong HA) and NT (weaker HA, larger market) foreshadowed decades of platform convergence culminating in Linux dominance and cloud abstraction.

3. **Services as competitive moat:** The insight that services components raise the bar for hardware-only competitors anticipated the industry shift toward managed services, SRE, and cloud operations.

4. **Messaging and audience:** The recommendation to move from "five nines" jargon to business-understandable language anticipated SLA-driven and error-budget-based communication in cloud computing.

## Usage

### Quick validation

```bash
cd /path/to/1998-hp-high-availability-and-metadata-7d1276
python3 scripts/demo_analysis.py
```

### Load data in Python

```python
import csv

with open('data/observations.csv', newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row['obs_id'], row['observation_type'], row['metric_name'])
```

### Load as Frictionless Data Package

```python
from frictionless import Package

package = Package('datapackage.json')
for resource in package.resources:
    print(resource.name, resource.read_rows())
```

## License

This dataset is released under [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/).

## Provenance

Extracted and structured by Archival Ingest Skill v13. The original document was an advisory report from Aberdeen Group to Hewlett-Packard. Entity status information and actual outcome observations are based on publicly available historical records as of March 2026.
