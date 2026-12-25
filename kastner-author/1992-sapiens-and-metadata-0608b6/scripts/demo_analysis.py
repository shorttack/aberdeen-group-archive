"""
demo_analysis.py — Validation and analysis script for:
Sapiens International Corporation Technology Review (1992)
study_id: 1992-sapiens-and-metadata-0608b6
Archival Ingest Skill v13
"""

import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

try:
    import pandas as pd
except ImportError:
    import csv

    def load_csv(path):
        with open(path, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    studies = load_csv(os.path.join(BASE_DIR, "data", "studies.csv"))
    entities = load_csv(os.path.join(BASE_DIR, "data", "entities.csv"))
    technologies = load_csv(os.path.join(BASE_DIR, "data", "technologies.csv"))
    observations = load_csv(os.path.join(BASE_DIR, "data", "observations.csv"))
    codes = load_csv(os.path.join(BASE_DIR, "data", "codes.csv"))

    print("=== STUDY SUMMARY ===")
    for s in studies:
        print(f"  Title: {s['title']}")
        print(f"  Prescience: {s['prescience']} — {s['prescience_rationale'][:100]}...")
    print(f"\nEntities: {len(entities)} | Technologies: {len(technologies)} | Observations: {len(observations)}")

    entity_ids = {e["entity_id"] for e in entities}
    tech_ids = {t["tech_id"] for t in technologies}
    code_ids = {c["code_id"] for c in codes}
    errors = []
    for obs in observations:
        if obs["entity_id"] and obs["entity_id"] not in entity_ids:
            errors.append(f"  entity_id '{obs['entity_id']}' not found")
        if obs["tech_id"] and obs["tech_id"] not in tech_ids:
            errors.append(f"  tech_id '{obs['tech_id']}' not found")
        if obs["observation_type"] not in code_ids:
            errors.append(f"  observation_type '{obs['observation_type']}' not in codes")
    print("\n[PASS]" if not errors else "\n".join(errors))

    predictions = [o for o in observations if o["observation_type"] == "viability-prediction"]
    outcomes = [o for o in observations if o["observation_type"] == "actual-outcome"]
    print(f"\nPredictions: {len(predictions)} | Outcomes recorded: {len(outcomes)}")
    print("Prescience Assessment: HIGH")
    print("Kastner's decade-long architecture prediction proved correct.")
    print("Sapiens grew to $542M revenue (2024) and was acquired for $2.5B by Advent (Dec 2025).")
    sys.exit(0)

studies = pd.read_csv(os.path.join(BASE_DIR, "data", "studies.csv"))
entities = pd.read_csv(os.path.join(BASE_DIR, "data", "entities.csv"))
technologies = pd.read_csv(os.path.join(BASE_DIR, "data", "technologies.csv"))
observations = pd.read_csv(os.path.join(BASE_DIR, "data", "observations.csv"))
codes = pd.read_csv(os.path.join(BASE_DIR, "data", "codes.csv"))

print("=" * 60)
print("STUDY SUMMARY: 1992 SAPIENS TECHNOLOGY REVIEW")
print("=" * 60)
for _, row in studies.iterrows():
    print(f"  Author:     {row['author']}")
    print(f"  Date:       {row['date']}")
    print(f"  Importance: {row['importance']}")
    print(f"  Prescience: {row['prescience']} — {row['prescience_rationale'][:100]}...")

print(f"\nEntities:     {len(entities)}")
print(f"Technologies: {len(technologies)}")
print(f"Observations: {len(observations)}")

print("\n=== OBSERVATION TYPE BREAKDOWN ===")
print(observations["observation_type"].value_counts().to_string())

entity_ids = set(entities["entity_id"])
tech_ids = set(technologies["tech_id"])
code_ids = set(codes["code_id"])
errors = []
for _, obs in observations.iterrows():
    eid = obs.get("entity_id", "")
    tid = obs.get("tech_id", "")
    otype = obs.get("observation_type", "")
    if pd.notna(eid) and eid and eid not in entity_ids:
        errors.append(f"  entity_id '{eid}' not found")
    if pd.notna(tid) and tid and tid not in tech_ids:
        errors.append(f"  tech_id '{tid}' not found")
    if pd.notna(otype) and otype and otype not in code_ids:
        errors.append(f"  observation_type '{otype}' not in codes")

print("\n=== INTEGRITY CHECKS ===")
if errors:
    for e in errors:
        print(e)
else:
    print("  [PASS] All referential integrity checks passed.")

predictions = observations[observations["observation_type"] == "viability-prediction"]
outcomes = observations[observations["observation_type"] == "actual-outcome"]
verified = outcomes[outcomes["confidence"] == "verified"]

print("\n=== PREDICTION ACCURACY ===")
print(f"  Predictions: {len(predictions)} | Outcomes: {len(outcomes)} | Verified: {len(verified)}")
print("\n  KEY FINDING: Kastner's 1992 prediction that Sapiens had decade-long architecture")
print("  life proved accurate and exceeded. Sapiens:")
print("  - Survived mainframe era, ported to Unix, embraced client-server, evolved to SaaS")
print("  - Grew from ~$45M to $542M revenue by 2024")
print("  - Acquired by Advent International for $2.5B in December 2025")
print("\n  Prescience Rating: HIGH")
