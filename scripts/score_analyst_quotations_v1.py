#!/usr/bin/env python3
"""score_analyst_quotations_v1.py -- prescience scoring for Aberdeen other-analyst quotes.

Thin wrapper over score_quotations_corpus_v1.py (unchanged): same model
(sonar-reasoning-pro), rubric, P2 -> P1-tiebreak policy, resume and caps.
Differences:
  * paths point at aberdeen-group-inc/quotations/ (or --qdir for testing)
  * prompts name the quoted analyst instead of "Peter S. Kastner"
  * the source column `quotation` is mapped to the scorer's `kastner_quotation`
Outputs: quotations_corpus_aq_v1.csv / .jsonl / _report.md, which
promote_quotations_to_master_v3.py --corpus ... --append promotes into
_master_quotations_prescience.csv (analyst populated; columns unchanged).
Dry-run default; --commit makes API calls. All other flags pass through.
"""
import csv, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import score_quotations_corpus_v1 as S

ARCHIVE = Path(__file__).resolve().parents[1]
qdir = ARCHIVE / "aberdeen-group-inc" / "quotations"
if "--qdir" in sys.argv:
    i = sys.argv.index("--qdir"); qdir = Path(sys.argv[i + 1]); del sys.argv[i:i + 2]

S.QUOTATIONS = qdir
S.CSV_PATH = qdir / "aberdeen_analyst_quotes.csv"
S.CORPUS_JSON = qdir / "article_corpus_aq_v1.json"
S.ROUTING_JSON = qdir / "routing_aq_v1.json"
S.OUT_CSV = qdir / "quotations_corpus_aq_v1.csv"
S.OUT_JSONL = qdir / "quotations_corpus_aq_v1.jsonl"
S.OUT_REPORT = qdir / "quotations_corpus_aq_v1_report.md"

for name in ("USER_TEMPLATE_P1", "USER_TEMPLATE_P2"):
    t = getattr(S, name)
    assert "Source: Peter S. Kastner," in t, f"{name}: expected source line not found"
    setattr(S, name, t.replace("Source: Peter S. Kastner,", "Source: {analyst}, Aberdeen Group --"))

def load_csv_by_row_id():
    if not S.CSV_PATH.exists(): sys.exit(f"FATAL: {S.CSV_PATH} not found")
    out = {}
    for r in csv.DictReader(open(S.CSV_PATH, newline="", encoding="utf-8")):
        r["kastner_quotation"] = r.get("quotation", "")
        out[r["row_id"]] = r
    return out

def build_prompt(pipeline, row, work_item, article):
    body = (article or {}).get("body", "") if pipeline == "P1" else ""
    template = S.USER_TEMPLATE_P1 if pipeline == "P1" else S.USER_TEMPLATE_P2
    return template.format(
        row_id=work_item["row_id"], analyst=row.get("analyst", "") or "an Aberdeen Group analyst",
        publication=row.get("publication", ""), date=row.get("date", ""), headline=row.get("headline", ""),
        horizon_label=work_item["horizon_label"], horizon_int=work_item["horizon_int"],
        quote=row.get("quotation", ""), immediate_context=row.get("immediate_context", ""),
        article_body=body[:30000] if pipeline == "P1" else "")

S.load_csv_by_row_id = load_csv_by_row_id
S.build_prompt = build_prompt

if __name__ == "__main__":
    S.main()
