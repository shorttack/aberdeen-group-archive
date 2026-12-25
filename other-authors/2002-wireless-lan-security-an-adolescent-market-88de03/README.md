# Wireless LAN Security: An Adolescent Market

**Aberdeen Group Archive — Frictionless Data Package v13**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2002-wireless-lan-security-an-adolescent-market-88de03 |
| Title | Wireless LAN Security: An Adolescent Market |
| Author | Eric Hemmendinger |
| Date | October 2002 |
| Type | market-study |
| Domain | network-security |
| Methodology | industry-analysis, competitive-profiling, technology-assessment, expert-opinion |
| License | CC-BY-4.0 |
| Importance | high |
| Relevance | medium |
| Prescience | medium |

## Abstract

This InSight addresses the challenge IT decision-makers face in securing wireless LAN environments and identifies three critical capabilities: VPNs, personal firewalls, and seamless WAP hand-off solutions. The study profiles the emerging WLAN security vendor landscape including AirDefense, Blue Socket, Cranite, Ecutel, Fortress Technologies, ReefEdge, and others, framing WLAN security as an adolescent market in need of maturation.

**Notable:** This study profiles 11 security startups, most of which were acquired or dissolved by 2011. It represents a comprehensive snapshot of the WLAN security startup ecosystem at its peak, before Cisco, Aruba, and Motorola consolidated the market.

## Data Tables Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study-level metadata with assessment ratings |
| entities.csv | 16 | Named organizations including 11 security startups |
| technologies.csv | 8 | Technologies evaluated including WEP, WPA, VPN, PKI |
| observations.csv | 18 | Structured analytical observations with outcomes |
| codes.csv | 19 | Controlled vocabulary definitions |

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))

studies = pd.read_csv(os.path.join(base, 'data/studies.csv'))
entities = pd.read_csv(os.path.join(base, 'data/entities.csv'))
technologies = pd.read_csv(os.path.join(base, 'data/technologies.csv'))
observations = pd.read_csv(os.path.join(base, 'data/observations.csv'))
codes = pd.read_csv(os.path.join(base, 'data/codes.csv'))

# Show vendor fate summary
status_counts = entities['status'].value_counts()
print("Entity status breakdown:")
print(status_counts)

# Framework factors
framework = observations[observations['observation_type'] == 'framework-factor']
print(f"\nThree-capability framework:")
for _, row in framework.iterrows():
    print(f"  - {row['metric_name']}: {row['metric_value']}")
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Citation

> Hemmendinger, E. (2002). *Wireless LAN Security: An Adolescent Market*. Aberdeen Group InSight, October 2002.
> Archived: https://web.archive.org/web/20021020092248/http://www.aberdeen.com:80/ab_abstracts/2002/10/10020017.htm
> Dataset DOI: [pending Zenodo registration]
> License: CC-BY-4.0 https://creativecommons.org/licenses/by/4.0/

## Methodology Summary

This Aberdeen InSight employed competitive profiling and industry analysis to evaluate the fragmented WLAN security vendor landscape in October 2002. The study's three-capability framework (VPN + personal firewall + seamless WAP handoff) provided a structured procurement guide for IT decision-makers. The study correctly anticipated market consolidation, with most identified startups absorbed by incumbents within a decade.
