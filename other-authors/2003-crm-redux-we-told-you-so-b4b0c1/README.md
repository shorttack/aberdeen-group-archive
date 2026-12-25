# CRM Redux - We Told You So

Aberdeen Group Archive — Frictionless Data Package v13

## Study Metadata

| Field | Value |
|-------|-------|
| study_id | `2003-crm-redux-we-told-you-so-b4b0c1` |
| author | Denis R. Pombriant |
| date | 2003-05-12 |
| type | perspective |
| subject_domain | CRM, enterprise-software, ROI |
| methodology | industry-analysis, field-research, expert-opinion |
| license | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| importance | high |
| relevance | medium |
| prescience | high |

## Abstract

This Aberdeen Group Perspective challenges the prevailing narrative that CRM implementations fail to deliver ROI, arguing that hand-wringing industry pundits recycled each other's opinions without primary research. By May 2003, Aberdeen had published the first comprehensive study of a large CRM client base, documenting clear evidence of value delivery and aligning with BusinessWeek's contemporaneous e-business special section. The study asserts that no $15 billion industry could exist without delivering genuine business value.

## Data Tables

| Table | File | Rows |
|-------|------|------|
| studies | data/studies.csv | 1 |
| entities | data/entities.csv | 2 |
| technologies | data/technologies.csv | 2 |
| observations | data/observations.csv | 10 |
| codes | data/codes.csv | 23 |

**Observation types:** actual-outcome: 1, benchmark-result: 1, expert-opinion: 3, market-data: 2, strategy-classification: 1, technology-assessment: 1, viability-prediction: 1

## Load with Python

```python
import pandas as pd, pathlib

pkg = pathlib.Path(__file__).parent
studies      = pd.read_csv(pkg / "data/studies.csv")
entities     = pd.read_csv(pkg / "data/entities.csv")
technologies = pd.read_csv(pkg / "data/technologies.csv")
observations = pd.read_csv(pkg / "data/observations.csv")
codes        = pd.read_csv(pkg / "data/codes.csv")

print(f"Observations: {len(observations)}")
print(observations.groupby('observation_type').size())
```

## Frictionless Validation

```bash
pip install frictionless
frictionless validate datapackage.json
```

## Citation

> Denis R. Pombriant (2003). *CRM Redux - We Told You So*. Aberdeen Group.
> Archived: https://web.archive.org/web/20040409230942/http://www.aberdeen.com:80/ab_abstracts/2003/05/05030010.htm
> Repackaged: Aberdeen Group Archive, CC-BY-4.0. https://creativecommons.org/licenses/by/4.0/
> DOI: [PENDING — assign via Zenodo]

## Assessment Rationale

- **Importance (high):** Represents Aberdeen's evidence-based counter-argument to widespread CRM failure narratives of 2001-2003; claims to be the first large-scale primary research study of CRM ROI, making it a significant marker in the CRM validation literature of that era.
- **Relevance (medium):** The methodological argument — that industry consensus without primary research is unreliable — remains perennially applicable; the specific CRM findings are dated but the ROI measurement frameworks influenced later CRM benchmarking practice.
- **Prescience (high):** The prediction that CRM would prove its value and the industry would survive the ROI skepticism proved definitively correct; the global CRM market reached $91 billion by 2025, and Salesforce alone became a $200B+ company.
