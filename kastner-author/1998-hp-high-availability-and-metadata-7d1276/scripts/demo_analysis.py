#!/usr/bin/env python3
"""
Archival Ingest Skill v13 - Validation and Demo Analysis Script

Study: Aberdeen Group Flash Report: High Availability Marketing Messages (1998)
Study ID: 1998-hp-high-availability-and-metadata-7d1276

This script validates the output package structure and data integrity,
then performs basic exploratory analysis on the extracted observations.
"""

import csv
import json
import os
import sys
from collections import Counter
from pathlib import Path

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
STUDY_ID = "1998-hp-high-availability-and-metadata-7d1276"
BASE_DIR = Path(__file__).resolve().parent.parent

EXPECTED_FILES = [
    "data/studies.csv",
    "data/entities.csv",
    "data/technologies.csv",
    "data/observations.csv",
    "data/codes.csv",
    "datapackage.json",
    "schema/schema_org.json",
    "source/original_text.md",
    "scripts/demo_analysis.py",
    "README.md",
]

EXPECTED_MIN_ROWS = {
    "data/studies.csv": 1,
    "data/entities.csv": 5,
    "data/technologies.csv": 5,
    "data/observations.csv": 15,
    "data/codes.csv": 5,
}

# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def load_csv(filepath):
    """Load a CSV file and return a list of dicts."""
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def print_section(title):
    """Print a formatted section header."""
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


def print_pass(msg):
    print(f"  [PASS] {msg}")


def print_fail(msg):
    print(f"  [FAIL] {msg}")


def print_info(msg):
    print(f"  [INFO] {msg}")


# ---------------------------------------------------------------------------
# Validation checks
# ---------------------------------------------------------------------------

def validate_file_existence():
    """Check that all expected files exist."""
    print_section("File Existence Check")
    all_ok = True
    for relpath in EXPECTED_FILES:
        full = BASE_DIR / relpath
        if full.exists():
            print_pass(f"{relpath}")
        else:
            print_fail(f"{relpath} -- MISSING")
            all_ok = False
    return all_ok


def validate_csv_row_counts():
    """Check minimum row counts for CSV files."""
    print_section("CSV Row Count Validation")
    all_ok = True
    for relpath, min_rows in EXPECTED_MIN_ROWS.items():
        full = BASE_DIR / relpath
        if not full.exists():
            print_fail(f"{relpath} -- file missing, cannot check row count")
            all_ok = False
            continue
        rows = load_csv(full)
        count = len(rows)
        if count >= min_rows:
            print_pass(f"{relpath}: {count} rows (min {min_rows})")
        else:
            print_fail(f"{relpath}: {count} rows (expected >= {min_rows})")
            all_ok = False
    return all_ok


def validate_study_id_consistency():
    """Check that study_id is consistent across all CSV files."""
    print_section("Study ID Consistency Check")
    all_ok = True
    csv_files_with_study_id = [
        "data/studies.csv",
        "data/entities.csv",
        "data/technologies.csv",
        "data/observations.csv",
    ]
    for relpath in csv_files_with_study_id:
        full = BASE_DIR / relpath
        if not full.exists():
            print_fail(f"{relpath} -- file missing")
            all_ok = False
            continue
        rows = load_csv(full)
        bad_ids = [r.get("study_id", "") for r in rows if r.get("study_id", "") != STUDY_ID]
        if not bad_ids:
            print_pass(f"{relpath}: all rows have correct study_id")
        else:
            print_fail(f"{relpath}: {len(bad_ids)} rows with incorrect study_id")
            all_ok = False
    return all_ok


def validate_primary_keys():
    """Check that primary keys are unique within each table."""
    print_section("Primary Key Uniqueness Check")
    pk_map = {
        "data/studies.csv": "study_id",
        "data/entities.csv": "entity_id",
        "data/technologies.csv": "tech_id",
        "data/observations.csv": "obs_id",
        "data/codes.csv": "code_id",
    }
    all_ok = True
    for relpath, pk_field in pk_map.items():
        full = BASE_DIR / relpath
        if not full.exists():
            print_fail(f"{relpath} -- file missing")
            all_ok = False
            continue
        rows = load_csv(full)
        keys = [r.get(pk_field, "") for r in rows]
        dupes = [k for k, v in Counter(keys).items() if v > 1]
        if not dupes:
            print_pass(f"{relpath}: {pk_field} values are unique ({len(keys)} keys)")
        else:
            print_fail(f"{relpath}: duplicate {pk_field} values: {dupes}")
            all_ok = False
    return all_ok


def validate_foreign_keys():
    """Check that foreign keys in observations reference valid entities/technologies."""
    print_section("Foreign Key Reference Check")
    all_ok = True

    entities_file = BASE_DIR / "data/entities.csv"
    techs_file = BASE_DIR / "data/technologies.csv"
    obs_file = BASE_DIR / "data/observations.csv"

    if not all(f.exists() for f in [entities_file, techs_file, obs_file]):
        print_fail("Cannot check foreign keys -- one or more files missing")
        return False

    entity_ids = {r["entity_id"] for r in load_csv(entities_file)}
    tech_ids = {r["tech_id"] for r in load_csv(techs_file)}
    observations = load_csv(obs_file)

    bad_entity_refs = []
    bad_tech_refs = []
    for obs in observations:
        eid = obs.get("entity_id", "").strip()
        tid = obs.get("tech_id", "").strip()
        if eid and eid not in entity_ids:
            bad_entity_refs.append((obs["obs_id"], eid))
        if tid and tid not in tech_ids:
            bad_tech_refs.append((obs["obs_id"], tid))

    if not bad_entity_refs:
        print_pass(f"All entity_id references in observations are valid")
    else:
        print_fail(f"Invalid entity_id references: {bad_entity_refs}")
        all_ok = False

    if not bad_tech_refs:
        print_pass(f"All tech_id references in observations are valid")
    else:
        print_fail(f"Invalid tech_id references: {bad_tech_refs}")
        all_ok = False

    return all_ok


def validate_json_files():
    """Check that JSON files are valid."""
    print_section("JSON Validity Check")
    json_files = ["datapackage.json", "schema/schema_org.json"]
    all_ok = True
    for relpath in json_files:
        full = BASE_DIR / relpath
        if not full.exists():
            print_fail(f"{relpath} -- file missing")
            all_ok = False
            continue
        try:
            with open(full, encoding="utf-8") as f:
                data = json.load(f)
            print_pass(f"{relpath}: valid JSON ({len(data)} top-level keys)")
        except json.JSONDecodeError as e:
            print_fail(f"{relpath}: invalid JSON -- {e}")
            all_ok = False
    return all_ok


# ---------------------------------------------------------------------------
# Analysis
# ---------------------------------------------------------------------------

def analyze_observations():
    """Perform basic analysis on the observations table."""
    print_section("Observation Analysis")

    obs_file = BASE_DIR / "data/observations.csv"
    if not obs_file.exists():
        print_fail("observations.csv missing -- cannot analyze")
        return

    observations = load_csv(obs_file)
    total = len(observations)
    print_info(f"Total observations: {total}")

    # By observation type
    type_counts = Counter(r["observation_type"] for r in observations)
    print_info("Observations by type:")
    for obs_type, count in sorted(type_counts.items(), key=lambda x: -x[1]):
        print(f"    {obs_type:30s}  {count}")

    # By methodology
    method_counts = Counter(r["methodology_code"] for r in observations)
    print_info("Observations by methodology:")
    for method, count in sorted(method_counts.items(), key=lambda x: -x[1]):
        print(f"    {method:30s}  {count}")

    # By confidence
    conf_counts = Counter(r["confidence"] for r in observations)
    print_info("Observations by confidence level:")
    for conf, count in sorted(conf_counts.items(), key=lambda x: -x[1]):
        print(f"    {conf:30s}  {count}")

    # Entities most referenced
    entity_counts = Counter(r["entity_id"] for r in observations if r["entity_id"].strip())
    print_info("Most referenced entities:")
    for eid, count in entity_counts.most_common(5):
        print(f"    {eid:30s}  {count}")

    # Predictions vs outcomes
    predictions = [r for r in observations if r["observation_type"] == "viability-prediction"]
    outcomes = [r for r in observations if r["observation_type"] == "actual-outcome"]
    print_info(f"Viability predictions: {len(predictions)}")
    print_info(f"Actual outcomes recorded: {len(outcomes)}")


def analyze_entities():
    """Summarize entity status distribution."""
    print_section("Entity Status Summary")

    ent_file = BASE_DIR / "data/entities.csv"
    if not ent_file.exists():
        print_fail("entities.csv missing -- cannot analyze")
        return

    entities = load_csv(ent_file)
    print_info(f"Total entities: {len(entities)}")

    status_counts = Counter(r["status"] for r in entities)
    print_info("Entities by status:")
    for status, count in sorted(status_counts.items(), key=lambda x: -x[1]):
        print(f"    {status:30s}  {count}")

    type_counts = Counter(r["entity_type"] for r in entities)
    print_info("Entities by type:")
    for etype, count in sorted(type_counts.items(), key=lambda x: -x[1]):
        print(f"    {etype:30s}  {count}")


def analyze_technologies():
    """Summarize technology lifecycle transitions."""
    print_section("Technology Lifecycle Transitions")

    tech_file = BASE_DIR / "data/technologies.csv"
    if not tech_file.exists():
        print_fail("technologies.csv missing -- cannot analyze")
        return

    technologies = load_csv(tech_file)
    print_info(f"Total technologies: {len(technologies)}")
    print_info("Lifecycle transitions (at study -> current):")
    for tech in technologies:
        at_study = tech["lifecycle_at_study"]
        current = tech["lifecycle_current"]
        arrow = "->" if at_study != current else "=="
        print(f"    {tech['tech_name']:35s}  {at_study:20s} {arrow} {current}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print(f"\nArchival Ingest Skill v13 - Validation & Analysis")
    print(f"Study: {STUDY_ID}")
    print(f"Base directory: {BASE_DIR}")

    results = []
    results.append(validate_file_existence())
    results.append(validate_csv_row_counts())
    results.append(validate_study_id_consistency())
    results.append(validate_primary_keys())
    results.append(validate_foreign_keys())
    results.append(validate_json_files())

    analyze_observations()
    analyze_entities()
    analyze_technologies()

    print_section("SUMMARY")
    passed = sum(results)
    total = len(results)
    if all(results):
        print(f"\n  All {total} validation checks PASSED.\n")
        return 0
    else:
        print(f"\n  {passed}/{total} validation checks passed. "
              f"{total - passed} FAILED.\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
