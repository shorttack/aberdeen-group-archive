#!/usr/bin/env python3
"""
Demo analysis and validation script for:
Unisys 'Benchmark Gorilla' Sets New SAP Standard on Windows- and Intel-based ES7000 Database Server
Aberdeen Group, November 2001
Study ID: 2001-unisys-benchmark-gorilla-sets-new-sap-and-intel-ba-19cf5a
"""

import os
import csv
import sys
from collections import defaultdict

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPT_DIR)
DATA_DIR = os.path.join(BASE_DIR, "data")


def load_csv(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 60)
    print("Aberdeen Group Archive — Validation Report")
    print("Study: Unisys 'Benchmark Gorilla' (ES7000 SAP benchmark)")
    print("=" * 60)

    studies = load_csv("studies.csv")
    entities = load_csv("entities.csv")
    technologies = load_csv("technologies.csv")
    observations = load_csv("observations.csv")
    codes = load_csv("codes.csv")

    print(f"\n[1] Table Row Counts")
    print(f"  studies.csv:      {len(studies)} row(s)")
    print(f"  entities.csv:     {len(entities)} row(s)")
    print(f"  technologies.csv: {len(technologies)} row(s)")
    print(f"  observations.csv: {len(observations)} row(s)")
    print(f"  codes.csv:        {len(codes)} row(s)")

    s = studies[0]
    print(f"\n[2] Study Metadata")
    print(f"  Title:      {s['title']}")
    print(f"  Author:     {s['author']}")
    print(f"  Date:       {s['date']}")
    print(f"  Importance: {s['importance']} — {s['importance_rationale']}")
    print(f"  Relevance:  {s['relevance']} — {s['relevance_rationale']}")
    print(f"  Prescience: {s['prescience']} — {s['prescience_rationale']}")

    print(f"\n[3] Observations by Type")
    obs_by_type = defaultdict(list)
    for o in observations:
        obs_by_type[o["observation_type"]].append(o)
    for otype, rows in sorted(obs_by_type.items()):
        print(f"  {otype}: {len(rows)}")

    print(f"\n[4] Benchmark Results")
    benchmarks = [o for o in observations if o["observation_type"] == "benchmark-result"]
    for b in benchmarks:
        print(f"  {b['metric_name']}: {b['metric_value']}")

    print(f"\n[5] Referential Integrity Checks")
    valid_entity_ids = {e["entity_id"] for e in entities}
    valid_tech_ids = {t["tech_id"] for t in technologies}
    valid_codes = {c["code_id"] for c in codes}

    errors = 0
    for o in observations:
        eid = o.get("entity_id", "").strip()
        tid = o.get("tech_id", "").strip()
        mc = o.get("methodology_code", "").strip()
        ot = o.get("observation_type", "").strip()

        if eid and eid not in valid_entity_ids:
            print(f"  [ERROR] Unknown entity_id '{eid}' in obs {o['obs_id']}")
            errors += 1
        if tid and tid not in valid_tech_ids:
            print(f"  [ERROR] Unknown tech_id '{tid}' in obs {o['obs_id']}")
            errors += 1
        if mc and mc not in valid_codes:
            print(f"  [ERROR] Unknown methodology_code '{mc}' in obs {o['obs_id']}")
            errors += 1
        if ot not in valid_codes:
            print(f"  [ERROR] Unknown observation_type '{ot}' in obs {o['obs_id']}")
            errors += 1

    if errors == 0:
        print("  All referential integrity checks passed.")
    else:
        print(f"  {errors} integrity error(s) found.")

    print(f"\n[6] Prediction vs. Actual Outcome Analysis")
    predictions = [o for o in observations if o["observation_type"] == "viability-prediction"]
    actuals = [o for o in observations if o["observation_type"] == "actual-outcome"]
    print(f"  Viability predictions: {len(predictions)}")
    print(f"  Actual outcomes:       {len(actuals)}")
    for p in predictions:
        print(f"  PREDICTION: {p['metric_name']} => {p['metric_value']}")
    for a in actuals:
        print(f"  OUTCOME:    {a['metric_name']} => {a['metric_value']}")
    print(f"\n  Study prescience rating: {s['prescience']}")

    print("\n" + "=" * 60)
    print("Validation complete.")
    print("=" * 60)
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
