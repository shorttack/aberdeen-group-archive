#!/usr/bin/env python3
"""
Demo Analysis Script — 2001-living-with-windows-xp-media-player-and-wireless-s-02f8a8
Aberdeen Group Archive Project — Archival Ingest Skill v13
Validates referential integrity and computes prediction accuracy.
"""

import os
import csv
import sys
from pathlib import Path

# Portable path resolution
SCRIPT_DIR = Path(os.path.dirname(os.path.abspath(__file__)))
BASE_DIR = SCRIPT_DIR.parent


def load_csv(relative_path):
    """Load a CSV file relative to BASE_DIR and return list of dicts."""
    filepath = BASE_DIR / relative_path
    if not filepath.exists():
        print(f"  [ERROR] File not found: {filepath}")
        return []
    with open(filepath, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 60)
    print(f"Demo Analysis: 2001-living-with-windows-xp-media-player-and-wireless-s-02f8a8")
    print("Aberdeen Group Archive Project — Skill v13")
    print("=" * 60)

    # 1. Load all tables
    studies = load_csv("data/studies.csv")
    entities = load_csv("data/entities.csv")
    technologies = load_csv("data/technologies.csv")
    observations = load_csv("data/observations.csv")
    codes = load_csv("data/codes.csv")

    print(f"\n[LOADED]")
    print(f"  Studies:       {len(studies)} rows")
    print(f"  Entities:      {len(entities)} rows")
    print(f"  Technologies:  {len(technologies)} rows")
    print(f"  Observations:  {len(observations)} rows")
    print(f"  Codes:         {len(codes)} rows")

    # 2. Completeness check
    errors = []
    required_fields = ["study_id", "title", "author", "date", "type",
                       "subject_domain", "methodology", "abstract", "license",
                       "importance", "relevance", "prescience"]
    for study in studies:
        for field in required_fields:
            if not study.get(field, "").strip():
                errors.append(f"studies.csv: missing {field}")

    # 3. Referential integrity
    entity_ids = {e["entity_id"] for e in entities}
    tech_ids = {t["tech_id"] for t in technologies}
    code_ids = {c["code_id"] for c in codes}

    for obs in observations:
        eid = obs.get("entity_id", "")
        if eid and eid not in entity_ids:
            errors.append(f"observations.csv: entity_id '{eid}' not in entities.csv")
        tid = obs.get("tech_id", "")
        if tid and tid not in tech_ids:
            errors.append(f"observations.csv: tech_id '{tid}' not in technologies.csv")
        otype = obs.get("observation_type", "")
        if otype and otype not in code_ids:
            errors.append(f"observations.csv: observation_type '{otype}' not in codes.csv")
        mcode = obs.get("methodology_code", "")
        if mcode and mcode not in code_ids:
            errors.append(f"observations.csv: methodology_code '{mcode}' not in codes.csv")

    # 4. Observation breakdown
    print("\n[OBSERVATION BREAKDOWN]")
    obs_by_type = {}
    for obs in observations:
        ot = obs.get("observation_type", "unknown")
        obs_by_type[ot] = obs_by_type.get(ot, 0) + 1
    for otype, count in sorted(obs_by_type.items()):
        print(f"  {otype:<30} {count}")

    # 5. Prediction accuracy
    predictions = [o for o in observations if o.get("observation_type") == "viability-prediction"]
    outcomes = [o for o in observations if o.get("observation_type") == "actual-outcome"]
    
    print(f"\n[PREDICTION ACCURACY]")
    print(f"  Predictions:    {len(predictions)}")
    print(f"  Actual outcomes: {len(outcomes)}")
    
    verified_outcomes = [o for o in outcomes if o.get("confidence") == "verified"]
    print(f"  Verified outcomes: {len(verified_outcomes)}")
    
    if predictions:
        # Match by entity_id + tech_id
        pred_keys = {(p["entity_id"], p["tech_id"]) for p in predictions}
        out_keys = {(o["entity_id"], o["tech_id"]) for o in outcomes}
        matched = pred_keys & out_keys
        coverage = len(matched) / len(pred_keys) * 100 if pred_keys else 0
        print(f"  Prediction coverage (matched to outcomes): {coverage:.0f}%")
        print(f"  Prescience rating (from studies.csv): {studies[0].get('prescience', 'N/A') if studies else 'N/A'}")

    # 6. Report
    print(f"\n[INTEGRITY REPORT]")
    if errors:
        print(f"  FAILED: {len(errors)} issue(s) found:")
        for err in errors:
            print(f"    - {err}")
    else:
        print(f"  PASSED: All referential integrity checks passed.")

    print("\n[STUDY METADATA]")
    if studies:
        s = studies[0]
        print(f"  Title:       {s.get('title', '')}")
        print(f"  Author:      {s.get('author', '')}")
        print(f"  Date:        {s.get('date', '')}")
        print(f"  Importance:  {s.get('importance', '')} — {s.get('importance_rationale', '')[:80]}...")
        print(f"  Relevance:   {s.get('relevance', '')} — {s.get('relevance_rationale', '')[:80]}...")
        print(f"  Prescience:  {s.get('prescience', '')} — {s.get('prescience_rationale', '')[:80]}...")

    print("\n" + "=" * 60)
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
