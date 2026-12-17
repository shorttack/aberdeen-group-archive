# Source CSV Schemas

Required columns the build pipeline expects.

## `_master_studies.csv`
16 cols: `study_id, title, author, date, type, subject_domain, methodology, source_file, abstract, license, importance, importance_rationale, relevance, relevance_rationale, prescience, prescience_rationale` plus optional `collection`.

## `_master_entities.csv`
9 cols: `entity_id, entity_name, entity_type, sector, status, successor, years_active, study_id, notes`.

## `_master_technologies.csv`
9 cols: `tech_id, tech_name, category, vendor, era, lifecycle_at_study, lifecycle_current, study_id, notes`.

## `_master_observations.csv`
12 cols: `obs_id, study_id, entity_id, tech_id, observation_type, year_observed, metric_name, metric_value, confidence, methodology_code, source_page, notes`.

## `_known_entities.csv`
Deduplicated entity dictionary. Same shape as `entities.csv` but no `study_id` requirement (study_id may be empty or first-seen).

## `_known_technologies.csv`
Deduplicated technology dictionary.

## `_collection_stats.csv`
At minimum: `collection, study_count`. Other columns optional.

## Duplicate handling
The archive has known duplicate `study_id`s due to path-merging (some studies appear in both `kastner-author/` and `project-examples/`, etc.). On load, dedupe by `study_id`, keeping the first occurrence. Log the dedupe count to the build manifest.
