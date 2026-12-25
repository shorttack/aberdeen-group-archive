#!/usr/bin/env python3
"""
Demo Analysis: Nortel: Transforming Business By Powering The Enterprise (1997)
Study ID: 1997-nortel--transforming-business-by-po-3edae6
Aberdeen Group Archival Pipeline v13

NOTE: This study covers Nortel Networks, which filed for bankruptcy on January 14, 2009.
At its 2000 peak, Nortel had a market cap of $297-400 billion.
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
    print("Aberdeen Group: Nortel: Transforming Business By Powering")
    print("The Enterprise (May 1997)")
    print("Archival Package Demo Analysis")
    print("\n  *** NORTEL FILED FOR BANKRUPTCY: January 14, 2009 ***")

    observations = load_csv("observations.csv")
    entities = load_csv("entities.csv")
    technologies = load_csv("technologies.csv")

    section("Package Overview")
    print(f"  Observations: {len(observations)}")
    print(f"  Entities:     {len(entities)}")
    print(f"  Technologies: {len(technologies)}")

    section("Observation Type Distribution")
    obs_types = Counter(o["observation_type"] for o in observations)
    for otype, count in sorted(obs_types.items(), key=lambda x: -x[1]):
        print(f"  {otype:<35} {count:>3}")

    section("Key Market Data Points")
    market_obs = [o for o in observations if o["observation_type"] == "market-data"]
    for obs in market_obs:
        print(f"  [{obs['year_observed']}] {obs['metric_name']}: {obs['metric_value']}")

    section("Customer Benchmark Results")
    benchmarks = [o for o in observations if o["observation_type"] == "benchmark-result"]
    for obs in benchmarks:
        print(f"  {obs['metric_name']}: {obs['metric_value']}")

    section("Predictions vs. Actual Outcomes")
    predictions = [o for o in observations if o["observation_type"] == "viability-prediction"]
    outcomes = [o for o in observations if o["observation_type"] == "actual-outcome"]
    print(f"  Predictions: {len(predictions)}  |  Outcomes: {len(outcomes)}")
    print()
    for pred in predictions:
        print(f"  PRED [{pred['year_observed']}]: {pred['metric_value'][:70]}")
        for out in outcomes:
            if out["metric_name"] == pred["metric_name"]:
                print(f"  OUT  [{out['year_observed']}]: {out['metric_value'][:70]}")
        print()

    section("Entity Status Post-1997")
    for ent in entities:
        status_str = f"[{ent['status']}]"
        successor_str = f"-> {ent['successor']}" if ent["successor"] else ""
        print(f"  {ent['entity_name'][:38]:<40} {status_str:<20} {successor_str}")

    section("Technology Lifecycle: ATM Obsolescence")
    for tech in technologies:
        if tech["lifecycle_current"] in ("Largely Obsolete", "Obsolete", "Legacy"):
            print(f"  {tech['tech_name']:<35} -> {tech['lifecycle_current']}")

    section("Study Prescience Assessment")
    studies = load_csv("studies.csv")
    s = studies[0]
    print(f"  Importance:  {s['importance']}/10")
    print(f"  Relevance:   {s['relevance']}/10")
    print(f"  Prescience:  {s['prescience']}/10  (LOW — Nortel bankrupted 2009)")
    print()
    print("  Key lesson: Vendor-sponsored profiles written at market peaks")
    print("  can dramatically misassess long-term viability.")
    print("  Aberdeen called Nortel the 'benchmark for the industry' in 1997.")
    print("  Nortel was bankrupt 12 years later.")

    print("\n" + "="*60)
    print("  Analysis complete.")
    print("="*60)


if __name__ == "__main__":
    main()
