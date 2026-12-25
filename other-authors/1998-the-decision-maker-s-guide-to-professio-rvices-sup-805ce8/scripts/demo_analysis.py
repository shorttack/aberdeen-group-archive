#!/usr/bin/env python3
"""
Demo Analysis Script
Study: The Decision-Maker's Guide to Professional Services Support for ERP Implementations
Aberdeen Group, 1998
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
    print("DEMO ANALYSIS: Decision-Maker's ERP Services Guide (805ce8)")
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
            errors.append(f"Missing obs type code: {o['observation_type']} in {o['obs_id']}")
        if o['methodology_code'] and o['methodology_code'] not in code_ids:
            errors.append(f"Missing methodology code: {o['methodology_code']} in {o['obs_id']}")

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
    print(f"Predictions: {len(predictions)}")
    print(f"Actual outcomes recorded: {len(outcomes)}")

    # Entity status summary
    print("\n--- Entity Status ---")
    for e in entities:
        status = e['status']
        successor = e['successor'] if e['successor'] else 'N/A'
        print(f"  {e['entity_name']}: {status} | successor: {successor}")

    print("\nAnalysis complete.")

if __name__ == '__main__':
    main()
