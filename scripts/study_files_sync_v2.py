#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Also fixed: v1 stopped on the study alias maps, which have no disposition column. Replaces study_files_sync_v1.py, which is kept unchanged.
"""study_files_sync_v2.py - bring ids in the study files into line with the masters.

The study files still hold placeholder, merged and wrong ids; rebuilding from them would bring old errors back.
  observations.csv: entity_id and tech_id are set to the master's value for the same observation (matched on obs_id, or
      on study + legacy_obs_id with the same metric name).
  entities.csv, technologies.csv: an id changes only when the row's own name proves the record: through an alias map,
      by letter case, because exactly one master record has that name, through the NAMES table below, or because every
      observation that used the id in that study now points at one other record. If the id plainly belongs to something
      else and no master record exists, the row gets a new id made from its own name, so it cannot pass as another
      company or product. Rows that become the same id are joined.
Names that only differ in wording (SAME) keep their id. New ids and anything left alone are listed in --out. Only ids (and joined notes) change. Only tracked study folders.
Dry-run by default; --commit writes one zip backup first.
"""
import argparse, csv, datetime as dt, glob, io, re, subprocess, sys, zipfile
from collections import Counter, defaultdict
from pathlib import Path
csv.field_size_limit(10**9)
R = Path(__file__).resolve().parent.parent
def table(b):
    t = b.decode("utf-8-sig"); bom = b.startswith(b"\xef\xbb\xbf"); eol = "\r\n" if b.split(b"\n", 1)[0].endswith(b"\r") else "\n"
    rows = list(csv.reader(io.StringIO(t, newline="")))
    for q in (csv.QUOTE_ALL, csv.QUOTE_MINIMAL, csv.QUOTE_NONNUMERIC):
        if out(rows, (bom, eol, q)) == b: return rows, (bom, eol, q), True
    return rows, (bom, eol, csv.QUOTE_ALL), False
def out(rows, f):
    s = io.StringIO(newline=""); csv.writer(s, quoting=f[2], lineterminator=f[1]).writerows(rows)
    return (b"\xef\xbb\xbf" if f[0] else b"") + s.getvalue().encode()
def read(p):
    with open(p, encoding="utf-8-sig", newline="") as h: return list(csv.DictReader(h))
GEN = {"inc", "corp", "corporation", "the", "of", "and", "company", "co", "group", "systems", "software", "computer", "ltd", "llc", "international"}
W = lambda s: set(re.findall("[a-z0-9]+", s.lower())) - GEN
SUF = {"inc", "incorporated", "corp", "corporation", "the", "company", "co", "ltd", "limited", "llc", "plc", "nv", "sa", "ag"}
NAMES = {"entity": {"ibm": "ibm", "ibm corporation": "ibm", "hewlett-packard": "hewlett-packard", "hewlett-packard (hp)": "hewlett-packard",
    "aberdeen group": "aberdeen-group", "aberdeengroup": "aberdeen-group", "aberdeen group inc.": "aberdeen-group", "compaq": "compaq",
    "cisco": "cisco-systems", "baan": "baan-company", "baan company": "baan-company", "sap se": "sap-ag", "dell technologies": "dell",
    "d&b software": "dun-bradstreet-software", "siemens-nixdorf informatik": "siemens-nixdorf", "hitachi": "hitachi", "john logan": "john-logan",
    "peter kastner": "peter-s-kastner"}, "tech": {}}
SAME = set("oracle-7 clustering oracle-9i oracle-v7 wifi walmart aberdeen-elearning aicpa encryption tsmc assembler phi-computer-services api "
           "ai-expert-systems 32-bit-minicomputer star-office".split())
def norm(s, paren=True):
    if not paren: s = re.sub(r"\([^)]*\)", " ", s)
    return " ".join(w for w in re.findall(r"[a-z0-9.+#/]+", s.lower().replace("&", " and ").replace("-", " ").replace(",", " ")) if w.strip(".") not in SUF)
def main():
    p = argparse.ArgumentParser(); p.add_argument("--out", required=True); p.add_argument("--commit", action="store_true"); a = p.parse_args()
    al = {"entity": {}, "tech": {}}
    for f in glob.glob(str(R / "alias-maps/*.csv")):
        for r in read(f):
            k = "tech" if "alias_tech_id" in r else "entity"
            if r.get("disposition") == "MERGE_INTO": al[k][r[f"alias_{k}_id"]] = r[f"canonical_{k}_id"]
    M = {k: {r[f"{k}_id"]: r[f"{k}_name"] for r in read(R / f)} for k, f in (("entity", "_master_entities.csv"), ("tech", "_master_technologies.csv"))}
    for k in al:
        for _ in range(4): al[k] = {x: al[k].get(y, y) for x, y in al[k].items()}
        al[k] = {x: y for x, y in al[k].items() if x not in M[k] and y in M[k]}
    low = {k: {} for k in M}; byname = {k: defaultdict(set) for k in M}
    for k in M:
        c = Counter(i.lower() for i in M[k]); low[k] = {i.lower(): i for i in M[k] if c[i.lower()] == 1}
        for i, n in M[k].items(): byname[k][norm(n)].add(i); (k == "entity") and byname[k][norm(n, False)].add(i)
    obs, leg = defaultdict(list), defaultdict(list)
    for r in read(R / "_master_observations.csv"):
        obs[r["obs_id"]].append(r); leg[r["study_id"], r["legacy_obs_id"], r["metric_name"]].append(r)
    def same(k, i, n): return i in M[k] and (not W(n) or bool(W(n) & W(M[k][i])))
    def resolve(k, i, n, d):
        if same(k, i, n): return i, "ok"
        j = al[k].get(i) or low[k].get(i.lower())
        if j and same(k, j, n): return j, "alias or letter case"
        for q in ((norm(n), norm(n, False)) if k == "entity" else (norm(n),)):
            h = byname[k].get(q) if q else None
            if h and len(h) == 1: return next(iter(h)), "found by name"
        j = NAMES[k].get(n.strip().lower())
        if j in M[k]: return j, "found in NAMES table"
        if i in SAME: return i, "ok (wording differs)"
        y = seenmap.get((k, d, i), set())
        if len(y) == 1 and next(iter(y)) != i and next(iter(y)): return next(iter(y)), "shown by the study's observations"
        j = "-".join(re.findall("[a-z0-9]+", re.sub(r"\([^)]*\)", " ", n).lower().replace("&", " and ")))[:60]
        flat = [x for x in M[k] if x.lower().replace("-", "") == j.replace("-", "")]
        if len(flat) == 1 and same(k, flat[0], n): return flat[0], "found by name"
        return (j, "found by name" if W(n) & W(M[k][j]) else "UNPROVEN") if j in M[k] else (j, "new id from own name")
    files = subprocess.run(["git", "ls-files", "-z"], cwd=R, capture_output=True, text=True, check=True).stdout.split("\0")
    seenmap = defaultdict(set)
    files = [f for f in files if re.search(r"/data/(observations|entities|technologies)\.csv$", f)]
    files.sort(key=lambda f: not f.endswith("observations.csv"))
    st, new, left, refmt = Counter(), {}, [], 0; ids = defaultdict(set); used = []
    for f in files:
        b = (R / f).read_bytes(); rows, fmt, rt = table(b); h, name, sid = rows[0], Path(f).stem, Path(f).parent.parent.name
        orig = [list(r) for r in rows]; col = {c: i for i, c in enumerate(h)}
        if any(len(r) != len(h) for r in rows if r): st["files with ragged rows, skipped"] += 1; left.append([f, "", "", "ragged rows, file skipped"]); continue
        if name == "observations":
            for r in rows[1:]:
                if not r: continue
                g = lambda c: r[col[c]] if c in col else ""
                m = obs.get(g("obs_id")) or []
                if len(m) != 1: m = [x for x in m if x["study_id"] in (sid, g("study_id"))] or leg.get((g("study_id") or sid, g("obs_id"), g("metric_name"))) or []
                if len(m) != 1: st["observations with no single master match, left alone"] += 1; continue
                for k in ("entity", "tech"):
                    c = f"{k}_id"
                    if c in col:
                        seenmap[k, Path(f).parent, r[col[c]]].add(m[0][c])
                        if r[col[c]] != m[0][c]: st[f"observation {k} links changed"] += 1; r[col[c]] = m[0][c]
                        if r[col[c]]: used.append((k, Path(f).parent, r[col[c]]))
        else:
            k = "entity" if name == "entities" else "tech"; ic, nc = col.get(f"{k}_id"), col.get(f"{k}_name")
            if ic is None or nc is None: left.append([f, "", "", "no id or name column"]); continue
            seen, keep = {}, [rows[0]]
            for r in rows[1:]:
                if not r: keep.append(r); continue
                i, why = resolve(k, r[ic], r[nc], Path(f).parent); st[f"{name}: {why}"] += 1
                if why not in ("ok", "alias or letter case", "found by name", "ok (wording differs)"): left.append([f, r[ic], r[nc], f"{why}: {i}"])
                changed = i != r[ic]; r[ic] = i
                if i in seen and (changed or seen[i][1]):
                    q = seen[i][0]; o = col.get("notes")
                    if o is not None and r[o].strip() and r[o].strip() not in q[o]: q[o] = (q[o].strip() + " | " + r[o].strip()).strip(" |")
                    st[f"{name}: rows joined"] += 1; continue
                seen.setdefault(i, (r, changed)); keep.append(r); ids[k, Path(f).parent].add(i)
            rows = keep
        if rows != orig:
            new[f] = out(rows, fmt); st["files changed"] += 1; refmt += not rt
    miss = {(k, d, i) for k, d, i in used if i not in ids[k, d]}
    for k, v in sorted(st.items()): print(f"{v:6}  {k}")
    print(f"{refmt:6}  changed files whose quoting is normalized\n{len(miss):6}  ids used by observations but not listed in that study's own file")
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, quoting=csv.QUOTE_ALL); w.writerow(["file", "id", "name_in_study_file", "why"]); w.writerows(left)
        w.writerows([str(d.relative_to(R) if d.is_absolute() else d), i, M[k].get(i, ""), f"{k} used by an observation but not listed"] for k, d, i in sorted(miss, key=str))
    print("Details listed in", a.out)
    if not a.commit: print("DRY-RUN - no files written."); return
    z = R.parent / "Claude-Only/backups" / f"study_files_sync_v2_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}.zip"
    with zipfile.ZipFile(z, "x", zipfile.ZIP_DEFLATED) as q:
        for f in new: q.write(R / f, f)
    for f, b in new.items(): (R / f).write_bytes(b)
    print("COMMITTED; backup", z)
if __name__ == "__main__": main()
