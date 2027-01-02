#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): reports go to Claude-Only instead of Perplexity_Only. Replaces eval_fl_v1.py, which is kept unchanged.
"""eval_fl_v2.py — fixed page-recall test for the FLORIDA source index (fl).

Reads scripts/fixtures/fl_gold_v1.csv (query, accepted doc:page targets). For each mode
(keyword, semantic, hybrid) reports Recall@1/@6/@10 and MRR@10. Primary measure (Kastner, 2026-12-20:
"plus or minus a page is acceptable"): a hit is a result on an accepted document within one page of an
accepted page. Exact-page Recall@6 is reported alongside for comparison. Deterministic. Read-only on the index; writes only
~/Desktop/Archive/Claude-Only/audits/fl_eval_<UTC>/ (results.csv QUOTE_ALL, report.md).
"""
import csv, importlib.util, sys
from argparse import Namespace
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fl", HERE / "fl_v1.py")
fl = importlib.util.module_from_spec(spec); spec.loader.exec_module(fl)

def main() -> int:
    gold = list(csv.DictReader(open(HERE / "fixtures/fl_gold_v1.csv")))
    c = fl.con()
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    od = Path.home() / f"Desktop/Archive/Claude-Only/audits/fl_eval_{ts}"; od.mkdir(parents=True)
    rows, summ = [], {}
    for mode in ("keyword", "semantic", "hybrid"):
        rr, r1, r6, r10, e6 = 0.0, 0, 0, 0, 0
        for g in gold:
            want = {(t.rsplit(":", 1)[0], int(t.rsplit(":", 1)[1])) for t in g["targets"].split("|")}
            hits = fl.search(c, g["query"], Namespace(mode=mode, collection=None, doc=None, pages=None), 10)
            def ok(r, tol):
                pg = r[2] if r[2] is not None else 0
                return any(r[1] == d and abs(pg - wp) <= tol for d, wp in want)
            rank = next((i for i, (r, _) in enumerate(hits, 1) if ok(r, 1)), None)
            exact = next((i for i, (r, _) in enumerate(hits, 1) if ok(r, 0)), None)
            top = f"{hits[0][0][1]} p.{hits[0][0][2]}" if hits else ""
            rows.append({"mode": mode, "id": g["id"], "query": g["query"], "expected": g["targets"],
                         "rank": rank or "", "exact_rank": exact or "", "top_hit": top})
            e6 += bool(exact and exact <= 6)
            if rank:
                rr += 1 / rank; r1 += rank == 1; r6 += rank <= 6; r10 += 1
        n = len(gold)
        summ[mode] = (r1 / n, r6 / n, r10 / n, rr / n, e6 / n)
    with (od / "results.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(rows)
    L = [f"# fl page-recall test — {ts}", "", f"{len(gold)} questions from `scripts/fixtures/fl_gold_v1.csv`.", "",
         "Hit = accepted document, within ±1 page of an accepted page.", "",
         "| Mode | Recall@1 | Recall@6 | Recall@10 | MRR@10 | Exact-page Recall@6 |", "|---|---:|---:|---:|---:|---:|"]
    for m, (a, b, cc, d, e) in summ.items():
        L.append(f"| {m} | {a:.2f} | {b:.2f} | {cc:.2f} | {d:.2f} | {e:.2f} |")
    L += ["", "## Misses at rank 6 (hybrid)", ""]
    L += [f"- {r['id']} {r['query']} — expected {r['expected']}, got rank {r['rank'] or '>10'}; top hit {r['top_hit']}"
          for r in rows if r["mode"] == "hybrid" and (not r["rank"] or r["rank"] > 6)] or ["- none"]
    (od / "report.md").write_text("\n".join(L) + "\n")
    print("\n".join(L)); print(f"-> {od}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
