"""
demo_analysis.py — Validation and analysis script for:
Aberdeen Group Recent Publications — Peter S. Kastner Edition (2001) (2be54d)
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
    print("=" * 70)
    print("Aberdeen Group Archive — Demo Analysis")
    print("Study: Aberdeen Group Recent Publications PSK 2001 (2be54d)")
    print("=" * 70)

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
    print(f"Type:        {s['type']}")
    print(f"Domain:      {s['subject_domain']}")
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

    print("\nEntity status breakdown:")
    statuses = Counter(e["status"] for e in entities)
    for st, cnt in sorted(statuses.items()):
        print(f"  {st:20s}: {cnt}")

    print("\nTechnology lifecycle at study (2001):")
    lifecycles = Counter(t["lifecycle_at_study"] for t in technologies)
    for lc, cnt in sorted(lifecycles.items()):
        print(f"  {lc:20s}: {cnt}")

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

    # Prediction accuracy analysis
    predictions = [o for o in observations if o["observation_type"] == "viability-prediction"]
    actuals = [o for o in observations if o["observation_type"] == "actual-outcome"]
    verified = [o for o in actuals if o["confidence"] == "verified"]

    print(f"\n--- Prescience Assessment ---")
    print(f"  Viability predictions:    {len(predictions)}")
    print(f"  Actual outcome records:   {len(actuals)}")
    print(f"  Verified outcomes:        {len(verified)}")
    print(f"  Prescience rating:        {s['prescience']}")
    print(f"\n  Summary: {s['prescience_rationale']}")

    print("\n--- Key Prediction Outcomes ---")
    pred_pairs = [
        ("Linux server dominance", "CORRECT — Linux dominates HPC and server market"),
        ("ASP sector viability", "CORRECT — Most ASPs failed; model became SaaS"),
        ("Windows XP user adoption", "CORRECT — Most widely deployed OS; supported until 2014"),
        ("Pocket PC vs Palm OS by 2005", "PARTIAL — Pocket PC gained; both disrupted by iPhone 2007"),
        ("Microsoft CRM entry", "CORRECT — Microsoft Dynamics became #2 CRM globally"),
        ("SAP Once and Future King", "CORRECT — SAP remains #1 ERP vendor globally in 2025"),
        ("Blade server SAN pairing", "CORRECT — HP dominated at 50% blade market with full SAN integration"),
    ]
    for pred, outcome in pred_pairs:
        print(f"  Prediction: {pred}")
        print(f"    Outcome:  {outcome}\n")

    print("=" * 70)
    print(f"Validation complete. {errors} errors found.")


if __name__ == "__main__":
    main()
