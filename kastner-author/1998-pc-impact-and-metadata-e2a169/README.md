# Don't Fall for the Siren-Song Price of Under-powered Desktop PCs

**Study ID:** `1998-pc-impact-and-metadata-e2a169`
**Author:** Peter S. Kastner (CIO, Aberdeen Group)
**Date:** September 10, 1998
**Type:** Impact Brief
**Source:** `1998 PC Impact and metadata.pdf`

## Overview

This data package contains the structured archival output for a 1998 Aberdeen Group Impact Brief in which Peter S. Kastner argues against corporate adoption of sub-$1,000 PCs. The brief recommends that IS executives invest in higher-specification desktops -- specifically a 400 MHz Pentium II with 128 MB RAM and a 17-inch monitor -- to maximize the 3-5 year useful economic life of corporate PCs.

The argument is grounded in Aberdeen's internal research showing that desktop workloads were growing rapidly due to software version upgrades, Internet/Intranet services, email volume, and background systems management tasks. A 233 MHz Pentium II with 32 MB RAM, considered "superb" a year earlier, was already becoming inadequate.

## Package Structure

```
1998-pc-impact-and-metadata-e2a169/
  datapackage.json          Frictionless Data Package descriptor
  README.md                 This file
  data/
    studies.csv             Study-level metadata (1 row, 16 fields)
    entities.csv            Organizations and persons referenced (5 rows)
    technologies.csv        Technologies discussed (17 rows)
    observations.csv        Structured observations and outcomes (41 rows)
    codes.csv               Code definitions for all coded fields (35 rows)
  schema/
    schema_org.json         Schema.org JSON-LD metadata
  source/
    original_text.md        Full original text with appended metadata
  scripts/
    demo_analysis.py        Validation and demo analysis script
```

## Data Files

### studies.csv
One row containing all study-level metadata including title, author, date, methodology, abstract, and editorial ratings for importance (3/5), relevance (2/5), and prescience (3/5).

### entities.csv
Five entities extracted from the study:
- **Aberdeen Group** -- Technology research firm, publisher of this brief (acquired 2008)
- **Intel** -- Processor manufacturer (active)
- **Microsoft** -- Software publisher (active)
- **Peter S. Kastner** -- Author and Aberdeen CIO
- **Global 1000** -- Reference corporate cohort

### technologies.csv
Seventeen technologies referenced in the study, spanning processors (Pentium II, Celeron, 486), operating systems (Windows 95/98, NT 5.0), productivity software (Office 97/2000), browsers (IE 4.0/5.0), email (Outlook 98), and network protocols (TCP/IP, NetBEUI, SNMP, 10 Mbps Ethernet). Each includes lifecycle status at study time and current status.

### observations.csv
Forty-one structured observations including:
- Market data (PC prices, CPU speeds, memory configurations)
- Performance assessments (desktop adequacy ratings)
- Workload measurements (virtual memory usage, software stacks)
- Viability predictions (future software releases, hardware recommendations)
- Actual outcomes (retrospective validation of predictions)

### codes.csv
Thirty-five code definitions covering methodology codes (CITED, QUAL, INTERNAL, INFERRED, RETRO), observation types, entity types, entity statuses, lifecycle stages, and confidence levels.

## Editorial Ratings

| Dimension | Score | Rationale |
|-----------|-------|-----------|
| Importance | 3/5 | Vendor-adjacent analyst brief with limited original data; represents common 1998 industry viewpoint |
| Relevance | 2/5 | Specific hardware recommendations entirely obsolete; TCO principle now standard practice |
| Prescience | 3/5 | Correctly predicted growing software demands; "welded case" model anticipated sealed devices; but Moore's Law eventually made cheap PCs viable |

## Usage

Run the validation script:

```bash
python scripts/demo_analysis.py
```

This will validate CSV structure, check referential integrity across tables, and print summary statistics.

## Provenance

- **Archival Ingest Skill version:** v13
- **Ingest date:** 2026-03-15
- **Package format:** Frictionless Data Package (tabular-data-package profile)
- **Schema:** Schema.org JSON-LD (ScholarlyArticle)
