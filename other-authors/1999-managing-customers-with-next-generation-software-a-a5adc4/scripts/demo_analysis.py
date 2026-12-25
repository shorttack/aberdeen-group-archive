"""
demo_analysis.py — Validation and analysis script for:
  Managing Customers with Next-Generation Software Applications: 1999 Edition
  Study ID: 1999-managing-customers-with-next-generation-software-a-a5adc4

Standalone script. Run from any directory:
  python scripts/demo_analysis.py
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
    print("Aberdeen Group Archive — Frictionless Data Package Validator")
    print("Study: Managing Customers with Next-Generation Software Apps: 1999")
    print("=" * 60)

    # Load all tables
    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    print(f"\n[1] Row counts")
    print(f"  studies.csv:      {len(studies)} row(s)")
    print(f"  entities.csv:     {len(entities)} row(s)")
    print(f"  technologies.csv: {len(technologies)} row(s)")
    print(f"  observations.csv: {len(observations)} row(s)")
    print(f"  codes.csv:        {len(codes)} row(s)")

    # Study summary
    print(f"\n[2] Study record")
    s = studies[0]
    print(f"  Title:      {s['title']}")
    print(f"  Author:     {s['author']}")
    print(f"  Date:       {s['date']}")
    print(f"  Domain:     {s['subject_domain']}")
    print(f"  Importance: {s['importance']}")
    print(f"  Relevance:  {s['relevance']}")
    print(f"  Prescience: {s['prescience']}")

    # Referential integrity: entity_ids in observations
    errors = []
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids = {t['tech_id'] for t in technologies}
    code_ids = {c['code_id'] for c in codes}

    print(f"\n[3] Referential integrity checks")
    for obs in observations:
        eid = obs.get('entity_id', '').strip()
        if eid and eid not in entity_ids:
            errors.append(f"  MISSING entity_id '{eid}' in obs {obs['obs_id']}")
        tid = obs.get('tech_id', '').strip()
        if tid and tid not in tech_ids:
            errors.append(f"  MISSING tech_id '{tid}' in obs {obs['obs_id']}")
        otype = obs.get('observation_type', '').strip()
        if otype and otype not in code_ids:
            errors.append(f"  MISSING observation_type code '{otype}' in obs {obs['obs_id']}")
        mcode = obs.get('methodology_code', '').strip()
        if mcode and mcode not in code_ids:
            errors.append(f"  MISSING methodology_code '{mcode}' in obs {obs['obs_id']}")

    if errors:
        print(f"  FAILED — {len(errors)} integrity error(s):")
        for e in errors:
            print(e)
    else:
        print(f"  PASSED — all entity_ids, tech_ids, and codes are valid")

    # Observation type breakdown
    print(f"\n[4] Observation breakdown by type")
    type_counts = {}
    for obs in observations:
        t = obs.get('observation_type', 'unknown')
        type_counts[t] = type_counts.get(t, 0) + 1
    for k, v in sorted(type_counts.items(), key=lambda x: -x[1]):
        print(f"  {k:30s}: {v}")

    # Prediction accuracy
    print(f"\n[5] Prediction accuracy")
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    print(f"  Viability predictions: {len(predictions)}")
    print(f"  Actual outcomes:       {len(outcomes)}")
    verified = [o for o in outcomes if o['confidence'] == 'verified']
    if predictions:
        pct = 100 * len(verified) / max(len(predictions), 1)
        print(f"  Verified outcomes:     {len(verified)} ({pct:.0f}% of predictions have verified outcomes)")

    # Entity status breakdown
    print(f"\n[6] Entity status breakdown")
    status_counts = {}
    for e in entities:
        st = e.get('status', 'unknown')
        status_counts[st] = status_counts.get(st, 0) + 1
    for k, v in sorted(status_counts.items(), key=lambda x: -x[1]):
        print(f"  {k:20s}: {v}")

    print(f"\n[7] Completeness check on studies.csv")
    required_fields = ['study_id','title','author','date','type','subject_domain',
                       'methodology','source_file','abstract','license',
                       'importance','importance_rationale','relevance',
                       'relevance_rationale','prescience','prescience_rationale']
    missing = [f for f in required_fields if not s.get(f, '').strip()]
    if missing:
        print(f"  FAILED — missing fields: {missing}")
    else:
        print(f"  PASSED — all {len(required_fields)} required fields populated")

    print(f"\n{'=' * 60}")
    print(f"Validation complete. {'PASSED' if not errors and not missing else 'REVIEW REQUIRED'}")
    print(f"{'=' * 60}")
    return 0 if not errors and not missing else 1

if __name__ == '__main__':
    sys.exit(main())
