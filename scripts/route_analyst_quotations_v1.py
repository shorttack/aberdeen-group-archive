#!/usr/bin/env python3
"""route_analyst_quotations_v1.py -- horizon routing for Aberdeen other-analyst quotes.

Reads  aberdeen-group-inc/quotations/aberdeen_analyst_quotes.csv
Writes aberdeen-group-inc/quotations/routing_aq_v1.json (with --commit)

Same horizon rules as route_quotations_to_horizon_v2.py:
  0 -> prefilter_skip; 1-3 -> SH-3y; 4-7 -> SH-5y; >=8 -> LH
  "3-7" -> two tuples (3 and 7); "5+" -> 5; unparseable -> excluded (warned)
Routing is per (article_seq, horizon); article_id = "ia-<article_seq>".
Dry-run default. Read-only on inputs.
"""
import argparse, csv, json, re, sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ARCHIVE = Path(__file__).resolve().parents[1]
QDIR = ARCHIVE / "aberdeen-group-inc" / "quotations"

def label(h):
    if h == 0: return "prefilter_skip"
    if h <= 3: return "SH-3y"
    if h <= 7: return "SH-5y"
    return "LH"

def parse_h(v):
    v = (v or "").strip()
    if re.fullmatch(r"\d+", v): return [int(v)]
    m = re.fullmatch(r"(\d+)\s*-\s*(\d+)", v)
    if m: return [int(m.group(1)), int(m.group(2))]
    m = re.fullmatch(r"(\d+)\+", v)
    if m: return [int(m.group(1))]
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", action="store_true")
    ap.add_argument("--qdir", type=Path, default=QDIR, help="quotations dir (testing)")
    a = ap.parse_args()
    src = a.qdir / "aberdeen_analyst_quotes.csv"
    rows = list(csv.DictReader(open(src, newline="", encoding="utf-8")))
    groups = defaultdict(list); warn = 0
    for r in rows:
        hs = parse_h(r.get("forecast_horizon_years"))
        if hs is None:
            warn += 1; print(f"WARN unparseable horizon row_id={r['row_id']}: {r.get('forecast_horizon_years')!r}"); continue
        for h in hs:
            groups[(f"ia-{r['article_seq']}", label(h), h)].append(r["row_id"])
    tuples = [{"article_id": k[0], "headline_norm": "", "horizon_label": k[1], "horizon_int": k[2], "csv_row_ids": v}
              for k, v in sorted(groups.items())]
    summ = Counter(t["horizon_label"] for t in tuples)
    out = {"schema_version": "v1", "generated_at": datetime.now(timezone.utc).isoformat(),
           "row_count_eligible": len(rows) - warn, "routing_tuple_count": len(tuples),
           "routing_tuples": tuples, "summary_by_label": dict(summ)}
    print(f"rows {len(rows)}  routed {len(rows)-warn}  tuples {len(tuples)}  {dict(summ)}")
    if a.commit:
        (a.qdir / "routing_aq_v1.json").write_text(json.dumps(out, indent=1)); print("wrote routing_aq_v1.json")
    else:
        print("DRY-RUN -- pass --commit to write")

if __name__ == "__main__":
    sys.exit(main())
