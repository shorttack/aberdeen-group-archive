#!/usr/local/bin/python3
"""local_first_read_v1.py - TRIAL: read documents for claims with local models only, and compare with the cloud reading.

v1 (2027-01-01, by Claude). In the December 29, 2026 test, local Qwen 3.8 found as many key points as GPT-6 Luna, but called
6 key forecasts facts and changed the meaning of 3 claims. So two small-model checks are added after the reading.
  read     the "source_recheck" model reads each document with the ingest prompt (same fields, same rules as Luna)
  check    scripts: quotation word for word, numbers in the document. The "sort" model: does it agree with the kind?
           The "source_check" model: does the document support the claim, and is the claim no firmer than the document?
  compare  against a folder of finished cloud answers for the same documents
Nothing leaves the Mac. Nothing is written to the masters. Until Pete approves it, this is a trial, not an ingest step.
  local_first_read_v1.py read    --work BATCH --out FOLDER --ids H001,H002     BATCH holds items.json and fixed/ID.txt
  local_first_read_v1.py check   --work BATCH --out FOLDER
  local_first_read_v1.py compare --work BATCH --out FOLDER --cloud BATCH/final_ready
Each step skips finished documents.
"""
import argparse, collections, json, re, sys, time, urllib.request
from pathlib import Path
sys.dont_write_bytecode = True
import local_models_v1 as lm, sort_records_v1 as sr, source_check_v1 as c, check_wiki_summaries_v1 as ck
PROMPT_FILE = Path(__file__).with_name("local_first_read_prompt_v1.txt")  # Luna's ingest prompt of December 29, 2026, unchanged
STUDY = ["market-study", "product-profile", "vendor-snapshot", "impact-brief", "white-paper", "case-analysis", "research-agenda", "press-release", "presentation", "web-page"]
SUPPORT = dict(type="choice", instructions="A claim was written from this document. Does the document say it? Compare every number, name and condition.", criteria=dict(
    supported="the document states it or plainly means it", changed="the document says something different about the same point: other number, name, subject, cause or condition", not_found="the document does not say it"))
FIRMER = dict(ck.FIRM, instructions="Does the claim present something as certain or as fact that the document only calls probable, possible, expected, planned or claimed?")
LETTER = {"forecast": "F", "judgment": "J", "advice": "J", "fact": "P"}
squash = lambda s: re.sub(r"[^a-z0-9$%]+", "", s.lower())
def post(path, d, t=1800): return json.load(urllib.request.urlopen(urllib.request.Request(f"{lm.OLLAMA}/{path}", json.dumps(d).encode(), {"Content-Type": "application/json"}), timeout=t))
def doc(W, i): return (W / f"fixed/{i}.txt").read_text()
def first_json(t): d, _ = json.JSONDecoder(strict=False).raw_decode(t[t.index("{"):]); assert d["observations"]; return d
def read(W, O, ids):
    m = lm.model("source_recheck")
    for i in ids:
        f = O / f"{i}.json"
        if f.exists(): continue
        t = doc(W, i); w = len(t.split()); p = PROMPT_FILE.read_text().replace("<<STUDY>>", json.dumps(STUDY)).replace("<<N>>", str(12 if w < 500 else 20 if w < 1500 else 35)) + t
        for k in (1, 2):
            t0 = time.time(); r = post("api/chat", dict(model=m, messages=[dict(role="user", content=p)], stream=False, think=False, keep_alive="15m", options=dict(temperature=0, seed=k, num_ctx=32768, num_predict=12000)))
            try: f.write_text(json.dumps(dict(id=i, model=m, sec=round(time.time() - t0), ans=first_json(r["message"]["content"])), indent=1)); print(time.strftime("%T"), i, w, "words", round(time.time() - t0), "s", flush=True); break
            except Exception as e: (O / f"{i}.raw{k}.txt").write_text(r["message"]["content"]); print(i, "try", k, type(e).__name__, flush=True)
def check_claim(t, T, N, o):
    a = post("v1/systemone", dict(model=lm.model("sort"), state=f"[{o.get('year') or '?'}] {o.get('item', '')}: {o['claim'][:420]} (source words: {o.get('quote', '')[:300]})", questions=dict(code=sr.Q), keep_alive="15m"))["answers"]["code"]
    b = post("v1/systemone", dict(model=lm.model("source_check"), state=dict(document=c.passages(t, o["claim"] + " " + o.get("quote", "")), claim=o["claim"]), questions=dict(fact=SUPPORT, firm=FIRMER), keep_alive="15m"))["answers"]
    q = squash(o.get("quote", "")); k = a["choice"]; mine = LETTER.get(o.get("kind"), "?")
    return dict(quote_ok=bool(q) and q in T, numbers_missing=sorted(ck.k.nums(o["claim"]) - N), sorted_as=k, sure=round(a["probabilities"][k], 3), kind_doubt=(k == "F") != (mine == "F") and a["probabilities"][k] >= .6,
                support=b["fact"]["choice"], support_sure=round(b["fact"]["probabilities"][b["fact"]["choice"]], 3), firmer=round(b["firm"]["noul"], 3))
def doubts(x): return [n for n, v in (("quotation", not x["quote_ok"]), ("number", x["numbers_missing"]), ("kind", x["kind_doubt"]), ("meaning", x["support"] != "supported"), ("firmer", x["firmer"] >= .5)) if v]
def check(W, O, ids):
    n = collections.Counter(); t0 = time.time()
    for i in ids:
        f = O / f"{i}.json"
        if not f.exists(): continue
        j = json.loads(f.read_text())
        if "checks" not in j: t = doc(W, i); T, N = squash(t), ck.k.nums(t); j["checks"] = [check_claim(t, T, N, o) for o in j["ans"]["observations"]]; f.write_text(json.dumps(j, indent=1))
        n["claims"] += len(j["checks"]); n["clean"] += sum(not doubts(x) for x in j["checks"]); [n.update(["doubt: " + d for d in doubts(x)]) for x in j["checks"]]
    print(dict(n), f"{time.time() - t0:.0f} s")
def grams(s, k=4): w = re.findall(r"[a-z0-9]+", s.lower()); return {tuple(w[a:a + k]) for a in range(len(w) - k + 1)} or {tuple(w)}
def compare(W, O, ids, cloud):
    n = collections.Counter(); only = []
    for i in ids:
        f, g = O / f"{i}.json", cloud / f"{i}.json"
        if not (f.exists() and g.exists()): continue
        L = json.loads(f.read_text()); R = json.loads(g.read_text())["ans"]; A = L["ans"]; n["documents"] += 1; n["seconds"] += L.get("sec", 0); X = L.get("checks") or [None] * len(A["observations"])
        n["same year"] += str(A.get("date"))[:4] == str(R.get("date"))[:4]; n["same authors"] += sorted(map(squash, A.get("authors") or [])) == sorted(map(squash, R.get("authors") or []))
        lg = [grams(o.get("quote", "")) for o in A["observations"]]; hit = set(); n["local claims"] += len(lg)
        for o in R["observations"]:
            n["cloud claims"] += 1; n["cloud " + o["kind"]] += 1; q = grams(o["quote"]); s = [len(q & z) / min(len(q), len(z)) for z in lg]; b = max(range(len(s)), key=s.__getitem__)
            if s[b] < .4: only.append((i, o["kind"], o["claim"])); continue
            hit.add(b); n["found by both"] += 1; n["both " + o["kind"]] += 1; x = A["observations"][b]; lk = x["kind"]; n["same kind"] += lk == o["kind"]
            if (lk == "forecast") != (o["kind"] == "forecast"): n["forecast disagreement"] += 1; n["... of those, doubted by the kind check"] += bool(X[b] and X[b]["kind_doubt"])
        n["local only"] += len(lg) - len(hit)
    for k, v in n.items(): print(f"  {k:45}{v}")
    (O / "cloud_only.json").write_text(json.dumps(only, indent=1)); print("cloud claims the local reading lacks:", O / "cloud_only.json")
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("step", choices=["read", "check", "compare"]); p.add_argument("--work", required=True, type=Path); p.add_argument("--out", required=True, type=Path); p.add_argument("--ids"); p.add_argument("--cloud", type=Path); a = p.parse_args()
    a.out.mkdir(parents=True, exist_ok=True); ids = a.ids.split(",") if a.ids else sorted(f.stem for f in (a.work / "fixed").glob("*.txt"))
    {"read": lambda: read(a.work, a.out, ids), "check": lambda: check(a.work, a.out, ids), "compare": lambda: compare(a.work, a.out, ids, a.cloud or a.work / "final_ready")}[a.step]()
if __name__ == "__main__": main()
