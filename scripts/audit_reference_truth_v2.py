#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): skips the Claude-Only folder too. Replaces audit_reference_truth_v1.py, which is kept unchanged.
"""audit_reference_truth_v2.py - READ-ONLY. Do the masters' links mean what they say?

audit_master_integrity_v3.py proves that ids resolve. This asks whether each id
resolves to the RIGHT company or technology. It writes one CSV row per suspect and
changes nothing.

  R1 name-mismatch   the same observation in the study's own file is linked to a company or
                     technology with a different name
  R2 dangling        id used by observations but absent from the master
  R3 id-vs-name      master row whose name shares nothing with its own id
  R4 text-contradict observation text names another company or technology listed in the
                     same study, and never the one it is linked to (a lead, not proof)
  R5 untestable      observation has no named counterpart in the study's own files
  R6 no-package      study has no structured package, so R1/R4/R5 cannot test it
  R7 duplicate-name  several master ids carry the same company or technology name

Usage: /usr/local/bin/python3 scripts/audit_reference_truth_v2.py --archive . --out DIR
"""
import argparse, collections, csv, os, re, sys
from pathlib import Path

csv.field_size_limit(10**9)
STOP = set("""inc incorporated corp corporation company co ltd limited llc plc ag sa bv gmbh the of and for a
software computer computers computing technologies technology international communications systems system group
server services solutions products enterprise data management platform network networks""".split())
SAME = [{"ibm", "international business machines"}, {"dec", "digital equipment", "digital"}, {"hp", "hewlett packard"},
        {"phi", "philip hankins"}, {"walmart", "wal mart", "wal mart stores"}, {"idc", "international data"},
        {"att", "at t"}, {"smcc", "sun microsystems"}, {"sgi", "silicon graphics"}, {"ncr", "national cash register"}]


def rd(p):
    with open(p, newline="", encoding="utf-8-sig", errors="replace") as f:
        return list(csv.DictReader(f))


def flat(s):
    return " ".join(re.findall(r"[a-z0-9]+", (s or "").lower()))


def toks(s):
    return {t for t in flat(s).split() if t not in STOP}


def initials(s):
    return "".join(w[0] for w in re.findall(r"[a-z0-9]+", re.sub(r"\(.*?\)", " ", s.lower())) if w not in ("of", "and", "the", "for"))


def stem(t):
    return t[:-1] if len(t) > 4 and t.endswith("s") else t


def same(a, b):
    fa, fb = flat(a), flat(b)
    if fa == fb or fa.replace(" ", "") == fb.replace(" ", ""):
        return True
    ta, tb = {stem(t) for t in toks(a)}, {stem(t) for t in toks(b)}
    if ta & tb or (not ta and not tb and set(fa.split()) & set(fb.split())):
        return True
    ca, cb = "".join(fa.split()), "".join(fb.split())
    for x, y, cy in ((a, tb, cb), (b, ta, ca)):
        i = initials(x)
        if len(i) > 1 and (i in y or any(len(t) > 1 and i.startswith(t) and len(t) >= 3 for t in y)):
            return True
    if any(len(t) > 4 and t in cb for t in ta) or any(len(t) > 4 and t in ca for t in tb):
        return True
    return any(any(re.search(rf"\b{re.escape(n)}\b", fa) for n in g) and any(re.search(rf"\b{re.escape(n)}\b", fb) for n in g) for g in SAME)


def mentioned(name, text):
    """True if the distinctive part of a name appears in already-flattened text."""
    for g in SAME:
        if any(re.search(rf"\b{re.escape(n)}\b", flat(name)) for n in g):
            if any(re.search(rf"\b{re.escape(n)}\b", text) for n in g):
                return True
    names = [name] + re.findall(r"\((.*?)\)", name)
    ws = {stem(t) for n in names for t in toks(n) if len(t) > 2}
    tt = {stem(t) for t in text.split()}
    i = initials(name)
    return bool(ws & tt) or (len(i) > 2 and i in tt)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--archive", default=".")
    p.add_argument("--masters", help="folder of _master_*.csv to test instead of --archive (e.g. a backup)")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    arc = Path(a.archive).expanduser()
    mst = Path(a.masters).expanduser() if a.masters else arc
    S, O = rd(mst / "_master_studies.csv"), rd(mst / "_master_observations.csv")
    kinds = {
        "entity": ("entity_id", "entity_name", rd(mst / "_master_entities.csv"), "entities.csv", rd(mst / "_master_entity_studies.csv")),
        "tech": ("tech_id", "tech_name", rd(mst / "_master_technologies.csv"), "technologies.csv", rd(mst / "_master_tech_studies.csv")),
    }
    sids = {s["study_id"] for s in S}
    pkg = collections.defaultdict(lambda: {"entity": collections.defaultdict(set), "tech": collections.defaultdict(set)})
    pobs = {}
    for root, dirs, files in os.walk(arc):
        if Path(root) == arc:
            dirs[:] = [d for d in dirs if d not in (".git", "reports", "Claude-Only", "Perplexity_Only", "Perplexity_Reference", "Pete_Only", "_skills")]
        if "observations.csv" in files:
            po = rd(Path(root) / "observations.csv")
            ids = {r.get("study_id") for r in po} & sids
            for r in po:
                for c in ("obs_id", "legacy_obs_id"):
                    if r.get(c):
                        pobs[r.get("study_id"), r[c]] = r
            for k, (ic, nc, _, fn, _) in kinds.items():
                if fn in files:
                    for r in rd(Path(root) / fn):
                        for s in ids:
                            if r.get(ic) and r.get(nc):
                                pkg[s][k][r[ic]].add(r[nc])
            for s in ids:
                pkg[s]
    matched = {o["study_id"] for o in O if (o["study_id"], o["obs_id"]) in pobs or (o["study_id"], o["legacy_obs_id"] or "-") in pobs}
    out, stat = [], collections.OrderedDict()

    def add(chk, kind, study, id_, master, other, n, sample=""):
        out.append(dict(check=chk, kind=kind, study_id=study, id=id_, master_name=master, study_or_other_name=other,
                        observations=n, sample=sample[:200].replace("\n", " ")))

    for kind, (ic, nc, M, _, J) in kinds.items():
        name = {r[ic]: r[nc] for r in M}
        use = collections.Counter(o[ic] for o in O if o[ic])
        g = collections.defaultdict(list)
        for o in O:
            if o[ic]:
                g[o["study_id"], o[ic]].append(o)
        pairs = set(g) | {(r["study_id"], r[ic]) for r in J}
        tested = 0
        for s, i in sorted(pairs):
            L = g.get((s, i), [])
            smp = f"{L[0]['metric_name']}: {L[0]['metric_value']}" if L else "study link only"
            if i not in name:
                add("R2", kind, s, i, "", " / ".join(sorted(pkg[s][kind].get(i, []))) if s in pkg else "", len(L), smp)
                continue
            if s not in pkg:
                continue
            loc = pkg[s][kind]
            wrong, none = collections.defaultdict(list), []
            for o in L:
                po = pobs.get((s, o["obs_id"])) or pobs.get((s, o["legacy_obs_id"] or "-"))
                # renumbered studies: no observation matches, so fall back to the id itself
                names = loc.get(po.get(ic) or "-") if po else (loc.get(i) if s not in matched else None)
                if not names:
                    none.append(o)
                elif any(same(name[i], x) for x in names):
                    tested += 1
                else:
                    tested += 1
                    wrong[" / ".join(sorted(names))].append(o)
            for x, bad in wrong.items():
                add("R1", kind, s, i, name[i], x, len(bad), f"{bad[0]['obs_id']}: {bad[0]['metric_name']}: {bad[0]['metric_value']}")
            if none:
                add("R5", kind, s, i, name[i], "", len(none), f"{none[0]['metric_name']}: {none[0]['metric_value']}")
            L = [o for o in L if not any(o in b for b in wrong.values())]
            others = {(j, x) for j, xs in loc.items() if j != i for x in xs if not same(x, name[i])}
            bad = []
            for o in L:
                t = flat(o["metric_name"] + " " + o["metric_value"])
                if mentioned(name[i], t) or any(mentioned(x, t) for x in loc.get(i, ())):
                    continue
                m = flat(o["metric_name"])
                hit = sorted(x for _, x in others if mentioned(x, m))
                if hit:
                    bad.append((o, hit))
            if bad:
                add("R4", kind, s, i, name[i], " / ".join(sorted({h for _, hs in bad for h in hs}))[:300], len(bad),
                    f"{bad[0][0]['obs_id']}: {bad[0][0]['metric_name']}: {bad[0][0]['metric_value']}")
        for r in M:
            i = r[ic]
            if re.match(r"(?i)^(ent|tech|e|t|enc)[-_]?s?\w{0,4}[-_]?\d+", i):
                continue
            if not same(i.replace("-", " "), r[nc]):
                add("R3", kind, "", i, r[nc], "", use[i])
        dup = collections.defaultdict(list)
        for r in M:
            dup[" ".join(sorted(toks(re.sub(r"\(.*?\)", " ", r[nc])))) or flat(r[nc])].append(r[ic])
        for k, v in dup.items():
            if len(v) > 1:
                add("R7", kind, "", " | ".join(sorted(v, key=lambda i: -use[i])), name[v[0]], "", sum(use[i] for i in v))
        stat[kind] = (sum(use.values()), tested)
    nop = collections.Counter(o["study_id"] for o in O if o["study_id"] not in pkg)
    for s in sorted(sids - set(pkg)):
        add("R6", "study", s, "", "", "", nop[s])
    d = Path(a.out).expanduser()
    d.mkdir(parents=True, exist_ok=True)
    with open(d / "reference_truth_suspects.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]), quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(sorted(out, key=lambda r: (r["check"], r["kind"], -r["observations"])))
    for k, (n, t) in stat.items():
        print(f"{k}: {n:,} linked observations; {t:,} testable against the study's own list")
    c = collections.defaultdict(lambda: [0, 0, set()])
    for r in out:
        x = c[r["check"], r["kind"]]
        x[0] += 1; x[1] += r["observations"]; x[2].add(r["study_id"])
    for (chk, k), (n, o, s) in sorted(c.items()):
        print(f"{chk} {k:7} rows {n:>5}  observations {o:>6}  studies {len(s - {''}):>4}")
    print(f"Wrote {d}/reference_truth_suspects.csv")


if __name__ == "__main__":
    main()
