# Directory to the Network
## Aberdeen Group Strategic Profile — Novell Inc. (1997)

**Study ID:** `1997-novell-directory-to-the-network-str-048b05`  
**Date:** June 1997  
**Author:** Aberdeen Group  
**Type:** Strategic Profile  
**License:** [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)  
**Source:** [Wayback Machine Archive](https://web.archive.org/web/19971210211945/http://www.aberdeen.com:80/secure/profiles/1997/novell1/body.htm)

---

## Overview

This Aberdeen Group Strategic Profile examines Novell's strategy for **Novell Directory Services (NDS)** as the company sought to position NDS as the de facto enterprise meta-directory standard in 1997. The study reviews NDS's cross-platform porting to NT Server and Unix, its LDAP integration strategy, and accompanying products (IntranetWare, ManageWise, GroupWise). Aberdeen concludes that NDS best meets enterprise directory criteria — Extensible, Scalable, Portable, Available — and is positioned well ahead of Microsoft's forthcoming Active Directory (predicted mid-1998 release).

### Ratings
| Dimension | Score | Notes |
|-----------|-------|-------|
| **Importance** | 5/5 | Documents the NDS vs. Active Directory battle — a defining event in enterprise networking |
| **Relevance** | 5/5 | Directly relevant to modern IAM, LDAP, Zero Trust, and hybrid identity architecture |
| **Prescience** | 5/5 | Vision of single hierarchical LDAP directory proved correct; vendor winner prediction wrong |

---

## Package Contents

```
1997-novell-directory-to-the-network-str-048b05/
├── README.md                    This file
├── datapackage.json             Frictionless Data Package descriptor
├── data/
│   ├── studies.csv              Study metadata with ratings (1 row)
│   ├── entities.csv             Organizations assessed (12 entities)
│   ├── technologies.csv         Technologies assessed (12 technologies)
│   ├── observations.csv         Observations, predictions & outcomes (20 rows)
│   └── codes.csv                Reference codes for methodology and observation types
├── schema/
│   └── schema_org.json          Schema.org Dataset metadata
├── source/
│   └── original_text.md         Full original document + metadata appendix + prescience detail
└── scripts/
    └── demo_analysis.py         Python demonstration analysis script
```

---

## Key Entities

| Entity | Type | Outcome |
|--------|------|---------|
| Novell Inc. | Vendor | Acquired by Attachmate 2011; IP ultimately to OpenText |
| Microsoft Corporation | Vendor | Active Directory (Windows 2000) became dominant |
| Banyan Systems | Vendor | Acquired by Gores Technology 2004; StreetTalk obsolete |
| Computer Associates | Vendor | Acquired by Broadcom 2018 |
| Oracle Corporation | Vendor | Active; used NDS briefly then moved to own directory |
| AT&T / Deutsche Telekom / NTT | Telecom | Active; hosted NDS in 1997 |

---

## Key Technologies

| Technology | Lifecycle at Study | Lifecycle Now |
|------------|-------------------|---------------|
| NDS (Novell Directory Services) | growth | legacy |
| Active Directory (Microsoft) | announced | dominant |
| LDAP | emerging | ubiquitous |
| NetWare NOS | mature | obsolete |
| X.500 | mature | niche |

---

## Predictions vs. Outcomes

| Prediction (1997) | Outcome | Accuracy |
|-------------------|---------|----------|
| NDS becomes de facto enterprise directory standard | Active Directory (Windows 2000) displaced NDS | Incorrect |
| Microsoft Active Directory ships mid-1998 at earliest | AD shipped February 2000 (~18 months late) | Directionally correct |
| 75% of Unix servers shipping NDS by end 1997 | Multiple Unix vendors adopted; Sun later forked own LDAP server | Partially correct |
| Single LDAP-synchronized enterprise directory is best practice | Exactly the architecture enterprises adopted | Correct |

---

## Usage

```bash
# Run the demo analysis
python scripts/demo_analysis.py

# Load observations in Python
import csv
with open("data/observations.csv") as f:
    obs = list(csv.DictReader(f))
predictions = [o for o in obs if o["observation_type"] == "viability-prediction"]
outcomes = [o for o in obs if o["observation_type"] == "actual-outcome"]
```

---

## Citation

Aberdeen Group. (1997). *Directory to the Network*. Aberdeen Group Strategic Profile. Boston, MA: Aberdeen Group, Inc.  
Archived: https://web.archive.org/web/19971210211945/http://www.aberdeen.com:80/secure/profiles/1997/novell1/body.htm  
This package: CC-BY-4.0
