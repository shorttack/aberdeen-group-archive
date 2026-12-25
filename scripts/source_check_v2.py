#!/usr/local/bin/python3
"""source_check_v2.py - source check, fast form: script first, then a local model on what the script cannot settle.

v1 asked the model about one record at a time and had it copy a quote. v2 sends up to 8 records of one study together,
with the source in numbered lines; the model answers with codes and a line number. A script then checks that the line
shares words with the record and that every number in the value is somewhere in the source.
Read-only for the archive. Results are JSON lines and resumable. --stop-at HH:MM ends the run cleanly.
  --test FILE   known-answer test       --second FILE  recheck what the fast pass flagged, with --model
  --all   whole archive (needs --settled from source_check_script_v1.py)
"""
import argparse, collections, datetime as dt, json, random, re, sys, time, urllib.request
from pathlib import Path
sys.dont_write_bytecode = True
import source_check_v1 as c, source_check_script_v1 as k
PROMPT = """You check archive records against their source document. Use only the numbered source lines below.

SOURCE
{src}

RECORDS
{recs}

For each record give one line: record number, FACT, FILED, LINE.
FACT: S if the source states the value or clearly means it. C if the source gives a different number, name, date or claim for the same item. N if the source does not address it. Compare every number exactly. Rounding words and word order do not matter.
FILED: W only if the item is about a different company or person than the one it is filed under and there is no good reason to file it there. R if it is about that one, or that one makes the product, owns the program, ran the survey, wrote the study, or said it.
LINE: the number of the source line that best decides it, or 0.
Judge every record on its own. Some records are wrong on purpose. Answer only with lines like: 1 S R 14"""
def lines(t):
    out = []
    for l in t.splitlines():
        l = l.strip()
        while len(l) > 320:
            i = max(l.rfind(". ", 80, 320), l.rfind("; ", 80, 320)); i = i + 1 if i > 0 else (l.rfind(" ", 80, 320) if l.rfind(" ", 80, 320) > 0 else 320)
            out.append(l[:i].strip()); l = l[i:].strip()
        if re.search(r"[A-Za-z0-9]", l): out.append(l)
    return out
def pick(L, recs, cap=12000):
    if sum(map(len, L)) <= cap: return range(len(L))
    W = [set(k.toks(l)) for l in L]; n = len(L); df = collections.Counter(w for s in W for w in s); import math
    sc = [];
    for r in recs:
        q = {w for w in k.toks(f"{r['entity']} {r['metric'].replace('_', ' ')} {r['value']}") if len(w) > 1}; v = [sum(math.log(n / df[w]) for w in q & s) for s in W]
        sm = [v[i] + .5 * ((v[i - 1] if i else 0) + (v[i + 1] if i + 1 < n else 0)) for i in range(n)]; sc.append(sorted(range(n), key=lambda i: -sm[i]))
    got, size, d = set(), 0, 0
    while size < cap and d < n:
        for s in sc:
            for i in range(max(0, s[d] - 2), min(n, s[d] + 3)):
                if i not in got: got.add(i); size += len(L[i])
        d += 1
    return sorted(got)
CALLS = 0
def guard(model, limit_gb):
    """The model runner keeps old prompts in memory and grows without limit; unload it before the Mac starts swapping."""
    global CALLS; CALLS += 1
    if CALLS % 5: return
    ps = json.load(urllib.request.urlopen("http://localhost:11434/api/ps", timeout=30)).get("models", [])
    if any(m["name"] == model and m["size"] > limit_gb * 1e9 for m in ps):
        b = json.dumps(dict(model=model, keep_alive=0)).encode(); urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/generate", b, {"Content-Type": "application/json"}), timeout=60).read(); time.sleep(3)
LIMIT = 32
def ask(model, prompt, n):
    guard(model, LIMIT)
    b = json.dumps(dict(model=model, prompt=prompt, stream=False, think=False, keep_alive="15m", options=dict(temperature=0, num_predict=40 * n + 60, num_ctx=16384))).encode()
    d = json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/generate", b, {"Content-Type": "application/json"}), timeout=400))
    return {int(a): (f, w, int(l)) for a, f, w, l in re.findall(r"^\W*(\d+)[\s,|.:]+([SCN])[\s,|]+([RW])[\s,|]+L?(\d+)", d.get("response") or "", re.M)}
def judge(model, recs, src, L, nset):
    ix = list(pick(L, recs)); body = "\n".join(f"{i + 1}. {L[i]}" for i in ix)
    rt = "\n".join(f"{j}. Filed under: {r['entity']} | Item: {r['metric']} | Value: {r['value'][:700]}" for j, r in enumerate(recs, 1))
    a = ask(model, PROMPT.format(src=body, recs=rt), len(recs)); out = []
    for j, r in enumerate(recs, 1):
        f, w, l = a.get(j, ("?", "?", 0)); x = dict(fact=f, filed=w, line=l, quote=L[l - 1][:300] if 0 < l <= len(L) else "")
        near = set(k.toks(" ".join(L[max(0, l - 3):l + 2]))) if x["quote"] else set(); val = {t for t in k.toks(r["value"] + " " + r["metric"].replace("_", " ")) if len(t) > 2 and t not in k.STOP}
        x["line_ok"] = bool(near & val); x["numbers_missing"] = sorted(k.nums(r["value"]) - nset)
        x["passes"] = f == "S" and w == "R" and x["line_ok"] and not x["numbers_missing"]; out.append({**r, **x})
    return out
def prep(t): L = lines(t); return t, L, k.nums(t)
def test(files, model, out, B):
    random.seed(3); T = {}; S = c.sources(); by = collections.defaultdict(list); name = {r["entity_id"]: r["entity_name"] for r in c.rows(c.R / "_master_entities.csv")}
    for f in files:
        for x in json.load(open(f)): T[x["id"]] = x
    for x in T.values(): by[x["study"], x["id"].split("|")[1]].append(x)
    sides = [collections.defaultdict(list), collections.defaultdict(list)]
    for (s, o), v in by.items():
        random.shuffle(v)
        for i, x in enumerate(v[:2]): sides[i][s].append(x)
    fill = collections.defaultdict(list)
    for r in c.rows(c.R / "_master_observations.csv"): fill[r["study_id"]].append(dict(id="filler", kind="filler", study=r["study_id"], entity=name.get(r["entity_id"], ""), metric=r["metric_name"], value=r["metric_value"]))
    n, t0, R = 0, time.time(), []
    for side in sides:
        for s, v in side.items():
            p = prep(c.text(S[s]))
            for i in range(0, len(v), B):
                g = v[i:i + B]; have = {x["metric"] for x in g}; g = g + [x for x in fill[s] if x["metric"] not in have][:B - len(g)]; random.shuffle(g); R += judge(model, g, *p); n += len(g)
    json.dump(R, open(out, "w"), indent=1); print(model, "batch", B, "|", n, "records,", round((time.time() - t0) / n, 2), "s each")
    for q in ("wrong_company", "changed_number", "right_company", "original_number"):
        v = [x for x in R if x["kind"] == q]; g = sum(x["passes"] for x in v)
        print(f"  {q:16}{len(v):4}  passed {g:3}  flagged {len(v) - g:3} ", dict(collections.Counter(x["fact"] + x["filed"] for x in v).most_common(5)))
def everything(model, out, settled, extra, B, stop):
    end = deadline(stop)
    S = c.sources(); name = {r["entity_id"]: r["entity_name"] for r in c.rows(c.R / "_master_entities.csv")}
    done = {json.loads(l)["id"] for f in [out, *settled] if Path(f).exists() for l in open(f)}; by = collections.defaultdict(list)
    for r in c.rows(c.R / "_master_observations.csv"):
        if r["obs_id"] not in done: by[r["study_id"]].append(dict(id=r["obs_id"], study=r["study_id"], entity=name.get(r["entity_id"], "") or "(none given)", entity_id=r["entity_id"], metric=r["metric_name"], value=r["metric_value"], year=r["year_observed"], type=r["observation_type"]))
    total = sum(map(len, by.values())); n = bad = 0; t0 = time.time(); print(time.strftime("%H:%M:%S"), total, "to do; stop at", end, flush=True)
    order = sorted(by); random.Random(1).shuffle(order)  # a stopped run is still a fair sample
    with open(out, "a") as f:
        for s in order:
            t = c.text(S.get(s, [])); x = Path(extra or "/nonexistent") / f"{s}.txt"; ex = len(t) <= 600 and x.exists(); t = c.plain(x) if ex else t
            if len(t) <= 600: continue
            p = prep(t)
            for i in range(0, len(by[s]), B):
                if end and dt.datetime.now() >= end: print(time.strftime("%H:%M:%S"), "STOPPED at the time limit;", n, "done; rerun to resume", flush=True); return
                try: R = judge(model, by[s][i:i + B], *p); bad = 0
                except Exception as e:
                    print(time.strftime("%H:%M:%S"), s, repr(e)[:160], flush=True); bad += 1; time.sleep(20)
                    if bad >= 5: sys.exit("ERROR: five failures in a row; rerun to resume")
                    continue
                for r in R: f.write(json.dumps({**r, "recovered_source": ex}) + "\n")
                f.flush(); o = n; n += len(R)
                if n // 500 > o // 500: print(time.strftime("%H:%M:%S"), n, "done,", round((time.time() - t0) / n, 2), "s each,", sum(x["passes"] for x in R), "of last", len(R), "passed", flush=True)
    print(time.strftime("%H:%M:%S"), "FINISHED", n, flush=True)
def second(first, model, out, extra, stop, istest):
    """Ask a stronger model, one record at a time, about the records the fast pass flagged."""
    end = deadline(stop); rows = json.load(open(first)) if istest else [json.loads(l) for l in open(first)]; rows = [r for r in rows if not r["passes"] and r["id"] != "filler"]
    done = {json.loads(l)["id"] for l in open(out)} if Path(out).exists() else set(); rows = [r for r in rows if r["id"] not in done]; S = c.sources(); cur = src = None; n = bad = 0; t0 = time.time()
    print(time.strftime("%H:%M:%S"), "second pass:", len(rows), "to do; stop at", end, flush=True); K = ("id", "kind", "study", "entity", "entity_id", "metric", "value", "year", "type", "recovered_source")
    with open(out, "a") as f:
        for r in rows:
            if end and dt.datetime.now() >= end: print(time.strftime("%H:%M:%S"), "STOPPED at the time limit;", n, "done; rerun to resume", flush=True); break
            if r["study"] != cur:
                cur = r["study"]; src = c.text(S.get(cur, [])); x = Path(extra or "/nonexistent") / f"{cur}.txt"; src = c.plain(x) if len(src) <= 600 and x.exists() else src; ns = k.nums(src)
            try: guard(model, 44); a = c.judge(model, r, src); bad = 0
            except Exception as e:
                print(time.strftime("%H:%M:%S"), r["id"], repr(e)[:160], flush=True); bad += 1; time.sleep(20)
                if bad >= 5: sys.exit("ERROR: five failures in a row; rerun to resume")
                continue
            a["numbers_missing"] = sorted(k.nums(r["value"]) - ns); a["passes"] = a["passes"] and not a["numbers_missing"]
            f.write(json.dumps({**{q: r[q] for q in K if q in r}, "first": r["fact"] + r["filed"], **a}) + "\n"); f.flush(); n += 1
            if n % 250 == 0: print(time.strftime("%H:%M:%S"), n, "done,", round((time.time() - t0) / n, 2), "s each", flush=True)
        else: print(time.strftime("%H:%M:%S"), "SECOND PASS FINISHED", n, round((time.time() - t0) / max(n, 1), 2), "s each", flush=True)
    if istest:
        R = [json.loads(l) for l in open(out)]
        for q in ("wrong_company", "changed_number", "right_company", "original_number"): v = [x for x in R if x["kind"] == q]; print(f"  {q:16} rechecked {len(v):3}  now passed {sum(x['passes'] for x in v):3}")
def deadline(stop):
    if not stop: return None
    h, m = map(int, stop.split(":")); e = dt.datetime.now().replace(hour=h, minute=m, second=0, microsecond=0); return e + dt.timedelta(days=e < dt.datetime.now())
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--test", nargs="*"); p.add_argument("--all", action="store_true"); p.add_argument("--model", default="qwen3.6:35b-mlx"); p.add_argument("--out", required=True)
    p.add_argument("--second"); p.add_argument("--second-is-test", action="store_true"); p.add_argument("--settled", nargs="*", default=[]); p.add_argument("--extra"); p.add_argument("--batch", type=int, default=8); p.add_argument("--stop-at"); a = p.parse_args()
    if a.test: test(a.test, a.model, a.out, a.batch)
    if a.second: second(a.second, a.model, a.out, a.extra, a.stop_at, a.second_is_test)
    if a.all: everything(a.model, a.out, a.settled, a.extra, a.batch, a.stop_at)
