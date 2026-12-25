"""
demo_analysis.py — Validation script for:
  Second-Generation PDAs: It's High Time for Wireless
  (2002-second-generation-pdas-it-s-high-time-for-wireless-c6563f)
  Aberdeen Group InSight, March 25, 2002

Validates referential integrity, code coverage, and prediction accuracy.
"""

import os
import csv
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, '..', 'data')


def load_csv(filename):
    path = os.path.join(DATA, filename)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 60)
    print("Aberdeen Group Archive — Frictionless Data Package")
    print("Study: Second-Generation PDAs: It's High Time for Wireless (2002)")
    print("=" * 60)

    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    print(f"\n[1] Study Summary")
    s = studies[0]
    print(f"    Title      : {s['title']}")
    print(f"    Author     : {s['author']}")
    print(f"    Date       : {s['date']}")
    print(f"    Importance : {s['importance']}")
    print(f"    Relevance  : {s['relevance']}")
    print(f"    Prescience : {s['prescience']}")

    print(f"\n[2] Table Row Counts")
    print(f"    studies.csv       : {len(studies)}")
    print(f"    entities.csv      : {len(entities)}")
    print(f"    technologies.csv  : {len(technologies)}")
    print(f"    observations.csv  : {len(observations)}")
    print(f"    codes.csv         : {len(codes)}")

    print(f"\n[3] Entity Status Summary")
    for e in entities:
        succ = e['successor'] if e['successor'] else '—'
        print(f"    {e['entity_name']:<35} status={e['status']:<12} successor={succ}")

    print(f"\n[4] Technology Lifecycle Changes")
    for t in technologies:
        print(f"    {t['tech_name']:<40} {t['lifecycle_at_study']:<15} -> {t['lifecycle_current']}")

    print(f"\n[5] Observations by Type")
    type_counts = {}
    for obs in observations:
        t = obs['observation_type']
        type_counts[t] = type_counts.get(t, 0) + 1
    for t, c in sorted(type_counts.items()):
        print(f"    {t:<30} {c}")

    print(f"\n[6] Referential Integrity Checks")
    errors = 0
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids = {t['tech_id'] for t in technologies}
    code_ids = {c['code_id'] for c in codes}

    for obs in observations:
        eid = obs['entity_id'].strip()
        if eid and eid not in entity_ids:
            print(f"    [ERROR] entity_id '{eid}' not found in entities.csv")
            errors += 1
        tid = obs['tech_id'].strip()
        if tid and tid not in tech_ids:
            print(f"    [ERROR] tech_id '{tid}' not found in technologies.csv")
            errors += 1
        otype = obs['observation_type'].strip()
        if otype and otype not in code_ids:
            print(f"    [ERROR] observation_type '{otype}' not found in codes.csv")
            errors += 1
        mcode = obs['methodology_code'].strip()
        if mcode and mcode not in code_ids:
            print(f"    [ERROR] methodology_code '{mcode}' not found in codes.csv")
            errors += 1

    if errors == 0:
        print(f"    All referential integrity checks PASSED.")
    else:
        print(f"    {errors} integrity error(s) found.")

    print(f"\n[7] Prediction Accuracy")
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    verified = [o for o in outcomes if o['confidence'] == 'verified']
    print(f"    Viability predictions  : {len(predictions)}")
    print(f"    Actual outcomes        : {len(outcomes)}")
    print(f"    Verified               : {len(verified)}")
    if predictions:
        rate = len(verified) / len(predictions) * 100
        print(f"    Verification rate      : {rate:.0f}%")
    print(f"    Prescience rating      : {s['prescience']}")
    print(f"    Note: Wireless enterprise mobility vision was correct;")
    print(f"          smartphones (iPhone 2007) became the ultimate delivery vehicle.")

    print(f"\n{'=' * 60}")
    print("Validation complete.")
    return 0 if errors == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
