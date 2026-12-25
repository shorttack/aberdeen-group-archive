"""
demo_analysis.py — Validation and analysis script for:
Encore Computer Series 91 & 93: Proposed 1991-1993 Market Strategy
study_id: 1991-encore-and-metadata-47f414
Archival Ingest Skill v13
"""

import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

try:
    import pandas as pd
except ImportError:
    print("pandas not available; using csv module fallback.")
    import csv

    def load_csv(path):
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return list(reader)

    studies = load_csv(os.path.join(BASE_DIR, "data", "studies.csv"))
    entities = load_csv(os.path.join(BASE_DIR, "data", "entities.csv"))
    technologies = load_csv(os.path.join(BASE_DIR, "data", "technologies.csv"))
    observations = load_csv(os.path.join(BASE_DIR, "data", "observations.csv"))
    codes = load_csv(os.path.join(BASE_DIR, "data", "codes.csv"))

    print("=== STUDY SUMMARY ===")
    for s in studies:
        print(f"  Title: {s['title']}")
        print(f"  Author: {s['author']}")
        print(f"  Date: {s['date']}")
        print(f"  Importance: {s['importance']}")
        print(f"  Prescience: {s['prescience']}")

    print(f"\nEntities: {len(entities)}")
    print(f"Technologies: {len(technologies)}")
    print(f"Observations: {len(observations)}")
    print(f"Codes: {len(codes)}")

    # Referential integrity
    entity_ids = {e["entity_id"] for e in entities}
    tech_ids = {t["tech_id"] for t in technologies}
    code_ids = {c["code_id"] for c in codes}

    errors = []
    for obs in observations:
        if obs["entity_id"] and obs["entity_id"] not in entity_ids:
            errors.append(f"  [ERROR] obs {obs['obs_id']}: entity_id '{obs['entity_id']}' not in entities.csv")
        if obs["tech_id"] and obs["tech_id"] not in tech_ids:
            errors.append(f"  [ERROR] obs {obs['obs_id']}: tech_id '{obs['tech_id']}' not in technologies.csv")
        if obs["observation_type"] not in code_ids:
            errors.append(f"  [ERROR] obs {obs['obs_id']}: observation_type '{obs['observation_type']}' not in codes.csv")

    if errors:
        print("\n=== INTEGRITY ERRORS ===")
        for e in errors:
            print(e)
    else:
        print("\n[PASS] All referential integrity checks passed.")

    # Prediction accuracy
    predictions = [o for o in observations if o["observation_type"] == "viability-prediction"]
    outcomes = [o for o in observations if o["observation_type"] == "actual-outcome"]
    print(f"\n=== PREDICTION ANALYSIS ===")
    print(f"  Predictions made: {len(predictions)}")
    print(f"  Actual outcomes recorded: {len(outcomes)}")
    for p in predictions:
        print(f"  Prediction: {p['metric_name']} -> {p['metric_value'][:80]}...")
    for o in outcomes:
        print(f"  Outcome: {o['metric_name']} -> {o['metric_value'][:80]}...")

    sys.exit(0)


# pandas path
studies = pd.read_csv(os.path.join(BASE_DIR, "data", "studies.csv"))
entities = pd.read_csv(os.path.join(BASE_DIR, "data", "entities.csv"))
technologies = pd.read_csv(os.path.join(BASE_DIR, "data", "technologies.csv"))
observations = pd.read_csv(os.path.join(BASE_DIR, "data", "observations.csv"))
codes = pd.read_csv(os.path.join(BASE_DIR, "data", "codes.csv"))

print("=" * 60)
print("STUDY SUMMARY")
print("=" * 60)
for _, row in studies.iterrows():
    print(f"  Title:      {row['title']}")
    print(f"  Author:     {row['author']}")
    print(f"  Date:       {row['date']}")
    print(f"  Importance: {row['importance']} — {row['importance_rationale'][:80]}...")
    print(f"  Prescience: {row['prescience']} — {row['prescience_rationale'][:80]}...")

print(f"\nEntities:     {len(entities)}")
print(f"Technologies: {len(technologies)}")
print(f"Observations: {len(observations)}")
print(f"Codes:        {len(codes)}")

print("\n=== OBSERVATION TYPE BREAKDOWN ===")
print(observations["observation_type"].value_counts().to_string())

# Referential integrity
entity_ids = set(entities["entity_id"])
tech_ids = set(technologies["tech_id"])
code_ids = set(codes["code_id"])

errors = []
for _, obs in observations.iterrows():
    eid = obs.get("entity_id", "")
    tid = obs.get("tech_id", "")
    otype = obs.get("observation_type", "")
    if pd.notna(eid) and eid and eid not in entity_ids:
        errors.append(f"  [ERROR] {obs['obs_id']}: entity_id '{eid}' not in entities.csv")
    if pd.notna(tid) and tid and tid not in tech_ids:
        errors.append(f"  [ERROR] {obs['obs_id']}: tech_id '{tid}' not in technologies.csv")
    if pd.notna(otype) and otype not in code_ids:
        errors.append(f"  [ERROR] {obs['obs_id']}: observation_type '{otype}' not in codes.csv")

print("\n=== INTEGRITY CHECKS ===")
if errors:
    for e in errors:
        print(e)
else:
    print("  [PASS] All referential integrity checks passed.")

# Prediction accuracy
predictions = observations[observations["observation_type"] == "viability-prediction"]
outcomes = observations[observations["observation_type"] == "actual-outcome"]
verified_outcomes = outcomes[outcomes["confidence"] == "verified"]

print("\n=== PREDICTION ANALYSIS ===")
print(f"  Predictions made: {len(predictions)}")
print(f"  Actual outcomes recorded: {len(outcomes)}")
print(f"  Verified outcomes: {len(verified_outcomes)}")

for _, p in predictions.iterrows():
    print(f"\n  Prediction: {p['metric_name']}")
    print(f"    Claimed: {p['metric_value'][:100]}")
    print(f"    Confidence at time: {p['confidence']}")

print("\n  Outcome Summary:")
for _, o in outcomes.iterrows():
    print(f"    [{o['confidence']}] {o['metric_name']}: {o['metric_value'][:100]}")

print("\n  Prescience Assessment: LOW")
print("  Encore failed to penetrate financial services markets and ceased operations in 1999.")
print("  Aberdeen's optimistic market projections were not achieved by the client.")
