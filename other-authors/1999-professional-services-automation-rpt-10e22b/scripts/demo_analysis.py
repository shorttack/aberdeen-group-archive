"""
demo_analysis.py — Validation and analysis script for:
  Professional Services Automation: Increasing Efficiencies and Profitability
  Study ID: 1999-professional-services-automation-rpt-10e22b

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
    print("Study: Professional Services Automation (1999)")
    print("=" * 60)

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

    s = studies[0]
    print(f"\n[2] Study record")
    print(f"  Title:      {s['title'][:80]}...")
    print(f"  Author:     {s['author']}")
    print(f"  Date:       {s['date']}")
    print(f"  Importance: {s['importance']}")
    print(f"  Prescience: {s['prescience']}")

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
            errors.append(f"  MISSING observation_type code '{otype}'")
        mcode = obs.get('methodology_code', '').strip()
        if mcode and mcode not in code_ids:
            errors.append(f"  MISSING methodology_code '{mcode}'")

    if errors:
        print(f"  FAILED — {len(errors)} integrity error(s):")
        for e in errors:
            print(e)
    else:
        print(f"  PASSED — all entity_ids, tech_ids, and codes are valid")

    print(f"\n[4] Observation type breakdown")
    type_counts = {}
    for obs in observations:
        t = obs.get('observation_type', 'unknown')
        type_counts[t] = type_counts.get(t, 0) + 1
    for k, v in sorted(type_counts.items(), key=lambda x: -x[1]):
        print(f"  {k:30s}: {v}")

    print(f"\n[5] Entity status breakdown")
    status_counts = {}
    for e in entities:
        st = e.get('status', 'unknown')
        status_counts[st] = status_counts.get(st, 0) + 1
    for k, v in sorted(status_counts.items(), key=lambda x: -x[1]):
        print(f"  {k:20s}: {v}")

    required_fields = ['study_id','title','author','date','type','subject_domain',
                       'methodology','source_file','abstract','license',
                       'importance','importance_rationale','relevance',
                       'relevance_rationale','prescience','prescience_rationale']
    missing = [f for f in required_fields if not s.get(f, '').strip()]
    print(f"\n[6] Completeness: {'PASSED' if not missing else 'FAILED — ' + str(missing)}")

    print(f"\n{'=' * 60}")
    print(f"Validation complete. {'PASSED' if not errors and not missing else 'REVIEW REQUIRED'}")
    return 0 if not errors and not missing else 1

if __name__ == '__main__':
    sys.exit(main())
