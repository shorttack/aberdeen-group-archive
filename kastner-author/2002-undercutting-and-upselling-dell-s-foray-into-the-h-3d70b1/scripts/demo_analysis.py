#!/usr/bin/env python3
"""
demo_analysis.py — Validation and analysis script
Study: Undercutting and Upselling: Dell's Foray into the Handheld Market
Aberdeen Group Archive — Frictionless Data Package v13
"""

import os
import csv
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')


def load_csv(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 60)
    print("Aberdeen Group Archive — Demo Analysis")
    print("Study: Dell's Foray into the Handheld Market (3d70b1)")
    print("=" * 60)

    # Load all tables
    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    # Study summary
    s = studies[0]
    print(f"\nStudy: {s['title']}")
    print(f"Author: {s['author']} | Date: {s['date']}")
    print(f"Importance: {s['importance']} | Relevance: {s['relevance']} | Prescience: {s['prescience']}")

    print(f"\nTable Row Counts:")
    print(f"  entities.csv:      {len(entities):>4} rows")
    print(f"  technologies.csv:  {len(technologies):>4} rows")
    print(f"  observations.csv:  {len(observations):>4} rows")
    print(f"  codes.csv:         {len(codes):>4} rows")

    # Referential integrity check
    print("\n--- Referential Integrity Check ---")
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids = {t['tech_id'] for t in technologies}
    code_ids = {c['code_id'] for c in codes}

    errors = []
    for obs in observations:
        if obs['entity_id'] and obs['entity_id'] not in entity_ids:
            errors.append(f"  [ERROR] entity_id '{obs['entity_id']}' in obs {obs['obs_id']} not in entities.csv")
        if obs['tech_id'] and obs['tech_id'] not in tech_ids:
            errors.append(f"  [ERROR] tech_id '{obs['tech_id']}' in obs {obs['obs_id']} not in technologies.csv")
        if obs['observation_type'] not in code_ids:
            errors.append(f"  [ERROR] observation_type '{obs['observation_type']}' not in codes.csv")
        if obs['methodology_code'] not in code_ids:
            errors.append(f"  [ERROR] methodology_code '{obs['methodology_code']}' not in codes.csv")

    if errors:
        for e in errors:
            print(e)
    else:
        print("  PASS: All foreign keys resolve correctly.")

    # Observation type breakdown
    print("\n--- Observation Type Breakdown ---")
    type_counts = {}
    for obs in observations:
        t = obs['observation_type']
        type_counts[t] = type_counts.get(t, 0) + 1
    for t, c in sorted(type_counts.items()):
        print(f"  {t:<30} {c:>3}")

    # Prediction accuracy analysis
    print("\n--- Prediction Accuracy Analysis ---")
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    verified = [o for o in outcomes if o['confidence'] == 'verified']

    print(f"  Viability predictions:   {len(predictions)}")
    print(f"  Actual outcome records:  {len(outcomes)}")
    print(f"  Verified outcomes:       {len(verified)}")

    print("\n--- Entity Status Summary ---")
    for e in entities:
        successor = f" -> {e['successor']}" if e['successor'] else ""
        print(f"  {e['entity_name']:<35} [{e['status']}{successor}]")

    print("\n--- Technology Lifecycle Summary ---")
    for t in technologies:
        print(f"  {t['tech_name']:<35} at_study={t['lifecycle_at_study']:<12} current={t['lifecycle_current']}")

    print("\nValidation complete.")
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())
