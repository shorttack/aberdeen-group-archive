#!/usr/local/bin/python3
"""presort_claims_v1.py - sort claims with the small local model BEFORE paying cloud models to search for evidence and score them.

v1 (2027-01-01, by Claude). Runs after setup.py has written claims_used.json in the scoring folder, and before queries.py.
Uses the model picked for "sort" in local_models_v1.py and the same question as sort_records_v1.py:
F forecast, J judgment or advice, P fact about past or present, N no usable claim. Free; nothing leaves the Mac.
  presort_claims_v1.py --work SCORING_FOLDER             sort, write presort.csv, list the claims that look unscorable
  presort_claims_v1.py --work SCORING_FOLDER --backtest  a finished batch: what would leaving them out have changed?
  presort_claims_v1.py --work SCORING_FOLDER --leave-out FILE.json --commit
                        FILE is a list of claim numbers, read and agreed first. Moves them from claims_used.json to
                        left_out.json. Without --commit it only says what it would do.
It never drops a claim by itself: a claim left out gets no score, so a person or Claude reads the list first.
"""
import argparse, collections, concurrent.futures as cf, csv, json, shutil, statistics, sys, time, urllib.request
from pathlib import Path
sys.dont_write_bytecode = True
import local_models_v1 as lm, sort_records_v1 as sr
def sort(c):
    s = f"[{str(c.get('date') or '?')[:4]}] {c['label']}: {c['claim'][:420]} (source words: {c['passage'][:300]})"
    b = json.dumps(dict(model=lm.model("sort"), state=s, questions=dict(code=sr.Q), keep_alive="15m")).encode()
    x = json.load(urllib.request.urlopen(urllib.request.Request(f"{lm.OLLAMA}/v1/systemone", b, {"Content-Type": "application/json"}), timeout=300))["answers"]["code"]
    return x["choice"], round(x["probabilities"][x["choice"]], 3)
def scores(W):
    """Score per claim as combine_v1.py counts it: the median of three models when at least two gave a score."""
    F = {}
    for r in map(json.loads, open(W / "judged.jsonl")):
        if F.get((r["n"], r["model"]), "ERR") == "ERR": F[r["n"], r["model"]] = r["score"]
    by = collections.defaultdict(list); [by[n].append(float(s)) for (n, m), s in F.items() if str(s) in "12345" and "sol" not in m]
    return {n: statistics.median(v) for n, v in by.items() if len(v) > 1}
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("--work", required=True, type=Path); p.add_argument("--out", type=Path, help="where presort.csv goes (default: the scoring folder)")
    p.add_argument("--threads", type=int, default=6); p.add_argument("--backtest", action="store_true"); p.add_argument("--leave-out"); p.add_argument("--commit", action="store_true"); a = p.parse_args()
    U = a.work / "claims_used.json"; C = json.load(open(U)); out = (a.out or a.work) / "presort.csv"
    if a.leave_out:
        drop = set(json.load(open(a.leave_out))); unknown = drop - {c["n"] for c in C}
        if unknown: sys.exit(f"Not in claims_used.json: {sorted(unknown)}")
        keep = [c for c in C if c["n"] not in drop]; gone = [c for c in C if c["n"] in drop]; n = collections.Counter(c["sid"] for c in keep)
        thin = sorted({c["sid"] for c in gone if n[c["sid"]] < 3})
        print(f"{len(gone)} claims left out, {len(keep)} stay. Studies now under three claims, which cannot be rated: {thin or 'none'}")
        if not a.commit: return print("Nothing written. Add --commit.")
        L = a.work / "left_out.json"; old = json.load(open(L)) if L.exists() else []
        shutil.copy2(U, a.work / f"claims_used.before_presort_{time.strftime('%Y%m%dT%H%M%S')}.json")
        json.dump(old + gone, open(L, "w"), indent=1); json.dump(keep, open(U, "w"), indent=1); return print("Written. The old list is kept beside it.")
    t = time.time()
    with cf.ThreadPoolExecutor(a.threads) as ex: R = list(ex.map(sort, C))
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["n", "study", "labelled", "code", "sure", "label", "claim", "passage"]); [w.writerow([c["n"], c["study"], c["kind"], k, s, c["label"], c["claim"], c["passage"]]) for c, (k, s) in zip(C, R)]
    n = collections.Counter((c["kind"], k) for c, (k, _) in zip(C, R)); bad = [(c, k, s) for c, (k, s) in zip(C, R) if k in "PN"]
    print(f"{len(C)} claims in {time.time() - t:.0f} s by {lm.model('sort')}. Labelled by the reader, then sorted as:"); [print(f"  {kind:9}", {k: n[kind, k] for k in "FJPN"}) for kind in sorted({c["kind"] for c in C})]
    print(f"Look unscorable (P or N): {len(bad)}. Results: {out}")
    if not a.backtest: return [print(f"  {c['n']} {k} {s} [{c['kind']}] {c['claim'][:200]}") for c, k, s in bad]
    S = scores(a.work); d = {c["n"]: (k, s) for c, (k, s) in zip(C, R)}
    print("\nBacktest: share of each group that got a usable score, and the average score")
    for name, test in (("F", lambda k, s: k == "F"), ("J", lambda k, s: k == "J"), ("P or N", lambda k, s: k in "PN"), ("P or N, sure >= .8", lambda k, s: k in "PN" and s >= .8), ("P or N, sure >= .95", lambda k, s: k in "PN" and s >= .95)):
        v = [c["n"] for c in C if test(*d[c["n"]])]; g = [S[x] for x in v if x in S]; print(f"  {name:20}{len(v):6} claims, scored {len(g) / max(1, len(v)):5.0%}, average {sum(g) / max(1, len(g)):.2f}")
    def rate(v): x = sum(v) / len(v) if len(v) > 2 else None; return "none" if x is None else "high" if x >= 4.2 - 1e-9 else "medium" if x >= 3 - 1e-9 else "low"
    for cut in (0, .8, .95):
        ch = collections.Counter()
        for s in {c["sid"] for c in C}:
            v = [c["n"] for c in C if c["sid"] == s]; x = rate([S[i] for i in v if i in S]); y = rate([S[i] for i in v if i in S and not (d[i][0] in "PN" and d[i][1] >= cut)]); ch[f"{x} to {y}" if x != y else "same"] += 1
        print(f"  study ratings if P and N at {cut}+ had been left out: {dict(ch)}")
if __name__ == "__main__": main()
