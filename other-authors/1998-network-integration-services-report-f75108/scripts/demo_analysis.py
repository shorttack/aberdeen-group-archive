#!/usr/bin/env python3
"""
Demo Analysis Script
Study: Transitions in Network Integration Services
Archive-22 Batch 1 | Archival Ingest Skill v13
"""

import os
import csv
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_csv(rel_path):
    path = os.path.join(BASE, rel_path)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def main():
    print("=" * 65)
    print("DEMO ANALYSIS: Transitions in Network Integration Services")
    print("=" * 65)

    studies = load_csv('data/studies.csv')
    entities = load_csv('data/entities.csv')
    technologies = load_csv('data/technologies.csv')
    observations = load_csv('data/observations.csv')
    codes = load_csv('data/codes.csv')

    s = studies[0]
    print(f"\n--- Study Summary ---")
    print(f"Title:       {s['title']}")
    print(f"Author:      {s['author']}")
    print(f"Date:        {s['date']}")
    print(f"Domain:      {s['subject_domain']}")
    print(f"Importance:  {s['importance']}")
    print(f"Relevance:   {s['relevance']}")
    print(f"Prescience:  {s['prescience']}")

    print(f"\n--- Table Counts ---")
    print(f"Entities:      {len(entities)}")
    print(f"Technologies:  {len(technologies)}")
    print(f"Observations:  {len(observations)}")
    print(f"Codes:         {len(codes)}")

    print(f"\n--- Observations by Type ---")
    type_counts = {}
    for o in observations:
        t = o['observation_type']
        type_counts[t] = type_counts.get(t, 0) + 1
    for t, c in sorted(type_counts.items()):
        print(f"  {t}: {c}")

    # Technology lifecycle summary
    print(f"\n--- Technology Lifecycles ---")
    for tech in technologies:
        print(f"  {tech['tech_name']}: {tech['lifecycle_at_study']} -> {tech['lifecycle_current']}")

    # Entity outcomes
    print(f"\n--- Vendor Outcomes Post-1998 ---")
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    for o in outcomes:
        eid = o['entity_id'] if o['entity_id'] else '(technology)'
        print(f"  [{o['year_observed']}] {eid}: {o['metric_name']}")

    # Referential integrity
    print(f"\n--- Referential Integrity ---")
    errors = 0
    entity_ids = {e['entity_id'] for e in entities} | {''}
    tech_ids = {t['tech_id'] for t in technologies} | {''}
    code_ids = {c['code_id'] for c in codes}

    for o in observations:
        if o['entity_id'] not in entity_ids:
            print(f"  [ERROR] Unknown entity_id '{o['entity_id']}' in {o['obs_id']}")
            errors += 1
        if o['tech_id'] not in tech_ids:
            print(f"  [ERROR] Unknown tech_id '{o['tech_id']}' in {o['obs_id']}")
            errors += 1
        if o['observation_type'] not in code_ids:
            print(f"  [ERROR] Unknown observation_type '{o['observation_type']}' in {o['obs_id']}")
            errors += 1
        if o['methodology_code'] not in code_ids:
            print(f"  [ERROR] Unknown methodology_code '{o['methodology_code']}' in {o['obs_id']}")
            errors += 1

    if errors == 0:
        print("  PASS — All referential integrity checks passed.")
    else:
        print(f"  FAIL — {errors} integrity error(s) found.")

    print(f"\n{'=' * 65}")
    print("Analysis complete.")
    return 0 if errors == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
