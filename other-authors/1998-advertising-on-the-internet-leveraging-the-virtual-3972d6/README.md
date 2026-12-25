# Advertising on the Internet: Leveraging the Virtual Channel for Promotion and Brand Building

**Aberdeen Group Research Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Author** | Aberdeen Group |
| **Date** | November 1998 |
| **Type** | Market Study |
| **Domain** | Internet Advertising |
| **Pages** | 105 |
| **Price at publication** | $1,295 |
| **License** | CC-BY-4.0 |
| **Archive URL** | https://web.archive.org/web/19991004004115/http://aberdeen.com:80/ab_company/hottopics/internetad/internetad.htm |

---

## Abstract

Aberdeen Group's 1998 study examined the nascent internet advertising market, predicting spending would reach $5.1 billion by 2000 and represent 4.5% of all advertising dollars. The report surveyed 17 technology vendors and provided a comprehensive guide covering advertising formats, measurement approaches, and ad server technology choices for organizations seeking to monetize and leverage web-based promotional channels. It addressed the tension between emerging rich media capabilities and the bandwidth constraints limiting widespread advertiser adoption.

---

## Document Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | **high** |
| Relevance | **medium** |
| Prescience | **medium** |

Aberdeen correctly identified the direction of internet advertising growth, though the dollar forecast ($5.1B by 2000) was actually exceeded — the market hit $4.62B in 1999 alone and was on track for $8-10B in 2000. The 4.5% share-of-advertising prediction was slightly high (actual ~3% by 2000).

---

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | data/studies.csv | 1 | Study metadata with ratings |
| Entities | data/entities.csv | 8 | Companies and organizations referenced |
| Technologies | data/technologies.csv | 6 | Technologies assessed |
| Observations | data/observations.csv | 15 | Extracted claims, predictions, and outcomes |
| Codes | data/codes.csv | 18 | Controlled vocabulary definitions |

---

## Quick Load (Python)

```python
import pandas as pd

base = "path/to/1998-advertising-on-the-internet-leveraging-the-virtual-3972d6"

studies = pd.read_csv(f"{base}/data/studies.csv")
entities = pd.read_csv(f"{base}/data/entities.csv")
technologies = pd.read_csv(f"{base}/data/technologies.csv")
observations = pd.read_csv(f"{base}/data/observations.csv")
codes = pd.read_csv(f"{base}/data/codes.csv")

print(observations.groupby("observation_type").size())
```

---

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group. (1998). *Advertising on the Internet: Leveraging the Virtual Channel for Promotion and Brand Building*. Aberdeen Group Research. One Boston Place, Boston, MA 02108. Archived at: https://web.archive.org/web/19991004004115/http://aberdeen.com:80/ab_company/hottopics/internetad/internetad.htm

**DOI:** [PENDING — assign via Zenodo on first deposit]

---

## Methodology

The report was compiled through in-depth interviews with Web publishers, ad sales professionals, media buyers, and technology vendors. Methodology codes: `industry-analysis`, `field-research`, `competitive-profiling`.
