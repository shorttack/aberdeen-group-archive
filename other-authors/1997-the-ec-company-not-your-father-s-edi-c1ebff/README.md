# The EC Company: Not Your Father's EDI

**Archival Data Package** | Aberdeen Group, May 1997 | Archived by Archive-19 Batch 2

---

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | `1997-the-ec-company-not-your-father-s-edi-c1ebff` |
| **Author** | Aberdeen Group |
| **Date** | May 1997 |
| **Type** | Market Study / Vendor Profile |
| **Domain** | EDI / Electronic Commerce / Supply Chain |
| **License** | CC-BY-4.0 |
| **Source File** | 1997 The EC Company_ Not Your Father's EDI pr.pdf |
| **Word Count** | 3,256 |
| **Wayback URL** | https://web.archive.org/web/19971007160337/http://www.aberdeen.com:80/secure/profiles/1997/ecco/body.htm |

## Abstract

Aberdeen Group profiles The EC Company, a 1994-founded Palo Alto start-up offering dramatically lower-cost EDI enablement for mid-market supply chain organizations. The study details the company's unique hub-centric network architecture, aggressive low-price strategy, and indirect channel distribution through Arthur Andersen, Huntington Bank, and Thompson Financial. Aberdeen concludes the company may break the mold of traditional VAN-based EDI if it can sustain transaction volume growth to achieve profitability within 18–24 months.

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | The study identified a genuine market gap — mid-market EDI adoption at only 2% vs. 95% Fortune 1000 penetration — and profiled an innovative solution architecture that presaged the internet-driven disruption of VAN-based EDI. |
| **Relevance** | high | The dynamics of disrupting expensive incumbent networks with internet-native, low-cost alternatives remain highly relevant to B2B integration, APIs, and supply chain digitization debates; the specific pricing and architecture detail provides rich historical context. |
| **Prescience** | medium | Aberdeen correctly identified internet-based EDI as the future and the hub model as architecturally sound; however, The EC Company itself did not survive — EDI disruption came through AS2/API standards and Sterling Commerce/GXS, not this startup. |

## Data Tables

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study metadata with ratings |
| entities.csv | 12 | EC Company, Arthur Andersen, competitors, investors |
| technologies.csv | 9 | EC Exchange, EDI VAN, EC Network, AS2 (post-pub) |
| observations.csv | 22 | Market data, benchmarks, predictions, outcomes |
| codes.csv | 23 | Controlled vocabulary |

## Load Example

```python
import pandas as pd
obs = pd.read_csv("data/observations.csv")
market_data = obs[obs["observation_type"] == "market-data"]
print(market_data[["metric_name","metric_value"]])
```

## Validation

```bash
frictionless validate datapackage.json
```

## Citation

> Aberdeen Group. (1997, May). *The EC Company: Not Your Father's EDI*. Aberdeen Group Research. Archived: https://web.archive.org/web/19971007160337/http://www.aberdeen.com:80/secure/profiles/1997/ecco/body.htm. Dataset DOI: [pending Zenodo deposit]
