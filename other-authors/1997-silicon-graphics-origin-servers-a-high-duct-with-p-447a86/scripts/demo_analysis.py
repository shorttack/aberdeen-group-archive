#!/usr/bin/env python3
"""
Demo analysis script for:
  Silicon Graphics Origin Servers: A Highly Scalable Product With Potential For The Enterprise
  Aberdeen Group (Wayne Kernochan), 1997
  Archival Ingest Skill v13
"""
import os, csv, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_csv(name):
    path = os.path.join(BASE, 'data', f'{name}.csv')
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def main():
    print("=" * 60)
    print("Silicon Graphics Origin Servers — Analysis")
    print("=" * 60)
    studies = load_csv('studies')
    entities = load_csv('entities')
    technologies = load_csv('technologies')
    observations = load_csv('observations')
    codes = load_csv('codes')

    s = studies[0]
    print(f"\nStudy: {s['title'][:60]}...")
    print(f"Author: {s['author']}, Date: {s['date']}")
    print(f"Importance: {s['importance']} | Relevance: {s['relevance']} | Prescience: {s['prescience']}")
    print(f"\nNote: Short abstract (267 words) — fewer observations than full-text studies")

    print(f"\nEntities: {len(entities)}")
    for e in entities:
        status = f"[{e['status']}]"
        succ = f" -> {e['successor']}" if e['successor'] else ""
        print(f"  {e['entity_name']} {status}{succ}")

    obs_types = {}
    for o in observations:
        obs_types[o['observation_type']] = obs_types.get(o['observation_type'], 0) + 1
    print(f"\nObservations ({len(observations)}) by type:")
    for ot, cnt in sorted(obs_types.items()):
        print(f"  {ot}: {cnt}")

    # Integrity
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids = {t['tech_id'] for t in technologies}
    code_ids = {c['code_id'] for c in codes}
    errors = []
    for o in observations:
        if o['entity_id'] and o['entity_id'] not in entity_ids:
            errors.append(f"Missing entity: {o['entity_id']}")
        if o['tech_id'] and o['tech_id'] not in tech_ids:
            errors.append(f"Missing tech: {o['tech_id']}")
        if o['observation_type'] not in code_ids:
            errors.append(f"Missing obs type: {o['observation_type']}")
        if o['methodology_code'] and o['methodology_code'] not in code_ids:
            errors.append(f"Missing method: {o['methodology_code']}")
    print("\n--- Referential Integrity ---")
    if errors:
        for e in errors: print(f"  [ERROR] {e}")
        sys.exit(1)
    else:
        print("  PASS")

    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    actuals = [o for o in observations if o['observation_type'] == 'actual-outcome']
    verified = [a for a in actuals if a['confidence'] == 'verified']
    print(f"\n--- Prediction Accuracy ---")
    print(f"  Predictions: {len(predictions)} | Actuals: {len(actuals)} | Verified: {len(verified)}")
    if predictions:
        print(f"  Rate: {len(verified)/len(predictions)*100:.0f}%")
        print("  NOTE: SGI failed to overcome workstation-culture barriers; Aberdeen's caution validated")
    print("\nDone.")

if __name__ == '__main__':
    main()
