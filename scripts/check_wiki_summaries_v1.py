#!/usr/local/bin/python3
"""check_wiki_summaries_v1.py - find statements in wiki summaries that the cited claims do not support.

v1 (2027-01-01, by Claude). The summaries are written by a local model. On January 1, 2027, one of three new ones spelled
out LSF wrongly and another dropped "probably" from a forecast. This lists suspects; it never changes a page.

Each sentence is compared with the claims it cites (or, if it cites none, those its paragraph cites, plus the abstract).
  Scripts: numbers the claims lack; an abbreviation spelled out in words the claims lack; a cited claim that is gone;
           filler about "the provided text".
  Pass 1:  the small "source_check" model: supported, different, or added? Stated more firmly than the claims?
  Pass 2:  the larger "source_recheck" model rechecks what was flagged, with every claim the page's summary cites.
A sentence stays on the list only if pass 2 also objects, or one of the last three script checks does. Models come from local_models_v1.py.
  check_wiki_summaries_v1.py --out FILE.jsonl  [--wiki DIR] [--pages study-x,ibm,...]    all pages with a summary by default
  check_wiki_summaries_v1.py --out FILE.jsonl --report                                   print what is still flagged
  check_wiki_summaries_v1.py --out FILE.jsonl --selftest                                 planted errors, known answers
Self-test, January 1, 2027: caught 90 of 90 wrong numbers, wrong names and added facts; flagged 1 of 120 untouched sentences.
It is poor at dropped words such as "probably" (2 of 30), so those come from a word check, listed apart and not counted.
Resumable: a sentence already in the file, unchanged and with unchanged claims, is skipped. Exit 2 if anything is flagged.
"""
import argparse, collections, concurrent.futures as cf, hashlib, json, random, re, sys, time, urllib.request
from pathlib import Path
import pandas as pd
sys.dont_write_bytecode = True
import local_models_v1 as lm, source_check_script_v1 as k
SUM = re.compile(r"\n## Summary\n(.*?)(?=\n## |\Z)", re.S)
CITE = re.compile(r"\[\[study-([^|\]]+)\|(OBS-\w+)\]\]|\[(OBS-\w+)\]", re.I)
ABBR = re.compile(r"((?:[A-Z][\w/&-]*[\s-]+(?:(?:of|and|for|the|to|in|on)\s+)*){1,6}[A-Z][\w/-]*)\s+\(([A-Z][A-Za-z0-9/&-]{1,7})\)")
FILLER = re.compile(r"\b(?:the )?(?:provided|supplied|given|available) (?:text|material|materials|records?|observations|sources?|abstract|excerpts?)\b|\bthe (?:material|text|records?|observations|excerpts?) (?:(?:does|do|did) not|states?|stated|confirms?|confirmed|indicates?|notes?|noted|provides?|presents?|shows?|contains?)\b", re.I)
SOFT = re.compile(r"\b(?:[Pp]robably|[Pp]erhaps|[Pp]ossibly|may|might)\b")  # not the month of May
HEDGED = re.compile(r"\b(?:probabl\w*|perhaps|possibl\w*|may|might|could|can|likely|potential\w*|expect\w*|predict\w*|forecast\w*|anticipat\w*|project(?:ed|s|ion)\w*|plan(?:s|ned)|believe\w*|suggest\w*|warn\w*|caution\w*|risk\w*|if|question\w*|unless|would|argu\w*|estimat\w*|approximat\w*|up to|not)\b", re.I)
NOT_END = re.compile(r"(?:\b(?:Inc|Corp|Co|Ltd|vs|Dr|Mr|Ms|No|St|Jr|approx|e\.g|i\.e|U\.S|U\.K)|\b[A-Z])\.$")
FACT = dict(type="choice", instructions="A summary sentence was written from the records. Compare it with them. Compare every number, name and date exactly. Judge only what the sentence says, not what it leaves out.", criteria=dict(
    supported="everything the sentence says is stated in the records or plainly follows from them",
    different="the sentence gives a number, name, date, cause or outcome that differs from the records",
    added="the sentence states a specific fact that the records do not contain"))
FIRM = dict(type="noul", instructions="Does the sentence present something as certain or as fact that the records only call probable, possible, expected, planned or claimed?", criteria={"true": "a word such as probably, may, could, expected, plans or claims in the records was dropped and the sentence is firmer", "false": "the sentence is about as certain as the records"})
ASK = """You check one sentence of a summary against the records it was written from. Use only the records.

RECORDS
{ev}

SENTENCE
{s}

Look for a real error a careful editor would fix: a wrong number, name or date; a cause, comparison or outcome the records do not give; a forecast, plan or vendor claim presented as settled fact; a specific fact found in no record. Rewording, rounding words, leaving things out, and plain inferences are fine. Each record starts with its year; a sentence may use it.
Reply with JSON only: {{"error": true or false, "problem": "one short sentence, or empty", "record_words": "5 to 25 consecutive words copied from the records that show it, or empty"}}"""

def post(path, d, t=600):
    return json.load(urllib.request.urlopen(urllib.request.Request(f"{lm.OLLAMA}/{path}", json.dumps(d).encode(), {"Content-Type": "application/json"}), timeout=t))

def sentences(par):
    """Split a paragraph; citations stay with the sentence they follow."""
    out = []; cur = ""
    for w in re.split(r"(?<=[.!?])\s+|(?<=\])\s+(?=[A-Z])|(?<=\)\))\s+(?=[A-Z])", par):
        bare = CITE.sub("", w).strip(" .,;()")
        if out and not cur and not bare: out[-1] += " " + w; continue  # citations printed after the full stop
        cur = f"{cur} {w}".strip()
        if NOT_END.search(cur): continue
        out.append(cur); cur = ""
    if cur: out.append(cur)
    return out

def clean(s):
    return re.sub(r"\s+([.,;])", r"\1", re.sub(r"[ \t]{2,}", " ", re.sub(r"\(\s*[,;]?\s*\)", "", re.sub(r"\[abstract\]", "", CITE.sub("", s), flags=re.I)))).strip(" ,;")

def load(wiki):
    D = Path(wiki) / "data"; O = pd.read_parquet(D / "observations.parquet").fillna({"metric_value": "", "metric_name": ""}); S = pd.read_parquet(D / "studies.parquet").set_index("study_id")
    idx = {}
    for r in O.itertuples():
        m = re.search(r"obs-\w+$", str(r.obs_id), re.I)
        y = r.year_observed if pd.notna(r.year_observed) else ""
        idx[(str(r.study_id).lower(), (m.group(0) if m else str(r.obs_id)).upper())] = f"({str(y)[:4] or 'undated'}) {r.metric_name}: {r.metric_value}"
    return idx, S

def items(wiki, idx, S, want=None):
    out = []
    low = {str(i).lower(): i for i in S.index}
    for f in sorted((Path(wiki) / "wiki").glob("*/*.md")):
        if f.parent.name not in ("studies", "entities", "technologies") or (want and f.stem not in want): continue
        t = f.read_text(encoding="utf-8"); m = SUM.search(t)
        if not m: continue
        txt = re.sub(r"\n_(?:Summary written by|\(truncated).*", "", m.group(1)); sid = None; head = ""
        if f.parent.name == "studies":
            x = re.search(r'^study_id: "?(.*?)"?$', t, re.M); sid = x.group(1) if x else None
            if sid and sid.lower() in low:
                r = S.loc[low[sid.lower()]]; head = f"Study: {r.get('title')}. Author: {r.get('author')}. Date: {r.get('date')}. Type: {r.get('type')}. Subject: {r.get('subject_domain')}.\nAbstract: {r.get('abstract')}"
        else:
            x = re.search(r'^title: "?(.*?)"?$', t, re.M); fm = t.split("\n---\n")[0]; head = "Page about: " + (x.group(1) if x else f.stem) + ". " + " ".join(re.findall(r"^(?:entity_type|sector|status|years_active|category|vendor|lifecycle_stage|stage|first_year\w*): .+$", fm, re.M))
        key = lambda c: ((c[0] or sid or "").lower(), (c[1] or c[2]).upper())
        page = list(dict.fromkeys(key(c) for c in CITE.findall(txt)))
        for par in filter(str.strip, txt.split("\n\n")):
            pc = list(dict.fromkeys(key(c) for c in CITE.findall(par)))
            for s in sentences(" ".join(par.split())):
                c = list(dict.fromkeys(key(c) for c in CITE.findall(s))); b = clean(s)
                if len(b.split()) < 4: continue
                use = c or pc or page; ev = [idx[x] for x in use if x in idx]; allv = [idx[x] for x in page if x in idx]
                out.append(dict(page=f"{f.parent.name}/{f.stem}", s=b, head=head, ev=ev, allv=allv, gone=["|".join(x) for x in c if x not in idx]))
    return out

def script_checks(i):
    src = i["head"] + "\n" + "\n".join(i["allv"]); cited = i["head"] + "\n" + "\n".join(i["ev"]); flags = []
    have = k.nums(cited); miss = sorted(n for n in k.nums(i["s"]) - have if not (len(n) == 4 and n.endswith("0") and n + "s" in i["s"]))
    if miss: flags.append("numbers not in the cited claims: " + ", ".join(miss))
    w = set(k.toks(src))
    for long, ab in ABBR.findall(i["s"]):
        lost = [x for x in k.toks(long) if len(x) > 2 and x not in k.STOP and x not in w]
        if lost: flags.append(f"abbreviation spelled out: {long} ({ab}), words not in the claims: {', '.join(lost)}")
    if FILLER.search(i["s"]): flags.append("talks about its own source material")
    if i["gone"]: flags.append("cited claim no longer exists: " + ", ".join(i["gone"]))
    return flags

def softer(i):
    """A word check the models are poor at (they missed 28 of 30 in the self-test): the claim hedges, the sentence does not."""
    return len(i["ev"]) == 1 and bool(SOFT.search(i["ev"][0])) and not HEDGED.search(i["s"])

def first(i):
    a = post("v1/systemone", dict(model=lm.model("source_check"), state=dict(records=(i["head"] + "\n" + "\n".join(f"- {e}" for e in i["ev"]))[:16000], sentence=i["s"]), questions=dict(fact=FACT, firm=FIRM), keep_alive="15m"))["answers"]
    f = a["fact"]["choice"]; return dict(fact=f, sure=round(a["fact"]["probabilities"][f], 3), firmer=round(a["firm"]["noul"], 3))

def second(i):
    ev = (i["head"] + "\n" + "\n".join(f"- {e}" for e in dict.fromkeys(i["ev"] + i["allv"])))[:30000]
    r = post("api/generate", dict(model=lm.model("source_recheck"), prompt=ASK.format(ev=ev, s=i["s"]), stream=False, think=False, keep_alive="15m", options=dict(temperature=0, num_predict=300, num_ctx=16384)))
    m = re.search(r"\{.*\}", r.get("response") or "", re.S)
    try: a = json.loads(m.group(0)); return dict(error=bool(a["error"]), problem=str(a.get("problem", "")), record_words=str(a.get("record_words", "")))
    except Exception: return dict(error=True, problem="unreadable answer from the second model", record_words="")

def ident(i): return hashlib.sha1("\x1f".join([i["page"], i["s"], i["head"], *i["ev"]]).encode()).hexdigest()[:16]
def suspect(p1): return p1["fact"] != "supported" or p1["firmer"] >= .5
def hard(flags): return any(f.startswith(("abbreviation", "cited claim", "talks about")) for f in flags)
def flagged(x): return hard(x["flags"]) or x.get("p2", {}).get("error", False)

def run(I, out, threads=6):
    """Pass 1 for everything, then pass 2, so the two models are not swapped in and out."""
    done = {}
    if out.exists():
        for l in open(out): x = json.loads(l); done.setdefault(x["id"], {}).update(x)
    todo = [i for i in I if "p1" not in done.get(ident(i), {})]; t0 = time.time()
    with open(out, "a") as f, cf.ThreadPoolExecutor(threads) as ex:
        def save(x): done.setdefault(x["id"], {}).update(x); f.write(json.dumps(x, ensure_ascii=False) + "\n"); f.flush()
        for n, (i, p1) in enumerate(zip(todo, ex.map(first, todo)), 1):
            save(dict(id=ident(i), page=i["page"], s=i["s"], flags=script_checks(i), softer=softer(i), p1=p1))
            if n % 1000 == 0: print(time.strftime("%T"), "pass 1:", n, "of", len(todo), flush=True)
        if todo: print(f"pass 1: {len(todo)} sentences, {(time.time() - t0) / len(todo):.2f} s each", flush=True)
        todo = [i for i in I if "p2" not in done[ident(i)] and (suspect(done[ident(i)]["p1"]) or done[ident(i)]["flags"])]; t0 = time.time()
        if todo: post("api/generate", dict(model=lm.model("source_check"), keep_alive=0))
        for n, i in enumerate(todo, 1):
            if n % 10 == 0 and any(m["name"] == lm.model("source_recheck") and m["size"] > 40e9 for m in lm.get("api/ps").get("models", [])): post("api/generate", dict(model=lm.model("source_recheck"), keep_alive=0)); time.sleep(3)
            save(dict(id=ident(i), p2=second(i)))
            if n % 200 == 0: print(time.strftime("%T"), "pass 2:", n, "of", len(todo), flush=True)
        if todo: print(f"pass 2: {len(todo)} sentences, {(time.time() - t0) / len(todo):.1f} s each", flush=True)
    return [dict(done[ident(i)], i=i) for i in I]

HEDGE = [(r"\b(?:is|are|was|were) (?:likely|expected|projected|planned|scheduled) to\b", "will"), (r"\b(?:may|might|could) (?!not)", "will "), (r"\bprobably ", ""), (r"\b(?:expected|predicted|anticipated|projected|forecast) that\b", "confirmed that")]
def selftest(I, out, each=30, seed=101):
    """Plants one error in real sentences that the scripts find clean; the same sentences unaltered are the controls."""
    R = random.Random(seed); pool = [i for i in I if i["ev"] and not script_checks(i)]; R.shuffle(pool); T = []; used = set()
    def plant(kind, fn):
        n = 0
        for i in pool:
            if n == each: break
            if id(i) in used: continue
            s = fn(i)
            if s and s != i["s"]: used.add(id(i)); n += 1; T.append(dict(i, kind=kind, s=s)); T.append(dict(i, kind="unaltered"))
    def num(i):
        m = [x for x in re.finditer(r"(?<![\w.,-])\d{2,3}(?![\w,]|\.\d)", i["s"])]
        if not m: return None
        m = R.choice(m); v = str(round(int(m.group()) * R.choice((.6, 1.4, 1.7)))); return None if v in k.nums(" ".join(i["ev"])) else i["s"][:m.start()] + v + i["s"][m.end():]
    def hedge(i):
        for a, b in HEDGE:
            if re.search(a, i["s"]): return re.sub(a, b, i["s"], count=1)
    def name(i):
        for a, b in (("IBM", "Digital"), ("Microsoft", "Novell"), ("Oracle", "Informix"), ("HP", "Sun"), ("Sun", "HP"), ("Intel", "Motorola"), ("Cisco", "3Com")):
            if re.search(rf"\b{a}\b", i["s"]) and not re.search(rf"\b{b}\b", " ".join(i["allv"]) + i["head"]): return re.sub(rf"\b{a}\b", b, i["s"])
    def added(i): return i["s"].rstrip(".") + R.choice((", which doubled its market share within two years.", ", after a lawsuit by a competitor.", ", according to a survey of 400 users.", ", because customers complained about cost."))
    for kind, fn in (("number", num), ("hedge dropped", hedge), ("name", name), ("added fact", added)): plant(kind, fn)
    res = run(T, out); print(f"\n{'planted error':16}{'tested':>7}{'pass 1':>8}{'final':>7}")
    for kind in ("number", "hedge dropped", "name", "added fact", "unaltered"):
        v = [x for x in res if x["i"]["kind"] == kind]; print(f"{kind:16}{len(v):7}{sum(suspect(x['p1']) or bool(x['flags']) for x in v):8}{sum(map(flagged, v)):7}")
    print("\nUnaltered sentences flagged (read these: some may be real errors):")
    for x in res:
        if x["i"]["kind"] == "unaltered" and flagged(x): print("-", x["page"], "|", x["s"][:300], "|", x.get("p2", {}).get("problem"))
    print("\nPlanted errors missed:")
    for x in res:
        if x["i"]["kind"] != "unaltered" and not flagged(x): print("-", x["i"]["kind"], "|", x["s"][:220], "|", x["p1"])

def report(res):
    bad = [x for x in res if flagged(x)]; n = collections.Counter(x["page"] for x in bad)
    for x in bad:
        print(f"\n{x['page']}\n  {x['s']}"); [print("  script:", f) for f in x["flags"]]
        if x.get("p2", {}).get("error"): print("  model:", x["p2"]["problem"], "| records say:", x["p2"]["record_words"])
    soft = [x for x in res if x.get("softer")]
    if soft: print(f"\nCertainty: {len(soft)} sentences whose one cited claim says may, might, probably or perhaps, while the sentence does not. Most will be fine; skim them.")
    for x in soft: print("-", x["page"], "|", x["s"][:260])
    print(f"\n{len(res)} sentences on {len({x['page'] for x in res})} pages; {len(bad)} flagged on {len(n)} pages"); return len(bad)

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("--out", required=True, type=Path); p.add_argument("--wiki", default=str(Path.home() / "Repos/kastner-aberdeen-wiki"))
    p.add_argument("--pages", help="page file names, no .md, separated by commas"); p.add_argument("--report", action="store_true"); p.add_argument("--selftest", action="store_true"); a = p.parse_args()
    want = set(a.pages.split(",")) if a.pages else None; I = items(a.wiki, *load(a.wiki), want)
    if want and len({i["page"] for i in I}) < len(want): print("no summary found on:", sorted(want - {i["page"].split("/")[1] for i in I}))
    if not I: sys.exit("No summaries to check.")
    if a.selftest: return selftest(I, a.out)
    if a.report:
        done = {}
        for l in open(a.out): x = json.loads(l); done.setdefault(x["id"], {}).update(x)
        res = [done[ident(i)] for i in I if "p1" in done.get(ident(i), {})]; print(f"{len(I) - len(res)} sentences not checked yet")
    else: res = run(I, a.out)
    sys.exit(2 if report(res) else 0)
if __name__ == "__main__": main()
