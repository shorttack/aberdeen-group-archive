"""
Demo Analysis Script
Aberdeen Group: Object Databases Such As O2 ODMG (1997)
Study ID: 1997-object-databases-such-as-o2-odmg--t-c98c72
"""

import csv
import json
import os
from collections import Counter

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_csv(filename):
    path = os.path.join(BASE_DIR, "data", filename)
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def main():
    print("=" * 70)
    print("Aberdeen Group (1997): Object Databases Such As O2 ODMG")
    print("Study ID: 1997-object-databases-such-as-o2-odmg--t-c98c72")
    print("=" * 70)

    studies = load_csv("studies.csv")
    study = studies[0]
    print(f"\nTitle:      {study['title']}")
    print(f"Author:     {study['author']}")
    print(f"Date:       {study['date']}")
    print(f"Type:       {study['type']}")
    print(f"Importance: {study['importance']}/5")
    print(f"Relevance:  {study['relevance']}/5")
    print(f"Prescience: {study['prescience']}/5")

    entities = load_csv("entities.csv")
    print(f"\n--- Entities ({len(entities)}) ---")
    for e in entities:
        print(f"  {e['entity_name']:40s} Status: {e['status']}")

    techs = load_csv("technologies.csv")
    print(f"\n--- Technologies ({len(techs)}) ---")
    for t in techs:
        print(f"  {t['tech_name']:45s} | {t['lifecycle_at_study']} → {t['lifecycle_current']}")

    obs = load_csv("observations.csv")
    print(f"\n--- Observations ({len(obs)}) ---")
    type_counts = Counter(o["observation_type"] for o in obs)
    for obs_type, count in sorted(type_counts.items(), key=lambda x: -x[1]):
        print(f"  {obs_type:35s}: {count}")

    predictions = [o for o in obs if o["observation_type"] == "viability-prediction"]
    outcomes = [o for o in obs if o["observation_type"] == "actual-outcome"]
    print(f"\n  Predictions: {len(predictions)} | Outcomes: {len(outcomes)}")

    print("\n--- Key Market Data ---")
    for o in obs:
        if o["observation_type"] == "market-data":
            print(f"  [{o['year_observed']}] {o['metric_name']}: {o['metric_value'][:80]}")

    print("\n" + "=" * 70)
    print("Analysis complete.")

if __name__ == "__main__":
    main()
