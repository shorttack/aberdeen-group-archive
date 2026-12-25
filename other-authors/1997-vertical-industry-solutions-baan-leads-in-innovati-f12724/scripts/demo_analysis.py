#!/usr/bin/env python3
"""
demo_analysis.py — Validation and analysis script for:
  Vertical Industry Solutions: Baan Leads In Innovation
  Aberdeen Group, July 1, 1997
  Study ID: 1997-vertical-industry-solutions-baan-leads-in-innovati-f12724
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
    print("=" * 70)
    print("Archival Ingest — Demo Analysis & Validation")
    print("Study: 1997-vertical-industry-solutions-baan-leads-in-innovati-f12724")
    print("=" * 70)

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
            errors.append(f"  [REVIEW] {obs['obs_id']}: entity_id '{eid}' not in entities.csv")
        if tid and tid not in tech_ids:
            errors.append(f"  [REVIEW] {obs['obs_id']}: tech_id '{tid}' not in technologies.csv")
        if mcode and mcode not in code_ids:
            errors.append(f"  [REVIEW] {obs['obs_id']}: methodology_code '{mcode}' not in codes.csv")
        if otype and otype not in code_ids:
            errors.append(f"  [REVIEW] {obs['obs_id']}: observation_type '{otype}' not in codes.csv")

    if errors:
        for e in errors:
            print(e)
    else:
        print("  All entity_id, tech_id, methodology_code, observation_type references valid.")

    print(f"\n[4] PREDICTION ACCURACY")
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    verified = [o for o in outcomes if o['confidence'] == 'verified']
    print(f"  Predictions made   : {len(predictions)}")
    print(f"  Actual outcomes    : {len(outcomes)}")
    print(f"  Verified outcomes  : {len(verified)}")
    print()
    for p in predictions:
        # Find matching outcome by entity
        match = next((o for o in outcomes if o['entity_id'] == p['entity_id']), None)
        print(f"  PREDICTION  [{p['entity_id']}]: {p['metric_name'][:60]}")
        print(f"    Claimed   : {p['metric_value'][:80]}")
        if match:
            print(f"    OUTCOME   : {match['metric_value'][:80]}")
            print(f"    Status    : {match['confidence'].upper()}")
        print()

    print(f"[5] PRESCIENCE RATING: {studies[0]['prescience'].upper()}")
    print(f"  {studies[0]['prescience_rationale'][:200]}")

    print(f"\n[6] ENTITY STATUS SUMMARY")
    for e in entities:
        print(f"  {e['entity_name']:<35} {e['status']:<15} {e['successor'] or ''}")

    print(f"\n[7] TECHNOLOGY LIFECYCLE SUMMARY")
    for t in technologies:
        print(f"  {t['tech_name']:<40} {t['lifecycle_at_study']:<12} -> {t['lifecycle_current']}")

    print(f"\n{'=' * 70}")
    if errors:
        print(f"WARNING: {len(errors)} referential integrity issues found.")
        sys.exit(1)
    else:
        print("PASSED: All integrity checks passed.")
    print("=" * 70)

if __name__ == '__main__':
    main()
