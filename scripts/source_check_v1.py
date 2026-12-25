#!/usr/local/bin/python3
"""source_check_v1.py - ask a local model whether an observation is supported by its own source text.

The archive's own metadata and observation tables are cut from the source text first, so the model cannot grade the
archive against itself. The model must quote the source; a script confirms the quote is really there. No quote, no pass.
Read-only for the archive: it writes only its results file (JSON lines, resumable).
  --make-test FILE  build the known-answer test set      --test FILE  run a model on it      --score FILE  report
  --all  check every observation that has source text (use --model and --out);
         --extra DIR holds <study_id>.txt for studies whose text is not in the archive
"""
import argparse, base64, collections, csv, glob, json, math, random, re, sys, time, urllib.request
from pathlib import Path
csv.field_size_limit(10**9)
R = Path(__file__).resolve().parent.parent
CUT = re.compile(r"^#{1,4} .*(frictionless|metadata appendix|study record|observation summary|document assessment|prescience detail|key observations|thread assessment|actual outcomes).*$", re.I | re.M)
rows = lambda p: list(csv.DictReader(open(p, encoding="utf-8-sig", newline="")))
squash = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
def sources():
    d = collections.defaultdict(list)
    for f in glob.glob(str(R / "**/source/*"), recursive=True):
        p = Path(f)
        if p.name in ("_raw_text.txt", "original_text.md"): d[p.parent.parent.name].append(p)
    return d
def plain(p):
    t = p.read_text(encoding="utf-8", errors="ignore"); q = re.sub(r"\s+", "", t)
    if len(q) > 200 and re.fullmatch(r"[A-Za-z0-9+/]+={0,2}", q):  # some source files were saved base64-encoded
        try: return base64.b64decode(q + "=" * (-len(q) % 4)).decode("utf-8")
        except ValueError: pass
    return t
def text(ps):
    best = ""
    for p in ps:
        t = plain(p); m = CUT.search(t); t = t[:m.start()] if m else t
        if len(t) > len(best): best = t
    return best
def passages(t, q, size=1600, top=7):
    if len(t) <= 13000: return t
    ch = [t[i:i + size + 200] for i in range(0, len(t), size)]; sets = [set(squash(c).split()) for c in ch]; n = len(ch)
    w = {x: math.log((n + 1) / (1 + sum(x in s for s in sets))) for x in set(squash(q).split())}
    best = sorted(range(n), key=lambda i: -sum(v for x, v in w.items() if x in sets[i]))[:top]
    return "\n[...]\n".join(ch[i] for i in sorted(set(best) | {0}))
PROMPT = """You check one archive record against its source document. Use only the source text below.

SOURCE TEXT
{src}

RECORD
Company or person the record is filed under: {ent}
Item: {metric}
Value: {value}

Decide:
1. "fact": "supported" if the source states the value or clearly means it; "contradicted" if the source gives a different number, name, date or claim for the same item; "not_found" if the source does not address it. Compare every number exactly. Rounding words ("about", "more than"), word order and unit spelling do not matter.
2. "about": the one company, person or organization in the source that the item is really about.
3. "filed_under": "wrong" only if the item is about a different company or person and the record has no good reason to be filed here. "right" if it is about the one it is filed under, or that one makes the product, owns the program, ran the survey, wrote the study, or said it.
4. "quote": copy 5 to 25 consecutive words from the source that decide the answer, exactly as written. Use "" if there are none.
Reply with JSON only: {{"fact": "...", "about": "...", "filed_under": "...", "quote": "..."}}"""
def ask(model, prompt):
    b = json.dumps(dict(model=model, prompt=prompt, stream=False, think=False, keep_alive="10m", options=dict(temperature=0, num_predict=512, num_ctx=16384))).encode()
    q = urllib.request.Request("http://localhost:11434/api/generate", b, {"Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(q, timeout=300)); s = (d.get("response") or d.get("thinking") or "")
    m = re.search(r"\{.*\}", s, re.S)
    try: return json.loads(m.group(0))
    except Exception: return dict(fact="unreadable", filed_under="unreadable", quote="", raw=s[:300])
def judge(model, c, src):
    p = passages(src, " ".join((c["entity"], c["metric"], c["value"]))); a = ask(model, PROMPT.format(ent=c["entity"], metric=c["metric"], value=c["value"], src=p))
    q = squash(str(a.get("quote", ""))).split(); t3 = [" ".join(q[i:i + 3]) for i in range(len(q) - 2)]; full = f" {squash(src)} "
    a["quote_real"] = bool(t3) and sum(f" {x} " in full for x in t3) / len(t3) >= 0.7  # allows a line break or stray mark inside
    n1, n2 = (set(squash(x).split()) - {"inc", "corp", "corporation", "company", "group", "computer", "systems", "software", "the", "of"} for x in (str(a.get("about", "")), c["entity"]))
    if a.get("filed_under") == "wrong" and n1 & n2: a["filed_under"] = "right"; a["filed_fixed"] = True  # it named the same company
    a["passes"] = a.get("fact") == "supported" and a.get("filed_under") == "right" and a["quote_real"]
    return a
def make(out, seed):
    random.seed(seed); S = sources(); T = {}
    def src(s):
        if s not in T: T[s] = text(S.get(s, []))
        return T[s]
    now = {r["obs_id"]: r for r in rows(R / "_master_observations.csv")}
    bk = R.parent / "Perplexity_Only/backups"; old = rows(next(bk.glob("_master_observations.csv.bak_entity_mislabels_v1_*")))
    name = {r["entity_id"]: r["entity_name"] for r in rows(R / "_master_entities.csv")}
    name0 = {r["entity_id"]: r["entity_name"] for r in rows(next(bk.glob("_master_entities.csv.bak_entity_mislabels_v1_*")))}
    tst = []; add = lambda k, r, e, v: tst.append(dict(id=f"{k}|{r['obs_id']}", kind=k, study=r["study_id"], entity=e, metric=r["metric_name"], value=v))
    link = [(o, now[o["obs_id"]]) for o in old if o["obs_id"] in now and o["entity_id"] and squash(name0.get(o["entity_id"], ""))[:5] != squash(name.get(now[o["obs_id"]]["entity_id"], ""))[:5]
            and now[o["obs_id"]]["entity_id"] and len(src(o["study_id"])) > 1500]
    al = {r["alias_entity_id"]: r["canonical_entity_id"] for f in glob.glob(str(R / "alias-maps/entity_alias_map_*.csv")) for r in rows(f) if r["disposition"] == "MERGE_INTO"}
    for _ in range(4): al = {k: al.get(v, v) for k, v in al.items()}
    link = [(o, n) for o, n in link if al.get(o["entity_id"], o["entity_id"]) != n["entity_id"]]  # a merge is not an error
    print("known wrong links with source text:", len(link), "in", len({o["study_id"] for o, _ in link}), "studies")
    for o, n in random.sample(link, min(40, len(link))): add("wrong_company", n, name0[o["entity_id"]], n["metric_value"]); add("right_company", n, name[n["entity_id"]], n["metric_value"])
    num = []
    for r in now.values():
        m = re.search(r"(?<![\w.,-])(\d{2,3}(?:\.\d)?)(?=%| percent| million| billion| users| MB| GB| MHz)", r["metric_value"])
        if m and r["entity_id"] and len(r["metric_value"]) > 25 and len(src(r["study_id"])) > 1500 and re.search(rf"(?<![\d.]){re.escape(m.group(1))}(?![\d])", src(r["study_id"])): num.append((r, m))
    random.shuffle(num); seen = set(); k = 0
    for r, m in num:
        if r["study_id"] in seen or k == 40: continue
        seen.add(r["study_id"]); k += 1; x = float(m.group(1)); y = x * random.choice((0.6, 1.4, 1.7)); y = f"{y:.1f}" if "." in m.group(1) else str(round(y))
        add("changed_number", r, name[r["entity_id"]], r["metric_value"][:m.start()] + y + r["metric_value"][m.end():]); add("original_number", r, name[r["entity_id"]], r["metric_value"])
    tst.sort(key=lambda t: t["study"]); json.dump(tst, open(out, "w"), indent=1); print(len(tst), "test records;", collections.Counter(t["kind"] for t in tst))
def run(tf, model, out):
    tst = json.load(open(tf)); S = sources(); done = {json.loads(l)["id"] for l in open(out)} if Path(out).exists() else set(); t0 = time.time(); n = 0
    with open(out, "a") as f:
        for c in tst:
            if c["id"] in done: continue
            a = judge(model, c, text(S[c["study"]])); f.write(json.dumps({**c, "model": model, **a}) + "\n"); f.flush(); n += 1
    print(model, n, "records,", round((time.time() - t0) / max(n, 1), 1), "s each")
def run_all(model, out, extra=None):
    S = sources(); name = {r["entity_id"]: r["entity_name"] for r in rows(R / "_master_entities.csv")}
    done = {json.loads(l)["id"] for l in open(out)} if Path(out).exists() else set(); cur, src, n, bad, t0 = None, "", 0, 0, time.time()
    todo = sorted((r for r in rows(R / "_master_observations.csv") if r["obs_id"] not in done), key=lambda r: (r["study_id"], r["obs_id"]))
    with open(out, "a") as f:
        for r in todo:
            if r["study_id"] != cur: cur = r["study_id"]; src = text(S.get(cur, [])); x = Path(extra or "/nonexistent") / f"{cur}.txt"; src = plain(x) if len(src) <= 600 and x.exists() else src
            if len(src) <= 600: continue
            c = dict(id=r["obs_id"], study=cur, entity=name.get(r["entity_id"], "") or "(none given)", entity_id=r["entity_id"], metric=r["metric_name"], value=r["metric_value"], year=r["year_observed"], type=r["observation_type"])
            for wait in (0, 10, 60):
                time.sleep(wait)
                try: a = judge(model, c, src); bad = 0; break
                except Exception as e: a = None; print(time.strftime("%H:%M:%S"), c["id"], repr(e)[:200], flush=True)
            if a is None:  # left out of the file, so a rerun tries it again
                bad += 1
                if bad >= 5: sys.exit("ERROR: five records in a row failed; stopped. Rerun to resume.")
                continue
            f.write(json.dumps({**c, "model": model, **a}) + "\n"); f.flush(); n += 1
            if n % 500 == 0: print(time.strftime("%H:%M:%S"), n, "done this run,", round((time.time() - t0) / n, 2), "s each", flush=True)
    print(time.strftime("%H:%M:%S"), "FINISHED", n, "this run", flush=True)
def score(out):
    r = [json.loads(l) for l in open(out)]; print(r[0]["model"], len(r))
    for k in ("wrong_company", "changed_number", "right_company", "original_number"):
        v = [x for x in r if x["kind"] == k]; p = sum(x["passes"] for x in v); bad = k in ("wrong_company", "changed_number")
        print(f"  {k:16} {len(v):3}  " + (f"caught {len(v) - p}, missed {p}" if bad else f"passed {p}, sent for review {len(v) - p}"), dict(collections.Counter((x.get('fact'), x.get('filed_under'), x['quote_real']) for x in v).most_common(5)))
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--make-test"); p.add_argument("--test"); p.add_argument("--extra"); p.add_argument("--all", action="store_true"); p.add_argument("--score"); p.add_argument("--model"); p.add_argument("--out"); p.add_argument("--seed", type=int, default=1223); a = p.parse_args()
    if a.make_test: make(a.make_test, a.seed)
    if a.test: run(a.test, a.model, a.out)
    if a.all: run_all(a.model, a.out, a.extra)
    if a.score: score(a.score)
