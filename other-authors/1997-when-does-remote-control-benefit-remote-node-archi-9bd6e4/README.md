# When Does Remote Control Benefit Remote Node Architecture?

**Aberdeen Group (Virginia Brooks) | June 1, 1997 | Impact Study**

---

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `when-does-remote-control-benefit-9bd6e4` |
| Author | Aberdeen Group (Virginia Brooks) |
| Date | June 1, 1997 |
| Type | Impact Study |
| Domain | Remote Access Technology |
| License | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| Source Archive | [Wayback Machine](https://web.archive.org/web/19970604114242/http://www.aberdeen.com:80/secure/impacts/1997/laplink2/body.htm) |

---

## Abstract

This Aberdeen Group impact study examines trade-offs between remote node (RAS) and remote control architectures for corporate remote access at the 28.8kbps modem era. Aberdeen's end-user research identifies five deployment conditions where remote control over remote node is advantageous: mobile user concentrations above 10%, large database access, 90–120 day software upgrade cycles, continuous remote support needs, and data interception risk. Traveling Software's LapLink is endorsed as the enabling hybrid solution.

---

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | **medium** | Vendor-sponsored impact study documenting the remote node vs. remote control debate at peak 28.8kbps modem era; useful period document. |
| **Relevance** | **low** | Dial-up remote access constraints are entirely obsolete. Historical interest only. |
| **Prescience** | **medium** | Remote control over remote node direction proved correct (RDP/Citrix dominance), but broadband+VPN was the actual mechanism, not the dial-up hybrid approach Aberdeen advocated. |

---

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| studies | `data/studies.csv` | 1 | Study metadata with ratings |
| entities | `data/entities.csv` | 3 | Organizations (Aberdeen, Traveling Software, Virginia Brooks) |
| technologies | `data/technologies.csv` | 6 | Remote access architectures and tools |
| observations | `data/observations.csv` | 20 | Claims, decisions criteria, predictions, outcomes |
| codes | `data/codes.csv` | 24 | Controlled vocabulary |

---

## Quick Load (Python)

```python
import pandas as pd
from pathlib import Path

base = Path(__file__).parent / "data"
observations = pd.read_csv(base / "observations.csv")
print(observations.groupby("observation_type").size())
```

---

## Validation

```bash
frictionless validate datapackage.json
python scripts/demo_analysis.py
```

---

## Citation

> Aberdeen Group (Brooks, V.). (1997, June 1). *When Does Remote Control Benefit Remote Node Architecture?* Aberdeen Group, Inc. Boston, Massachusetts. Archived at https://web.archive.org/web/19970604114242/http://www.aberdeen.com:80/secure/impacts/1997/laplink2/body.htm. Accessed via Archive-20 dataset (DOI: [PENDING]).

---

## Files

```
1997-when-does-remote-control-benefit-remote-node-archi-9bd6e4/
├── README.md
├── datapackage.json
├── data/
│   ├── studies.csv          (1 row)
│   ├── entities.csv         (3 rows)
│   ├── technologies.csv     (6 rows)
│   ├── observations.csv     (20 rows)
│   └── codes.csv            (24 rows)
├── schema/
│   └── schema_org.json
├── source/
│   └── original_text.md
└── scripts/
    └── demo_analysis.py
```
