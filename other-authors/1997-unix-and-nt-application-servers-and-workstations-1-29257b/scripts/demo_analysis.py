#!/usr/bin/env python3
"""
demo_analysis.py — Validation and analysis script for:
  Unix and NT Application Servers and Workstations: 1997-2000 Projections
  John R. Logan / Aberdeen Group, 1997
  Study ID: 1997-unix-and-nt-application-servers-and-workstations-1-29257b
"""

import os
import sys
import csv
from collections import Counter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_csv(filename):
    path = os.path.join(BASE, 'data', filename)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def main():
    print("=" * 60)
    print("Archival Ingest — Demo Analysis & Validation")
    print("Study: 1997-unix-and-nt-application-servers-and-workstations-1-29257b")
    print("NOTE: Abstract-only capture (99 words). Limited observations.")
    print("=" * 60)

    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    print(f"\n[1] SUMMARY STATISTICS")
    print(f"  Study title : {studies[0]['title']}")
    print(f"  Author      : {studies[0]['author']}")
    print(f"  Date        : {studies[0]['date']}")
    print(f"  Importance  : {studies[0]['importance']}")
    print(f"  Relevance   : {studies[0]['relevance']}")
    print(f"  Prescience  : {studies[0]['prescience']}")
    print(f"  Entities    : {len(entities)}")
    print(f"  Technologies: {len(technologies)}")
    print(f"  Observations: {len(observations)}")
    print(f"  Codes       : {len(codes)}")

    print(f"\n[2] OBSERVATION TYPES")
    obs_types = Counter(o['observation_type'] for o in observations)
    for otype, count in sorted(obs_types.items(), key=lambda x: -x[1]):
        print(f"  {otype:<30} {count}")

    print(f"\n[3] REFERENTIAL INTEGRITY")
    errors = []
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids = {t['tech_id'] for t in technologies}
    code_ids = {c['code_id'] for c in codes}

    for obs in observations:
        eid = obs.get('entity_id', '').strip()
        tid = obs.get('tech_id', '').strip()
        mcode = obs.get('methodology_code', '').strip()
        otype = obs.get('observation_type', '').strip()
        if eid and eid not in entity_ids:
            errors.append(f"  [REVIEW] obs {obs['obs_id']}: entity_id '{eid}' not in entities.csv")
        if tid and tid not in tech_ids:
            errors.append(f"  [REVIEW] obs {obs['obs_id']}: tech_id '{tid}' not in technologies.csv")
        if mcode and mcode not in code_ids:
            errors.append(f"  [REVIEW] obs {obs['obs_id']}: methodology_code '{mcode}' not in codes.csv")
        if otype and otype not in code_ids:
            errors.append(f"  [REVIEW] obs {obs['obs_id']}: observation_type '{otype}' not in codes.csv")

    if errors:
        for e in errors:
            print(e)
    else:
        print("  All references valid.")

    print(f"\n[4] PREDICTION ACCURACY")
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    print(f"  Predictions: {len(predictions)}, Outcomes: {len(outcomes)}")
    for p in predictions:
        match = next((o for o in outcomes if o['tech_id'] == p['tech_id']), None)
        if match:
            print(f"  Prediction: {p['metric_name'][:50]} -> {match['confidence'].upper()}")

    print(f"\n[5] TECHNOLOGY LIFECYCLE")
    for t in technologies:
        print(f"  {t['tech_name']:<40} {t['lifecycle_at_study']:<12} -> {t['lifecycle_current']}")

    print(f"\n{'=' * 60}")
    if errors:
        print(f"WARNING: {len(errors)} integrity issues found.")
        sys.exit(1)
    else:
        print("PASSED: All integrity checks passed.")
    print("=" * 60)

if __name__ == '__main__':
    main()
