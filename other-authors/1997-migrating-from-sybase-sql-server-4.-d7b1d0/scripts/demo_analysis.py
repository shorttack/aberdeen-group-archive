#!/usr/bin/env python3
"""
Demo Analysis: Migrating From Sybase SQL Server 4.9 To Informix (1997)
Study ID: 1997-migrating-from-sybase-sql-server-4.-d7b1d0
Aberdeen Group Archival Pipeline v13
"""

import csv
import json
from pathlib import Path
from collections import Counter, defaultdict

BASE_DIR = Path(__file__).parent.parent


def load_csv(filename):
    with open(BASE_DIR / "data" / filename, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_json(filename):
    with open(BASE_DIR / filename, encoding="utf-8") as f:
        return json.load(f)


def section(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")


def main():
    print("Aberdeen Group Study: Migrating From Sybase SQL Server 4.9")
    print("To Informix: An Attractive Alternative (1997)")
    print("Archival Package Demo Analysis")

    # Load data
    observations = load_csv("observations.csv")
    entities = load_csv("entities.csv")
    technologies = load_csv("technologies.csv")
    pkg = load_json("datapackage.json")

    section("Package Metadata")
    print(f"  Title:   {pkg['title']}")
    print(f"  Created: {pkg['created']}")
    print(f"  License: {pkg['licenses'][0]['name']}")
    print(f"  Resources: {len(pkg['resources'])}")

    section("Observation Summary")
    obs_types = Counter(o["observation_type"] for o in observations)
    for otype, count in sorted(obs_types.items(), key=lambda x: -x[1]):
        print(f"  {otype:<35} {count:>3}")
    print(f"\n  Total observations: {len(observations)}")

    section("Predictions vs. Actual Outcomes")
    predictions = [o for o in observations if o["observation_type"] == "viability-prediction"]
    outcomes = [o for o in observations if o["observation_type"] == "actual-outcome"]
    print(f"  Viability predictions: {len(predictions)}")
    print(f"  Actual outcomes:       {len(outcomes)}")
    print()
    for pred in predictions:
        print(f"  PREDICTION: {pred['metric_name']}")
        print(f"    Value:      {pred['metric_value']}")
        print(f"    Confidence: {pred['confidence']}")
        # Find matching outcome
        for out in outcomes:
            if out["metric_name"] == pred["metric_name"]:
                print(f"    OUTCOME:    {out['metric_value']}")
        print()

    section("Entity Status (Post-1997)")
    for ent in entities:
        status_str = f"[{ent['status']}]"
        successor_str = f"-> {ent['successor']}" if ent["successor"] else ""
        print(f"  {ent['entity_name']:<40} {status_str:<15} {successor_str}")

    section("Technology Lifecycle Analysis")
    lifecycle_current = Counter(t["lifecycle_current"] for t in technologies)
    print("  Current lifecycle states:")
    for state, count in sorted(lifecycle_current.items(), key=lambda x: -x[1]):
        print(f"    {state:<35} {count:>2}")

    section("Key Findings")
    key_obs = [o for o in observations if o["confidence"] == "high"]
    print(f"  High-confidence observations: {len(key_obs)}")
    print()
    for obs in key_obs[:5]:
        print(f"  [{obs['observation_type']}] {obs['metric_name']}")
        print(f"    -> {obs['metric_value'][:80]}")

    section("Prescience Assessment")
    studies_file = BASE_DIR / "data" / "studies.csv"
    with open(studies_file, newline="", encoding="utf-8") as f:
        study = list(csv.DictReader(f))[0]
    print(f"  Importance:  {study['importance']}/10 — {study['importance_rationale'][:80]}...")
    print(f"  Relevance:   {study['relevance']}/10 — {study['relevance_rationale'][:80]}...")
    print(f"  Prescience:  {study['prescience']}/10 — {study['prescience_rationale'][:80]}...")

    print("\n" + "="*60)
    print("  Analysis complete.")
    print("="*60)


if __name__ == "__main__":
    main()
