#!/usr/bin/env python3
"""
demo_analysis.py — Validation and analysis script for the Information Technology in the Retail Sector: The Integration Imperative dataset.
Archival Ingest v13 | Archive-21 Batch 2
"""

import os
import sys
import csv
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, '..', 'data')


def load_csv(name):
    path = os.path.join(DATA, name)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 60)
    print("DATASET VALIDATION AND ANALYSIS")
    print("Information Technology in the Retail Sector: The Integration Imperative")
    print("=" * 60)

    # Load all tables
    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    print(f"\n[1] STUDY SUMMARY")
    s = studies[0]
    print(f"  Title:     {s['title']}")
    print(f"  Author:    {s['author']}")
    print(f"  Date:      {s['date']}")
    print(f"  Type:      {s['type']}")
    print(f"  Domain:    {s['subject_domain']}")
    print(f"  Importance:{s['importance']} — {s['importance_rationale'][:80]}...")
    print(f"  Relevance: {s['relevance']} — {s['relevance_rationale'][:80]}...")
    print(f"  Prescience:{s['prescience']} — {s['prescience_rationale'][:80]}...")

    print(f"\n[2] ROW COUNTS")
    print(f"  studies.csv      : {len(studies)} row(s)")
    print(f"  entities.csv     : {len(entities)} row(s)")
    print(f"  technologies.csv : {len(technologies)} row(s)")
    print(f"  observations.csv : {len(observations)} row(s)")
    print(f"  codes.csv        : {len(codes)} row(s)")

    print(f"\n[3] OBSERVATIONS BY TYPE")
    obs_by_type = defaultdict(int)
    for o in observations:
        obs_by_type[o['observation_type']] += 1
    for t, count in sorted(obs_by_type.items()):
        print(f"  {t:<30} : {count}")

    print(f"\n[4] REFERENTIAL INTEGRITY CHECKS")
    errors = 0

    # Check entity_ids in observations exist in entities
    entity_ids = {e['entity_id'] for e in entities}
    for o in observations:
        eid = o.get('entity_id', '').strip()
        if eid and eid not in entity_ids:
            print(f"  [ERROR] obs {o['obs_id']}: entity_id '{eid}' not in entities.csv")
            errors += 1

    # Check tech_ids in observations exist in technologies
    tech_ids = {t['tech_id'] for t in technologies}
    for o in observations:
        tid = o.get('tech_id', '').strip()
        if tid and tid not in tech_ids:
            print(f"  [ERROR] obs {o['obs_id']}: tech_id '{tid}' not in technologies.csv")
            errors += 1

    # Check observation_types exist in codes
    code_ids = {c['code_id'] for c in codes}
    for o in observations:
        ot = o.get('observation_type', '').strip()
        if ot and ot not in code_ids:
            print(f"  [ERROR] obs {o['obs_id']}: observation_type '{ot}' not in codes.csv")
            errors += 1

    if errors == 0:
        print(f"  All referential integrity checks PASSED.")
    else:
        print(f"  {errors} referential integrity error(s) found.")

    print(f"\n[5] PREDICTION ACCURACY ANALYSIS")
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    verified = [o for o in outcomes if o.get('confidence') == 'verified']
    print(f"  Viability predictions  : {len(predictions)}")
    print(f"  Actual outcomes logged : {len(outcomes)}")
    print(f"  Verified outcomes      : {len(verified)}")
    if predictions:
        rate = len(verified) / len(predictions) * 100
        print(f"  Verification coverage  : {rate:.0f}%")

    print(f"\n[6] ENTITY STATUS SUMMARY")
    status_counts = defaultdict(int)
    for e in entities:
        status_counts[e.get('status', 'unknown')] += 1
    for status, count in sorted(status_counts.items()):
        print(f"  {status:<20} : {count}")

    print(f"\n[7] TECHNOLOGY LIFECYCLE SUMMARY")
    lc_counts = defaultdict(int)
    for t in technologies:
        lc_counts[t.get('lifecycle_current', 'unknown')] += 1
    for lc, count in sorted(lc_counts.items()):
        print(f"  {lc:<20} : {count}")

    print(f"\n[8] COMPLETENESS CHECK")
    required_fields = ['study_id', 'title', 'author', 'date', 'type',
                       'subject_domain', 'methodology', 'source_file', 'abstract',
                       'license', 'importance', 'relevance', 'prescience']
    missing = 0
    for field in required_fields:
        val = s.get(field, '').strip()
        if not val:
            print(f"  [REVIEW] studies.csv missing field: {field}")
            missing += 1
    if missing == 0:
        print(f"  All {len(required_fields)} required fields present in studies.csv.")

    print(f"\n{'='*60}")
    print("VALIDATION COMPLETE")
    print(f"{'='*60}\n")


if __name__ == '__main__':
    main()
