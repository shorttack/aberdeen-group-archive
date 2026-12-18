# YAML Frontmatter Schemas (per page type)

Every emitted Markdown page starts with YAML frontmatter. Schemas below.

## Entity page
```yaml
---
title: "IBM"
slug: ibm
page_type: entity
entity_type: company
sector: computing
status: active
successor: ""
years_active: "1911-present"
tier: 1
study_count: 249
obs_count: 412
aliases: ["International Business Machines", "IBM Corp", "Big Blue"]
tags: [type/entity, sector/computing, status/active]
source_csv: known_entities.csv
---
```

## Technology page
```yaml
---
title: "IBM AS/400"
slug: as400
page_type: technology
category: platform
vendor: IBM
era: "1988-2000"
lifecycle_at_study: mature
lifecycle_current: legacy-supported
tier: 1
study_count: 87
obs_count: 162
aliases: ["AS/400", "iSeries", "IBM i"]
tags: [type/technology, category/platform, vendor/IBM]
source_csv: known_technologies.csv
---
```

## Study page
```yaml
---
title: "Expert Witness Report: IE v. Andersen Consulting"
slug: ie-andersen-expert-report-a1b2c3
page_type: study
author: "Peter S. Kastner"
date: "1999-06-01"
study_type: expert-report
subject_domain: IT-litigation
methodology: "industry-analysis, competitive-profiling"
importance: high
importance_rationale: "First independent analysis of the IE/Andersen relationship breakdown."
relevance: medium
relevance_rationale: "..."
prescience: high
prescience_rationale: "..."
license: CC-BY-4.0
tier: 1
entity_count: 19
tech_count: 8
obs_count: 29
tags: [type/study, prescience/high, importance/high, decade/1990s]
source_csv: master_studies.csv
---
```

## Volume 1 chapter page
```yaml
---
title: "Chapter 7: Founding Aberdeen Group (1988-1997)"
slug: volume-1-ch07-founding-aberdeen-1988-1997
page_type: chapter
volume: 1
chapter_number: 7
era: "1988-1997"
tier: 1
obs_count: 105
aliases: ["Founding Aberdeen", "Aberdeen Group founding chapter"]
tags: [type/chapter, volume/1, decade/1990s]
related_chapters: [volume-1-ch06-dec-mainframes-last-stand-1987-1988, volume-1-ch08-aberdeen-go-go-years-1998-2006]
source_csv: master_studies.csv
---
```

## Collection / theme / decade overview
```yaml
---
title: "Personal Computers & OS"
slug: theme-personal-computers-os
page_type: theme
tier: 1
study_count: 142
tech_count: 318
era: "1980-2010"
tags: [type/theme]
---
```

## Stub page
Minimal frontmatter — same fields as the full version but with `tier: 2` and most counts at 0/1.
