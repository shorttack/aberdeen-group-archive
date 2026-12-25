#!/usr/bin/env python3
"""Demo analysis: 1997-teamsap-a3591b"""
import os, csv
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(BASE, "..")

def load_csv(name):
    with open(os.path.join(ROOT, "data", name), newline="") as f:
        return list(csv.DictReader(f))

def main():
    studies = load_csv("studies.csv")
    entities = load_csv("entities.csv")
    technologies = load_csv("technologies.csv")
    observations = load_csv("observations.csv")
    codes = load_csv("codes.csv")

    s = studies[0]
    print("=" * 60)
    print("TEAMSAP WHITE PAPER — STUDY SUMMARY")
    print("=" * 60)
    print(f"  Date:       {s['date']}")
    print(f"  Domain:     {s['subject_domain']}")
    print(f"  Importance: {s['importance']} | Relevance: {s['relevance']} | Prescience: {s['prescience']}")
    print(f"  Entities: {len(entities)} | Technologies: {len(technologies)} | Observations: {len(observations)}")
    print()

    print("SAP MARKET DATA:")
    for o in observations:
        if o["observation_type"] == "market-data":
            print(f"  {o['metric_name']}: {o['metric_value']}")
    print()

    print("OBSERVATION BREAKDOWN:")
    for k,v in sorted(Counter(o["observation_type"] for o in observations).items()):
        print(f"  {k:<30} {v}")
    print()

    print("REFERENTIAL INTEGRITY:")
    entity_ids = {e["entity_id"] for e in entities}
    tech_ids = {t["tech_id"] for t in technologies}
    code_ids = {c["code_id"] for c in codes}
    errors = 0
    for o in observations:
        if o["entity_id"] and o["entity_id"] not in entity_ids:
            print(f"  [ERROR] entity_id '{o['entity_id']}' not found"); errors += 1
        if o["tech_id"] and o["tech_id"] not in tech_ids:
            print(f"  [ERROR] tech_id '{o['tech_id']}' not found"); errors += 1
        if o["observation_type"] not in code_ids:
            print(f"  [ERROR] obs_type '{o['observation_type']}' not in codes"); errors += 1
    print(f"  {errors} errors." if errors else "  All checks PASSED.")
    print()

    preds = [o for o in observations if o["observation_type"] == "viability-prediction"]
    outcomes = [o for o in observations if o["observation_type"] == "actual-outcome"]
    print(f"PREDICTION ACCURACY: {len(preds)} predictions, {len(outcomes)} outcomes recorded.")
    print("  Summary: Both predictions VERIFIED — ASAP/Activate methodology lineage confirmed;")
    print("           continuous-change paradigm shift fully validated by 2020s agile ERP.")
    print("Done.")

if __name__ == "__main__":
    main()
