#!/usr/bin/env python3
"""
demo_analysis.py — Validation and summary script for 1998-y2k-report-f512fb
Aberdeen Group Archive — Archival Ingest Skill v13
"""
import os
import csv
import sys
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, '..', 'data')


def load_csv(filename):
    path = os.path.join(DATA, filename)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 60)
    print("Aberdeen Group Archive — Study Package Validation")
    print("Study ID: 1998-y2k-report-f512fb")
    print("=" * 60)

    # Load all tables
    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    # --- Study summary ---
    s = studies[0]
    print(f"\nTitle:   {s['title']}")
    print(f"Author:  {s['author']}")
    print(f"Date:    {s['date']}")
    print(f"Domain:  {s['subject_domain']}")
    print(f"Importance: {s['importance']} — {s['importance_rationale'][:80]}...")
    print(f"Relevance:  {s['relevance']} — {s['relevance_rationale'][:80]}...")
    print(f"Prescience: {s['prescience']} — {s['prescience_rationale'][:80]}...")

    # --- Row counts ---
    print(f"\nRow counts:")
    print(f"  studies.csv:      {len(studies)}")
    print(f"  entities.csv:     {len(entities)}")
    print(f"  technologies.csv: {len(technologies)}")
    print(f"  observations.csv: {len(observations)}")
    print(f"  codes.csv:        {len(codes)}")

    # --- Observation type breakdown ---
    obs_types = defaultdict(int)
    for o in observations:
        obs_types[o['observation_type']] += 1
    print(f"\nObservation types:")
    for otype, count in sorted(obs_types.items(), key=lambda x: -x[1]):
        print(f"  {otype:<30} {count}")

    # --- Referential integrity: entity_ids ---
    entity_ids = {e['entity_id'] for e in entities}
    entity_ids.add('')  # nullable
    bad_entities = [o['obs_id'] for o in observations if o['entity_id'] not in entity_ids]
    if bad_entities:
        print(f"\n[FAIL] Orphaned entity_ids in observations: {bad_entities}")
    else:
        print(f"\n[PASS] All entity_id references valid")

    # --- Referential integrity: tech_ids ---
    tech_ids = {t['tech_id'] for t in technologies}
    tech_ids.add('')  # nullable
    bad_techs = [o['obs_id'] for o in observations if o['tech_id'] not in tech_ids]
    if bad_techs:
        print(f"[FAIL] Orphaned tech_ids in observations: {bad_techs}")
    else:
        print(f"[PASS] All tech_id references valid")

    # --- Code coverage ---
    valid_obs_types = {c['code_id'] for c in codes if c['code_type'] == 'observation_type'}
    bad_obs_types = [o['obs_id'] for o in observations if o['observation_type'] not in valid_obs_types]
    if bad_obs_types:
        print(f"[FAIL] Unknown observation_types: {bad_obs_types}")
    else:
        print(f"[PASS] All observation_type codes defined in codes.csv")

    valid_method = {c['code_id'] for c in codes if c['code_type'] == 'methodology'}
    bad_methods = [o['obs_id'] for o in observations if o['methodology_code'] not in valid_method]
    if bad_methods:
        print(f"[FAIL] Unknown methodology_codes: {bad_methods}")
    else:
        print(f"[PASS] All methodology_code references valid")

    # --- Prediction accuracy ---
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    actuals = [o for o in observations if o['observation_type'] == 'actual-outcome']
    if predictions:
        print(f"\nPrediction accuracy assessment:")
        print(f"  viability-prediction rows: {len(predictions)}")
        print(f"  actual-outcome rows:       {len(actuals)}")
        print(f"  Prediction-outcome pairs: {min(len(predictions), len(actuals))}")
        verified = [a for a in actuals if a['confidence'] == 'verified']
        print(f"  Verified outcomes:        {len(verified)}")
        print(f"  Prescience rating: {s['prescience']} (mixed — Y2K disaster prediction was overstated but urgency was validated)")

    # --- Completeness check ---
    required_fields = ['study_id', 'title', 'author', 'date', 'type', 'subject_domain',
                       'methodology', 'source_file', 'abstract', 'license',
                       'importance', 'relevance', 'prescience']
    missing = [f for f in required_fields if not s.get(f)]
    if missing:
        print(f"\n[REVIEW] Missing required study fields: {missing}")
    else:
        print(f"[PASS] All required study fields present")

    print("\n" + "=" * 60)
    print("Validation complete.")
    print("=" * 60)


if __name__ == '__main__':
    main()
