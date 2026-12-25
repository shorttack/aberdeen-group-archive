# Silicon Graphics Origin Servers: A Highly Scalable Product With Potential For The Enterprise

**Archival Dataset — Aberdeen Group Research Study (1997)**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | silicon-graphics-origin-servers-a-high-duct-with-p-447a86 |
| **Author** | Aberdeen Group (Wayne Kernochan) |
| **Date** | 1997 (Vol. 10/No. 18) |
| **Type** | Product Viewpoint / Market Study |
| **Domain** | Enterprise Server Architectures |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Word Count** | ~267 (abstract only) |

---

## Abstract

Aberdeen Group assesses SGI Origin servers as highly scalable with strong TPC-C benchmark results and VLM/complex-data capabilities. Notes SGI must overcome its technical-workstation culture and improve IS support/service to compete in commercial enterprise markets. Recommends IS buyers monitor SGI for performance-critical application buying decisions.

---

## Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | medium |
| Relevance | low |
| Prescience | medium |

---

## SGI Outcome Summary

SGI's trajectory after this 1997 study:
- 2001: Net loss $115M on $647M revenue
- 2006: Filed Chapter 11 bankruptcy
- 2009: Assets acquired by Rackable Systems for ~$42.5M
- 2016: SGI (Rackable) acquired by HPE for $275M

---

## Data Tables

| Table | File | Rows |
|-------|------|------|
| Studies | data/studies.csv | 1 |
| Entities | data/entities.csv | 2 |
| Technologies | data/technologies.csv | 3 |
| Observations | data/observations.csv | 11 |
| Codes | data/codes.csv | 18 |

---

## Quick Load (Python)

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
observations = pd.read_csv('data/observations.csv')
print(studies[['title', 'prescience', 'prescience_rationale']].to_string())
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group (Wayne Kernochan). *Silicon Graphics Origin Servers: A Highly Scalable Product With Potential For The Enterprise*. Aberdeen Group Vol. 10/No. 18, 1997. Archival dataset DOI: [PENDING — assign via Zenodo].
