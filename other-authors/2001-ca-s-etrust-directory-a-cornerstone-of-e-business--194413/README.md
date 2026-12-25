# CA's eTrust Directory: A Cornerstone of e-Business Infrastructure

**Aberdeen Group Profile | June 2001**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | `2001-ca-s-etrust-directory-a-cornerstone-of-e-business--194413` |
| Author | Jim Hurley |
| Date | 2001-06-01 |
| Type | market-study |
| Domain | information-security |
| Methodology | competitive-profiling, expert-opinion |
| License | CC-BY-4.0 |
| Importance | **medium** |
| Relevance | **low** |
| Prescience | **medium** |

## Abstract

This Aberdeen Profile examines Computer Associates' eTrust security solution suite, arguing that CA is one of the only suppliers that can realistically be considered a trusted, one-stop enterprise-class supplier of security solutions. Jim Hurley argues that CA's eTrust enables IS executives to transform security from disconnected piece-parts into a production-grade risk management whole for Internet-centric enterprises.

## Data Tables

| File | Rows | Description |
|------|------|-------------|
| `data/studies.csv` | 1 | Study-level metadata and assessments |
| `data/entities.csv` | 2 | Companies and organizations referenced |
| `data/technologies.csv` | 7 | Technologies discussed |
| `data/observations.csv` | 12 | Analytical observations, predictions, outcomes |
| `data/codes.csv` | 18 | Controlled vocabulary definitions |

## Key Finding: Prescience Assessment

| Claim | Outcome |
|-------|---------|
| Integrated security suites will beat point solutions | CORRECT — Palo Alto, CrowdStrike, Microsoft Defender all use integrated-suite approach |
| CA eTrust will be the dominant enterprise security platform | INCORRECT — CA acquired by Broadcom 2018; next-gen vendors prevailed |

## Load Example (Python)

```python
import pandas as pd

studies = pd.read_csv("data/studies.csv")
observations = pd.read_csv("data/observations.csv")
print(f"Study: {studies['title'].iloc[0]}")
print(observations[['observation_type','metric_name']].to_string())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Demo Analysis

```bash
python scripts/demo_analysis.py
```

## Citation

> Hurley, Jim. "CA's eTrust Directory: A Cornerstone of e-Business Infrastructure." Aberdeen Group Profile, June 2001.
> Archived: https://web.archive.org/web/20021012132338/http://www.aberdeen.com:80/ab_abstracts/2001/06/06012589.htm
> Dataset archived by Aberdeen Group Archive project, 2026. License: CC-BY-4.0.
> DOI: [pending Zenodo deposit]

## Context Note

Aberdeen Profile format: a vendor spotlight analyzing a specific product/solution. This profile was also referenced in the PSK publication catalog (study 2be54d). The security integration argument — that enterprise security platforms should provide unified coverage rather than point solutions — anticipates zero-trust and XDR architectures that emerged 2010-2020.
