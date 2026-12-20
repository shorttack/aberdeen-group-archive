# Master CSV integrity audit — audit_master_integrity_v3

Run: 2026-12-20T18:19:29Z  ·  archive: `agarch`

**Result: 4 ERROR checks, 27 WARN checks, 17 INFO checks.** Read-only; no master modified.

## Row counts

| File | Rows | Cols |
|---|---:|---:|
| `_master_studies.csv` | 1,517 | 20 |
| `_master_observations.csv` | 25,196 | 17 |
| `_master_entities.csv` | 3,324 | 8 |
| `_master_technologies.csv` | 4,401 | 8 |
| `_master_codes.csv` | 1,297 | 4 |
| `_master_entity_studies.csv` | 4,044 | 2 |
| `_master_tech_studies.csv` | 5,507 | 2 |
| `_master_prescience_scores.csv` | 21,854 | 12 |
| `_master_prescience_short_horizon.csv` | 17,030 | 16 |
| `_master_quotations_prescience.csv` | 334 | 31 |
| `_master_player_rebuttals.csv` | 1 | 8 |
| `_master_entity_field_conflicts.csv` | 3,698 | 5 |
| `_prediction_outcome_links.csv` | 3,347 | 13 |
| `_known_entities.csv` | 3,329 | 9 |
| `_known_technologies.csv` | 4,396 | 9 |
| `_collection_stats.csv` | 953 | 12 |

## Findings

| Sev | Check | File | Finding | Count |
|---|---|---|---|---:|
| ERROR | C13b:outcome_obs_id | `_prediction_outcome_links.csv` | outcome_obs_id dangling: matches no current or legacy obs_id | 403 |
| ERROR | C13b:prediction_obs_id | `_prediction_outcome_links.csv` | prediction_obs_id dangling: matches no current or legacy obs_id | 392 |
| ERROR | C2 | `_master_observations.csv` | entity_id not found in _master_entities | 2 |
| ERROR | C3 | `_master_observations.csv` | tech_id not found in _master_technologies | 206 |
| WARN | B2:_prediction_outcome_links.csv:prediction_obs_id+outcome_obs_id | `_prediction_outcome_links.csv` | duplicate key (prediction_obs_id+outcome_obs_id) | 99 |
| WARN | B3:_master_entities.csv | `_master_entities.csv` | entity_id values differing only by case/space | 1 |
| WARN | B3:_master_technologies.csv | `_master_technologies.csv` | tech_id values differing only by case/space | 1 |
| WARN | C13a:outcome_obs_id | `_prediction_outcome_links.csv` | outcome_obs_id uses a pre-normaliser legacy id (remappable via legacy_obs_id) | 803 |
| WARN | C13a:prediction_obs_id | `_prediction_outcome_links.csv` | prediction_obs_id uses a pre-normaliser legacy id (remappable via legacy_obs_id) | 760 |
| WARN | C18 | `_prediction_outcome_links.csv` | link row fields disagree with the referenced observation (stale denormalised copy) | 251 |
| WARN | C20 | `_master_observations.csv` | obs_id not in <study_id>-OBS-NNN form | 1,219 |
| WARN | D4 | `_master_entity_studies.csv` | entity used by an observation but no entity_studies row for that study | 337 |
| WARN | D5 | `_master_tech_studies.csv` | tech used by an observation but no tech_studies row for that study | 227 |
| WARN | E11 | `_master_prescience_scores.csv` | row_class inconsistent with score / parse_ok | 790 |
| WARN | E14 | `_master_observations.csv` | year_observed not a plain 4-digit year in 1940–2035 (breakdown {'<empty>': 2455, 'non-YYYY': 119, 'out-of-range': 5}) | 124 |
| WARN | E15 | `_master_studies.csv` | date not ISO YYYY-MM-DD | 123 |
| WARN | E18 | `_master_observations.csv` | verification_method = placeholder | 16 |
| WARN | E2 | `_master_studies.csv` | prescience_3y_enum outside allowed set ['', 'high', 'low', 'medium', 'not-applicable'] | 7 |
| WARN | E3 | `_master_studies.csv` | prescience_5y_enum outside allowed set ['', 'high', 'low', 'medium', 'not-applicable'] | 7 |
| WARN | E6 | `_master_observations.csv` | confidence outside allowed set ['high', 'low', 'medium', 'partially-verified', 'refuted', 'verified'] | 62 |
| WARN | F1:_master_entities.csv | `_master_entities.csv` | workflow markers left in data successor[DEFERRED]=281; notes[REVIEW]=181; status[REVIEW]=115; status[DEFERRED]=105; years_active[DEFERRED]=77; years_active[REVIEW]=11; sector[DEFERRED]=1; successor[REVIEW]=1 | 772 |
| WARN | F1:_master_observations.csv | `_master_observations.csv` | workflow markers left in data metric_value[DEFERRED]=58; confidence[DEFERRED]=58; year_observed[REVIEW]=8; notes[REVIEW]=7; year_observed[DEFERRED]=6; source_page[DEFERRED]=6; metric_value[REVIEW]=3; metric_name[REVIEW]=1 | 147 |
| WARN | F1:_master_studies.csv | `_master_studies.csv` | workflow markers left in data prescience_3y_enum[DEFERRED]=6; prescience_5y_enum[DEFERRED]=6; abstract[REVIEW]=2 | 14 |
| WARN | F1:_master_technologies.csv | `_master_technologies.csv` | workflow markers left in data lifecycle_current[REVIEW]=52; lifecycle_current[DEFERRED]=39; era[DEFERRED]=4; lifecycle_at_study[DEFERRED]=3; notes[REVIEW]=2 | 100 |
| WARN | F2:_master_entities.csv | `_master_entities.csv` | null-ish strings (nan/None/NULL/N/A) stored as text | 26 |
| WARN | F2:_master_observations.csv | `_master_observations.csv` | null-ish strings (nan/None/NULL/N/A) stored as text | 219 |
| WARN | F2:_master_technologies.csv | `_master_technologies.csv` | null-ish strings (nan/None/NULL/N/A) stored as text | 2 |
| WARN | G1 | `_master_studies.csv` | authored prescience differs from Rule A recompute (no player rebuttal on file) | 72 |
| WARN | G2 | `_known_entities.csv` | _known_entities.csv out of sync with master (97 cache-only, 92 master-only) | 189 |
| WARN | G3 | `_known_technologies.csv` | _known_technologies.csv out of sync with master (66 cache-only, 71 master-only) | 137 |
| WARN | G4 | `_collection_stats.csv` | stale derived file: 573 studies missing, 0 unknown ids, 2 obs-count mismatches | 575 |
| INFO | A7 | `(all)` | record terminators differ across files (csv.writer default CRLF vs LF) | 16 |
| INFO | C14 | `_master_entities.csv` | successor is free text, not an entity_id (cannot be joined) | 1,395 |
| INFO | C14b | `_master_entities.csv` | successor sentinel spellings (normalisation candidates) | 543 |
| INFO | C15 | `_master_observations.csv` | methodology_code values not present in _master_codes.code_id | 32 |
| INFO | D1 | `_master_studies.csv` | studies with zero observations | 2 |
| INFO | D2 | `_master_entities.csv` | entities referenced by no study or observation | 1,858 |
| INFO | D3 | `_master_technologies.csv` | technologies referenced by no study or observation | 1,305 |
| INFO | D6 | `_master_prescience_scores.csv` | observations with no long-horizon score row (excluding not-applicable studies) | 0 |
| INFO | E12 | `_master_prescience_scores.csv` | source_pass × scorer_version combinations (label drift inventory) | 9 |
| INFO | E13 | `_master_observations.csv` | observation_type vocabulary: 577 distinct; values used ≤2 times | 354 |
| INFO | E17 | `_master_studies.csv` | methodology lists using ',' without space (format drift) | 113 |
| INFO | G1b | `_master_studies.csv` | G1 divergence pattern tally | 9 |
| INFO | G2b | `_known_entities.csv` | shared ids whose field values differ between cache and master | 2,517 |
| INFO | G3b | `_known_technologies.csv` | shared ids whose field values differ between cache and master | 3,071 |
| INFO | G6 | `_master_entity_field_conflicts.csv` | conflict rows whose id is neither an entity nor a tech | 85 |
| INFO | H1 | `_master_entities.csv` | entity_name values colliding after normalisation (alias-map candidates; KEEP_SEPARATE flags apply) | 283 |
| INFO | H2 | `_master_technologies.csv` | tech_name values colliding after normalisation (alias-map candidates; KEEP_SEPARATE flags apply) | 250 |

## Samples (first rows per check)

### C13b:outcome_obs_id — outcome_obs_id dangling: matches no current or legacy obs_id

- `OBS-027` no current or legacy match
- `applied-materials-ramp-interview-for-max-fd966d-OBS-030` no current or legacy match
- `OBS-031` no current or legacy match
- `OBS-026` no current or legacy match
- `OBS-026` no current or legacy match
- `OBS-027` no current or legacy match
- `OBS-028` no current or legacy match
- `OBS-029` no current or legacy match
- `OBS-030` no current or legacy match
- `OBS-030` no current or legacy match
- `OBS-028` no current or legacy match
- `OBS-026` no current or legacy match

### C13b:prediction_obs_id — prediction_obs_id dangling: matches no current or legacy obs_id

- `applied-materials-ramp-interview-for-max-fd966d-OBS-029` no current or legacy match
- `OBS-011` no current or legacy match
- `OBS-012` no current or legacy match
- `OBS-012` no current or legacy match
- `OBS-012` no current or legacy match
- `OBS-012` no current or legacy match
- `OBS-012` no current or legacy match
- `OBS-013` no current or legacy match
- `OBS-014` no current or legacy match
- `OBS-015` no current or legacy match
- `OBS-015` no current or legacy match
- `OBS-015` no current or legacy match

### C2 — entity_id not found in _master_entities

- `1997-dev-expanding-universes-for-busines-c42c71-OBS-021` entity_id=ENT-BO-002
- `aberdeen-1995-sun-microsystems-computer-company-OBS-021` entity_id=ENT-SAP

### C3 — tech_id not found in _master_technologies

- `1992-tpc-benchmarks-vp-745fa1-OBS-028` tech_id=microsoft-backoffice
- `1992-tpc-benchmarks-vp-745fa1-OBS-030` tech_id=webex-training-center
- `1997-commercial-risc-unix-1996-mvp-711569-OBS-001` tech_id=data-mining
- `1997-commercial-risc-unix-1996-mvp-711569-OBS-002` tech_id=data-mining
- `1997-commercial-risc-unix-1996-mvp-711569-OBS-003` tech_id=data-mining
- `1997-commercial-risc-unix-1996-mvp-711569-OBS-010` tech_id=sun-ultrasparc
- `1997-commercial-risc-unix-1996-mvp-711569-OBS-016` tech_id=microsoft-backoffice
- `1997-commercial-risc-unix-1996-mvp-711569-OBS-019` tech_id=data-mining
- `1997-commercial-risc-unix-1996-mvp-711569-OBS-026` tech_id=data-mining
- `1997-commercial-risc-unix-1996-mvp-711569-OBS-028` tech_id=sun-ultrasparc
- `1997-data-integration-management-in-hete-de2429-OBS-005` tech_id=data-mining
- `1997-data-integration-management-in-hete-de2429-OBS-006` tech_id=data-mining

### B2:_prediction_outcome_links.csv:prediction_obs_id+outcome_obs_id — duplicate key (prediction_obs_id+outcome_obs_id)

- `OBS-012|OBS-028` 2 copies
- `OBS-015|OBS-026` 2 copies
- `OBS-015|OBS-030` 2 copies
- `1997-ca-s-unicenter-tng-framework-pk-apr-50d15f-OBS-016|1997-ca-s-unicenter-tng-framework-pk-apr-50d15f-OBS-017` 4 copies
- `1997-ca-s-unicenter-tng-framework-pk-apr-50d15f-OBS-018|1997-ca-s-unicenter-tng-framework-pk-apr-50d15f-OBS-019` 4 copies
- `OBS-DYF-009|OBS-DYF-010` 4 copies
- `OBS-DYF-009|OBS-DYF-012` 4 copies
- `OBS-DYF-009|OBS-DYF-014` 4 copies
- `OBS-DYF-009|OBS-DYF-016` 4 copies
- `OBS-DYF-011|OBS-DYF-010` 4 copies
- `OBS-DYF-011|OBS-DYF-012` 4 copies
- `OBS-DYF-011|OBS-DYF-014` 4 copies

### B3:_master_entities.csv — entity_id values differing only by case/space

- `ssa` SSA / ssa

### B3:_master_technologies.csv — tech_id values differing only by case/space

- `java` JAVA / java

### C13a:outcome_obs_id — outcome_obs_id uses a pre-normaliser legacy id (remappable via legacy_obs_id)

- `informdsa-9f8bcf-006` -> informdsa-9f8bcf-OBS-006
- `informdsa-9f8bcf-017` -> informdsa-9f8bcf-OBS-017
- `inforx95-3-9a45fe-020` -> inforx95-3-9a45fe-OBS-020
- `inforx95-3-9a45fe-029` -> inforx95-3-9a45fe-OBS-029
- `71496c-OBS-003` -> 1998-enterprise-application-integration-advanced-techno-71496c-OBS-003
- `71496c-OBS-003` -> 1998-enterprise-application-integration-advanced-techno-71496c-OBS-003
- `01-difranco-OBS-012` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-012
- `01-difranco-OBS-014` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-014
- `01-difranco-OBS-027` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-027
- `01-difranco-OBS-012` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-012
- `01-difranco-OBS-014` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-014
- `01-difranco-OBS-027` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-027

### C13a:prediction_obs_id — prediction_obs_id uses a pre-normaliser legacy id (remappable via legacy_obs_id)

- `01-difranco-OBS-011` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-011
- `01-difranco-OBS-011` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-011
- `01-difranco-OBS-011` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-011
- `01-difranco-OBS-013` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-013
- `01-difranco-OBS-013` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-013
- `01-difranco-OBS-013` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-013
- `01-difranco-OBS-015` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-015
- `01-difranco-OBS-015` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-015
- `01-difranco-OBS-019` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-019
- `01-difranco-OBS-019` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-019
- `01-difranco-OBS-026` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-026
- `01-difranco-OBS-026` -> 01-difranco-report-on-aberdeen-group-res-444a19-OBS-026

### C18 — link row fields disagree with the referenced observation (stale denormalised copy)

- `1999pr~2-cd0049-OBS-006` prediction_tech_id=java obs=JAVA
- `develo~1-d25652-OBS-007` outcome_tech_id=java obs=JAVA
- `1999pr~2-cd0049-OBS-006` prediction_tech_id=java obs=JAVA
- `trends99-18726b-OBS-010` outcome_tech_id=java obs=JAVA
- `1999pr~2-cd0049-OBS-006` prediction_tech_id=java obs=JAVA
- `progress-version-8-2-development-environment-3cadac-OBS-008` outcome_tech_id=java obs=JAVA
- `1999pr~2-cd0049-OBS-006` prediction_tech_id=java obs=JAVA
- `soft-mountain-java-a396b5-OBS-007` outcome_tech_id=java obs=JAVA
- `1999pr~2-cd0049-OBS-006` prediction_tech_id=java obs=JAVA
- `1997-unify-vision-8fcfc3-OBS-010` outcome_tech_id=java obs=JAVA
- `1999pr~2-cd0049-OBS-006` prediction_tech_id=java obs=JAVA
- `1999-aberdeengroup-newsletter-april-1999-d157ec-OBS-008` outcome_tech_id=java obs=JAVA

### C20 — obs_id not in <study_id>-OBS-NNN form

- `2001-aberdeen-group-recent-publications-psk-2be54d-OBS-013b` 
- `2001-aberdeen-group-recent-publications-psk-2be54d-OBS-014b` 
- `2001-aberdeen-group-recent-publications-psk-2be54d-OBS-015b` 
- `2001-aberdeen-group-recent-publications-psk-2be54d-OBS-019b` 
- `2001-aberdeen-group-recent-publications-psk-2be54d-OBS-023b` 
- `2001-aberdeen-group-recent-publications-psk-2be54d-OBS-028b` 
- `2001-aberdeen-group-recent-publications-psk-2be54d-OBS-029b` 
- `aberdeen-eii-2003-ea3f1a-obs-001` 
- `aberdeen-eii-2003-ea3f1a-obs-002` 
- `aberdeen-eii-2003-ea3f1a-obs-003` 
- `aberdeen-eii-2003-ea3f1a-obs-004` 
- `aberdeen-eii-2003-ea3f1a-obs-005` 

### D4 — entity used by an observation but no entity_studies row for that study

- `ENT-BO-002` 1997-dev-expanding-universes-for-busines-c42c71
- `ENT-SAP` aberdeen-1995-sun-microsystems-computer-company
- `aberdeen-group` poolsofstoragewp-3a0151
- `alienware` dct-weekly-2002-10-06-mx
- `alienware` dct-weekly-2003-01-19-mx
- `amd` dct-amd-athlon-weekly-prices-2002-03-mx
- `apple` volume-2-ch01-managed-conversation-analyst-relations
- `apple-computer` dct-apple-powermac-g5-2003-06-mx
- `apple-computer` dct-business-2002-11-pc-deals-mx
- `apple-computer` dct-why-aberdeen-follows-pc-deals-2002-mx
- `best-buy` dct-weekly-2002-08-24-pc-deals-script-mx
- `best-buy` dct-weekly-2002-10-27-mx

### D5 — tech used by an observation but no tech_studies row for that study

- `aberdeen-group` nbc-nightly-sars-economic-impact-electronics-39b4da
- `amd-athlon-xp` dct-amd-athlon-weekly-prices-2002-03-mx
- `amd-athlon-xp` dct-emachines-q1-2003-lineup-mx
- `amd-athlon-xp` dct-weekly-2002-08-24-pc-deals-analysis-mx
- `amd-athlon-xp` dct-weekly-2002-10-06-mx
- `amd-athlon-xp` dct-weekly-2002-10-27-mx
- `amd-athlon-xp` dct-weekly-2002-11-03-mx
- `amd-athlon-xp` dct-weekly-2002-11-17-mx
- `amd-athlon-xp` dct-weekly-2002-12-15-mx
- `amd-athlon-xp` dct-weekly-2002-12-22-mx
- `amd-athlon-xp` dct-weekly-2002-12-30-mx
- `amd-athlon-xp` dct-weekly-2003-01-05-mx

### E11 — row_class inconsistent with score / parse_ok

- `written-iha-full-report-draft-jul-28-075611-OBS-021` row_class=scored score='-1' parse_ok=true
- `written-iha-full-report-draft-jul-28-075611-OBS-018` row_class=scored score='-1' parse_ok=true
- `ra-indbpinrevlog-rg-3865-b61078-OBS-037` row_class=scored score='-1' parse_ok=true
- `ra-indbpinrevlog-rg-3865-b61078-OBS-033` row_class=scored score='-1' parse_ok=true
- `ra-web-site-search-3910-5f9297-OBS-015` row_class=scored score='-1' parse_ok=true
- `callcenteroptimization-researchreport-rk-3503-0ea8b5-OBS-039` row_class=scored score='-1' parse_ok=true
- `callcenteroptimization-researchreport-rk-3503-0ea8b5-OBS-035` row_class=scored score='-1' parse_ok=true
- `callcenteroptimization-researchreport-rk-3503-0ea8b5-OBS-038` row_class=scored score='-1' parse_ok=true
- `callcenteroptimization-researchreport-rk-3503-0ea8b5-OBS-009` row_class=scored score='-1' parse_ok=true
- `callcenteroptimization-researchreport-rk-3503-0ea8b5-OBS-043` row_class=scored score='-1' parse_ok=true
- `f-4q05-bp-intl-logistics-081905a-31c05c-OBS-002` row_class=scored score='-1' parse_ok=true
- `1q06-ff-bp-retail-transportation-081905a-192432-OBS-002` row_class=scored score='-1' parse_ok=true

### E14 — year_observed not a plain 4-digit year in 1940–2035 (breakdown {'<empty>': 2455, 'non-YYYY': 119, 'out-of-range': 5})

- `1997-data-integration-management-in-hete-de2429-OBS-020` 2000s
- `1997-data-integration-management-in-hete-de2429-OBS-021` 2020s
- `1997-data-integration-management-in-hete-de2429-OBS-022` 2020s
- `1997-data-mining-buying-guide-71e463-OBS-025` 2020s
- `1997-data-mining-buying-guide-71e463-OBS-027` 2020s
- `1997-datafocus'-nutcracker--enterprise-c-bfc11e-OBS-025` 2020s
- `auditor-report-4-43ad9b-OBS-019` unknown [REVIEW]
- `computer-dating-1960s-businessinsider-gr-2b9490-OBS-005` 1965-2011
- `dell-ars-white-paper-prod-7-11m-c60434-OBS-020` unknown [REVIEW]
- `goremote-profile-5-2a-8fa814-OBS-021` unknown [REVIEW]
- `hp-can-boost-soa-offerings-with-acquisit-48e07e-OBS-017` unknown [REVIEW]
- `hp-compaq-kastner-insight1-a5a4e0-OBS-015` unknown [REVIEW]

### E15 — date not ISO YYYY-MM-DD

- `1992-tpc-benchmarks-vp-ed0e0d` 1992-03
- `1996-electronic-commerce-25d31b` 1996
- `2004-05dell-storage-profile-editpk-05170-3c00b1` 2004-05
- `2010-intel-ia-continuum-wp-1-2-fc5653` 2010
- `aberdeen-managing-is-amidst-it-chaos-lan-05ea75` 1993-05
- `aberdeen-open-oltp-enterprise-managers-k-3fc536` 1991
- `aberdeen-open-online-transaction-process-ea272f` 1991
- `aberdeen-snr-architecture-three-tier-sli-abaaa5` 1992
- `aberdeenmaxtortooldemo-03-2-5a8f38` 2003
- `amd-profile01-64e43b` 2002-02
- `auditor-report-4-43ad9b` 2004-04
- `cacustsell98-3b53c6` 1998

### E18 — verification_method = placeholder

- `08-phase2-project-kickoff-2ea711-OBS-005` [UNVERIFIED]
- `08-phase2-project-kickoff-2ea711-OBS-023` [UNVERIFIED]
- `10-maxtor-workshop-02-09-eod-53f22b-OBS-023` [UNVERIFIED]
- `10-maxtor-workshop-02-09-eod-53f22b-OBS-026` [UNVERIFIED]
- `10-maxtor-workshop-02-09-eod-53f22b-OBS-030` [UNVERIFIED]
- `13-hh-time-compression-downtime-strategy-4e50c9-OBS-018` [UNVERIFIED]
- `15-classification-key-applications-55b6be-OBS-011` [UNVERIFIED]
- `17-maxtor-tool-decision-components-d9c2fb-OBS-014` [UNVERIFIED]
- `18-maxtor-strategy-event-template-faeb40-OBS-013` [UNVERIFIED]
- `19-maxline-data-timeline-slide-6e6572-OBS-011` [UNVERIFIED]
- `19-maxline-data-timeline-slide-6e6572-OBS-013` [UNVERIFIED]
- `20-maxline-mtbf-analysis-4d9111-OBS-022` [UNVERIFIED]

### E2 — prescience_3y_enum outside allowed set ['', 'high', 'low', 'medium', 'not-applicable']

- `[DEFERRED]` 6 rows
- `pending` 1 rows

### E3 — prescience_5y_enum outside allowed set ['', 'high', 'low', 'medium', 'not-applicable']

- `[DEFERRED]` 6 rows
- `pending` 1 rows

### E6 — confidence outside allowed set ['high', 'low', 'medium', 'partially-verified', 'refuted', 'verified']

- `[DEFERRED]` 58 rows
- `<empty>` 4 rows

### F1:_master_entities.csv — workflow markers left in data successor[DEFERRED]=281; notes[REVIEW]=181; status[REVIEW]=115; status[DEFERRED]=105; years_active[DEFERRED]=77; years_active[REVIEW]=11; sector[DEFERRED]=1; successor[REVIEW]=1

- `2wire` notes: Residential gateway supplier with HomePNA and 802.11b variants [REVIEW]
- `accenture` successor: [DEFERRED]
- `access-dtv` notes: ISP server software enabling broadband video distribution [REVIEW]
- `accessdtv` notes: Digital/analog TV card [REVIEW]
- `adobe-inc` successor: [DEFERRED]
- `adp` successor: [DEFERRED]
- `ads-tech` notes: Pyro ProDV [REVIEW]
- `advanced-micro-devices` successor: [DEFERRED]
- `agenda-computing` successor: [DEFERRED]
- `airborne-express` years_active: unknown [REVIEW]
- `aj-dennis` notes: Copied on letter. [REVIEW]
- `akamai-technologies` successor: [DEFERRED]

### F1:_master_observations.csv — workflow markers left in data metric_value[DEFERRED]=58; confidence[DEFERRED]=58; year_observed[REVIEW]=8; notes[REVIEW]=7; year_observed[DEFERRED]=6; source_page[DEFERRED]=6; metric_value[REVIEW]=3; metric_name[REVIEW]=1

- `auditor-report-4-43ad9b-OBS-019` year_observed: unknown [REVIEW]
- `charles-t-casale-influence-cdfb3f-OBS-016` notes: Likely AI error: Aberdeen Group founded ~1988 by Kastner and Casale; not operational 1979-
- `dct-memoir-ramp-vs-dct-prescience-2026-OBS-014` metric_value: 101 total (35 verified / 26 high / 24 medium / 9 partially-verified / 1 refuted / 6 unknow
- `dct-memoir-ramp-vs-dct-prescience-2026-OBS-015` metric_value: 58 total (41 verified / 10 partially-verified / 1 refuted / 6 unknown [REVIEW])
- `dell-ars-white-paper-prod-7-11m-c60434-OBS-020` year_observed: unknown [REVIEW]
- `goremote-profile-5-2a-8fa814-OBS-021` year_observed: unknown [REVIEW]
- `hp-can-boost-soa-offerings-with-acquisit-48e07e-OBS-017` year_observed: unknown [REVIEW]
- `hp-compaq-kastner-insight1-a5a4e0-OBS-015` year_observed: unknown [REVIEW]
- `open-tpc-database-benchmarks-9-058487-OBS-009` metric_name: Kastner affiliation [REVIEW]
- `open-tpc-database-benchmarks-9-058487-OBS-009` notes: Affiliation anomaly flagged [REVIEW]
- `snap-appliances-snapshot-10-15pk-f183fe-OBS-020` metric_value: unknown [REVIEW]
- `technology-themes-ee5ba4-OBS-019` year_observed: unknown [REVIEW]

### F1:_master_studies.csv — workflow markers left in data prescience_3y_enum[DEFERRED]=6; prescience_5y_enum[DEFERRED]=6; abstract[REVIEW]=2

- `informationweek-ca-victorious-incumbents-143e3b` abstract: InformationWeek reports the aftermath of the Sam Wyly proxy fight against Computer Associa
- `vitria-testimonials-kastner-bpa-soa-rese-93ccae` abstract: Vitria Technology testimonials page (archived 2009) features Peter S. Kastner, Vice Presid
- `2026-kastner-appdev-tools-gui-cade` prescience_3y_enum: [DEFERRED]
- `2026-kastner-appdev-tools-gui-cade` prescience_5y_enum: [DEFERRED]
- `2026-kastner-compaq-dell-pc-clones-split` prescience_3y_enum: [DEFERRED]
- `2026-kastner-compaq-dell-pc-clones-split` prescience_5y_enum: [DEFERRED]
- `2026-kastner-compaq-long-fall-demise` prescience_3y_enum: [DEFERRED]
- `2026-kastner-compaq-long-fall-demise` prescience_5y_enum: [DEFERRED]
- `2026-kastner-database-decade-rdbms` prescience_3y_enum: [DEFERRED]
- `2026-kastner-database-decade-rdbms` prescience_5y_enum: [DEFERRED]
- `2026-kastner-fault-tolerant-wars` prescience_3y_enum: [DEFERRED]
- `2026-kastner-fault-tolerant-wars` prescience_5y_enum: [DEFERRED]

### F1:_master_technologies.csv — workflow markers left in data lifecycle_current[REVIEW]=52; lifecycle_current[DEFERRED]=39; era[DEFERRED]=4; lifecycle_at_study[DEFERRED]=3; notes[REVIEW]=2

- `15-inch-lcd` lifecycle_current: unknown [REVIEW]
- `17-inch-lcd` lifecycle_current: unknown [REVIEW]
- `aberdeen-elearning` lifecycle_current: unknown [REVIEW]
- `aberdeen-research-channels` lifecycle_current: unknown [REVIEW]
- `aberdeen-ttcm` lifecycle_current: unknown [REVIEW]
- `active-project` lifecycle_current: unknown [REVIEW]
- `amd-athlon` lifecycle_current: unknown [REVIEW]
- `application-hosting` lifecycle_current: [DEFERRED]
- `continuous-data-protection` lifecycle_current: unknown [REVIEW]
- `credit-card-dispute-image-app` lifecycle_current: unknown [REVIEW]
- `desktop-pc` lifecycle_current: unknown [REVIEW]
- `dvd-cd-rw-combo` lifecycle_current: unknown [REVIEW]

### F2:_master_entities.csv — null-ish strings (nan/None/NULL/N/A) stored as text

- `successor` 19 cells
- `years_active` 7 cells

### F2:_master_observations.csv — null-ish strings (nan/None/NULL/N/A) stored as text

- `source_page` 216 cells
- `metric_value` 3 cells

### F2:_master_technologies.csv — null-ish strings (nan/None/NULL/N/A) stored as text

- `lifecycle_current` 1 cells
- `vendor` 1 cells

### G1 — authored prescience differs from Rule A recompute (no player rebuttal on file)

- `volume-1-appendix-career-timeline` authored=medium ruleA=low mean=1.01 n=90
- `volume-1-ch01-waiting-for-automation-1960-1969` authored=high ruleA=low mean=1.43 n=100
- `volume-1-ch02-physics-of-the-machine-1969-1972` authored=medium ruleA=low mean=1.47 n=77
- `volume-1-ch03-physics-of-consulting-1972-1979` authored=high ruleA=low mean=1.87 n=78
- `volume-1-ch04-prime-computer-1979-1981` authored=high ruleA=low mean=1.98 n=127
- `volume-1-ch05-stratus-fault-tolerant-wars-1981-1987` authored=high ruleA=medium mean=2.06 n=99
- `volume-1-ch06-dec-mainframes-last-stand-1987-1988` authored=high ruleA=low mean=1.69 n=95
- `volume-1-ch07-founding-aberdeen-1988-1997` authored=high ruleA=medium mean=2.24 n=105
- `volume-1-ch08-aberdeen-go-go-years-1998-2006` authored=high ruleA=low mean=1.94 n=125
- `volume-1-ch09-expert-witness-technology-on-trial-1992-2015` authored=high ruleA=medium mean=2.01 n=70
- `volume-1-epilogue-argument-with-reality` authored=high ruleA=medium mean=2.56 n=41
- `applied-materials-ramp-interview-for-max-fd966d` authored=medium ruleA=not-applicable mean=- n=0

### G2 — _known_entities.csv out of sync with master (97 cache-only, 92 master-only)

- `ENT-001` in cache only
- `ENT-002` in cache only
- `ENT-003` in cache only
- `ENT-004` in cache only
- `ENT-005` in cache only
- `ENT-006` in cache only
- `ENT-007` in cache only
- `ENT-008` in cache only
- `ENT-009` in cache only
- `ENT-010` in cache only
- `ENT-011` in cache only
- `ENT-012` in cache only

### G3 — _known_technologies.csv out of sync with master (66 cache-only, 71 master-only)

- `TECH-001` in cache only
- `TECH-002` in cache only
- `TECH-003` in cache only
- `TECH-004` in cache only
- `TECH-005` in cache only
- `TECH-006` in cache only
- `TECH-007` in cache only
- `TECH-008` in cache only
- `TECH-009` in cache only
- `TECH-010` in cache only
- `TECH-011` in cache only
- `TECH-012` in cache only

### G4 — stale derived file: 573 studies missing, 0 unknown ids, 2 obs-count mismatches

- `08011974-195886` missing from stats
- `09010002-18ee8a` missing from stats
- `09010004-25b35c` missing from stats
- `09010005-d36601` missing from stats
- `09010006-f43488` missing from stats
- `09010007-2a8be4` missing from stats
- `09010008-931106` missing from stats
- `10991290-4e6131` missing from stats
- `1996-electronic-commerce-06b0b5` missing from stats
- `1998-software-ag-insurance-74c710` missing from stats
- `applied-materials-ramp-interview-for-max-fd966d` stats=33 live=0
- `dct-access-pc-deals-2002-2003` stats=122 live=249

### A7 — record terminators differ across files (csv.writer default CRLF vs LF)

- `_collection_stats.csv` CRLF
- `_known_entities.csv` CRLF
- `_known_technologies.csv` CRLF
- `_master_codes.csv` CRLF
- `_master_entities.csv` CRLF
- `_master_entity_field_conflicts.csv` CRLF
- `_master_entity_studies.csv` CRLF
- `_master_observations.csv` LF
- `_master_player_rebuttals.csv` LF
- `_master_prescience_scores.csv` CRLF
- `_master_prescience_short_horizon.csv` CRLF
- `_master_quotations_prescience.csv` LF

### C14 — successor is free text, not an entity_id (cannot be joined)

- `Spiceworks Ziff Davis` 10 rows
- `Oracle Corporation (2010)` 6 rows
- `Compaq (1998); HP (2002)` 5 rows
- `IBM (ongoing)` 5 rows
- `WorldCom / Verizon Business` 5 rows
- `Microsoft` 4 rows
- `IBM` 4 rows
- `Aberdeen (Harte-Hanks; divested 2019)` 3 rows
- `Acquired by Wang Software pre-1997` 3 rows
- `Aberdeen Group (acquired by Harte-Hanks 2006)` 3 rows
- `Unisys (1986)` 3 rows
- `DXC Technology` 3 rows

### C14b — successor sentinel spellings (normalisation candidates)

- `[DEFERRED]` 281 rows
- `unknown` 190 rows
- `[none]` 51 rows
- `N/A` 13 rows
- `n/a` 6 rows
- `Unknown` 2 rows

### C15 — methodology_code values not present in _master_codes.code_id

- `broadcast-archive` 30 obs
- `market-segmentation` 2 obs

### D1 — studies with zero observations

- `applied-materials-ramp-interview-for-max-fd966d` market-study
- `2026-kastner-prescience-methodology-demo-v2-0cdf49` topic-analysis

### D2 — entities referenced by no study or observation

- `16pf-assessment` 
- `1click-charge` 
- `24-7-media` 
- `247-media` 
- `2wire` 
- `3com-corp` 
- `3m-health-information` 
- `7software` 
- `DOUG-MACINTYRE` 
- `DUN-BRADSTREET-CORP` 
- `ENT-ABD-001` 
- `ENT-ATTACHMATE` 

### D3 — technologies referenced by no study or observation

- `100base-t` 
- `10gbe` 
- `17-inch-lcd` 
- `32-bit-architecture` 
- `32-bit-computing-architecture` 
- `32-bit-x86` 
- `3com-netbuilder` 
- `3d-tri-gate` 
- `3d-xpoint-optane` 
- `3g-networks` 
- `3gio-pcie` 
- `64-bit-computing-architecture` 

### E12 — source_pass × scorer_version combinations (label drift inventory)

- `pass_c_sonar_v1|v6` 8641 rows
- `pass_c_sonar_v1|v7` 4766 rows
- `pass_c_sonar_v1|pass_c_sonar_v6` 4302 rows
- `pass_c_cloud|pass_c_cloud_v1` 4070 rows
- `pass_c_sonar_v1_parse_fail|pass_c_sonar_v6` 52 rows
- `pass_c_cloud_parse_fail|pass_c_cloud_v1` 12 rows
- `pass_c_prefilter_v1|pass_c_sonar_v6` 4 rows
- `pass_c_prefilter_v1|v6` 4 rows
- `pass_c_prefilter_v1|v7` 3 rows

### E13 — observation_type vocabulary: 577 distinct; values used ≤2 times

- `strategic-analogy` 1 obs
- `resource-commitment` 1 obs
- `evangelization-target` 1 obs
- `storage-buying-framework` 1 obs
- `market-building-channels` 1 obs
- `workshop-deliverable` 1 obs
- `competitive-threat` 1 obs
- `category-definition` 1 obs
- `category-creation-strategy` 1 obs
- `content-placement-model` 1 obs
- `tier-recommendation` 1 obs
- `measurement-framework` 1 obs

### E17 — methodology lists using ',' without space (format drift)

- `market-tracking,expert-opinion,price-tracking` 22 studies
- `industry-analysis,market-overview` 6 studies
- `industry-analysis,expert-opinion` 6 studies
- `market-tracking,industry-analysis,expert-opinion` 5 studies
- `vendor-briefing,product-evaluation,user-interviews` 4 studies
- `industry-analysis,competitive-profiling,field-research` 4 studies
- `archive-mining,longitudinal-single-entity,prediction-vs-outcome-scorecard,thematic-thread-decomposition,wiki-driven-replication` 3 studies
- `industry-analysis,competitive-profiling,expert-opinion` 3 studies
- `industry-analysis,expert-opinion,competitive-profiling` 3 studies
- `document-review,consulting-engagement` 2 studies
- `primary-research,industry-analysis` 2 studies
- `industry-analysis,market-tracking,competitive-profiling` 2 studies

### G1b — G1 divergence pattern tally

- `authored=high ruleA=medium` 18 studies
- `authored=not-applicable ruleA=low` 17 studies
- `authored=high ruleA=low` 15 studies
- `authored=medium ruleA=low` 10 studies
- `authored=medium ruleA=high` 5 studies
- `authored=low ruleA=medium` 3 studies
- `authored=not-applicable ruleA=high` 2 studies
- `authored=medium ruleA=not-applicable` 1 studies
- `authored=not-applicable ruleA=medium` 1 studies

### G2b — shared ids whose field values differ between cache and master

- `gartner-group` entity_type
- `gartner-group` sector
- `gartner-group` status
- `gartner-group` successor
- `gartner-group` notes
- `forrester` successor
- `forrester` notes
- `peter-kastner` entity_type
- `peter-kastner` sector
- `peter-kastner` status
- `peter-kastner` successor
- `peter-kastner` years_active

### G3b — shared ids whose field values differ between cache and master

- `rdbms` tech_name
- `rdbms` category
- `rdbms` vendor
- `rdbms` era
- `rdbms` lifecycle_at_study
- `rdbms` lifecycle_current
- `rdbms` notes
- `db2` tech_name
- `db2` category
- `db2` vendor
- `db2` era
- `db2` lifecycle_at_study

### G6 — conflict rows whose id is neither an entity nor a tech

- `ABERDEEN-GROUP` notes
- `DEC` sector
- `DEC` status
- `DEC` successor
- `DEC` notes
- `ENT-S1-001` entity_type
- `ENT-S1-001` sector
- `ENT-S1-001` status
- `ENT-S1-001` years_active
- `ENT-S1-001` notes
- `ENT-S1-005` entity_type
- `ENT-S1-005` sector

### H1 — entity_name values colliding after normalisation (alias-map candidates; KEEP_SEPARATE flags apply)

- `aberdeen` ENT-ABD-001 | ENT-BO-013 | ENT-DOT-001 | ENT-DR-004 | ENT-DYF-002 | ENT-DYS-015 | ENT-EC-001 | ENT-HP-007 | ENT-I2O-008 | ENT-INS-003 | ENT-IRP-001 | ENT-KD1-002 | ENT-KOD-009 | ENT-LAP-003 | ENT-LUC-005 | ENT-MC-003 | ENT-OBJ-003 | ENT-PS-013 | ENT-SB-009 | ENT-SGI-007 | ENT-XED-004 | e1-02 | e4-04 | e5-04 | e89-02 | e90-02 | e91-02 | enc-02 | ent-aberdeen | ent-irp-002
- `microsoft` ENT-BO-003 | ENT-DOT-003 | ENT-HP-006 | ENT-I2O-005 | ENT-KOD-005 | ENT-LAP-002 | ENT-MICROSOFT | ENT-MSFT-001 | ENT-NOV-002 | ENT-SB-008 | e3-03 | e91-04 | microsoft | microsoft-corp | microsoft-corporation
- `ibm` ENT-BO-009 | ENT-IBM | ENT-IBM-001 | ENT-IBM-002 | ENT-MC-002 | ENT-NOV-004 | ENT-O2-003 | e2-04 | e3-05 | e4-01 | e5-01 | e89-03 | e91-03 | enc-03 | ibm-corp | ibm-corporation | ibm-linux
- `hewlettpackard` ENT-DYS-005 | ENT-HP-001 | ENT-I2O-004 | ENT-NOV-009 | ENT-PS-005 | e2-01 | e3-01 | e89-04 | e91-18 | enc-04 | hewlett-packard-co | hewlett-packard-company | hp-hewlett-packard | ent-hp
- `oracle` ENT-BO-004 | ENT-IRP-004 | ENT-NOV-006 | ENT-ORA-001 | ENT-ORACLE | ENT-ORACLE-DB | ENT-ORACLE-DB4 | ENT-PS-015 | ENT-SB-002 | e90-05 | oracle-corp | oracle-corporation | oracle
- `digitalequipmentdec` ENT-S2-001 | ENT-S4-001 | ENT-SGI-004 | dec-corporation | digital-equipment | digital-equipment-corp | digital-equipment-corporation
- `compaqcomputer` ENT-HP-002 | ENT-I2O-003 | ENT-SB-007 | ENT-SGI-003 | compaq | compaq-computer | compaq-computer-corporation | e3-02
- `transactionprocessingperformancecounciltpc` tpc | tpc-council | tpc-org | transaction-processing-council | transaction-processing-performance-council
- `informix` ENT-INFMX | ENT-INFORMIX | ENT-O2-002 | ENT-PS-003 | informix-corp | informix-corporation
- `computersciencescsc` computer-science-corporation | computer-sciences-corp | computer-sciences-corporation
- `novell` ENT-HP-010 | ENT-I2O-006 | ENT-NOV-001 | ENT-NOVELL | e91-05 | novell | novell-inc
- `computerassociatesinternationalca` computer-associates | computer-associates-ca | computer-associates-international

### H2 — tech_name values colliding after normalisation (alias-map candidates; KEEP_SEPARATE flags apply)

- `computertelephonyintegrationcti` TECH-CTI-001 | TECH-OBJ-006 | TECH-SB-007 | computer-telephony-integration | cti | cti-computer-telephony-integration | cti-framework | tech-cti
- `enterpriseapplicationintegrationeai` eai | eai-general | eai-technology | enterprise-application-integration | enterprise-application-integration-eai
- `corbacommonobjectrequestbrokerarchitecture` TECH-DOT-002 | TECH-IRP-005 | corba | corba-common-object-request-broker-architecture | corba-general
- `salesforceautomationsfa` TECH-SB-005 | sales-force-automation | sfa | sfa-application | sfa-sales-force-automation | tech-sfa
- `customerinteractionsoftwarecis` cis | cis-customer-interaction-software | cis-platform | customer-interaction-software | tech-cis
- `windows2000datacenterserver` windows-2000-datacenter | windows-2000-datacenter-server | windows-datacenter-2000
- `relationalolaprolap` TECH-BO-009 | TECH-MC-003 | TECH-ROLAP | rdbms-olap | relational-olap | rolap
- `microsoftexchangeserver` TECH-EXCHANGE | TECH-S3-011 | exchange-server | microsoft-exchange | t3-04
- `teradatadatawarehouse` teradata-data-warehouse | teradata-dw | teradata-warehouse | teradata-dbms
- `acceleratedsapasap` acceleratedsap | acceleratedsap-asap | sap-acceleratedsap | sap-asap
- `objectorientedtechnologyoot` TECH-IMI-002 | TECH-IRP-001 | oot | oot-object-oriented-technology
- `clientserverarchitecture` TECH-IMI-004 | TECH-INS-004 | t90-05 | t91-08 | tech-client-server
