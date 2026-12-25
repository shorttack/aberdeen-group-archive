# WebEx: Taking Conferencing to the Business Communications Summit

**Aberdeen Group Archive — Frictionless Data Package v13**

## Study Metadata

| Field | Value |
|-------|-------|
| Study ID | 2002-webex-taking-conferencing-to-the-business-communic-85e330 |
| Title | WebEx: Taking Conferencing to the Business Communications Summit |
| Author | Peter S. Kastner |
| Date | April 2002 |
| Type | market-study |
| Domain | unified-communications |
| Methodology | industry-analysis, competitive-profiling, technology-assessment, expert-opinion |
| License | CC-BY-4.0 |
| Importance | high |
| Relevance | high |
| Prescience | high |

## Abstract

This Profile examines WebEx Communications, Inc.'s conferencing platform and its private-network infrastructure approach to delivering data-rich online business meetings. The study covers WebEx Meeting Center, WebEx OnCall, WebEx OnStage, and the forthcoming WebEx Training Center, arguing that WebEx's utility-grade infrastructure positions it as the leader in business communications.

**Notable:** WebEx was acquired by Cisco in May 2007 for $3.2 billion — one of the most successful enterprise software acquisitions of the 2000s. This study, written 5 years before the acquisition, correctly identified WebEx as the market leader.

## Data Tables Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study-level metadata with high/high/high assessment ratings |
| entities.csv | 5 | Named organizations referenced in the study |
| technologies.csv | 8 | Technologies evaluated or mentioned |
| observations.csv | 17 | Structured analytical observations with outcomes |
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

# Show prescience rating
print(studies[['title', 'prescience', 'prescience_rationale']].to_string())

# Filter to verified outcomes
verified = observations[observations['confidence'] == 'verified']
print(f"Verified outcomes: {len(verified)}")
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Citation

> Kastner, P.S. (2002). *WebEx: Taking Conferencing to the Business Communications Summit*. Aberdeen Group Profile, April 2002.
> Archived: https://web.archive.org/web/20021216042403/http://www.aberdeen.com:80/ab_abstracts/2002/04/04022865.htm
> Dataset DOI: [pending Zenodo registration]
> License: CC-BY-4.0 https://creativecommons.org/licenses/by/4.0/

## Methodology Summary

This Aberdeen Profile employed technology assessment and competitive profiling to evaluate WebEx Communications' platform architecture, product suite, and market positioning. The study's central argument — that WebEx's private-network infrastructure provided a durable competitive moat — was validated by Cisco's $3.2B acquisition in 2007.
