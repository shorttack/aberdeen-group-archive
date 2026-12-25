#!/usr/local/bin/python3
"""source_check_v3.py - check records against their own source text with two local models (picks from local_models_v1.py).

Pass 1: the small decision model gives a verdict on each record. A script also lists numbers in the value that the source lacks.
Pass 2: a larger model rechecks everything pass 1 flagged and must quote the source; a script confirms the quote is there.
A record passes if pass 1 is clean or pass 2 passes it. Read-only for the archive; results are JSON lines and resumable.
Pass 1 takes about 5 seconds a record. For the whole archive in one night use source_check_v2.py, which sends eight at a time.
  --studies ID [ID ...] | --ids FILE.json | --all      --out FILE.jsonl      [--extra DIR] [--test FILE.json]
"""
import argparse, csv, json, re, sys, time, urllib.request
from pathlib import Path
sys.dont_write_bytecode = True
import local_models_v1 as lm, source_check_v1 as c, source_check_script_v1 as k
FACT = dict(type="choice", instructions="Compare the record with the source text. Compare every number exactly.", criteria=dict(supported="the source states the value or clearly means it", contradicted="the source gives a different number, name, date or claim for the same item", not_found="the source does not address it"))
FILED = dict(type="noul", instructions="Is the record filed under the right company or person?", criteria={"true": "the item is about it, or it makes the product, owns the program, ran the survey, wrote the study, or said it", "false": "the item is about a different company or person"})
def post(path, d, t=900): return json.load(urllib.request.urlopen(urllib.request.Request(f"{lm.OLLAMA}/{path}", json.dumps(d).encode(), {"Content-Type": "application/json"}), timeout=t))
def first(m, r, src):
    a = post("v1/systemone", dict(model=m, state=dict(source=c.passages(src, " ".join((r["entity"], r["metric"], r["value"]))), record=dict(filed_under=r["entity"], item=r["metric"], value=r["value"])), questions=dict(fact=FACT, filed=FILED), keep_alive="15m"))["answers"]
    miss = sorted(k.nums(r["value"]) - k.nums(src)); f = a["fact"]["choice"]; w = a["filed"]["noul"]
    return dict(fact=f, sure=round(a["fact"]["probabilities"][f], 3), filed_right=round(w, 3), numbers_missing=miss, clean=f == "supported" and w >= .5 and not miss)
def second(m, r, src, n):
    if n % 5 == 4 and any(x["name"] == m and x["size"] > 40e9 for x in lm.get("api/ps").get("models", [])): post("api/generate", dict(model=m, keep_alive=0)); time.sleep(3)
    a = c.judge(m, r, src); return {q: a.get(q) for q in ("fact", "about", "filed_under", "quote", "quote_real", "passes")}
def load(a):
    if a.test: return json.load(open(a.test))
    name = {r["entity_id"]: r["entity_name"] for r in c.rows(c.R / "_master_entities.csv")}; ids = set(json.load(open(a.ids))) if a.ids else None; st = set(a.studies or [])
    return [dict(id=r["obs_id"], study=r["study_id"], entity=name.get(r["entity_id"], "") or "(none given)", metric=r["metric_name"], value=r["metric_value"]) for r in c.rows(c.R / "_master_observations.csv") if a.all or (ids and r["obs_id"] in ids) or r["study_id"] in st]
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--studies", nargs="+"); g.add_argument("--ids"); g.add_argument("--all", action="store_true"); g.add_argument("--test"); p.add_argument("--out", required=True); p.add_argument("--extra"); a = p.parse_args()
    R = load(a); S = c.sources(); out = Path(a.out); M1, M2 = lm.model("source_check"), lm.model("source_recheck"); cache = {}
    if not R: sys.exit("No matching records.")
    def src(s):
        if s not in cache:
            cache.clear(); t = c.text(S.get(s, [])); x = Path(a.extra or "/nonexistent") / f"{s}.txt"; cache[s] = c.plain(x) if len(t) <= 600 and x.exists() else t
        return cache[s]
    done = {}
    if out.exists():
        for l in open(out): x = json.loads(l); done.setdefault(x["id"], {})[x["pass"]] = x
    def save(f, r, n, d): x = {**r, "pass": n, **d}; done.setdefault(r["id"], {})[n] = x; f.write(json.dumps(x) + "\n"); f.flush()
    with open(out, "a") as f:
        t0 = time.time(); todo = [r for r in R if 1 not in done.get(r["id"], {})]; n = 0
        for r in todo:
            t = src(r["study"]); save(f, r, 1, first(M1, r, t) if len(t) > 600 else dict(fact="no_source", clean=False)); n += 1
            if n % 100 == 0: print(time.strftime("%T"), "pass 1:", n, "of", len(todo), flush=True)
        if n: print(f"pass 1 ({M1}): {n} records, {(time.time() - t0) / n:.1f} s each", flush=True)
        flag = [r for r in R if not done[r["id"]][1]["clean"] and done[r["id"]][1]["fact"] != "no_source"]; todo = [r for r in flag if 2 not in done[r["id"]]]
        t0 = time.time()
        for n, r in enumerate(todo): save(f, r, 2, second(M2, r, src(r["study"]), n))
        if todo: print(f"pass 2 ({M2}): {len(todo)} records, {(time.time() - t0) / len(todo):.1f} s each", flush=True)
    good = lambda r: done[r["id"]][1]["clean"] or done[r["id"]].get(2, {}).get("passes", False); ns = sum(done[r["id"]][1]["fact"] == "no_source" for r in R)
    print(f"{len(R)} records: {sum(map(good, R))} passed, {len(flag)} rechecked, {len(R) - ns - sum(map(good, R))} still flagged, {ns} with no source text. Results: {out}")
    if a.test:
        for q in ("wrong_company", "changed_number", "right_company", "original_number"): v = [r for r in R if r["kind"] == q]; print(f"  {q:16} passed {sum(map(good, v))} of {len(v)}")
if __name__ == "__main__": main()
