#!/usr/bin/env python3
"""
Demo Analysis Script
Study: Enterprise Application Integration: Advanced Technologies and a Sense of Process
Aberdeen Group, December 1998
Authors: Peter S. Kastner, Ed Black, Jeanine Fournier
Archival Ingest Skill v13
"""

import os
import csv
import sys
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")


def load_csv(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    print("=" * 60)
    print("ARCHIVAL STUDY ANALYSIS REPORT")
    print("=" * 60)

    studies = load_csv("studies.csv")
    entities = load_csv("entities.csv")
    technologies = load_csv("technologies.csv")
    observations = load_csv("observations.csv")
    codes = load_csv("codes.csv")

    s = studies[0]
    print(f"\nStudy: {s['title']}")
    print(f"Authors: {s['author']}")
    print(f"Date: {s['date']}")
    print(f"\nRatings:")
    print(f"  Importance:  {s['importance'].upper():8s} — {s['importance_rationale'][:80]}...")
    print(f"  Relevance:   {s['relevance'].upper():8s} — {s['relevance_rationale'][:80]}...")
    print(f"  Prescience:  {s['prescience'].upper():8s} — {s['prescience_rationale'][:80]}...")

    print(f"\nData Table Summary:")
    print(f"  Entities:       {len(entities)}")
    print(f"  Technologies:   {len(technologies)}")
    print(f"  Observations:   {len(observations)}")

    obs_types = defaultdict(int)
    for o in observations:
        obs_types[o["observation_type"]] += 1
    print(f"\nObservations by Type:")
    for otype, count in sorted(obs_types.items()):
        print(f"  {otype:35s}: {count}")

    # Entity status breakdown
    statuses = defaultdict(int)
    for e in entities:
        statuses[e["status"]] += 1
    print(f"\nEntity Status Breakdown:")
    for status, count in sorted(statuses.items()):
        print(f"  {status:20s}: {count}")

    # Acquisition chain display
    acquired = [e for e in entities if e["status"] == "acquired" and e["entity_type"] == "company"]
    if acquired:
        print(f"\nAcquisition Chains ({len(acquired)} companies acquired):")
        for e in acquired:
            print(f"  {e['entity_name']:35s} -> {e['successor']}")

    # Referential integrity
    print(f"\nReferential Integrity Checks:")
    entity_ids = {e["entity_id"] for e in entities}
    tech_ids = {t["tech_id"] for t in technologies}
    code_ids = {c["code_id"] for c in codes}

    errors = []
    for o in observations:
        if o["entity_id"] and o["entity_id"] not in entity_ids:
            errors.append(f"  MISSING entity_id: {o['entity_id']} in obs {o['obs_id']}")
        if o["tech_id"] and o["tech_id"] not in tech_ids:
            errors.append(f"  MISSING tech_id: {o['tech_id']} in obs {o['obs_id']}")
        if o["observation_type"] not in code_ids:
            errors.append(f"  MISSING obs type code: {o['observation_type']} in obs {o['obs_id']}")
        if o["methodology_code"] not in code_ids:
            errors.append(f"  MISSING methodology code: {o['methodology_code']} in obs {o['obs_id']}")

    if errors:
        print("  FAILED:")
        for e in errors:
            print(e)
        sys.exit(1)
    else:
        print("  PASSED — All entity_ids, tech_ids, and codes resolve correctly.")

    # Prediction accuracy
    predictions = [o for o in observations if o["observation_type"] == "viability-prediction"]
    outcomes = [o for o in observations if o["observation_type"] == "actual-outcome"]
    verified = [o for o in outcomes if o["confidence"] == "verified"]
    print(f"\nPrescience Analysis:")
    print(f"  Predictions made:   {len(predictions)}")
    print(f"  Outcomes recorded:  {len(outcomes)}")
    print(f"  Verified outcomes:  {len(verified)}")

    print(f"\n{'=' * 60}")
    print("Analysis complete.")


if __name__ == "__main__":
    main()
