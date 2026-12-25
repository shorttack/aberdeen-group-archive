#!/usr/local/bin/python3
"""rescore_pass_c_obs_v1.py - re-score named observations with the canonical Pass C scorer.

Why: run_prescience_pass_c_v8.py skips any obs already in _master_prescience_scores.csv,
so a score made against text that was later corrected can never be refreshed by a normal
run. This driver imports the v8 module unchanged (same prompt, model, SCORER_VERSION and
field values), reads each named obs from _master_observations.csv as it stands now, and
scores it. It writes ONLY a batch CSV in the v8 11-column format. It never touches a master.
Promote the batch with replace_pass_c_scores_v1.py.

Usage:
  rescore_pass_c_obs_v1.py --obs-ids <id1,id2> --output <batch.csv> --dry-run   # show input, no API call
  rescore_pass_c_obs_v1.py --obs-ids <id1,id2> --output <batch.csv>             # one API call per obs
"""
import argparse, csv, datetime as dt, importlib.util, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("pc8", HERE / "run_prescience_pass_c_v8.py")
pc8 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc8)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--obs-ids", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    csv.field_size_limit(10**9)
    want = [s.strip() for s in a.obs_ids.split(",") if s.strip()]
    rows = {r["obs_id"]: r for r in pc8.load_master_obs(pc8.MASTER_OBS) if r["obs_id"] in set(want)}
    missing = [w for w in want if w not in rows]
    if missing:
        sys.exit(f"not in _master_observations.csv: {missing}")
    meta = pc8.load_study_meta()
    out = Path(a.output)
    if out.exists():
        sys.exit(f"{out} exists; refusing to append to an old batch (remove it first)")
    for oid in want:
        r = rows[oid]
        print(f"[obs] {oid}\n  study: {r['study_id']}\n  metric_value: {r['metric_value']}")
        pre, reason = pc8.classify_prefilter(r)
        if pre:
            print(f"  PREFILTER: {reason} (no API call)")
        if a.dry_run or pre:
            continue
        title = meta.get(r["study_id"], {}).get("title") or r["study_id"]
        res = pc8.score_obs(pc8.load_api_key(), r, title)
        pc8.append_csv_row(out, {
            "obs_id": oid, "study_id": r["study_id"], "model": pc8.MODEL_TAG,
            "prescience_score": str(res["prescience_score"]), "confidence": str(res["confidence"]),
            "rationale": res["rationale"],
            "scored_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "scorer_version": pc8.SCORER_VERSION, "source_pass": pc8.SOURCE_PASS_API,
            "elapsed_sec": str(res.get("elapsed_sec", "")), "parse_ok": str(res.get("parse_ok", "")).lower(),
        })
        print(f"  score={res['prescience_score']} confidence={res['confidence']}\n  rationale: {res['rationale'][:400]}")
    print("[done]", "dry-run, no API calls" if a.dry_run else f"batch: {out}")


if __name__ == "__main__":
    main()
