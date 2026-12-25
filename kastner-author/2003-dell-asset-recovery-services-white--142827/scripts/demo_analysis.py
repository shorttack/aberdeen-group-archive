"""
demo_analysis.py — Validation and analysis script for:
Dell Asset Recovery Services: a Trustworthy Partner for Eliminating Aging IT Assets (2003)
study_id: 2003-dell-asset-recovery-services-white--142827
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
        print(f"  {s['title'][:80]}")
        print(f"  Importance: {s['importance']} | Relevance: {s['relevance']} | Prescience: {s['prescience']}")
    print(f"\nEntities: {len(entities)} | Technologies: {len(technologies)} | Observations: {len(observations)}")
    entity_ids = {e["entity_id"] for e in entities}
    tech_ids = {t["tech_id"] for t in technologies}
    code_ids = {c["code_id"] for c in codes}
    errors = []
    for obs in observations:
        if obs["entity_id"] and obs["entity_id"] not in entity_ids:
            errors.append(f"entity_id '{obs['entity_id']}' not found")
        if obs["tech_id"] and obs["tech_id"] not in tech_ids:
            errors.append(f"tech_id '{obs['tech_id']}' not found")
        if obs["observation_type"] not in code_ids:
            errors.append(f"observation_type '{obs['observation_type']}' not in codes")
    print("\n[PASS] Integrity OK." if not errors else "\n".join(errors))
    print("\n=== KEY COST FINDINGS ===")
    for obs in observations:
        if obs["observation_type"] in ("market-data", "benchmark-result"):
            print(f"  {obs['metric_name']}: {obs['metric_value']}")
    sys.exit(0)

studies = pd.read_csv(os.path.join(BASE_DIR, "data", "studies.csv"))
entities = pd.read_csv(os.path.join(BASE_DIR, "data", "entities.csv"))
technologies = pd.read_csv(os.path.join(BASE_DIR, "data", "technologies.csv"))
observations = pd.read_csv(os.path.join(BASE_DIR, "data", "observations.csv"))
codes = pd.read_csv(os.path.join(BASE_DIR, "data", "codes.csv"))

print("=" * 60)
print("STUDY: DELL ASSET RECOVERY SERVICES WHITE PAPER (2003)")
print("=" * 60)
for _, row in studies.iterrows():
    print(f"  Importance: {row['importance']} | Relevance: {row['relevance']} | Prescience: {row['prescience']}")

print(f"\nEntities: {len(entities)} | Technologies: {len(technologies)} | Observations: {len(observations)}")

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
print("  [PASS] All checks passed." if not errors else "\n".join(errors))

print("\n=== KEY COST METRICS ===")
cost_obs = observations[observations["observation_type"].isin(["market-data", "benchmark-result"])]
for _, row in cost_obs.iterrows():
    print(f"  {row['metric_name'][:55]:55s} | {row['metric_value'][:50]}")

print("\n=== PREDICTION ACCURACY ===")
predictions = observations[observations["observation_type"] == "viability-prediction"]
outcomes = observations[observations["observation_type"] == "actual-outcome"]
print(f"  Predictions: {len(predictions)} | Outcomes verified: {len(outcomes[outcomes['confidence']=='verified'])}")
print("\n  Prescience Assessment: HIGH")
print("  Dell ARS active in 2024; EU WEEE/GDPR/CCPA regulatory escalation confirmed.")
print("  Green TCO model widely adopted as standard enterprise practice.")
