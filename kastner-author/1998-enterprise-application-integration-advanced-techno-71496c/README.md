# Enterprise Application Integration: Advanced Technologies and a Sense of Process

**Aberdeen Group Research Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Authors** | Peter S. Kastner, Ed Black, Jeanine Fournier |
| **Date** | December 1998 |
| **Type** | Market Study (2nd EAI report of 1998) |
| **Domain** | Enterprise Application Integration (EAI) |
| **Pages** | 95 |
| **Price at publication** | $895 (reduced to $495) |
| **License** | CC-BY-4.0 |
| **Archive URL (overview)** | https://web.archive.org/web/19991012100552/http://aberdeen.com:80/ab_company/hottopics/eai/eai.htm |
| **Archive URL (report)** | https://web.archive.org/web/19981205204259/http://www.aberdeen.com:80/research/reports/eairpt1.htm |

---

## Abstract

Aberdeen Group's December 1998 study defined Enterprise Application Integration (EAI) as a new and distinct market in its early formation stage, predicting the EAI market would reach $1 billion by the year 2000. Authored by Ed Black, Jeanine Fournier, and Peter S. Kastner, the report profiled 20 EAI suppliers, segmented the technology landscape, and identified key user and supplier success factors. It argued that EAI solutions extended beyond traditional middleware to provide reusable architecture-based integration for heterogeneous enterprise environments.

---

## Document Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | **high** |
| Relevance | **high** |
| Prescience | **high** |

This study is notable for defining a market category before it was widely understood. Aberdeen's $1B market prediction was actually conservative — the EAI/integration market reached $7.85B by 2014. The vendors profiled were acquired for billions: Active Software ($1.3B, 2000), TIBCO ($4.3B, 2014), CrossWorld (IBM, 2001).

---

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | data/studies.csv | 1 | Study metadata with ratings |
| Entities | data/entities.csv | 14 | Companies and individuals referenced |
| Technologies | data/technologies.csv | 7 | Technologies assessed |
| Observations | data/observations.csv | 18 | Claims, predictions, and outcomes |
| Codes | data/codes.csv | 18 | Controlled vocabulary definitions |

---

## Quick Load (Python)

```python
import pandas as pd

base = "path/to/1998-enterprise-application-integration-advanced-techno-71496c"
observations = pd.read_csv(f"{base}/data/observations.csv")
entities = pd.read_csv(f"{base}/data/entities.csv")

# Show predictions and their outcomes
preds = observations[observations.observation_type == "viability-prediction"]
outcomes = observations[observations.observation_type == "actual-outcome"]
print(f"Predictions: {len(preds)}, Verified outcomes: {len(outcomes)}")

# Show acquisition chain
print(entities[["entity_name", "status", "successor"]].to_string())
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Kastner, P.S., Black, E., & Fournier, J. (1998). *Enterprise Application Integration: Advanced Technologies and a Sense of Process*. Aberdeen Group Research. One Boston Place, Boston, MA 02108. Archived at: https://web.archive.org/web/19991012100552/http://aberdeen.com:80/ab_company/hottopics/eai/eai.htm

**DOI:** [PENDING — assign via Zenodo on first deposit]

---

## Methodology

Four-month research program including interviews with EAI suppliers, EBA providers, consulting/integration services firms, and early-adopter users. Methodology codes: `industry-analysis`, `competitive-profiling`, `field-research`.
