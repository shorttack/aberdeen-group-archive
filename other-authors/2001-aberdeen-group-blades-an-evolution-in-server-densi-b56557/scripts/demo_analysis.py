"""
demo_analysis.py — Validation and analysis script for:
Blades: An Evolution in Server Density (b56557)
Aberdeen Group Archive v13
"""

import os
import csv
from collections import Counter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(BASE_DIR, "data")


def load_csv(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 60)
    print("Aberdeen Group Archive — Demo Analysis")
    print("Study: Blades: An Evolution in Server Density (b56557)")
    print("=" * 60)

    studies = load_csv("studies.csv")
    entities = load_csv("entities.csv")
    technologies = load_csv("technologies.csv")
    observations = load_csv("observations.csv")
    codes = load_csv("codes.csv")

    # Study summary
    s = studies[0]
    print(f"\nStudy ID:    {s['study_id']}")
    print(f"Title:       {s['title']}")
    print(f"Author:      {s['author']}")
    print(f"Date:        {s['date']}")
    print(f"Type:        {s['type']}")
    print(f"Domain:      {s['subject_domain']}")
    print(f"Importance:  {s['importance']}")
    print(f"Relevance:   {s['relevance']}")
    print(f"Prescience:  {s['prescience']}")

    print(f"\nEntities:    {len(entities)}")
    print(f"Technologies:{len(technologies)}")
    print(f"Observations:{len(observations)}")

    # Observation type breakdown
    print("\nObservations by type:")
    obs_types = Counter(o["observation_type"] for o in observations)
    for ot, cnt in sorted(obs_types.items()):
        print(f"  {ot:30s}: {cnt}")

    # Referential integrity
    print("\n--- Referential Integrity Checks ---")
    entity_ids = {e["entity_id"] for e in entities} | {""}
    tech_ids = {t["tech_id"] for t in technologies} | {""}
    code_ids = {c["code_id"] for c in codes}

    errors = 0
    for o in observations:
        if o["entity_id"] not in entity_ids:
            print(f"  [ERROR] obs {o['obs_id']}: entity_id '{o['entity_id']}' not in entities.csv")
            errors += 1
        if o["tech_id"] not in tech_ids:
            print(f"  [ERROR] obs {o['obs_id']}: tech_id '{o['tech_id']}' not in technologies.csv")
            errors += 1
        if o["observation_type"] not in code_ids:
            print(f"  [ERROR] obs {o['obs_id']}: observation_type '{o['observation_type']}' not in codes.csv")
            errors += 1
        if o["methodology_code"] not in code_ids:
            print(f"  [ERROR] obs {o['obs_id']}: methodology_code '{o['methodology_code']}' not in codes.csv")
            errors += 1

    if errors == 0:
        print("  All referential integrity checks PASSED.")

    # Prediction accuracy
    predictions = [o for o in observations if o["observation_type"] == "viability-prediction"]
    actuals = [o for o in observations if o["observation_type"] == "actual-outcome"]
    print(f"\n--- Prescience Assessment ---")
    print(f"  Viability predictions: {len(predictions)}")
    print(f"  Actual outcomes:       {len(actuals)}")
    print(f"  Prescience rating:     {s['prescience']}")
    print(f"  Rationale: {s['prescience_rationale']}")

    print("\n" + "=" * 60)
    print("Validation complete.")


if __name__ == "__main__":
    main()
