#!/usr/bin/env python3
"""
Demo Analysis Script — Oracle8: The Database For Network Computing (1997)
Author: Peter S. Kastner, Aberdeen Group
Archival Ingest Skill v13
"""

import os, csv, sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_csv(filename):
    with open(os.path.join(BASE_DIR, 'data', filename), newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def main():
    print("=" * 60)
    print("ARCHIVAL DATASET VALIDATION")
    print("Oracle8: The Database For Network Computing (1997)")
    print("Author: Peter S. Kastner, Aberdeen Group")
    print("=" * 60)

    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    s = studies[0]
    print(f"\n[1] STUDY: {s['title']}")
    print(f"  Author     : {s['author']}")
    print(f"  Importance : {s['importance']}")
    print(f"  Relevance  : {s['relevance']}")
    print(f"  Prescience : {s['prescience']}")

    print(f"\n[2] COUNTS: {len(entities)} entities, {len(technologies)} technologies, {len(observations)} observations")

    print(f"\n[3] OBSERVATIONS BY TYPE")
    obs_types = {}
    for o in observations:
        obs_types[o['observation_type']] = obs_types.get(o['observation_type'], 0) + 1
    for t, n in sorted(obs_types.items()):
        print(f"  {t:<30}: {n}")

    print(f"\n[4] BENCHMARK RESULTS")
    for o in observations:
        if o['observation_type'] == 'benchmark-result':
            print(f"  [{o['obs_id'][-7:]}] {o['metric_name']}: {o['metric_value'][:70]}")

    print(f"\n[5] REFERENTIAL INTEGRITY")
    errors = 0
    eids = {e['entity_id'] for e in entities} | {''}
    tids = {t['tech_id'] for t in technologies} | {''}
    cids = {c['code_id'] for c in codes}
    for o in observations:
        if o['entity_id'] and o['entity_id'] not in eids:
            print(f"  FAIL: entity {o['entity_id']}"); errors += 1
        if o['tech_id'] and o['tech_id'] not in tids:
            print(f"  FAIL: tech {o['tech_id']}"); errors += 1
        if o['observation_type'] not in cids:
            print(f"  FAIL: obs_type {o['observation_type']}"); errors += 1
        if o['methodology_code'] not in cids:
            print(f"  FAIL: method {o['methodology_code']}"); errors += 1
    if errors == 0:
        print("  All checks PASSED.")

    print(f"\n[6] PREDICTION ACCURACY (PSK)")
    preds = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    for p in preds:
        match = next((o for o in outcomes if o['metric_name'] == p['metric_name']), None)
        if match:
            print(f"  Prediction : {p['metric_name']}")
            print(f"    Claimed  : {p['metric_value'][:80]}")
            print(f"    Outcome  : {match['metric_value'][:80]}")
            print(f"    Status   : {match['confidence']}")

    print("\n" + "=" * 60)
    return 0 if errors == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
