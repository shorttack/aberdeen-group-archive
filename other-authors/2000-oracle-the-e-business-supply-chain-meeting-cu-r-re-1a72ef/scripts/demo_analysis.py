#!/usr/bin/env python3
"""
Demo Analysis Script for: The e-Business Supply Chain: Meeting Customer Requirements in the Internet Economy
Aberdeen Group Archive-24 | Frictionless Data Package v1.0.0

Standalone validation script — validates referential integrity, code coverage,
and prediction accuracy for this study package.

Usage:
    python scripts/demo_analysis.py
"""

import os
import sys
import csv

def load_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def main():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    print("=" * 60)
    print(f"DEMO ANALYSIS: The e-Business Supply Chain: Meeting Customer Requirements in the Internet Economy")
    print(f"Study ID: 2000-oracle-the-e-business-supply-chain-meeting-cu-r-re-1a72ef")
    print("=" * 60)

    # Load all tables
    studies = load_csv(os.path.join(base, "data", "studies.csv"))
    entities = load_csv(os.path.join(base, "data", "entities.csv"))
    technologies = load_csv(os.path.join(base, "data", "technologies.csv"))
    observations = load_csv(os.path.join(base, "data", "observations.csv"))
    codes = load_csv(os.path.join(base, "data", "codes.csv"))

    print(f"\nLoaded tables:")
    print(f"  studies.csv:       {len(studies)} rows")
    print(f"  entities.csv:      {len(entities)} rows")
    print(f"  technologies.csv:  {len(technologies)} rows")
    print(f"  observations.csv:  {len(observations)} rows")
    print(f"  codes.csv:         {len(codes)} rows")

    errors = []

    # 1. Referential integrity: entity_id
    entity_ids = {e["entity_id"] for e in entities} | {""}
    for obs in observations:
        if obs["entity_id"] not in entity_ids:
            errors.append(f"  [FAIL] obs {obs['obs_id']}: entity_id '{obs['entity_id']}' not in entities.csv")

    # 2. Referential integrity: tech_id
    tech_ids = {t["tech_id"] for t in technologies} | {""}
    for obs in observations:
        if obs["tech_id"] not in tech_ids:
            errors.append(f"  [FAIL] obs {obs['obs_id']}: tech_id '{obs['tech_id']}' not in technologies.csv")

    # 3. Code coverage: observation_type
    code_ids = {c["code_id"] for c in codes}
    for obs in observations:
        if obs["observation_type"] not in code_ids:
            errors.append(f"  [FAIL] obs {obs['obs_id']}: observation_type '{obs['observation_type']}' not in codes.csv")

    # 4. Code coverage: methodology_code
    for obs in observations:
        if obs["methodology_code"] and obs["methodology_code"] not in code_ids:
            errors.append(f"  [FAIL] obs {obs['obs_id']}: methodology_code '{obs['methodology_code']}' not in codes.csv")

    # 5. Completeness check on studies.csv
    required_fields = ["study_id", "title", "author", "date", "type", "subject_domain",
                       "methodology", "source_file", "abstract", "license",
                       "importance", "relevance", "prescience"]
    for study in studies:
        for field in required_fields:
            if not study.get(field, "").strip():
                errors.append(f"  [FAIL] studies.csv: empty required field '{field}'")

    print("\n--- Validation Results ---")
    if errors:
        for e in errors:
            print(e)
        print(f"\n  {len(errors)} validation error(s) found.")
    else:
        print("  [PASS] All referential integrity checks passed.")
        print("  [PASS] All code coverage checks passed.")
        print("  [PASS] All required study fields populated.")

    # 6. Prediction accuracy
    predictions = [o for o in observations if o["observation_type"] == "viability-prediction"]
    outcomes = [o for o in observations if o["observation_type"] == "actual-outcome"]

    print(f"\n--- Prediction Analysis ---")
    print(f"  Viability predictions:   {len(predictions)}")
    print(f"  Actual outcomes on file: {len(outcomes)}")

    if predictions:
        for i, pred in enumerate(predictions, 1):
            print(f"\n  Prediction {i}: {pred['metric_name']}")
            print(f"    Claimed: {pred['metric_value'][:80]}...")
            print(f"    Year:    {pred['year_observed']}")
            # Find matching outcome
            matched = [o for o in outcomes if
                       (pred["entity_id"] and pred["entity_id"] == o["entity_id"]) or
                       (pred["tech_id"] and pred["tech_id"] == o["tech_id"])]
            if matched:
                o = matched[0]
                print(f"    Outcome: {o['metric_value'][:80]}...")
                print(f"    Confidence: {o['confidence']}")
            else:
                print(f"    Outcome: [No matching actual-outcome row found]")

    # 7. Observation type breakdown
    print("\n--- Observation Type Breakdown ---")
    type_counts = {}
    for obs in observations:
        t = obs["observation_type"]
        type_counts[t] = type_counts.get(t, 0) + 1
    for t, count in sorted(type_counts.items()):
        print(f"  {t:<30} {count}")

    print("\n--- Study Assessment ---")
    if studies:
        s = studies[0]
        print(f"  Importance:  {s.get('importance', 'N/A')} — {s.get('importance_rationale', '')[:80]}...")
        print(f"  Relevance:   {s.get('relevance', 'N/A')} — {s.get('relevance_rationale', '')[:80]}...")
        print(f"  Prescience:  {s.get('prescience', 'N/A')} — {s.get('prescience_rationale', '')[:80]}...")

    print("\n" + "=" * 60)
    print("Analysis complete.")
    return 0 if not errors else 1

if __name__ == "__main__":
    sys.exit(main())
