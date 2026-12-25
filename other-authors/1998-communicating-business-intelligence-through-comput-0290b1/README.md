# Communicating Business Intelligence Through Computer-Telephony Integration

**Aberdeen Group Research Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Author** | Bill Hills |
| **Date** | 1998 |
| **Type** | Market Study |
| **Domain** | Computer-Telephony Integration (CTI) |
| **Pages** | 79 |
| **Price at publication** | $895 |
| **License** | CC-BY-4.0 |
| **Archive URL** | https://web.archive.org/web/19991007165504/http://aberdeen.com:80/ab_reports/cti.htm |

---

## Abstract

Aberdeen Group's 1998 study on CTI documented the shift from call-center-only deployment to enterprise-wide CTI, predicting packet-switched telephony and server-based PBX would disrupt the traditional PBX market. Profiling 16 CTI suppliers, the report identified three primary CTI benefits and three market catalysts. The two vendors highlighted in the report — GeoTel and Dialogic — were both acquired within 12 months of publication for $2B and $780M respectively.

---

## Document Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | **high** |
| Relevance | **medium** |
| Prescience | **high** |

Aberdeen's architectural prediction (CTI redefining telephony, PBX displacement) proved correct over the subsequent decade as VoIP, hosted PBX, and UCaaS replaced traditional hardware PBX infrastructure.

---

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | data/studies.csv | 1 | Study metadata with ratings |
| Entities | data/entities.csv | 15 | Companies and organizations |
| Technologies | data/technologies.csv | 7 | Technologies assessed |
| Observations | data/observations.csv | 18 | Claims, predictions, and outcomes |
| Codes | data/codes.csv | 18 | Controlled vocabulary definitions |

---

## Quick Load (Python)

```python
import pandas as pd

base = "path/to/1998-communicating-business-intelligence-through-comput-0290b1"
observations = pd.read_csv(f"{base}/data/observations.csv")
entities = pd.read_csv(f"{base}/data/entities.csv")

# Show acquired entities
print(entities[entities.status == 'acquired'][['entity_name', 'successor']])
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Hills, B. (1998). *Communicating Business Intelligence Through Computer-Telephony Integration*. Aberdeen Group Research. One Boston Place, Boston, MA 02108. Archived at: https://web.archive.org/web/19991007165504/http://aberdeen.com:80/ab_reports/cti.htm

**DOI:** [PENDING — assign via Zenodo on first deposit]

---

## Methodology

Field research, vendor interviews, competitive profiling of 16 CTI suppliers. Methodology codes: `industry-analysis`, `competitive-profiling`, `field-research`.
