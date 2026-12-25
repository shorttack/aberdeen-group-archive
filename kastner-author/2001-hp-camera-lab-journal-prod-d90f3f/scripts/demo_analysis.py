#!/usr/bin/env python3
"""
demo_analysis.py — Validation and demonstration analysis script
for study: 2001-hp-camera-lab-journal-prod-d90f3f

Archival Ingest Skill v13

Usage:
    python scripts/demo_analysis.py

Validates all CSV files against expected schema and prints summary statistics.
"""

import csv
import json
import os
import sys
from pathlib import Path
from collections import Counter

# Resolve package root (one level up from scripts/)
PACKAGE_ROOT = Path(__file__).resolve().parent.parent

EXPECTED_FILES = [
    "data/studies.csv",
    "data/entities.csv",
    "data/technologies.csv",
    "data/observations.csv",
    "data/codes.csv",
    "datapackage.json",
    "schema/schema_org.json",
    "README.md",
    "scripts/demo_analysis.py",
    "source/original_text.md",
]

CANONICAL_OBSERVATION_TYPES = {
    "strategy-classification",
    "viability-prediction",
    "actual-outcome",
    "technology-assessment",
    "benchmark-result",
    "framework-factor",
    "market-data",
    "expert-opinion",
}

STUDIES_COLUMNS = [
    "study_id", "title", "author", "date", "type", "subject_domain",
    "methodology", "source_file", "abstract", "license", "importance",
    "importance_rationale", "relevance", "relevance_rationale",
    "prescience", "prescience_rationale",
]

ENTITIES_COLUMNS = [
    "entity_id", "entity_name", "entity_type", "sector", "status",
    "successor", "years_active", "study_id", "notes",
]

TECHNOLOGIES_COLUMNS = [
    "tech_id", "tech_name", "category", "vendor", "era",
    "lifecycle_at_study", "lifecycle_current", "study_id", "notes",
]

OBSERVATIONS_COLUMNS = [
    "obs_id", "study_id", "entity_id", "tech_id", "observation_type",
    "year_observed", "metric_name", "metric_value", "confidence",
    "methodology_code", "source_page", "notes",
]

CODES_COLUMNS = ["code_id", "code_type", "label", "definition"]


def load_csv(relative_path):
    """Load a CSV file and return list of dicts."""
    full_path = PACKAGE_ROOT / relative_path
    with open(full_path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_json(relative_path):
    """Load a JSON file and return parsed object."""
    full_path = PACKAGE_ROOT / relative_path
    with open(full_path, encoding="utf-8") as f:
        return json.load(f)


def check_file_exists(relative_path):
    """Return True if file exists at the given relative path."""
    return (PACKAGE_ROOT / relative_path).exists()


def validate_columns(rows, expected_columns, table_name):
    """Validate that a CSV has the expected columns."""
    errors = []
    if not rows:
        errors.append(f"{table_name}: empty (no rows found)")
        return errors
    actual_columns = list(rows[0].keys())
    for col in expected_columns:
        if col not in actual_columns:
            errors.append(f"{table_name}: missing column '{col}'")
    extra = [c for c in actual_columns if c not in expected_columns]
    if extra:
        errors.append(f"{table_name}: unexpected extra columns: {extra}")
    return errors


def validate_observation_types(observations):
    """Check all observation_type values are canonical."""
    errors = []
    for row in observations:
        ot = row.get("observation_type", "")
        if ot not in CANONICAL_OBSERVATION_TYPES:
            errors.append(
                f"observations: invalid observation_type '{ot}' in {row.get('obs_id', '?')}"
            )
    return errors


def validate_foreign_keys(observations, entities, technologies, studies):
    """Basic foreign key checks."""
    errors = []
    study_ids = {r["study_id"] for r in studies}
    entity_ids = {r["entity_id"] for r in entities} | {""}
    tech_ids = {r["tech_id"] for r in technologies} | {""}

    for row in observations:
        if row["study_id"] not in study_ids:
            errors.append(
                f"observations: {row['obs_id']} references unknown study_id '{row['study_id']}'"
            )
        if row["entity_id"] not in entity_ids:
            errors.append(
                f"observations: {row['obs_id']} references unknown entity_id '{row['entity_id']}'"
            )
        if row["tech_id"] not in tech_ids:
            errors.append(
                f"observations: {row['obs_id']} references unknown tech_id '{row['tech_id']}'"
            )
    return errors


def print_section(title):
    print()
    print("=" * 60)
    print(f"  {title}")
    print("=" * 60)


def main():
    all_errors = []
    all_warnings = []

    print_section("FILE PRESENCE CHECK")
    for rel_path in EXPECTED_FILES:
        exists = check_file_exists(rel_path)
        status = "OK" if exists else "MISSING"
        print(f"  [{status}]  {rel_path}")
        if not exists:
            all_errors.append(f"Missing file: {rel_path}")

    print_section("LOADING DATA FILES")
    try:
        studies = load_csv("data/studies.csv")
        print(f"  studies.csv:       {len(studies)} rows")
    except Exception as e:
        print(f"  studies.csv:       ERROR - {e}")
        studies = []
        all_errors.append(str(e))

    try:
        entities = load_csv("data/entities.csv")
        print(f"  entities.csv:      {len(entities)} rows")
    except Exception as e:
        print(f"  entities.csv:      ERROR - {e}")
        entities = []
        all_errors.append(str(e))

    try:
        technologies = load_csv("data/technologies.csv")
        print(f"  technologies.csv:  {len(technologies)} rows")
    except Exception as e:
        print(f"  technologies.csv:  ERROR - {e}")
        technologies = []
        all_errors.append(str(e))

    try:
        observations = load_csv("data/observations.csv")
        print(f"  observations.csv:  {len(observations)} rows")
    except Exception as e:
        print(f"  observations.csv:  ERROR - {e}")
        observations = []
        all_errors.append(str(e))

    try:
        codes = load_csv("data/codes.csv")
        print(f"  codes.csv:         {len(codes)} rows")
    except Exception as e:
        print(f"  codes.csv:         ERROR - {e}")
        codes = []
        all_errors.append(str(e))

    print_section("SCHEMA VALIDATION")

    for table_name, rows, expected_cols in [
        ("studies.csv", studies, STUDIES_COLUMNS),
        ("entities.csv", entities, ENTITIES_COLUMNS),
        ("technologies.csv", technologies, TECHNOLOGIES_COLUMNS),
        ("observations.csv", observations, OBSERVATIONS_COLUMNS),
        ("codes.csv", codes, CODES_COLUMNS),
    ]:
        errs = validate_columns(rows, expected_cols, table_name)
        if errs:
            for e in errs:
                print(f"  [FAIL] {e}")
                all_errors.append(e)
        else:
            print(f"  [OK]   {table_name} columns match expected schema")

    print_section("OBSERVATION TYPE VALIDATION")
    ot_errors = validate_observation_types(observations)
    if ot_errors:
        for e in ot_errors:
            print(f"  [FAIL] {e}")
            all_errors.append(e)
    else:
        print("  [OK]   All observation_type values are canonical")

    print_section("FOREIGN KEY VALIDATION")
    fk_errors = validate_foreign_keys(observations, entities, technologies, studies)
    if fk_errors:
        for e in fk_errors:
            print(f"  [FAIL] {e}")
            all_errors.append(e)
    else:
        print("  [OK]   All foreign key references valid")

    print_section("JSON FILE VALIDATION")
    for json_path in ["datapackage.json", "schema/schema_org.json"]:
        try:
            obj = load_json(json_path)
            print(f"  [OK]   {json_path} — valid JSON, top-level keys: {list(obj.keys())[:5]}")
        except Exception as e:
            msg = f"{json_path}: {e}"
            print(f"  [FAIL] {msg}")
            all_errors.append(msg)

    print_section("SUMMARY STATISTICS")

    if studies:
        s = studies[0]
        print(f"  Study ID:       {s.get('study_id', 'N/A')}")
        print(f"  Title:          {s.get('title', 'N/A')}")
        print(f"  Author:         {s.get('author', 'N/A')}")
        print(f"  Date:           {s.get('date', 'N/A')}")
        print(f"  Importance:     {s.get('importance', 'N/A')}")
        print(f"  Relevance:      {s.get('relevance', 'N/A')}")
        print(f"  Prescience:     {s.get('prescience', 'N/A')}")

    if observations:
        print()
        print("  Observation type breakdown:")
        type_counts = Counter(r["observation_type"] for r in observations)
        for ot, count in sorted(type_counts.items(), key=lambda x: -x[1]):
            print(f"    {ot:<30} {count}")

    if entities:
        print()
        print("  Entities:")
        for e in entities:
            print(f"    {e['entity_id']}: {e['entity_name']} — {e['status']}")

    if technologies:
        print()
        print("  Technologies:")
        for t in technologies:
            print(f"    {t['tech_id']}: {t['tech_name']} — current: {t['lifecycle_current']}")

    print_section("VALIDATION RESULT")
    if all_errors:
        print(f"  FAILED — {len(all_errors)} error(s):")
        for e in all_errors:
            print(f"    - {e}")
        sys.exit(1)
    else:
        print(f"  PASSED — All {len(EXPECTED_FILES)} files present, all schema checks passed.")
        print()


if __name__ == "__main__":
    main()
