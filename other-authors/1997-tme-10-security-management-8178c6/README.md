# TME 10 Security Management: Mainframe-class Security for Enterprise Network Computing

**Aberdeen Group Research Archive — Frictionless Data Package**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Author | Aberdeen Group |
| Date | February 1997 |
| Type | white-paper (vendor profile) |
| Domain | enterprise-security-management |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source | [Wayback Machine](https://web.archive.org/web/19970604113214/http://www.aberdeen.com:80/secure/profiles/1997/tivoli/body.htm) |
| Word Count | 2,220 |

---

## Abstract

Aberdeen Group profiles Tivoli's TME 10 Security Management product, positioning it as the first solution to bring mainframe-class security (RACF/ACF2-style) to distributed enterprise networks spanning Unix, Windows NT, Novell NetWare, and OS/390. The study documents IS executive frustrations with fragmented, platform-specific security tools and concludes that TME 10 SM fills a critical gap in Tivoli's product portfolio. Aberdeen recommends IS executives evaluate the product immediately.

---

## Document Assessment

| Dimension | Rating |
|-----------|--------|
| Importance | high |
| Relevance | medium |
| Prescience | high |

---

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| studies | data/studies.csv | 1 | Study-level metadata with ratings |
| entities | data/entities.csv | 12 | Named organizations with current status |
| technologies | data/technologies.csv | 10 | Technologies with lifecycle status |
| observations | data/observations.csv | 20 | Structured analytical observations |
| codes | data/codes.csv | 18 | Controlled vocabulary definitions |

---

## Python Load Example

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
entities = pd.read_csv('data/entities.csv')
technologies = pd.read_csv('data/technologies.csv')
observations = pd.read_csv('data/observations.csv')
codes = pd.read_csv('data/codes.csv')

print(f"Study: {studies['title'].iloc[0]}")
print(f"Observations: {len(observations)}")
print(observations['observation_type'].value_counts())
```

---

## Validation

```bash
frictionless validate datapackage.json
```

---

## Citation

> Aberdeen Group. (1997, February). *TME 10 Security Management: Mainframe-class Security for Enterprise Network Computing*. Aberdeen Group Vendor Profile. Archived: https://web.archive.org/web/19970604113214/http://www.aberdeen.com:80/secure/profiles/1997/tivoli/body.htm. Packaged by Archival Ingest Skill v13, 2026. DOI: [pending]

---

## Methodology

This study uses field research (IS executive interviews), industry analysis, and competitive profiling to evaluate Tivoli's TME 10 Security Management product. Aberdeen documents four key IS security pain points and evaluates TME 10 SM's role-based architecture against them. The study reflects Aberdeen's vendor profile format common in the 1997 period.
