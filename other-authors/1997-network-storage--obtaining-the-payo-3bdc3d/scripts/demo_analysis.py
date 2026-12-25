#!/usr/bin/env python3
"""
Demo Analysis: Network Storage: Obtaining the Payoff for Your Enterprise (1997)
Study ID: 1997-network-storage--obtaining-the-payo-3bdc3d
Aberdeen Group Archival Pipeline v13
"""

import csv
import json
from pathlib import Path
from collections import Counter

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
    print("Aberdeen Group: Network Storage: Obtaining the Payoff (1997)")
    print("Technology Viewpoint — Abstract Only")
    print("Archival Package Demo Analysis")

    observations = load_csv("observations.csv")
    entities = load_csv("entities.csv")
    technologies = load_csv("technologies.csv")

    section("Package Overview (Brief Study: Abstract Only)")
    print(f"  Observations: {len(observations)}")
    print(f"  Entities:     {len(entities)}")
    print(f"  Technologies: {len(technologies)}")
    print(f"  Source length: ~1,254 characters (abstract only)")

    section("Observation Types")
    obs_types = Counter(o["observation_type"] for o in observations)
    for otype, count in sorted(obs_types.items(), key=lambda x: -x[1]):
        print(f"  {otype:<35} {count:>3}")

    section("Framework Factors Identified")
    factors = [o for o in observations if o["observation_type"] == "framework-factor"]
    print("  Hill's three network storage requirements:")
    for f in factors:
        factor_name = f["metric_name"].replace("network_storage_framework_factor_", "").upper()
        print(f"    - {factor_name}")

    section("Predictions vs. Actual Outcomes")
    predictions = [o for o in observations if o["observation_type"] == "viability-prediction"]
    outcomes = [o for o in observations if o["observation_type"] == "actual-outcome"]
    print(f"  Predictions: {len(predictions)}  |  Outcomes: {len(outcomes)}")
    for pred in predictions:
        print(f"\n  PRED [{pred['year_observed']}]: {pred['metric_value'][:70]}")
        for out in outcomes:
            if out["metric_name"] == pred["metric_name"]:
                print(f"  OUT  [{out['year_observed']}]: {out['metric_value'][:70]}")

    section("Technology Evolution: DAS -> NAS/SAN -> Cloud")
    techs_by_era = sorted(technologies, key=lambda t: t["lifecycle_at_study"])
    print(f"  {'Technology':<35} {'At Study':<20} {'Current'}")
    print(f"  {'-'*35} {'-'*20} {'-'*20}")
    for tech in techs_by_era:
        print(f"  {tech['tech_name']:<35} {tech['lifecycle_at_study']:<20} {tech['lifecycle_current']}")

    section("Study Scores")
    studies = load_csv("studies.csv")
    s = studies[0]
    print(f"  Importance:  {s['importance']}/10  (highly relevant historically)")
    print(f"  Relevance:   {s['relevance']}/10  (prefigures cloud storage)")
    print(f"  Prescience:  {s['prescience']}/10  (exceptional accuracy)")
    print(f"\n  Note: This study is an abstract only (1,254 chars).")
    print(f"  Full report was paywalled; not available in archive.")

    print("\n" + "="*60)
    print("  Analysis complete.")
    print("="*60)


if __name__ == "__main__":
    main()
