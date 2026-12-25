# Better Performance and Lower Prices Through TPC Benchmarks

**Study ID:** `1992-tpc-benchmarks-vp-745fa1`
**Author:** Aberdeen Group
**Date:** March 15, 1992
**Type:** ViewPoint (industry analysis)
**License:** CC-BY-4.0

---

## Overview

This package archives an Aberdeen Group ViewPoint from March 1992 that provides the first comprehensive independent analysis of Transaction Processing Council (TPC) benchmarks and their impact on commercial computer buyers. The document actually contains three sections:

1. **"Better Performance and Lower Prices Through TPC Benchmarks"** — The main ViewPoint examining TPC-A, TPC-B, and TPC-C benchmarks and industry price-performance competition
2. **"Digital's VAX: Alive and Kicking With TPC Benchmarks"** — Companion ViewPoint on Digital Equipment Corporation's VAX price-performance realignment (announced March 15, 1992)
3. **"Hewlett-Packard: Gaining Respect"** — Short section on HP's TPC benchmark improvements

The study documents dramatic price-performance improvements (79% drop in K$/TPS-A since January 1990), profiles six changes in TPC-A price-performance leadership in the first 2.5 months of 1992 alone, and makes a notably prescient prediction that TPC-C would become "a very important and closely watched benchmark" — which proved entirely correct.

---

## Assessment Ratings

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | High | First comprehensive independent analysis of TPC benchmarks' impact on buyer value; shaped enterprise procurement practices |
| **Relevance** | Medium | Benchmarking methodology principles transfer to modern cloud/database benchmarking; TPC-C still active; specific hardware dated |
| **Prescience** | High | Predicted TPC-C dominance (correct), continued price-performance improvements through 1993 (correct), Unix/RDBMS contenders gaining (correct) |

---

## Package Contents

```
1992-tpc-benchmarks-vp-745fa1/
├── README.md                    # This file
├── datapackage.json             # Frictionless Data Package descriptor
├── data/
│   ├── studies.csv              # Study metadata with assessment ratings
│   ├── entities.csv             # Organizations and companies (11 entities)
│   ├── technologies.csv         # Technologies and platforms (16 technologies)
│   ├── observations.csv         # Extracted data points (40 observations)
│   └── codes.csv                # Controlled vocabulary definitions
├── schema/
│   └── schema_org.json          # Schema.org JSON-LD metadata
├── scripts/
│   └── demo_analysis.py         # Validation and demonstration script
└── source/
    └── original_text.md         # Full original document text
```

---

## Data Files

### studies.csv
Single-row metadata record for the study with 16 fields including title, author, date, methodology, abstract, and assessment ratings (importance, relevance, prescience) with rationales.

### entities.csv
11 entities extracted from the document:
- Transaction Processing Council (TPC) — active
- Aberdeen Group — acquired (Spiceworks Ziff Davis)
- Digital Equipment Corporation (DEC) — acquired by Compaq 1998, then HP 2002
- Hewlett-Packard — split into HP Inc. and HPE 2015
- IBM — active
- Sequent Computer Systems — acquired by IBM 1999
- Bull (Groupe Bull) — acquired by Atos 2014
- Data General — acquired by EMC 1999
- Sun Microsystems — acquired by Oracle 2010
- Compaq — merged with HP 2002
- Intel — active

### technologies.csv
16 technologies covering benchmarks (TPC-A, TPC-B, TPC-C), platforms (VAX, MicroVAX, AS/400, HP 3000, Unix servers), databases (Rdb/VMS, ALLBASE), operating systems (VAX VMS, MPE/iX, HP-UX), and standards (PCI bus, RDBMS). Each record includes lifecycle status at time of study and current (2026) lifecycle status.

### observations.csv
40 observations covering:
- **Benchmark results**: Specific K$/TPS-A measurements for HP, Digital, IBM, Bull, Sun, Data General
- **Market data**: Price-performance trends, improvement rates, competitive dynamics
- **Technology assessments**: Evaluations of platform capabilities and strategic positioning
- **Viability predictions**: Aberdeen forecasts for TPC-C adoption and price-performance trajectories
- **Strategy classifications**: Vendor strategic moves (Digital VAX fire sale analysis)
- **Framework factors**: TPC methodology constraints and benchmark structure
- **Expert opinions**: Analyst conclusions and recommendations

### codes.csv
Controlled vocabulary definitions for:
- 8 observation_type values (canonical set)
- 3 confidence levels (high, medium, low)
- 4 methodology codes

---

## Key Findings from the Study

### Price-Performance Trends (TPC-A)
- HP 960 established first TPC-A result at **$36.5K/TPS-A** in January 1990
- Best result improved to **$7.7K/TPS-A** by Q1 1992 — a **79% drop** in 2.25 years
- Price-performance improved **5x over two years** and **35% in Q1 1992 alone**
- Six changes in TPC-A leadership in first 2.5 months of 1992 (Bull, Sun, Data General among new leaders)
- Aberdeen predicted rate of improvement would slow near **$6.5K/TPS-A** around 1994

### Digital Equipment Corporation (VAX) — March 15, 1992 Realignment
- VAX 6000-640: **>200 TPS-A** (vs 27 TPS on VAX 8830 in 1988 — 7x improvement)
- MicroVAX 3100-80: **$7.69K/TPS-A** — best industry price-performance
- Flat price-performance curve: entire VAX product line within 20% of each other
- Contrast: IBM AS/400 was 77% more expensive at high-end vs entry-level

### Hewlett-Packard Improvements (since January 1990)
- HP 3000 midrange: **61% price-performance improvement**
- HP 3000 midrange: **171% throughput improvement**
- HP equalized price-performance between MPE/iX and HP-UX (no OS-choice penalty)
- ALLBASE RDBMS improved from also-ran to serious contender

---

## Prescient Predictions

| Prediction | Outcome |
|-----------|---------|
| TPC-C will become "very important and closely watched" | Correct — TPC-C became the dominant OLTP benchmark for 30+ years |
| Buyers will see continuing price-performance improvements through 1993 | Correct — competition intensified further |
| Unix/RDBMS contenders will compete more often with TPC-A | Correct — Unix/Linux ultimately displaced proprietary platforms |
| Price-performance would slow near $6.5K/TPS-A around 1994 | Broadly correct — terminal cost floor proved real constraint |

---

## Usage Notes

To use this data package programmatically, run the demo analysis script:

```bash
python3 scripts/demo_analysis.py
```

The script validates all CSV files, checks row counts, and prints summary statistics.

For Frictionless Data tools:
```bash
pip install frictionless
frictionless validate datapackage.json
```

---

## Source Document Notes

The source file (`1992 TPC Benchmarks VP.txt`) contains the original document text (lines 1-105) followed by a "Metadata 2024" section (lines 106 onward) that is a post-hoc analysis appended by a later processor — NOT part of the original Aberdeen Group document. The `source/original_text.md` file preserves only the original 1992 text in its "Original Document Text" section and notes the appended material separately.

---

## Citation

Aberdeen Group. (1992, March 15). *Better Performance and Lower Prices Through TPC Benchmarks* [ViewPoint]. Aberdeen Group. Archived as study `1992-tpc-benchmarks-vp-745fa1`, licensed CC-BY-4.0.
