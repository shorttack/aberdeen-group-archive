#!/usr/bin/env python3
"""
demo_analysis.py
Validation and summary analysis for the Archival Ingest Package:
  2002-webex--taking-conferencing-to-the-summit-05f195

Usage:
    python scripts/demo_analysis.py

Requires: Python 3.7+, pandas (pip install pandas)
Optional: frictionless (pip install frictionless) for schema validation
"""

import sys
import os
import csv
from pathlib import Path

# ---------------------------------------------------------------------------
# Path setup — resolve relative to this script's location
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
PACKAGE_DIR = SCRIPT_DIR.parent
DATA_DIR = PACKAGE_DIR / "data"

STUDIES_CSV = DATA_DIR / "studies.csv"
ENTITIES_CSV = DATA_DIR / "entities.csv"
TECHNOLOGIES_CSV = DATA_DIR / "technologies.csv"
OBSERVATIONS_CSV = DATA_DIR / "observations.csv"
CODES_CSV = DATA_DIR / "codes.csv"
DATAPACKAGE_JSON = PACKAGE_DIR / "datapackage.json"

STUDY_ID = "2002-webex--taking-conferencing-to-the-summit-05f195"

VALID_OBSERVATION_TYPES = {
    "strategy-classification",
    "viability-prediction",
    "actual-outcome",
    "technology-assessment",
    "benchmark-result",
    "framework-factor",
    "market-data",
    "expert-opinion",
}

VALID_CONFIDENCE = {"high", "medium", "low"}
VALID_IMPORTANCE = {"high", "medium", "low"}

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def read_csv(path):
    """Return list of dicts from a CSV file."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def section(title):
    print()
    print("=" * 70)
    print(f"  {title}")
    print("=" * 70)


def ok(msg):
    print(f"  [PASS] {msg}")


def fail(msg):
    print(f"  [FAIL] {msg}")
    return 1


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

def validate_files_exist():
    section("1. File existence check")
    errors = 0
    required = [
        STUDIES_CSV, ENTITIES_CSV, TECHNOLOGIES_CSV,
        OBSERVATIONS_CSV, CODES_CSV, DATAPACKAGE_JSON,
        PACKAGE_DIR / "schema" / "schema_org.json",
        PACKAGE_DIR / "README.md",
        SCRIPT_DIR / "demo_analysis.py",
        PACKAGE_DIR / "source" / "original_text.md",
    ]
    for f in required:
        if f.exists():
            ok(f.name)
        else:
            errors += fail(f"Missing: {f}")
    return errors


def validate_studies():
    section("2. studies.csv validation")
    errors = 0
    rows = read_csv(STUDIES_CSV)

    if len(rows) != 1:
        errors += fail(f"Expected 1 study row, found {len(rows)}")
    else:
        ok(f"Row count: {len(rows)}")

    row = rows[0]
    expected_cols = [
        "study_id", "title", "author", "date", "type", "subject_domain",
        "methodology", "source_file", "abstract", "license",
        "importance", "importance_rationale",
        "relevance", "relevance_rationale",
        "prescience", "prescience_rationale",
    ]
    missing_cols = [c for c in expected_cols if c not in row]
    if missing_cols:
        errors += fail(f"Missing columns: {missing_cols}")
    else:
        ok(f"All {len(expected_cols)} expected columns present")

    if row.get("study_id") == STUDY_ID:
        ok(f"study_id matches: {STUDY_ID}")
    else:
        errors += fail(f"study_id mismatch: got '{row.get('study_id')}'")

    for field in ("importance", "relevance", "prescience"):
        val = row.get(field, "")
        if val in VALID_IMPORTANCE:
            ok(f"{field} = '{val}' (valid)")
        else:
            errors += fail(f"{field} = '{val}' not in {VALID_IMPORTANCE}")

    return errors


def validate_entities():
    section("3. entities.csv validation")
    errors = 0
    rows = read_csv(ENTITIES_CSV)
    ok(f"Row count: {len(rows)}")

    ids = [r["entity_id"] for r in rows]
    if len(ids) == len(set(ids)):
        ok("All entity_id values are unique")
    else:
        errors += fail("Duplicate entity_id values found")

    for row in rows:
        if row.get("study_id") != STUDY_ID:
            errors += fail(f"entity {row['entity_id']} has wrong study_id: '{row.get('study_id')}'")

    ok(f"Entities: {[r['entity_name'] for r in rows]}")
    return errors


def validate_technologies():
    section("4. technologies.csv validation")
    errors = 0
    rows = read_csv(TECHNOLOGIES_CSV)
    ok(f"Row count: {len(rows)}")

    ids = [r["tech_id"] for r in rows]
    if len(ids) == len(set(ids)):
        ok("All tech_id values are unique")
    else:
        errors += fail("Duplicate tech_id values found")

    lifecycle_current_vals = [r.get("lifecycle_current", "") for r in rows]
    print(f"  Lifecycle (current) distribution:")
    from collections import Counter
    for val, count in sorted(Counter(lifecycle_current_vals).items()):
        print(f"    {val}: {count}")

    return errors


def validate_observations():
    section("5. observations.csv validation")
    errors = 0
    rows = read_csv(OBSERVATIONS_CSV)
    ok(f"Row count: {len(rows)}")

    ids = [r["obs_id"] for r in rows]
    if len(ids) == len(set(ids)):
        ok("All obs_id values are unique")
    else:
        errors += fail("Duplicate obs_id values found")

    bad_types = []
    for row in rows:
        ot = row.get("observation_type", "")
        if ot not in VALID_OBSERVATION_TYPES:
            bad_types.append((row["obs_id"], ot))
    if bad_types:
        errors += fail(f"Invalid observation_type values: {bad_types}")
    else:
        ok(f"All observation_type values are valid canonical types")

    bad_conf = []
    for row in rows:
        c = row.get("confidence", "")
        if c and c not in VALID_CONFIDENCE:
            bad_conf.append((row["obs_id"], c))
    if bad_conf:
        errors += fail(f"Invalid confidence values: {bad_conf}")
    else:
        ok("All confidence values valid")

    from collections import Counter
    type_counts = Counter(r["observation_type"] for r in rows)
    print(f"  Observation type distribution:")
    for ot, count in sorted(type_counts.items()):
        print(f"    {ot}: {count}")

    return errors


def validate_codes():
    section("6. codes.csv validation")
    errors = 0
    rows = read_csv(CODES_CSV)
    ok(f"Row count: {len(rows)}")

    ids = [r["code_id"] for r in rows]
    if len(ids) == len(set(ids)):
        ok("All code_id values are unique")
    else:
        errors += fail("Duplicate code_id values found")

    obs_type_codes = {r["label"] for r in rows if r.get("code_type") == "observation_type"}
    missing_from_codes = VALID_OBSERVATION_TYPES - obs_type_codes
    if missing_from_codes:
        errors += fail(f"observation_type codes missing from codes.csv: {missing_from_codes}")
    else:
        ok("All canonical observation_type values have code definitions")

    return errors


def validate_foreign_keys():
    section("7. Foreign key integrity")
    errors = 0
    studies = read_csv(STUDIES_CSV)
    entities = read_csv(ENTITIES_CSV)
    technologies = read_csv(TECHNOLOGIES_CSV)
    observations = read_csv(OBSERVATIONS_CSV)

    study_ids = {r["study_id"] for r in studies}
    entity_ids = {r["entity_id"] for r in entities} | {""}
    tech_ids = {r["tech_id"] for r in technologies} | {""}

    for row in observations:
        if row["study_id"] not in study_ids:
            errors += fail(f"{row['obs_id']}: study_id '{row['study_id']}' not in studies")
        if row.get("entity_id", "") not in entity_ids:
            errors += fail(f"{row['obs_id']}: entity_id '{row['entity_id']}' not in entities")
        if row.get("tech_id", "") not in tech_ids:
            errors += fail(f"{row['obs_id']}: tech_id '{row['tech_id']}' not in technologies")

    if errors == 0:
        ok("All foreign key references resolve correctly")
    return errors


def print_summary():
    section("8. Content summary")
    studies = read_csv(STUDIES_CSV)
    entities = read_csv(ENTITIES_CSV)
    technologies = read_csv(TECHNOLOGIES_CSV)
    observations = read_csv(OBSERVATIONS_CSV)
    codes = read_csv(CODES_CSV)

    s = studies[0]
    print(f"  Study:        {s['title']}")
    print(f"  Author:       {s['author']}")
    print(f"  Date:         {s['date']}")
    print(f"  Importance:   {s['importance']}")
    print(f"  Relevance:    {s['relevance']}")
    print(f"  Prescience:   {s['prescience']}")
    print(f"  Entities:     {len(entities)}")
    print(f"  Technologies: {len(technologies)}")
    print(f"  Observations: {len(observations)}")
    print(f"  Codes:        {len(codes)}")

    print()
    print("  Key market metrics (2002):")
    market_obs = [o for o in observations if o["observation_type"] == "market-data"]
    for o in market_obs:
        print(f"    {o['metric_name']}: {o['metric_value']}")

    print()
    print("  Predictions made in 2002:")
    pred_obs = [o for o in observations if o["observation_type"] == "viability-prediction"]
    for o in pred_obs:
        print(f"    {o['metric_name']}: {o['metric_value']}")

    print()
    print("  Actual outcomes recorded:")
    outcome_obs = [o for o in observations if o["observation_type"] == "actual-outcome"]
    for o in outcome_obs:
        print(f"    [{o['year_observed']}] {o['notes'][:80]}...")


def try_frictionless_validation():
    section("9. Frictionless schema validation (optional)")
    try:
        import frictionless
        report = frictionless.validate(str(DATAPACKAGE_JSON))
        if report.valid:
            ok("Frictionless validation passed")
        else:
            print(f"  [WARN] Frictionless validation found issues:")
            for error in report.flatten(["rowNumber", "fieldNumber", "message"]):
                print(f"    Row {error[0]}, Field {error[1]}: {error[2]}")
    except ImportError:
        print("  [SKIP] frictionless not installed. Run: pip install frictionless")
    except Exception as e:
        print(f"  [SKIP] frictionless validation error: {e}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    print()
    print("Archival Ingest Package Validation")
    print(f"Package: {STUDY_ID}")
    print(f"Package root: {PACKAGE_DIR}")

    total_errors = 0
    total_errors += validate_files_exist()
    total_errors += validate_studies()
    total_errors += validate_entities()
    total_errors += validate_technologies()
    total_errors += validate_observations()
    total_errors += validate_codes()
    total_errors += validate_foreign_keys()
    print_summary()
    try_frictionless_validation()

    section("Result")
    if total_errors == 0:
        print("  ALL CHECKS PASSED")
        print()
        return 0
    else:
        print(f"  {total_errors} CHECK(S) FAILED — review output above")
        print()
        return 1


if __name__ == "__main__":
    sys.exit(main())
