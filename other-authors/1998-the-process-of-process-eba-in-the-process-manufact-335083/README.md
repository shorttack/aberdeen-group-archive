# The "Process of Process": EBA in the Process Manufacturing Industries

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | process-of-process-eba-335083 |
| **Author** | Aberdeen Group |
| **Date** | March 1998 |
| **Type** | Market Study |
| **Domain** | ERP / Process Manufacturing |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Source Archive** | [Wayback Machine](https://web.archive.org/web/19991012164753/http://aberdeen.com:80/ab_company/hottopics/process/process.htm) |

## Abstract

This 90-page Aberdeen Group report examines Enterprise Business Applications (EBA) for the process manufacturing sector, including food, chemical, pharmaceutical, and other continuous-process industries. It evaluates major EBA suppliers, their core products, key alliances, and vertical industry targeting, while identifying the unique IT requirements of process manufacturers including potency control, temperature regulation, shelf life, catch-weight management, and regulatory compliance tracking. The report benchmarks market dynamics and critical success factors for both users and suppliers of process-specific enterprise software.

## Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Aberdeen was among the first analyst firms to systematically distinguish process-specific EBA needs from discrete manufacturing ERP, addressing a major gap in the late-1990s market research landscape. |
| **Relevance** | medium | The analytical framework distinguishing process from discrete manufacturing remains conceptually valid; specific vendor profiles are dated but category definitions are still referenced. |
| **Prescience** | medium | The report correctly identified that many leading ERP vendors lacked genuine process-manufacturing depth; SAP and Oracle ultimately closed these gaps through acquisition and module extension. |

## Data Tables

| Table | File | Rows | Description |
|-------|------|------|-------------|
| Studies | `data/studies.csv` | 1 | Study metadata with assessments |
| Entities | `data/entities.csv` | 5 | Organizations mentioned |
| Technologies | `data/technologies.csv` | 5 | Technologies analyzed |
| Observations | `data/observations.csv` | 18 | Extracted analytical claims |
| Codes | `data/codes.csv` | 18 | Controlled vocabulary |

## Load Example (Python)

```python
import pandas as pd

studies = pd.read_csv('data/studies.csv')
entities = pd.read_csv('data/entities.csv')
technologies = pd.read_csv('data/technologies.csv')
observations = pd.read_csv('data/observations.csv')
codes = pd.read_csv('data/codes.csv')

print(f"Study: {studies.iloc[0]['title']}")
print(f"Observations: {len(observations)}")
print(observations['observation_type'].value_counts())
```

## Validation

```bash
frictionless validate datapackage.json
```

## Run Demo Analysis

```bash
python scripts/demo_analysis.py
```

## Citation

```
Aberdeen Group. (1998). The "Process of Process": EBA in the Process Manufacturing Industries.
Aberdeen Group, One Boston Place, Boston, MA 02108.
Archived: https://web.archive.org/web/19991012164753/http://aberdeen.com:80/ab_company/hottopics/process/process.htm
Dataset DOI: [pending Zenodo deposit]
```

## Methodology

This report used primary field research (interviews with EBA suppliers and process manufacturing end users), competitive profiling of major EBA vendors, and industry analysis of market dynamics and segmentation. The report covered the food, chemical, pharmaceutical, and oil/gas process manufacturing segments.
