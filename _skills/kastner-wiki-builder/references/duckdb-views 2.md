# DuckDB Views Catalog

These views are created in `db/kastner.duckdb` during Phase 2.

## Tables (from Parquet)

```sql
CREATE TABLE studies AS SELECT * FROM 'data/studies.parquet';
CREATE TABLE entities AS SELECT * FROM 'data/entities.parquet';
CREATE TABLE technologies AS SELECT * FROM 'data/technologies.parquet';
CREATE TABLE observations AS SELECT * FROM 'data/observations.parquet';
CREATE TABLE known_entities AS SELECT * FROM 'data/known_entities.parquet';
CREATE TABLE known_technologies AS SELECT * FROM 'data/known_technologies.parquet';
```

## Views

```sql
CREATE VIEW studies_with_high_prescience AS
SELECT study_id, title, author, date, prescience, prescience_rationale, importance
FROM studies WHERE prescience = 'high' ORDER BY date;

CREATE VIEW studies_by_decade AS
SELECT
  CAST(SUBSTRING(date, 1, 3) || '0s' AS VARCHAR) AS decade,
  COUNT(*) AS study_count
FROM studies WHERE date IS NOT NULL AND date <> '' GROUP BY decade ORDER BY decade;

CREATE VIEW entities_with_observation_count AS
SELECT
  e.entity_id, e.entity_name, e.entity_type, e.sector,
  COUNT(DISTINCT o.study_id) AS study_count,
  COUNT(o.obs_id) AS obs_count
FROM known_entities e
LEFT JOIN observations o ON o.entity_id = e.entity_id
GROUP BY e.entity_id, e.entity_name, e.entity_type, e.sector
ORDER BY obs_count DESC;

CREATE VIEW technologies_by_lifecycle AS
SELECT lifecycle_current, COUNT(*) AS tech_count
FROM known_technologies GROUP BY lifecycle_current ORDER BY tech_count DESC;

CREATE VIEW entity_cooccurrence AS
SELECT
  a.entity_id AS entity_a, b.entity_id AS entity_b,
  COUNT(DISTINCT a.study_id) AS shared_studies
FROM entities a JOIN entities b
  ON a.study_id = b.study_id AND a.entity_id < b.entity_id
GROUP BY a.entity_id, b.entity_id
HAVING shared_studies >= 3
ORDER BY shared_studies DESC;

CREATE VIEW tech_decade_distribution AS
SELECT
  t.tech_id, t.tech_name, t.vendor,
  CAST(SUBSTRING(s.date, 1, 3) || '0s' AS VARCHAR) AS decade,
  COUNT(*) AS mentions
FROM technologies t JOIN studies s ON t.study_id = s.study_id
WHERE s.date IS NOT NULL AND s.date <> ''
GROUP BY t.tech_id, t.tech_name, t.vendor, decade
ORDER BY t.tech_id, decade;

CREATE VIEW kastner_authored_studies AS
SELECT * FROM studies
WHERE LOWER(author) LIKE '%kastner%'
  AND LOWER(author) NOT LIKE '%quoted%';

CREATE VIEW kastner_quoted_studies AS
SELECT * FROM studies
WHERE LOWER(author) LIKE '%quoted%kastner%' OR LOWER(notes) LIKE '%kastner quoted%';

CREATE VIEW top_vendors_by_mentions AS
SELECT vendor, COUNT(*) AS tech_rows
FROM technologies WHERE vendor IS NOT NULL AND vendor <> ''
GROUP BY vendor ORDER BY tech_rows DESC LIMIT 50;

CREATE VIEW volume_1_chapters AS
SELECT * FROM studies WHERE study_id LIKE 'volume-1-%' ORDER BY study_id;

CREATE VIEW observations_by_year AS
SELECT year_observed, COUNT(*) AS obs_count
FROM observations WHERE year_observed IS NOT NULL AND year_observed <> ''
GROUP BY year_observed ORDER BY year_observed;

CREATE VIEW prescience_summary AS
SELECT prescience, COUNT(*) AS study_count
FROM studies GROUP BY prescience ORDER BY study_count DESC;

CREATE VIEW importance_summary AS
SELECT importance, COUNT(*) AS study_count
FROM studies GROUP BY importance ORDER BY study_count DESC;
```

## Sample SQL files (`db/queries/`)

- `top-prescient-studies.sql`
- `entity-cooccurrence.sql`
- `decade-tech-distribution.sql`
- `volume-1-by-chapter.sql`
- `kastner-corpus-summary.sql`
