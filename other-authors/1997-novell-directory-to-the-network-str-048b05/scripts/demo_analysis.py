"""
Demo Analysis Script
Aberdeen Group: Directory to the Network (1997)
Study ID: 1997-novell-directory-to-the-network-str-048b05

Demonstrates loading and analyzing the Frictionless Data Package.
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

def load_json(filename):
    path = os.path.join(BASE_DIR, filename)
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def main():
    print("=" * 70)
    print("Aberdeen Group (1997): Directory to the Network")
    print("Study ID: 1997-novell-directory-to-the-network-str-048b05")
    print("=" * 70)

    # Load study metadata
    studies = load_csv("studies.csv")
    study = studies[0]
    print(f"\nTitle:      {study['title']}")
    print(f"Author:     {study['author']}")
    print(f"Date:       {study['date']}")
    print(f"Type:       {study['type']}")
    print(f"Domain:     {study['subject_domain']}")
    print(f"Importance: {study['importance']}/5 — {study['importance_rationale'][:80]}...")
    print(f"Relevance:  {study['relevance']}/5 — {study['relevance_rationale'][:80]}...")
    print(f"Prescience: {study['prescience']}/5 — {study['prescience_rationale'][:80]}...")

    # Entities summary
    entities = load_csv("entities.csv")
    print(f"\n--- Entities ({len(entities)}) ---")
    for e in entities:
        print(f"  {e['entity_name']:35s} [{e['entity_type']:20s}] Status: {e['status']}")

    # Technologies summary
    techs = load_csv("technologies.csv")
    print(f"\n--- Technologies ({len(techs)}) ---")
    for t in techs:
        print(f"  {t['tech_name']:40s} | At study: {t['lifecycle_at_study']:12s} | Now: {t['lifecycle_current']}")

    # Observations analysis
    obs = load_csv("observations.csv")
    print(f"\n--- Observations ({len(obs)}) ---")
    type_counts = Counter(o["observation_type"] for o in obs)
    for obs_type, count in sorted(type_counts.items(), key=lambda x: -x[1]):
        print(f"  {obs_type:35s}: {count}")

    predictions = [o for o in obs if o["observation_type"] == "viability-prediction"]
    outcomes = [o for o in obs if o["observation_type"] == "actual-outcome"]
    print(f"\n  Predictions:    {len(predictions)}")
    print(f"  Outcomes:       {len(outcomes)}")

    print("\n--- Prediction / Outcome Pairs ---")
    for p in predictions:
        print(f"\n  PREDICTION [{p['year_observed']}]: {p['metric_name']}")
        print(f"    Value: {p['metric_value'][:80]}")
    for o in outcomes:
        print(f"\n  OUTCOME [{o['year_observed']}]: {o['metric_name']}")
        print(f"    Value: {o['metric_value'][:80]}")

    # Technology lifecycle shift
    print("\n--- Technology Lifecycle Changes (Study Era → Current) ---")
    for t in techs:
        if t["lifecycle_at_study"] != t["lifecycle_current"]:
            print(f"  {t['tech_name']:40s}: {t['lifecycle_at_study']} → {t['lifecycle_current']}")

    print("\n" + "=" * 70)
    print("Analysis complete.")

if __name__ == "__main__":
    main()
