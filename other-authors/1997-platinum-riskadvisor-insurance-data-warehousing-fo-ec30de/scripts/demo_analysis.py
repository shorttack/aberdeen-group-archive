#!/usr/bin/env python3
"""
demo_analysis.py — Validation and analysis script for:
  PLATINUM RiskAdvisor: Insurance Data Warehousing For Intelligent Risk Management
  Study ID: platinum-riskadvisor-ec30de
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
    print("Study: PLATINUM RiskAdvisor: Insurance Data Warehousing")
    print("=" * 60)

    studies = load_csv('studies.csv')
    entities = load_csv('entities.csv')
    technologies = load_csv('technologies.csv')
    observations = load_csv('observations.csv')
    codes = load_csv('codes.csv')

    print(f"\n[SUMMARY]")
    print(f"  Studies:      {len(studies)}")
    print(f"  Entities:     {len(entities)}")
    print(f"  Technologies: {len(technologies)}")
    print(f"  Observations: {len(observations)}")
    print(f"  Codes:        {len(codes)}")

    s = studies[0]
    print(f"\n[STUDY RECORD]")
    print(f"  Title:        {s['title'][:60]}...")
    print(f"  Author:       {s['author']}")
    print(f"  Date:         {s['date']}")
    print(f"  Importance:   {s['importance']}")
    print(f"  Relevance:    {s['relevance']}")
    print(f"  Prescience:   {s['prescience']}")

    obs_types = {}
    for obs in observations:
        t = obs['observation_type']
        obs_types[t] = obs_types.get(t, 0) + 1
    print(f"\n[OBSERVATIONS BY TYPE]")
    for k, v in sorted(obs_types.items()):
        print(f"  {k}: {v}")

    print(f"\n[KEY MARKET DATA]")
    for obs in observations:
        if obs['observation_type'] == 'market-data':
            print(f"  {obs['metric_name']}: {obs['metric_value'][:70]}")

    print(f"\n[BENCHMARK RESULTS]")
    for obs in observations:
        if obs['observation_type'] == 'benchmark-result':
            print(f"  {obs['metric_name']}: {obs['metric_value'][:70]}")

    print(f"\n[REFERENTIAL INTEGRITY]")
    errors = 0
    entity_ids = {e['entity_id'] for e in entities}
    tech_ids = {t['tech_id'] for t in technologies}
    code_ids = {c['code_id'] for c in codes}

    for obs in observations:
        eid = obs.get('entity_id', '').strip()
        if eid and eid not in entity_ids:
            print(f"  [ERROR] entity_id '{eid}' not in entities.csv")
            errors += 1
        tid = obs.get('tech_id', '').strip()
        if tid and tid not in tech_ids:
            print(f"  [ERROR] tech_id '{tid}' not in technologies.csv")
            errors += 1
        otype = obs.get('observation_type', '').strip()
        if otype and otype not in code_ids:
            print(f"  [ERROR] observation_type '{otype}' not in codes.csv")
            errors += 1
        mcode = obs.get('methodology_code', '').strip()
        if mcode and mcode not in code_ids:
            print(f"  [ERROR] methodology_code '{mcode}' not in codes.csv")
            errors += 1

    if errors == 0:
        print(f"  PASS — All referential integrity checks passed.")
    else:
        print(f"  FAIL — {errors} error(s) found.")

    print(f"\n[PREDICTION ACCURACY]")
    predictions = [o for o in observations if o['observation_type'] == 'viability-prediction']
    outcomes = [o for o in observations if o['observation_type'] == 'actual-outcome']
    print(f"  Predictions: {len(predictions)} | Actual outcomes: {len(outcomes)}")
    for p in predictions:
        print(f"  PREDICT: {p['metric_name']}")
    for o in outcomes:
        print(f"  OUTCOME: {o['metric_name']} -> {o['metric_value'][:60]}...")
    print(f"  Prescience: {s['prescience']} — PLATINUM acquired by CA $3.5B 1999; concept validated")

    print(f"\n[TECHNOLOGY LIFECYCLE: STILL-ACTIVE vs OBSOLETE]")
    active = [t for t in technologies if t['lifecycle_current'] == 'active']
    obsolete = [t for t in technologies if t['lifecycle_current'] == 'obsolete']
    print(f"  Active in 2026: {len(active)} — {[t['tech_name'] for t in active]}")
    print(f"  Obsolete:       {len(obsolete)}")

    print(f"\n{'=' * 60}")
    print(f"Validation complete. Errors: {errors}")
    print(f"{'=' * 60}")
    return 0 if errors == 0 else 1

if __name__ == '__main__':
    sys.exit(main())
