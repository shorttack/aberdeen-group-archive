# Obsidian Bases (.base) Schemas

Bases is Obsidian's native database-view system (GA 2025). Each `.base` file is a YAML doc describing a filtered, sorted view over the vault's notes (using their frontmatter).

Bases live in `wiki/bases/`.

## File: `bases/all-studies.base`
```yaml
filters:
  and:
    - file.path.startsWith("studies/")
views:
  - type: table
    name: "All Studies"
    order:
      - file.name
      - title
      - date
      - author
      - importance
      - prescience
    sort:
      - field: date
        direction: asc
```

## File: `bases/high-prescience.base`
```yaml
filters:
  and:
    - file.path.startsWith("studies/")
    - prescience == "high"
views:
  - type: table
    name: "High Prescience"
    order:
      - title
      - date
      - prescience_rationale
    sort:
      - field: date
        direction: asc
```

## File: `bases/entities-by-traffic.base`
```yaml
filters:
  and:
    - file.path.startsWith("entities/")
    - tier == 1
views:
  - type: table
    name: "Top Entities"
    order:
      - title
      - sector
      - study_count
      - obs_count
    sort:
      - field: study_count
        direction: desc
```

## File: `bases/technologies-by-traffic.base`
Same shape as entities, swapping path and labels.

## File: `bases/volume-1.base`
```yaml
filters:
  and:
    - file.path.startsWith("volume-1/")
views:
  - type: table
    name: "Volume 1"
    order:
      - chapter_number
      - title
      - era
      - obs_count
    sort:
      - field: chapter_number
        direction: asc
```

## File: `bases/by-decade.base`
```yaml
filters:
  and:
    - page_type == "study"
views:
  - type: table
    group: tags
    order:
      - title
      - date
      - importance
      - prescience
```
