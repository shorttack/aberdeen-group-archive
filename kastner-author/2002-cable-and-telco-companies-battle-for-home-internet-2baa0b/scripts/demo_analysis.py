#!/usr/bin/env python3
"""
Demo Analysis Script
Study: Cable and Telco Companies Battle for Home Internet Gateway and Network
Aberdeen Group InSight, June 13, 2002
Authors: Russ Craig, Peter Kastner
Dataset ID: 2002-cable-and-telco-companies-battle-for-home-internet-2baa0b
"""
import os
import csv
import sys
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')


def load_csv(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 70)
    print("DEMO ANALYSIS: Cable and Telco Companies Battle for Home Internet")
    print("Aberdeen Group InSight, June 13, 2002")
    print("=" * 70)

    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    study = studies[0]
    print(f"\nStudy: {study['title']}")
    print(f"Authors: {study['author']}")
    print(f"Date: {study['date']}")
    print(f"Importance: {study['importance']} | Relevance: {study['relevance']} | Prescience: {study['prescience']}")

    print(f"\nEntities ({len(entities)}):")
    for e in entities:
        print(f"  {e['entity_name']} [{e['status']}]")

    print(f"\nTechnologies ({len(technologies)}):")
    for t in technologies:
        print(f"  {t['tech_name']}: {t['lifecycle_at_study']} -> {t['lifecycle_current']}")

    print(f"\nObservations ({len(observations)}):")
    obs_types = defaultdict(int)
    for o in observations:
        obs_types[o['observation_type']] += 1
    for otype, count in sorted(obs_types.items(), key=lambda x: -x[1]):
        print(f"  {otype}: {count}")

    # Referential integrity
    print("\n--- Referential Integrity Check ---")
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids = {t['tech_id'] for t in technologies}
    code_ids = {c['code_id'] for c in codes}
    errors = 0

    for o in observations:
        if o['entity_id'] and o['entity_id'] not in entity_ids:
            print(f"  [ERROR] entity_id '{o['entity_id']}' in {o['obs_id']} not in entities.csv")
            errors += 1
        if o['tech_id'] and o['tech_id'] not in tech_ids:
            print(f"  [ERROR] tech_id '{o['tech_id']}' in {o['obs_id']} not in technologies.csv")
            errors += 1
        if o['observation_type'] not in code_ids:
            print(f"  [ERROR] obs type '{o['observation_type']}' not in codes.csv")
            errors += 1
        if o['methodology_code'] and o['methodology_code'] not in code_ids:
            print(f"  [ERROR] method code '{o['methodology_code']}' not in codes.csv")
            errors += 1

    if errors == 0:
        print("  All referential integrity checks PASSED.")

    # Prediction accuracy
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    print(f"\n--- Prediction Accuracy ---")
    print(f"  Predictions: {len(predictions)}, Actual outcomes: {len(outcomes)}")
    print(f"  Prescience rating: {study['prescience']}")
    verified = [o for o in outcomes if o['confidence'] == 'verified']
    print(f"  Verified outcomes: {len(verified)}/{len(outcomes)}")

    print("\n" + "=" * 70)
    print("Validation complete.")
    return 0 if errors == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
