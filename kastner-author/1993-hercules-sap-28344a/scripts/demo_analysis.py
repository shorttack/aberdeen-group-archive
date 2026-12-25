"""
demo_analysis.py — Validation and analysis script for:
Aberdeen Group Recommendation: HP 9000 Series 800 for SAP R3 at Hercules, Inc. (1993)
study_id: 1993-hercules-sap-28344a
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
        print(f"  {s['title']}")
        print(f"  Prescience: {s['prescience']}")
    print(f"Entities: {len(entities)} | Technologies: {len(technologies)} | Observations: {len(observations)}")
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
    print("\n[PASS] All integrity checks passed." if not errors else "\n".join(errors))
    print("\nPrescience: HIGH — HP won; DEC acquired by Compaq 1998; SAP R3 became global ERP standard")
    sys.exit(0)

studies = pd.read_csv(os.path.join(BASE_DIR, "data", "studies.csv"))
entities = pd.read_csv(os.path.join(BASE_DIR, "data", "entities.csv"))
technologies = pd.read_csv(os.path.join(BASE_DIR, "data", "technologies.csv"))
observations = pd.read_csv(os.path.join(BASE_DIR, "data", "observations.csv"))
codes = pd.read_csv(os.path.join(BASE_DIR, "data", "codes.csv"))

print("=" * 60)
print("STUDY SUMMARY: 1993 HERCULES SAP PLATFORM SELECTION")
print("=" * 60)
for _, row in studies.iterrows():
    print(f"  Date:       {row['date']}")
    print(f"  Importance: {row['importance']}")
    print(f"  Prescience: {row['prescience']}")

print(f"\nEntities: {len(entities)} | Technologies: {len(technologies)} | Observations: {len(observations)}")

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
print("  [PASS] All referential integrity checks passed." if not errors else "\n".join(errors))

print("\n=== FIVE-CRITERIA VENDOR SCORECARD ===")
print("  HP 9000 Series 800: RECOMMENDED (all 5 criteria met)")
print("  IBM RS/6000:         VIABLE but deficient (AIX stability, no SMP, RIOS end-of-life)")
print("  DEC Alpha/OSF1:     NOT RECOMMENDED (beta quality, 5th Unix attempt, no TPC-A results)")

print("\n=== PREDICTION ACCURACY ===")
outcomes = observations[observations["observation_type"] == "actual-outcome"]
for _, o in outcomes.iterrows():
    print(f"  [{o['confidence']}] {o['metric_name'][:60]}: {o['metric_value'][:80]}...")

print("\n  Overall Prescience: HIGH")
print("  HP dominated RISC/Unix; DEC acquired by Compaq 1998; SAP R3 became global ERP standard.")
