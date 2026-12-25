#!/usr/bin/env python3
"""
demo_analysis.py — Validation and analysis script for:
  Pilot Internet Publisher: A Foundation for Web-Enabled OLAP
  Study ID: pilot-internet-publisher-51e601
  Archival Ingest Skill v13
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
    print("ARCHIVAL INGEST v13 — Demo Analysis")
    print("Study: Pilot Internet Publisher: A Foundation for Web-Enabled OLAP")
    print("=" * 60)

    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    # Summary statistics
    print(f"\n[SUMMARY]")
    print(f"  Studies:      {len(studies)}")
    print(f"  Entities:     {len(entities)}")
    print(f"  Technologies: {len(technologies)}")
    print(f"  Observations: {len(observations)}")
    print(f"  Codes:        {len(codes)}")

    s = studies[0]
    print(f"\n[STUDY RECORD]")
    print(f"  Title:        {s['title']}")
    print(f"  Author:       {s['author']}")
    print(f"  Date:         {s['date']}")
    print(f"  Importance:   {s['importance']}")
    print(f"  Relevance:    {s['relevance']}")
    print(f"  Prescience:   {s['prescience']}")

    # Observation type breakdown
    obs_types = {}
    for obs in observations:
        t = obs['observation_type']
        obs_types[t] = obs_types.get(t, 0) + 1
    print(f"\n[OBSERVATIONS BY TYPE]")
    for k, v in sorted(obs_types.items()):
        print(f"  {k}: {v}")

    # Market data summary
    print(f"\n[MARKET DATA OBSERVATIONS]")
    market_obs = [o for o in observations if o['observation_type'] == 'market-data']
    for o in market_obs:
        print(f"  {o['metric_name']}: {o['metric_value']}")

    # Referential integrity checks
    print(f"\n[REFERENTIAL INTEGRITY]")
    errors = 0

    entity_ids = {e['entity_id'] for e in entities}
    tech_ids = {t['tech_id'] for t in technologies}
    code_ids = {c['code_id'] for c in codes}

    for obs in observations:
        eid = obs.get('entity_id', '').strip()
        if eid and eid not in entity_ids:
            print(f"  [ERROR] entity_id '{eid}' in observations not found in entities.csv")
            errors += 1
        tid = obs.get('tech_id', '').strip()
        if tid and tid not in tech_ids:
            print(f"  [ERROR] tech_id '{tid}' in observations not found in technologies.csv")
            errors += 1
        otype = obs.get('observation_type', '').strip()
        if otype and otype not in code_ids:
            print(f"  [ERROR] observation_type '{otype}' not found in codes.csv")
            errors += 1
        mcode = obs.get('methodology_code', '').strip()
        if mcode and mcode not in code_ids:
            print(f"  [ERROR] methodology_code '{mcode}' not found in codes.csv")
            errors += 1

    if errors == 0:
        print(f"  PASS — All referential integrity checks passed.")
    else:
        print(f"  FAIL — {errors} referential integrity error(s) found.")

    # Prediction accuracy
    print(f"\n[PREDICTION ACCURACY]")
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    print(f"  Viability predictions: {len(predictions)}")
    print(f"  Actual outcomes:       {len(outcomes)}")
    if predictions:
        print(f"\n  Prediction 1: '{predictions[0]['metric_name']}'")
        print(f"    Claimed: {predictions[0]['metric_value'][:80]}...")
        if len(outcomes) >= 1:
            print(f"    Outcome: {outcomes[0]['metric_value'][:80]}...")
    if len(predictions) > 1:
        print(f"\n  Prediction 2: '{predictions[1]['metric_name']}'")
        print(f"    Claimed: {predictions[1]['metric_value'][:80]}...")
        if len(outcomes) >= 2:
            print(f"    Outcome: {outcomes[1]['metric_value'][:80]}...")
    print(f"\n  Prescience rating: {s['prescience']} — {s['prescience_rationale'][:100]}...")

    # Technology lifecycle analysis
    print(f"\n[TECHNOLOGY LIFECYCLE ANALYSIS]")
    for tech in technologies:
        print(f"  {tech['tech_name']}: {tech['lifecycle_at_study']} (1997) -> {tech['lifecycle_current']} (2026)")

    print(f"\n[COMPLETENESS CHECK]")
    required_fields = ['study_id', 'title', 'author', 'date', 'type', 'subject_domain', 'license']
    for field in required_fields:
        val = s.get(field, '').strip()
        status = 'OK' if val else '[REVIEW] MISSING'
        print(f"  {field}: {status}")

    print(f"\n{'=' * 60}")
    print(f"Validation complete. Errors: {errors}")
    print(f"{'=' * 60}")
    return 0 if errors == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
