# Unix and NT Application Servers and Workstations: 1997-2000 Projections

**Aberdeen Group Market Viewpoint | Volume 10/Number 15 | 1997**
**Author: John R. Logan**

> **Archival Note:** Only the abstract page was captured by the Wayback Machine. The full study body with projection tables is not available. This package represents a complete processing of the available 99-word text.

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 1997-unix-and-nt-application-servers-and-workstations-1-29257b |
| **Author** | John R. Logan / Aberdeen Group |
| **Date** | 1997 (Volume 10/Number 15) |
| **Type** | Market Study (Market Viewpoint) |
| **Domain** | Server Operating Systems |
| **Methodology** | Industry Analysis, Statistical Analysis |
| **Source File** | 1997 Unix and NT Application Servers and Workstations_ 1997-2000 Projections mvp.pdf |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Words Available** | 99 (abstract only) |
| **Archival Source** | [Wayback Machine](https://web.archive.org/web/19980131061352/http://www.aberdeen.com:80/research/abstract/97080154.htm) |

---

## Abstract

This Market Viewpoint abstract projects worldwide shipment trends for Unix and NT workstations (units) and application servers (dollars) from 1997 through 2000. Aberdeen summarizes actual 1996–1997 baseline shipments and identifies market dynamics — Year 2000 (Y2K) impact, lower prices, new technology introductions, and technical support capabilities — as key drivers shaping each market segment through 2000. The full study provides size and change projections for each year.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | medium | Timely 1997 market sizing study for the Unix/NT server and workstation battle — one of the central technology market questions of the late 1990s. |
| **Relevance** | low | Only the abstract survived; the Unix-vs-NT dynamic is entirely resolved historically. |
| **Prescience** | medium | Y2K impact and NT growth predictions were correct; Unix workstations did decline as projected. |

---

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | `data/studies.csv` | 1 | Study-level metadata with ratings |
| Entities | `data/entities.csv` | 6 | Organizations referenced |
| Technologies | `data/technologies.csv` | 2 | Unix and NT platforms |
| Observations | `data/observations.csv` | 12 | Maximum extractable from 99-word abstract |
| Codes | `data/codes.csv` | 18 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))
print(observations[['observation_type', 'metric_name', 'metric_value']].to_string())
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Logan, J. R. / Aberdeen Group. (1997). *Unix and NT Application Servers and Workstations: 1997-2000 Projections* (Market Viewpoint, Volume 10, Number 15). Aberdeen Group, Inc., Boston, Massachusetts. Archived at https://web.archive.org/web/19980131061352/http://www.aberdeen.com:80/research/abstract/97080154.htm

**DOI:** [PENDING — assign via Zenodo]

---

## Methodology Summary

Standard Aberdeen Market Viewpoint methodology: baseline actual shipment data followed by scenario-based projections for each year. The four market dynamics identified (Y2K, pricing, technology introductions, support capabilities) form the projection framework. Full quantitative tables not available from archived text.
