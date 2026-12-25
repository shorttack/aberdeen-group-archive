# e-Learning in the Enterprise

## Study Metadata

| Field | Value |
|-------|-------|
| **Study ID** | 1999-e-learning-in-the-enterprise-psk-d0fc8a |
| **Author** | Peter S. Kastner |
| **Date** | November 1999 |
| **Type** | market-study |
| **Domain** | e-learning |
| **Methodology** | industry-analysis, competitive-profiling, market-data, field-research, expert-opinion |
| **License** | [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) |
| **Importance** | high |
| **Relevance** | high |
| **Prescience** | high |

## Abstract

This Aberdeen Group study by Peter S. Kastner examines the emerging e-Learning market in November 1999, defining e-Learning as a knowledge and information infrastructure leveraging Internet power to provide timely training. The report forecasts that the worldwide e-Learning market will grow from near zero in 1996 to over $10 billion by 2002, that classroom training will reach parity with technology-based training (TBT) by 2002, and that e-Learning will capture approximately one-third of the total training market. Eleven vendor profiles are provided including SmartForce, click2learn.com, Lotus Development, Macromedia, Arthur Andersen Virtual Learning Network, and others.

## Data Tables Summary

| Table | Rows | Description |
|-------|------|-------------|
| studies.csv | 1 | Study-level metadata with importance/relevance/prescience ratings |
| entities.csv | 13 | Companies and organizations referenced in the study |
| technologies.csv | 9 | Technologies analyzed including lifecycle assessments |
| observations.csv | 30 | Extracted factual claims, predictions, and outcomes |
| codes.csv | 19 | Controlled vocabulary |

## Python Load Example

```python
import pandas as pd
import os

base = os.path.dirname(os.path.abspath(__file__))
data_dir = os.path.join(base, 'data')

observations = pd.read_csv(os.path.join(data_dir, 'observations.csv'))
predictions = observations[observations['observation_type'] == 'viability-prediction']
outcomes = observations[observations['observation_type'] == 'actual-outcome']
print(f"Predictions: {len(predictions)}, Verified outcomes: {len(outcomes)}")
print(predictions[['metric_name', 'metric_value']].to_string())
```

## Frictionless Validation

```bash
frictionless validate datapackage.json
```

## Methodology Summary

Peter S. Kastner's e-Learning study combined quantitative market forecasting (training modality share projections 1995–2002), field research (corporate survey data on adoption rates), competitive profiling (11 vendor assessments), and expert editorial analysis. The study was the first Aberdeen report to define the e-Learning market taxonomy that became industry-standard language.

## Citation

> Kastner, P.S. (1999, November). *e-Learning in the Enterprise*. Aberdeen Group, Inc., Boston, MA. Archived as: 1999-e-learning-in-the-enterprise-psk-d0fc8a. License: CC-BY-4.0. DOI: [pending Zenodo assignment].
