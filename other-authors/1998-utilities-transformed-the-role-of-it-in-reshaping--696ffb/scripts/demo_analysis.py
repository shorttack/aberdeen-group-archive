#!/usr/bin/env python3
"""
Demo Analysis Script
Study: Utilities Transformed: The Role of IT in Reshaping the Energy Business, 1998 Edition
Aberdeen Group (Barton Taylor), 1998
Archival Ingest Skill v13
"""

import os
import csv
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_csv(rel_path):
    rows = []
    fpath = os.path.join(BASE, rel_path)
    with open(fpath, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows

def main():
    print("=" * 60)
    print("DEMO ANALYSIS: Utilities Transformed IT (696ffb)")
    print("=" * 60)

    studies = load_csv('data/studies.csv')
    entities = load_csv('data/entities.csv')
    technologies = load_csv('data/technologies.csv')
    observations = load_csv('data/observations.csv')
    codes = load_csv('data/codes.csv')

    s = studies[0]
    print(f"\nStudy: {s['title']}")
    print(f"Author: {s['author']}")
    print(f"Date: {s['date']}")
    print(f"Domain: {s['subject_domain']}")
    print(f"Importance: {s['importance']} | Relevance: {s['relevance']} | Prescience: {s['prescience']}")

    print(f"\nEntities: {len(entities)}")
    print(f"Technologies: {len(technologies)}")
    print(f"Observations: {len(observations)}")

    obs_types = defaultdict(int)
    for o in observations:
        obs_types[o['observation_type']] += 1
    print("\nObservations by type:")
    for k, v in sorted(obs_types.items()):
        print(f"  {k}: {v}")

    # Referential integrity
    print("\n--- Referential Integrity ---")
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids = {t['tech_id'] for t in technologies}
    code_ids = {c['code_id'] for c in codes}

    errors = []
    for o in observations:
        if o['entity_id'] and o['entity_id'] not in entity_ids:
            errors.append(f"Missing entity_id: {o['entity_id']} in {o['obs_id']}")
        if o['tech_id'] and o['tech_id'] not in tech_ids:
            errors.append(f"Missing tech_id: {o['tech_id']} in {o['obs_id']}")
        if o['observation_type'] not in code_ids:
            errors.append(f"Missing obs type: {o['observation_type']} in {o['obs_id']}")
        if o['methodology_code'] and o['methodology_code'] not in code_ids:
            errors.append(f"Missing methodology: {o['methodology_code']} in {o['obs_id']}")

    if errors:
        print(f"ERRORS ({len(errors)}):")
        for e in errors:
            print(f"  [REVIEW] {e}")
    else:
        print("All referential integrity checks PASSED.")

    # Prediction accuracy
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    print(f"\n--- Prediction Accuracy ---")
    print(f"Predictions made: {len(predictions)}")
    print(f"Actual outcomes recorded: {len(outcomes)}")

    matched = 0
    for p in predictions:
        for ao in outcomes:
            p_ent = p['entity_id']
            p_tech = p['tech_id']
            ao_ent = ao['entity_id']
            ao_tech = ao['tech_id']
            if (p_ent and p_ent == ao_ent) or (p_tech and p_tech == ao_tech):
                print(f"\n  PRED: {p['metric_name'][:60]}")
                print(f"  OUT:  {ao['metric_value'][:80]}")
                matched += 1
                break

    if predictions:
        pct = (matched / len(predictions)) * 100
        print(f"\nMatched: {matched}/{len(predictions)} ({pct:.0f}%)")

    # Technology lifecycle summary
    print("\n--- Technology Lifecycle (at study vs. current) ---")
    for t in technologies:
        print(f"  {t['tech_name'][:40]}: {t['lifecycle_at_study']} -> {t['lifecycle_current']}")

    print("\nAnalysis complete.")

if __name__ == '__main__':
    main()
