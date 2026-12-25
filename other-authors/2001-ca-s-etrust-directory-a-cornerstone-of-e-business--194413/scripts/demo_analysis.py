"""
demo_analysis.py — Validation and analysis script for:
CA's eTrust Directory: A Cornerstone of e-Business Infrastructure (194413)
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
    print("=" * 65)
    print("Aberdeen Group Archive — Demo Analysis")
    print("Study: CA eTrust Directory (194413)")
    print("=" * 65)

    studies = load_csv("studies.csv")
    entities = load_csv("entities.csv")
    technologies = load_csv("technologies.csv")
    observations = load_csv("observations.csv")
    codes = load_csv("codes.csv")

    s = studies[0]
    print(f"\nStudy ID:    {s['study_id']}")
    print(f"Title:       {s['title']}")
    print(f"Author:      {s['author']}")
    print(f"Date:        {s['date']}")
    print(f"Importance:  {s['importance']}")
    print(f"Relevance:   {s['relevance']}")
    print(f"Prescience:  {s['prescience']}")

    print(f"\nEntities:    {len(entities)}")
    print(f"Technologies:{len(technologies)}")
    print(f"Observations:{len(observations)}")

    print("\nObservations by type:")
    obs_types = Counter(o["observation_type"] for o in observations)
    for ot, cnt in sorted(obs_types.items()):
        print(f"  {ot:35s}: {cnt}")

    print("\nTechnologies referenced:")
    for t in technologies:
        print(f"  {t['tech_name']:40s} [{t['lifecycle_at_study']} -> {t['lifecycle_current']}]")

    # Referential integrity
    print("\n--- Referential Integrity Checks ---")
    entity_ids = {e["entity_id"] for e in entities} | {""}
    tech_ids = {t["tech_id"] for t in technologies} | {""}
    code_ids = {c["code_id"] for c in codes}

    errors = 0
    for o in observations:
        if o["entity_id"] not in entity_ids:
            print(f"  [ERROR] {o['obs_id']}: entity_id '{o['entity_id']}' not found")
            errors += 1
        if o["tech_id"] not in tech_ids:
            print(f"  [ERROR] {o['obs_id']}: tech_id '{o['tech_id']}' not found")
            errors += 1
        if o["observation_type"] not in code_ids:
            print(f"  [ERROR] {o['obs_id']}: obs type '{o['observation_type']}' not found in codes")
            errors += 1
        if o["methodology_code"] not in code_ids:
            print(f"  [ERROR] {o['obs_id']}: methodology '{o['methodology_code']}' not found in codes")
            errors += 1

    if errors == 0:
        print("  All referential integrity checks PASSED.")

    print(f"\n--- Prescience Analysis ---")
    print(f"  Rating: {s['prescience']}")
    print(f"  {s['prescience_rationale']}")
    print("\n  Key finding: The directional prediction (integrated security platforms")
    print("  beat point solutions) proved correct, but CA was not the beneficiary.")
    print("  CrowdStrike, Palo Alto Networks, and Microsoft Defender prevailed instead.")

    print("\n" + "=" * 65)
    print(f"Validation complete. {errors} errors found.")


if __name__ == "__main__":
    main()
