# Dataview Queries

Embed these on index/overview pages. They require the Dataview plugin enabled in Obsidian.

## Per-decade overview page
```dataview
TABLE author, prescience, importance, date
FROM "studies"
WHERE contains(tags, "decade/1990s")
SORT date ASC
```

## Theme overview page
```dataview
TABLE study_count AS "Studies", obs_count AS "Observations"
FROM "entities"
WHERE contains(tags, "theme/personal-computers-os")
SORT study_count DESC
LIMIT 30
```

## High-prescience studies
```dataview
TABLE date, author, prescience_rationale
FROM "studies"
WHERE prescience = "high"
SORT date ASC
```

## Most-cited entities
```dataview
TABLE study_count, obs_count
FROM "entities"
WHERE tier = 1
SORT study_count DESC
LIMIT 50
```

## Volume 1 chapters
```dataview
TABLE chapter_number, era, obs_count
FROM "volume-1"
SORT chapter_number ASC
```

## Studies by importance
```dataview
TABLE author, date, prescience
FROM "studies"
WHERE importance = "high"
SORT date ASC
```

## Co-cited entities (per-entity-page boilerplate)
```dataview
TABLE study_count
FROM "entities"
WHERE contains(file.outlinks, this.file.link)
SORT study_count DESC
LIMIT 15
```
