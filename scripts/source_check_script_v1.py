#!/usr/local/bin/python3
"""source_check_script_v1.py - the part of the source check that needs no model.

A record is settled here only if one short stretch of its own source holds every number in the value, nearly all of the
value's distinctive words, and the name of the company it is filed under. Anything else goes to the model
(source_check_v1.py). Read-only for the archive.   --test FILE  score on known answers    --all --out FILE  whole archive
"""
import argparse, collections, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
import source_check_v1 as c
GEN = set("inc corp corporation company co ltd llc group computer computers systems system software international technologies technology the of and sa ag nv formerly later".split())
STOP = set("the and for with that this from are was were has have had its their they not but can will would which into than also more most over per all any one two other such been being may about when what who how our your out each both only".split())
NUM = re.compile(r"\d+(?:[.,]\d+)*")
nums = lambda s: {x.replace(",", "").rstrip(".") for x in NUM.findall(s)}
stem = lambda w: re.sub(r"(ing|ed|es|s|ly)$", "", w) if len(w) > 4 else w
toks = lambda s: [stem(w) for w in re.findall(r"[a-z0-9]+", re.sub(r"(?<=\d),(?=\d)", "", s.lower()))]
ALIAS = {"ibm": {"ibm"}, "digital-equipment-corporation": {"dec", "digital"}, "hewlett-packard": {"hp", "hewlett"}}
def names(ent, eid=""):
    out = set(); base = re.sub(r"\([^)]*\)", " ", ent)
    w = [x for x in re.findall(r"[a-z0-9]+", base.lower()) if x not in GEN and len(x) > 1]
    if w: out.add(stem(w[0]))
    out |= {stem(x.lower()) for x in re.findall(r"\(([A-Z][A-Za-z0-9&]{1,7})\)", ent)}
    n = ent.lower()
    if "digital equipment" in n: out |= {"dec", "digital"}
    if "hewlett" in n: out |= {"hp"}
    return out
class Source:
    def __init__(s, t):
        s.raw = t; s.w, s.at = [], []
        for m in re.finditer(r"[A-Za-z0-9]+(?:,\d{3})*", t): s.w.append(stem(m.group(0).lower().replace(",", ""))); s.at.append(m.start())
        s.pos = collections.defaultdict(list); s.nums = [(m.start(), m.group(0).replace(",", "").rstrip(".")) for m in NUM.finditer(t)]
        for i, x in enumerate(s.w): s.pos[x].append(i)
def check(src, ent, value, span=70, need=0.85, minw=5):
    vw = [w for w in dict.fromkeys(toks(value)) if len(w) > 2 and w not in STOP and not w.isdigit()]
    vn = nums(value); nm = names(ent)
    if len(vw) + len(vn) < minw or not nm: return None
    if vn - {n for _, n in src.nums}: return None
    c1 = collections.Counter()
    for w in vw:
        for i in src.pos.get(w, ()): c1[i // 35] += 1
    for b, _ in c1.most_common(4):
        a, z = max(0, b * 35 - 20), min(len(src.w), b * 35 + 35 + span // 2); win = set(src.w[a:z])
        if sum(w in win for w in vw) < need * len(vw): continue
        lo, hi = src.at[a], src.at[z - 1] + 30
        if vn - {n for p, n in src.nums if lo <= p <= hi}: continue
        if nm & win: return src.raw[lo:hi]
    return None
def test(files):
    S = c.sources(); C = {}; k = collections.Counter(); seen = set(); miss = []
    for f in files:
        for x in json.load(open(f)):
            if (x["id"], x["value"]) in seen: continue
            seen.add((x["id"], x["value"])); C.setdefault(x["study"], None); C[x["study"]] = C[x["study"]] or Source(c.text(S[x["study"]]))
            ok = bool(check(C[x["study"]], x["entity"], x["value"])); k[x["kind"], ok] += 1
            if ok and x["kind"] in ("wrong_company", "changed_number"): miss.append((x["kind"], x["study"][:30], x["entity"][:25], x["value"][:110]))
    for a in ("wrong_company", "changed_number", "right_company", "original_number"): print(f"{a:16} settled as good {k[a, True]:3}   left for the model {k[a, False]:3}")
    for m in miss: print("  WRONGLY SETTLED", *m, sep=" | ")
def everything(out, extra):
    S = c.sources(); name = {r["entity_id"]: r["entity_name"] for r in c.rows(c.R / "_master_entities.csv")}; k = collections.Counter(); cur = src = None
    with open(out, "w") as f:
        for r in sorted(c.rows(c.R / "_master_observations.csv"), key=lambda r: r["study_id"]):
            if r["study_id"] != cur:
                cur = r["study_id"]; t = c.text(S.get(cur, [])); x = Path(extra) / f"{cur}.txt"
                if len(t) <= 600 and x.exists(): t = c.plain(x)
                src = Source(t) if len(t) > 600 else None
            if not src: k["no source text"] += 1; continue
            p = check(src, name.get(r["entity_id"], ""), r["metric_value"]); k["settled by script" if p else "left for the model"] += 1
            if p: f.write(json.dumps(dict(id=r["obs_id"], study=cur, passage=p)) + "\n")
    print(dict(k))
if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--test", nargs="*"); p.add_argument("--all", action="store_true"); p.add_argument("--out"); p.add_argument("--extra", default="/nonexistent"); a = p.parse_args()
    if a.test: test(a.test)
    if a.all: everything(a.out, a.extra)
