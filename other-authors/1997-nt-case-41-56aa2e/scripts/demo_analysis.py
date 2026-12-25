#!/usr/bin/env python3
"""
Demo Analysis: NT Case 41 — Migration Migraines (1997)
Study ID: 1997-nt-case-41-56aa2e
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
    print("Aberdeen Group Study: NT Case 41 — Migration Migraines (1997)")
    print("Archival Package Demo Analysis")

    observations = load_csv("observations.csv")
    entities = load_csv("entities.csv")
    technologies = load_csv("technologies.csv")

    section("Quantitative Migration Impacts")
    benchmarks = [o for o in observations if o["observation_type"] == "benchmark-result"]
    for obs in benchmarks:
        print(f"  {obs['metric_name']:<45} {obs['metric_value']}")

    section("Observation Type Distribution")
    obs_types = Counter(o["observation_type"] for o in observations)
    for otype, count in sorted(obs_types.items(), key=lambda x: -x[1]):
        print(f"  {otype:<35} {count:>3}")
    print(f"\n  Total observations: {len(observations)}")

    section("Technology Lifecycle (at study vs. current)")
    print(f"  {'Technology':<35} {'At Study':<20} {'Current'}")
    print(f"  {'-'*35} {'-'*20} {'-'*20}")
    for tech in technologies:
        print(f"  {tech['tech_name']:<35} {tech['lifecycle_at_study']:<20} {tech['lifecycle_current']}")

    section("Predictions vs. Outcomes")
    preds = [o for o in observations if o["observation_type"] == "viability-prediction"]
    outcomes = [o for o in observations if o["observation_type"] == "actual-outcome"]
    print(f"  Predictions: {len(preds)}  |  Outcomes: {len(outcomes)}")
    for pred in preds:
        print(f"\n  PRED [{pred['year_observed']}]: {pred['metric_value'][:70]}")
        for out in outcomes:
            if out["metric_name"] == pred["metric_name"]:
                print(f"  OUT  [{out['year_observed']}]: {out['metric_value'][:70]}")

    section("Key IT Governance Insight")
    gov_obs = [o for o in observations if "governance" in o["metric_name"].lower()]
    for obs in gov_obs:
        print(f"  [{obs['observation_type']}] {obs['metric_name']}")
        print(f"    -> {obs['metric_value']}")

    section("Study Scores")
    studies = load_csv("studies.csv")
    s = studies[0]
    print(f"  Importance:  {s['importance']}/10")
    print(f"  Relevance:   {s['relevance']}/10")
    print(f"  Prescience:  {s['prescience']}/10")

    print("\n" + "="*60)
    print("  Analysis complete.")
    print("="*60)


if __name__ == "__main__":
    main()
