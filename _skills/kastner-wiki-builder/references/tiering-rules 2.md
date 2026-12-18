# Tiering Rules

Each page is tier-1 (LLM-summarized, rich) or tier-2 (templated stub).

## Tier-1 inclusion criteria

A page is tier-1 if ANY of the following hold:

### Studies
- `importance == 'high'`, OR
- `prescience == 'high'`, OR
- Listed in the "Highlighted" or "Fifteen Prescience" section of `llms-full.txt` (we don't re-parse the file; we hardcode the slugs in `references/marquee-studies.txt`), OR
- `study_id` starts with `volume-1-`

Expected count: ~50-80 study tier-1 pages.

### Entities
- Appears in `>= 10` distinct `study_id`s in `observations.csv`, OR
- Appears in `entities.csv` rows for any tier-1 study

Expected count: ~200 entity tier-1 pages.

### Technologies
- Appears in `>= 10` distinct `study_id`s in `observations.csv`, OR
- Appears in `technologies.csv` rows for any tier-1 study

Expected count: ~150 tech tier-1 pages.

### Collections, themes, decades, chapters
- Always tier-1.

Expected count: 6 collections + 14 themes + 6 decades + 14 chapters = 40 pages.

## Tier-2 (stub)

Everything else. Template-rendered with:
- YAML frontmatter
- One-sentence summary (auto-built from CSV `notes` + counts)
- "Studies citing this" list (up to 10, linked)
- "DuckDB pointer" with copy-paste SQL

## Decision flow

```
for each entity_id in known_entities:
    obs_studies = COUNT(DISTINCT study_id) where entity_id matches
    tier = 1 if obs_studies >= 10 or appears_in_marquee_study else 2
    if tier == 1: queue for LLM summarization
    emit page
```
