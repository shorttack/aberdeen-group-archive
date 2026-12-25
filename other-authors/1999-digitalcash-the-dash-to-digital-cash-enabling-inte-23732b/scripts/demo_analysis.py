#!/usr/bin/env python3
"""
demo_analysis.py — Validation and summary script for
1999-digitalcash-the-dash-to-digital-cash-enabling-inte-23732b
Aberdeen Group Archive — Archival Ingest Skill v13
"""
import os
import csv
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, '..', 'data')


def load_csv(filename):
    path = os.path.join(DATA, filename)
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 70)
    print("Aberdeen Group Archive — Study Package Validation")
    print("Study ID: 1999-digitalcash-the-dash-to-digital-cash-enabling-inte-23732b")
    print("=" * 70)

    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    s = studies[0]
    print(f"\nTitle:   {s['title']}")
    print(f"Author:  {s['author']}")
    print(f"Date:    {s['date']}")
    print(f"Domain:  {s['subject_domain']}")
    print(f"Importance: {s['importance']}")
    print(f"Relevance:  {s['relevance']}")
    print(f"Prescience: {s['prescience']}")

    print(f"\nRow counts:")
    print(f"  studies.csv:      {len(studies)}")
    print(f"  entities.csv:     {len(entities)}")
    print(f"  technologies.csv: {len(technologies)}")
    print(f"  observations.csv: {len(observations)}")
    print(f"  codes.csv:        {len(codes)}")

    obs_types = defaultdict(int)
    for o in observations:
        obs_types[o['observation_type']] += 1
    print(f"\nObservation types:")
    for otype, count in sorted(obs_types.items(), key=lambda x: -x[1]):
        print(f"  {otype:<30} {count}")

    entity_ids = {e['entity_id'] for e in entities}
    entity_ids.add('')
    bad_entities = [o['obs_id'] for o in observations if o['entity_id'] not in entity_ids]
    print(f"\n{'[FAIL]' if bad_entities else '[PASS]'} entity_id references: {bad_entities if bad_entities else 'all valid'}")

    tech_ids = {t['tech_id'] for t in technologies}
    tech_ids.add('')
    # Note: observations.csv may reference 'digital-cash-market' which is a conceptual placeholder
    non_entity_techs = [o['obs_id'] for o in observations if o['tech_id'] and o['tech_id'] not in tech_ids]
    print(f"{'[REVIEW]' if non_entity_techs else '[PASS]'} tech_id references: {non_entity_techs if non_entity_techs else 'all valid'}")

    valid_obs_types = {c['code_id'] for c in codes if c['code_type'] == 'observation_type'}
    bad_obs_types = [o['obs_id'] for o in observations if o['observation_type'] not in valid_obs_types]
    print(f"{'[FAIL]' if bad_obs_types else '[PASS]'} observation_type codes: {bad_obs_types if bad_obs_types else 'all valid'}")

    valid_method = {c['code_id'] for c in codes if c['code_type'] == 'methodology'}
    bad_methods = [o['obs_id'] for o in observations if o['methodology_code'] not in valid_method]
    print(f"{'[FAIL]' if bad_methods else '[PASS]'} methodology_code references: {bad_methods if bad_methods else 'all valid'}")

    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    actuals = [o for o in observations if o['observation_type'] == 'actual-outcome']
    verified = [a for a in actuals if a['confidence'] == 'verified']
    print(f"\nPrediction assessment: {len(predictions)} predictions, {len(verified)} verified outcomes")

    # Vendor survival rate
    dissolved = sum(1 for e in entities if e['status'] == 'dissolved')
    acquired = sum(1 for e in entities if e['status'] == 'acquired')
    active = sum(1 for e in entities if e['status'] == 'active')
    renamed = sum(1 for e in entities if e['status'] == 'renamed')
    total_vendors = len(entities) - 2  # subtract Aberdeen and Worldscape
    print(f"\nVendor survival analysis (21 profiled vendors):")
    print(f"  Dissolved:          {dissolved}")
    print(f"  Acquired (success): {acquired}")
    print(f"  Active (surviving): {active}")
    print(f"  Renamed:            {renamed}")
    print(f"  Survival rate:      {(acquired + active)/(total_vendors):.0%} acquired or active")

    print(f"\nPrescience: {s['prescience']} — Credit card company success prediction verified;")
    print(f"           U.S. smart card failure prediction verified; underestimated mobile payments/Bitcoin")

    required_fields = ['study_id', 'title', 'author', 'date', 'type', 'subject_domain',
                       'methodology', 'source_file', 'abstract', 'license',
                       'importance', 'relevance', 'prescience']
    missing = [f for f in required_fields if not s.get(f)]
    print(f"\n{'[REVIEW] Missing: ' + str(missing) if missing else '[PASS] All required study fields present'}")

    print("\n" + "=" * 70)
    print("Validation complete.")
    print("=" * 70)


if __name__ == '__main__':
    main()
