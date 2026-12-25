#!/usr/bin/env python3
"""
Validation and demo analysis script for Archival Ingest Skill v13 output.

Study: Don't Fall for the Siren-Song Price of Under-powered Desktop PCs
Study ID: 1998-pc-impact-and-metadata-e2a169
Author: Peter S. Kastner, Aberdeen Group
Date: September 10, 1998

Usage:
    python scripts/demo_analysis.py
"""

import csv
import json
import os
import sys
from collections import Counter
from pathlib import Path


def find_package_root():
    """Locate the data package root directory."""
    script_dir = Path(__file__).resolve().parent
    package_root = script_dir.parent
    if (package_root / "datapackage.json").exists():
        return package_root
    # Fallback: try cwd
    if Path("datapackage.json").exists():
        return Path(".")
    print("ERROR: Cannot locate datapackage.json. Run from package root or scripts/ directory.")
    sys.exit(1)


def load_csv(filepath):
    """Load a CSV file and return list of dicts."""
    rows = []
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows


def validate_csv_structure(name, rows, required_fields):
    """Validate that a CSV has the expected fields."""
    errors = []
    if not rows:
        errors.append(f"  {name}: EMPTY - no data rows found")
        return errors

    actual_fields = set(rows[0].keys())
    missing = set(required_fields) - actual_fields
    if missing:
        errors.append(f"  {name}: Missing fields: {sorted(missing)}")

    # Check for empty primary keys
    pk_field = required_fields[0]
    for i, row in enumerate(rows):
        if not row.get(pk_field, "").strip():
            errors.append(f"  {name}: Row {i+1} has empty primary key ({pk_field})")

    return errors


def validate_referential_integrity(observations, entities, technologies, studies):
    """Check that foreign keys in observations reference valid entities and technologies."""
    errors = []
    entity_ids = {e["entity_id"] for e in entities}
    tech_ids = {t["tech_id"] for t in technologies}
    study_ids = {s["study_id"] for s in studies}

    for obs in observations:
        obs_id = obs.get("obs_id", "?")

        # Check study_id reference
        sid = obs.get("study_id", "").strip()
        if sid and sid not in study_ids:
            errors.append(f"  {obs_id}: study_id '{sid}' not found in studies.csv")

        # Check entity_id reference (optional field)
        eid = obs.get("entity_id", "").strip()
        if eid and eid not in entity_ids:
            errors.append(f"  {obs_id}: entity_id '{eid}' not found in entities.csv")

        # Check tech_id reference (optional field)
        tid = obs.get("tech_id", "").strip()
        if tid and tid not in tech_ids:
            errors.append(f"  {obs_id}: tech_id '{tid}' not found in technologies.csv")

    return errors


def validate_datapackage(root):
    """Validate datapackage.json structure."""
    errors = []
    dp_path = root / "datapackage.json"
    try:
        with open(dp_path, "r", encoding="utf-8") as f:
            dp = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError) as e:
        errors.append(f"  datapackage.json: {e}")
        return errors, None

    required_top = ["name", "title", "resources"]
    for field in required_top:
        if field not in dp:
            errors.append(f"  datapackage.json: Missing top-level field '{field}'")

    resources = dp.get("resources", [])
    if not resources:
        errors.append("  datapackage.json: No resources defined")
    else:
        for res in resources:
            res_path = root / res.get("path", "")
            if not res_path.exists():
                errors.append(f"  datapackage.json: Resource file missing: {res.get('path')}")

    return errors, dp


def validate_schema_org(root):
    """Validate schema_org.json structure."""
    errors = []
    schema_path = root / "schema" / "schema_org.json"
    try:
        with open(schema_path, "r", encoding="utf-8") as f:
            schema = json.load(f)
    except (json.JSONDecodeError, FileNotFoundError) as e:
        errors.append(f"  schema_org.json: {e}")
        return errors

    required = ["@context", "@type", "name", "author", "datePublished"]
    for field in required:
        if field not in schema:
            errors.append(f"  schema_org.json: Missing field '{field}'")

    if schema.get("@context") != "https://schema.org":
        errors.append("  schema_org.json: @context should be 'https://schema.org'")

    return errors


def print_section(title, width=60):
    """Print a section header."""
    print()
    print("=" * width)
    print(f"  {title}")
    print("=" * width)


def main():
    root = find_package_root()
    print(f"Package root: {root.resolve()}")

    all_errors = []
    all_warnings = []

    # ----------------------------------------------------------------
    # 1. Validate file existence
    # ----------------------------------------------------------------
    print_section("1. FILE EXISTENCE CHECK")
    expected_files = [
        "datapackage.json",
        "README.md",
        "data/studies.csv",
        "data/entities.csv",
        "data/technologies.csv",
        "data/observations.csv",
        "data/codes.csv",
        "schema/schema_org.json",
        "source/original_text.md",
        "scripts/demo_analysis.py",
    ]
    for f in expected_files:
        path = root / f
        if path.exists():
            print(f"  [OK]   {f}")
        else:
            print(f"  [FAIL] {f} -- NOT FOUND")
            all_errors.append(f"Missing file: {f}")

    # ----------------------------------------------------------------
    # 2. Load and validate CSVs
    # ----------------------------------------------------------------
    print_section("2. CSV STRUCTURE VALIDATION")

    studies = load_csv(root / "data" / "studies.csv")
    entities = load_csv(root / "data" / "entities.csv")
    technologies = load_csv(root / "data" / "technologies.csv")
    observations = load_csv(root / "data" / "observations.csv")
    codes = load_csv(root / "data" / "codes.csv")

    csv_checks = [
        ("studies.csv", studies,
         ["study_id", "title", "author", "date", "type", "subject_domain",
          "methodology", "source_file", "abstract", "license",
          "importance", "importance_rationale", "relevance", "relevance_rationale",
          "prescience", "prescience_rationale"]),
        ("entities.csv", entities,
         ["entity_id", "entity_name", "entity_type", "sector", "status",
          "successor", "years_active", "study_id", "notes"]),
        ("technologies.csv", technologies,
         ["tech_id", "tech_name", "category", "vendor", "era",
          "lifecycle_at_study", "lifecycle_current", "study_id", "notes"]),
        ("observations.csv", observations,
         ["obs_id", "study_id", "entity_id", "tech_id", "observation_type",
          "year_observed", "metric_name", "metric_value", "confidence",
          "methodology_code", "source_page", "notes"]),
        ("codes.csv", codes,
         ["code_id", "code_type", "code_value", "label", "description"]),
    ]

    for name, rows, fields in csv_checks:
        errs = validate_csv_structure(name, rows, fields)
        if errs:
            all_errors.extend(errs)
            print(f"  [FAIL] {name} ({len(rows)} rows) -- {len(errs)} error(s)")
            for e in errs:
                print(f"         {e}")
        else:
            print(f"  [OK]   {name} ({len(rows)} rows, {len(fields)} fields)")

    # ----------------------------------------------------------------
    # 3. Referential integrity
    # ----------------------------------------------------------------
    print_section("3. REFERENTIAL INTEGRITY")

    ref_errors = validate_referential_integrity(observations, entities, technologies, studies)
    if ref_errors:
        all_errors.extend(ref_errors)
        print(f"  [FAIL] {len(ref_errors)} referential integrity error(s):")
        for e in ref_errors:
            print(f"         {e}")
    else:
        print("  [OK]   All foreign key references are valid")

    # ----------------------------------------------------------------
    # 4. Validate datapackage.json
    # ----------------------------------------------------------------
    print_section("4. DATAPACKAGE.JSON VALIDATION")

    dp_errors, dp = validate_datapackage(root)
    if dp_errors:
        all_errors.extend(dp_errors)
        for e in dp_errors:
            print(f"  [FAIL] {e}")
    else:
        print(f"  [OK]   Valid datapackage.json with {len(dp.get('resources', []))} resources")

    # ----------------------------------------------------------------
    # 5. Validate schema_org.json
    # ----------------------------------------------------------------
    print_section("5. SCHEMA.ORG VALIDATION")

    schema_errors = validate_schema_org(root)
    if schema_errors:
        all_errors.extend(schema_errors)
        for e in schema_errors:
            print(f"  [FAIL] {e}")
    else:
        print("  [OK]   Valid Schema.org JSON-LD")

    # ----------------------------------------------------------------
    # 6. Summary statistics
    # ----------------------------------------------------------------
    print_section("6. DATA SUMMARY")

    print(f"  Study:         {studies[0]['title']}")
    print(f"  Author:        {studies[0]['author']}")
    print(f"  Date:          {studies[0]['date']}")
    print(f"  Importance:    {studies[0]['importance']}/5")
    print(f"  Relevance:     {studies[0]['relevance']}/5")
    print(f"  Prescience:    {studies[0]['prescience']}/5")
    print()
    print(f"  Entities:      {len(entities)}")
    print(f"  Technologies:  {len(technologies)}")
    print(f"  Observations:  {len(observations)}")
    print(f"  Codes:         {len(codes)}")

    # Observation type distribution
    print()
    print("  Observation types:")
    type_counts = Counter(obs["observation_type"] for obs in observations)
    for obs_type, count in sorted(type_counts.items(), key=lambda x: -x[1]):
        print(f"    {obs_type:30s} {count:3d}")

    # Methodology code distribution
    print()
    print("  Methodology codes:")
    method_counts = Counter(obs["methodology_code"] for obs in observations)
    for method, count in sorted(method_counts.items(), key=lambda x: -x[1]):
        print(f"    {method:30s} {count:3d}")

    # Confidence distribution
    print()
    print("  Confidence levels:")
    conf_counts = Counter(obs["confidence"] for obs in observations)
    for conf, count in sorted(conf_counts.items(), key=lambda x: -x[1]):
        print(f"    {conf:30s} {count:3d}")

    # Technology lifecycle summary
    print()
    print("  Technology lifecycle (current):")
    lifecycle_counts = Counter(t["lifecycle_current"] for t in technologies)
    for lc, count in sorted(lifecycle_counts.items(), key=lambda x: -x[1]):
        print(f"    {lc:30s} {count:3d}")

    # ----------------------------------------------------------------
    # 7. Final verdict
    # ----------------------------------------------------------------
    print_section("7. VALIDATION RESULT")

    if all_errors:
        print(f"  FAIL -- {len(all_errors)} error(s) found:")
        for e in all_errors:
            print(f"    - {e}")
        return 1
    else:
        print("  PASS -- All validations passed successfully.")
        print()
        print("  Package is ready for use.")
        return 0


if __name__ == "__main__":
    sys.exit(main())
