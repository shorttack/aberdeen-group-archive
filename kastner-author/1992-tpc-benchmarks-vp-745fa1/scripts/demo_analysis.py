#!/usr/bin/env python3
"""
Demo analysis and validation script for the 1992-tpc-benchmarks-vp-745fa1 data package.

This script:
1. Validates all CSV files can be loaded and have expected columns
2. Checks row counts against expected values
3. Validates referential integrity (foreign keys)
4. Validates observation_type values against canonical codes
5. Prints summary statistics and key findings
6. Demonstrates basic data analysis using only stdlib (csv module)

Usage:
    python3 scripts/demo_analysis.py

Run from the package root directory:
    cd /path/to/1992-tpc-benchmarks-vp-745fa1
    python3 scripts/demo_analysis.py
"""

import csv
import json
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

PACKAGE_ROOT = Path(__file__).parent.parent
STUDY_ID = "1992-tpc-benchmarks-vp-745fa1"

EXPECTED_COLUMNS = {
    "studies": [
        "study_id", "title", "author", "date", "type", "subject_domain",
        "methodology", "source_file", "abstract", "license",
        "importance", "importance_rationale",
        "relevance", "relevance_rationale",
        "prescience", "prescience_rationale",
    ],
    "entities": [
        "entity_id", "entity_name", "entity_type", "sector", "status",
        "successor", "years_active", "study_id", "notes",
    ],
    "technologies": [
        "tech_id", "tech_name", "category", "vendor", "era",
        "lifecycle_at_study", "lifecycle_current", "study_id", "notes",
    ],
    "observations": [
        "obs_id", "study_id", "entity_id", "tech_id", "observation_type",
        "year_observed", "metric_name", "metric_value", "confidence",
        "methodology_code", "source_page", "notes",
    ],
    "codes": [
        "code_id", "code_type", "label", "definition",
    ],
}

EXPECTED_ROW_COUNTS = {
    "studies": 1,
    "entities": 11,
    "technologies": 16,
    "observations": 40,
    "codes": 15,
}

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

CANONICAL_CONFIDENCE_LEVELS = {"high", "medium", "low"}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def load_csv(name):
    """Load a CSV file from data/ and return list of dicts."""
    path = PACKAGE_ROOT / "data" / f"{name}.csv"
    if not path.exists():
        print(f"  ERROR: {path} not found")
        return None
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_json(rel_path):
    """Load a JSON file relative to package root."""
    path = PACKAGE_ROOT / rel_path
    if not path.exists():
        print(f"  ERROR: {path} not found")
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def check(condition, message, *, fatal=False):
    """Print PASS or FAIL for a check."""
    status = "PASS" if condition else "FAIL"
    print(f"  [{status}] {message}")
    if not condition and fatal:
        print("       Fatal error — aborting.")
        sys.exit(1)
    return condition


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

def validate_schema(tables):
    """Validate column headers match expected schema."""
    print("\n=== Schema Validation ===")
    all_ok = True
    for name, rows in tables.items():
        if rows is None:
            check(False, f"{name}.csv: file missing")
            all_ok = False
            continue
        if not rows:
            check(False, f"{name}.csv: empty file")
            all_ok = False
            continue
        actual_cols = list(rows[0].keys())
        expected_cols = EXPECTED_COLUMNS[name]
        missing = [c for c in expected_cols if c not in actual_cols]
        extra = [c for c in actual_cols if c not in expected_cols]
        if not missing and not extra:
            check(True, f"{name}.csv: all {len(expected_cols)} expected columns present")
        else:
            if missing:
                check(False, f"{name}.csv: missing columns: {missing}")
                all_ok = False
            if extra:
                # Extra columns are allowed but warn
                print(f"  [WARN] {name}.csv: extra columns (not in spec): {extra}")
    return all_ok


def validate_row_counts(tables):
    """Validate row counts match expected values."""
    print("\n=== Row Count Validation ===")
    all_ok = True
    for name, expected in EXPECTED_ROW_COUNTS.items():
        rows = tables.get(name)
        if rows is None:
            all_ok = False
            continue
        actual = len(rows)
        ok = check(
            actual == expected,
            f"{name}.csv: {actual} rows (expected {expected})"
        )
        if not ok:
            all_ok = False
    return all_ok


def validate_referential_integrity(tables):
    """Check foreign key relationships."""
    print("\n=== Referential Integrity ===")
    all_ok = True

    studies = tables.get("studies") or []
    entities = tables.get("entities") or []
    technologies = tables.get("technologies") or []
    observations = tables.get("observations") or []

    study_ids = {r["study_id"] for r in studies}
    entity_ids = {r["entity_id"] for r in entities} | {""}
    tech_ids = {r["tech_id"] for r in technologies} | {""}

    # Check all entities reference valid study
    bad_entity_studies = [
        r["entity_id"] for r in entities
        if r.get("study_id") not in study_ids
    ]
    ok = check(
        not bad_entity_studies,
        f"entities.csv: all study_id refs valid"
        + (f" (bad: {bad_entity_studies})" if bad_entity_studies else "")
    )
    if not ok:
        all_ok = False

    # Check all technologies reference valid study
    bad_tech_studies = [
        r["tech_id"] for r in technologies
        if r.get("study_id") not in study_ids
    ]
    ok = check(
        not bad_tech_studies,
        f"technologies.csv: all study_id refs valid"
        + (f" (bad: {bad_tech_studies})" if bad_tech_studies else "")
    )
    if not ok:
        all_ok = False

    # Check observations reference valid study, entity, tech
    bad_obs_study = [r["obs_id"] for r in observations if r.get("study_id") not in study_ids]
    bad_obs_entity = [r["obs_id"] for r in observations if r.get("entity_id") not in entity_ids]
    bad_obs_tech = [r["obs_id"] for r in observations if r.get("tech_id") not in tech_ids]

    check(not bad_obs_study, f"observations.csv: all study_id refs valid"
          + (f" (bad: {bad_obs_study[:5]})" if bad_obs_study else ""))
    check(not bad_obs_entity, f"observations.csv: all entity_id refs valid (empty allowed)"
          + (f" (bad: {bad_obs_entity[:5]})" if bad_obs_entity else ""))
    check(not bad_obs_tech, f"observations.csv: all tech_id refs valid (empty allowed)"
          + (f" (bad: {bad_obs_tech[:5]})" if bad_obs_tech else ""))

    for bad in [bad_obs_study, bad_obs_entity, bad_obs_tech]:
        if bad:
            all_ok = False

    return all_ok


def validate_controlled_vocabulary(tables):
    """Check that observation_type and confidence use only canonical values."""
    print("\n=== Controlled Vocabulary Validation ===")
    all_ok = True

    observations = tables.get("observations") or []

    bad_obs_types = [
        r["obs_id"] for r in observations
        if r.get("observation_type") not in CANONICAL_OBSERVATION_TYPES
    ]
    ok = check(
        not bad_obs_types,
        f"observations.csv: all observation_type values canonical"
        + (f" (bad: {bad_obs_types[:5]})" if bad_obs_types else "")
    )
    if not ok:
        all_ok = False

    bad_confidence = [
        r["obs_id"] for r in observations
        if r.get("confidence") not in CANONICAL_CONFIDENCE_LEVELS
    ]
    ok = check(
        not bad_confidence,
        f"observations.csv: all confidence values canonical"
        + (f" (bad: {bad_confidence[:5]})" if bad_confidence else "")
    )
    if not ok:
        all_ok = False

    return all_ok


def validate_json_files():
    """Check that JSON files exist and are valid JSON."""
    print("\n=== JSON File Validation ===")
    all_ok = True

    for rel_path in ["datapackage.json", "schema/schema_org.json"]:
        data = load_json(rel_path)
        ok = check(data is not None, f"{rel_path}: valid JSON")
        if ok:
            if rel_path == "datapackage.json":
                has_name = "name" in data
                has_resources = "resources" in data and len(data["resources"]) == 5
                check(has_name, "datapackage.json: has 'name' field")
                check(has_resources, "datapackage.json: has 5 resources")
            elif rel_path == "schema/schema_org.json":
                has_context = "@context" in data
                has_type = "@type" in data
                check(has_context, "schema_org.json: has @context")
                check(has_type, "schema_org.json: has @type")
        else:
            all_ok = False

    return all_ok


def validate_source_file():
    """Check that source/original_text.md exists."""
    print("\n=== Source File Validation ===")
    path = PACKAGE_ROOT / "source" / "original_text.md"
    ok = check(path.exists(), "source/original_text.md: exists")
    if ok:
        size = path.stat().st_size
        check(size > 1000, f"source/original_text.md: non-trivial size ({size} bytes)")
    return ok


# ---------------------------------------------------------------------------
# Analysis / Summary
# ---------------------------------------------------------------------------

def print_summary_statistics(tables):
    """Print summary statistics and key findings."""
    print("\n=== Summary Statistics ===")

    studies = tables.get("studies") or []
    entities = tables.get("entities") or []
    technologies = tables.get("technologies") or []
    observations = tables.get("observations") or []

    if studies:
        s = studies[0]
        print(f"\nStudy: {s.get('title', 'N/A')}")
        print(f"  Author : {s.get('author', 'N/A')}")
        print(f"  Date   : {s.get('date', 'N/A')}")
        print(f"  Ratings: Importance={s.get('importance','?')} | "
              f"Relevance={s.get('relevance','?')} | "
              f"Prescience={s.get('prescience','?')}")

    print(f"\nRecord counts:")
    print(f"  Entities     : {len(entities)}")
    print(f"  Technologies : {len(technologies)}")
    print(f"  Observations : {len(observations)}")

    if observations:
        obs_type_counts = Counter(r.get("observation_type") for r in observations)
        print(f"\nObservations by type:")
        for obs_type, count in sorted(obs_type_counts.items()):
            print(f"  {obs_type:<30} {count:>3}")

        confidence_counts = Counter(r.get("confidence") for r in observations)
        print(f"\nObservations by confidence:")
        for level, count in sorted(confidence_counts.items()):
            print(f"  {level:<10} {count:>3}")

    if technologies:
        lifecycle_counts = Counter(r.get("lifecycle_current") for r in technologies)
        print(f"\nTechnology current lifecycle status:")
        for status, count in sorted(lifecycle_counts.items()):
            print(f"  {status:<20} {count:>3}")

    if entities:
        entity_status = Counter(r.get("status") for r in entities)
        print(f"\nEntity current status:")
        for status, count in sorted(entity_status.items()):
            print(f"  {status:<25} {count:>3}")

    # Key benchmark data points
    print(f"\nKey benchmark data points from observations:")
    benchmark_obs = [r for r in observations if r.get("observation_type") == "benchmark-result"]
    for obs in benchmark_obs[:8]:
        entity_note = f"[{obs.get('entity_id', '')}]" if obs.get("entity_id") else ""
        print(f"  {obs.get('obs_id')}: {obs.get('metric_name')} = {obs.get('metric_value')} {entity_note}")


def print_predictions_summary(tables):
    """Print all viability predictions for prescience assessment."""
    print("\n=== Viability Predictions (for Prescience Review) ===")
    observations = tables.get("observations") or []
    predictions = [r for r in observations if r.get("observation_type") == "viability-prediction"]
    for p in predictions:
        print(f"\n  {p.get('obs_id')} ({p.get('year_observed')}): {p.get('metric_name')}")
        print(f"    Value: {p.get('metric_value')}")
        print(f"    Note : {p.get('notes', '')[:100]}...")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print("=" * 60)
    print(f"Data Package Validation: {STUDY_ID}")
    print("=" * 60)

    # Load all tables
    print("\n--- Loading CSV files ---")
    tables = {}
    for name in EXPECTED_COLUMNS:
        rows = load_csv(name)
        tables[name] = rows
        status = f"{len(rows)} rows" if rows is not None else "MISSING"
        print(f"  {name}.csv: {status}")

    # Run validations
    results = [
        validate_schema(tables),
        validate_row_counts(tables),
        validate_referential_integrity(tables),
        validate_controlled_vocabulary(tables),
        validate_json_files(),
        validate_source_file(),
    ]

    # Summary statistics
    print_summary_statistics(tables)
    print_predictions_summary(tables)

    # Final result
    all_passed = all(results)
    print("\n" + "=" * 60)
    if all_passed:
        print("RESULT: ALL VALIDATIONS PASSED")
    else:
        print("RESULT: SOME VALIDATIONS FAILED — review output above")
    print("=" * 60)

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
