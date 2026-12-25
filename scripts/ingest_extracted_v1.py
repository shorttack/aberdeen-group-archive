#!/usr/local/bin/python3
"""ingest_extracted_v1.py - file locally extracted records in the masters (Pete's go-ahead of 2026-12-24).

New studies: press articles quoting Kastner (Safari files) and ten 1998 Aberdeen slide decks. Redone studies: the thin ones whose titles
were garbled; their canned "This study analyzes ..." record is replaced by real ones and the canned abstract by one drawn from the text.
Every record carries the source quotation that a script found word for word in the document. Companies and technologies are linked only
when the name matches one already in the masters; otherwise the name goes in notes. New records are not yet scored.
Press text is copyrighted: it goes to the private repo with the address it came from. Slide decks are Aberdeen's and go in source/.
--catalog is catalog_v1.json: reviewed title, author, publication, date and type for each new study. Dry-run by default; --commit backs up first.
"""
import argparse, collections, csv, datetime as dt, hashlib, io, json, re, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
DAY = "2026-12-24"; W = c.R.parent / "Perplexity_Only/source_check_20261223"; V = Path.home() / "Repos/kastner-restricted-sources"
CANNED = re.compile(r"\W*This study analyzes .*prepared extraction artifacts", re.S); OK = {"market-data", "expert-opinion", "viability-prediction", "market-trend", "competitive-assessment", "product-launch", "strategic-decision", "corporate-action", "policy-recommendation"}
SUF = re.compile(r"\b(inc|incorporated|corp|corporation|company|co|ltd|llc|plc|group|computer|software|systems|international)\b")
nk = lambda s: re.sub(r"[^a-z0-9]+", " ", re.sub(r"\(.*?\)", " ", s.lower())).strip()
def names(rows, key, name):
    full = collections.defaultdict(set); short = collections.defaultdict(set)
    for r in rows:
        n = nk(r[name]); full[n].add(r[key]); s = " ".join(SUF.sub(" ", n).split())
        if len(s) > 2: short[s].add(r[key])
    def get(x):
        n = nk(x)
        for d, y in ((full, n), (short, n), (short, " ".join(SUF.sub(" ", n).split()))):
            if y and len(d.get(y, ())) == 1: return next(iter(d[y]))
        return ""
    return get
def main():
    p = argparse.ArgumentParser(); p.add_argument("--catalog", required=True); p.add_argument("--commit", action="store_true"); a = p.parse_args(); R = c.R; new = {}; K = json.load(open(a.catalog))
    ent = names(c.rows(R / "_master_entities.csv"), "entity_id", "entity_name"); tec = names(c.rows(R / "_master_technologies.csv"), "tech_id", "tech_name"); ALIAS = {"peter kastner": "peter-s-kastner", "peter s kastner": "peter-s-kastner", "kastner": "peter-s-kastner", "aberdeen group": "aberdeen-group", "aberdeen": "aberdeen-group", "aberdeen group inc": "aberdeen-group",
        "ibm": "ibm", "ibm corp": "ibm", "hewlett packard": "hewlett-packard", "hp": "hewlett-packard", "h p": "hewlett-packard", "hewlett packard co": "hewlett-packard", "hp compaq": "hp-compaq", "hp compaq merger": "hp-compaq", "amd": "amd",
        "computer associates": "computer-associates", "computer associates international inc": "computer-associates", "computer associates international": "computer-associates", "ca": "computer-associates", "digital": "digital-equipment-corporation", "sun": "sun-microsystems",
        "sun microsystems": "sun-microsystems", "sun microsystems inc": "sun-microsystems", "netscape": "netscape-communications", "gartner": "gartner", "international data corp": "idc"}
    who = lambda x: ALIAS.get(nk(x)) or ent(x)
    def load(f):
        rows, fmt, rt = table(f.read_bytes())
        if not rt: sys.exit(f"ERROR: writing {f} would reformat other rows; nothing written")
        return rows, fmt
    J = {j["id"]: j for f in ("jobs_new_v1.json", "jobs_redo_v1.json") for j in json.load(open(W / f))}; X = {x["id"]: x for f in ("extract_new_v1.jsonl", "extract_redo_v1.jsonl") for x in map(json.loads, open(W / f))}
    f = R / "_master_studies.csv"; srows, sf = load(f); sh = srows[0]; have = {r[0] for r in srows[1:]}; fo = R / "_master_observations.csv"; orows, of = load(fo); oh = orows[0]; o, s, mv = map(oh.index, ("obs_id", "study_id", "metric_value"))
    redo = {i for i, j in J.items() if j["kind"] == "study"}; top = collections.Counter(); gone = set(); texts = collections.defaultdict(set)
    for r in orows[1:]:
        if r[s] in redo:
            m = re.search(r"-OBS-(\d+)$", r[o]); top[r[s]] = max(top[r[s]], int(m.group(1))); texts[r[s]].add(nk(r[mv]))
            if CANNED.match(r[mv]) and X.get(r[s], {}).get("records"): gone.add(r[o])
    drop = set(json.load(open(W / "redo_repeats_v1.json"))) if (W / "redo_repeats_v1.json").exists() else set(); add = []; link = collections.Counter(); st = {}; n = collections.Counter(); folders = {}; priv = []
    def obs(sid, recs, year, page, src):
        L = []
        for k, r in enumerate(recs):
            if f"{sid}#{k}" in drop: n["repeats a record already there"] += 1; continue
            top[sid] += 1; e, t = who(r["subject"]), tec(r.get("technology", "") or "").replace("sql-server-2000-era", ""); spk = r.get("speaker", "").strip()
            if not e and spk: e = who(spk) if nk(spk) in ALIAS else ""
            nt = f'Source words: "{re.sub(chr(10), " ", r["quote"]).strip()}"' + (f" Said by {spk}." if spk else "") + ("" if e or not r['subject'].strip() else f" About: {r['subject']}.") + (f" Technology: {r['technology']}." if r.get("technology") and not t else "") + src
            d = dict(obs_id=f"{sid}-OBS-{top[sid]:03d}", study_id=sid, entity_id=e, tech_id=t, observation_type=r["type"].split(" ")[0] if r["type"].split(" ")[0] in OK else "expert-opinion", year_observed=year, metric_name=r["item"].strip(), metric_value=re.sub(r"\s+", " ", r["claim"]).strip(), confidence="high", verification_method="ingest-extraction", methodology_code="expert-opinion" if spk else "industry-analysis", source_page=page, notes=nt)
            L.append([d.get(x, "") for x in oh]); n["records"] += 1; n["linked to a company or person"] += bool(e); n["linked to a technology"] += bool(t)
            if e: link["entity", e, sid] += 1
            if t: link["tech", t, sid] += 1
        return L
    for i, k in K.items():
        j, x = J[i], X[i]
        if not x["records"]: n["new studies skipped: nothing usable"] += 1; continue
        slug = re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", k["title"].lower())).strip("-")[:40].strip("-"); sid = f"{slug}-{hashlib.md5((j.get('file') or j['text']).encode()).hexdigest()[:6]}"
        if sid in have: sys.exit(f"ERROR: {sid} exists")
        have.add(sid); m = x["meta"]; art = j["kind"] == "article"; year = k["date"][:4]
        row = dict(study_id=sid, title=k["title"], author=k["author"], date=k["date"], type=k["type"], subject_domain=m.get("domain", ""), methodology=("press-coverage, expert-quote-aggregation" if art else "industry-analysis, presentation") + ", quote-checked-local-extraction", source_file=Path(j.get("file") or j["text"]).name if art else k["file"], abstract=m.get("abstract", ""), license="CC-BY-4.0", importance=m.get("importance", ""), importance_rationale=m.get("importance_why", ""), relevance=m.get("relevance", ""), relevance_rationale=m.get("relevance_why", ""), prescience="not-applicable", prescience_rationale="Rule A: no usable scored obs -> not-applicable. Not yet scored.")
        st[sid] = [row.get(h, "") for h in sh]; L = obs(sid, x["records"], year, "online" if art else "slide deck", f" {k['publication']}, {k['date']}." if art else ""); add += L; n["new articles" if art else "new decks"] += 1
        folders[sid] = (("kastner-author" if "kastner" in k["author"].lower() else "other-authors"), row, L, None if art else W / "conv_slides" / (Path(j["text"]).stem + ".pdf"), W / j["text"], k, j)
        if art: priv.append((sid, j, k))
    red = {}
    for i in sorted(redo):
        x = X.get(i)
        if not x or not x["records"]: n["redone studies with nothing usable"] += 1; continue
        d = J[i]["date"]; red[i] = obs(i, x["records"], d[:4], "source PDF", ""); n["redone studies"] += 1
    body = [oh]; last = {r[s]: q for q, r in enumerate(orows)}
    for q, r in enumerate(orows[1:], 1):
        if r[o] not in gone: body.append(r)
        if r[s] in red and last[r[s]] == q: body += red[r[s]]
    body += add; assert len({r[o] for r in body}) == len(body); new[fo] = out(body, of); print(f"{fo.name}: {len(orows) - 1} -> {len(body) - 1} (canned removed {len(gone)})")
    ix = sh.index
    for r in srows[1:]:
        if r[0] in red:
            m = X[r[0]]["meta"]; n["canned abstracts replaced"] += bool(CANNED.match(r[ix("abstract")])) and bool(m.get("abstract"))
            if CANNED.match(r[ix("abstract")]) and m.get("abstract"): r[ix("abstract")] = m["abstract"]
            if r[ix("prescience")] == "not-applicable": r[ix("prescience")], r[ix("prescience_rationale")] = "not-applicable", f"Rule A: no usable scored obs -> not-applicable. Records re-extracted {DAY}; not yet scored."
    new[f] = out(srows + list(st.values()), sf); print(f"{f.name}: {len(srows) - 1} -> {len(srows) - 1 + len(st)}")
    for name in ("_master_prescience_scores.csv", "_master_prescience_short_horizon.csv", "_prediction_outcome_links.csv"):
        g = R / name; rows, fmt = load(g); I = [q for q, h in enumerate(rows[0]) if h.endswith("obs_id")]; kp = [rows[0]] + [r for r in rows[1:] if not any(r[q] in gone for q in I)]; new[g] = out(kp, fmt); print(f"{name}: {len(rows) - 1} -> {len(kp) - 1}")
    for kind, name in (("entity", "_master_entity_studies.csv"), ("tech", "_master_tech_studies.csv")):
        g = R / name; rows, fmt = load(g); seen = {tuple(r[:2]) for r in rows[1:]}; more = [[e, sid] for (k0, e, sid) in link if k0 == kind and (e, sid) not in seen]; new[g] = out(rows + more, fmt); print(f"{name}: {len(rows) - 1} -> {len(rows) - 1 + len(more)}")
    def cs(H, L): b = io.StringIO(newline=""); w = csv.writer(b, quoting=csv.QUOTE_ALL, lineterminator="\r\n"); w.writerow(H); w.writerows(L); return b.getvalue().encode()
    ME = {r["entity_id"]: r for r in c.rows(R / "_master_entities.csv")}; MT = {r["tech_id"]: r for r in c.rows(R / "_master_technologies.csv")}; copy = []
    for sid, (top_, row, L, pdf, txt, k, j) in folders.items():
        d = R / top_ / sid; new[d / "data/studies.csv"] = cs(sh, [st[sid]]); new[d / "data/observations.csv"] = cs(oh, L)
        for nm, key, M in (("entities", "entity_id", ME), ("technologies", "tech_id", MT)):
            H = list(next(iter(M.values()))) + ["study_id"]; u = sorted({r[oh.index(key)] for r in L} - {""}); new[d / f"data/{nm}.csv"] = cs(H, [list(M[y].values()) + [sid] for y in u])
        src = f"The article is under its publisher's copyright, so its text is not in this public archive. It was read from a saved copy of {j['url']}" if pdf is None else "The slides are in `source/original.pdf`, with their text in `source/_raw_text.txt`."
        new[d / "README.md"] = f"# {row['title']}\n\n| Field | Value |\n|---|---|\n| Author | {row['author']} |\n| Publication | {k['publication']} |\n| Date | {row['date']} |\n| Type | {row['type']} |\n\n{row['abstract']}\n\n## Records\n\n`data/observations.csv` has {len(L)} records. Each was extracted by a local language model and kept only if the words it rests on were found exactly in the source; those words are in the `notes` column. Records have not been scored for prescience.\n\n## Source\n\n{src}\n".encode()
        if pdf is not None: copy += [(pdf, d / "source/original.pdf"), (txt, d / "source/_raw_text.txt")]
    for i in red:
        for q in R.rglob(f"{i}/data/observations.csv"):
            fr, ff, ok = table(q.read_bytes())
            if not ok: continue
            fh = fr[0]; oi = fh.index("obs_id"); new[q] = out([fh] + [r for r in fr[1:] if r and r[oi] not in gone] + [[r[oh.index(h)] if h in oh else "" for h in fh] for r in red[i]], ff)
    print(dict(n)); print("study folders", len(folders), "| articles to the private repo", len(priv), "| files to write", len(new) + len(copy))
    if not a.commit: print("DRY-RUN"); return
    b = R.parent / "Perplexity_Only/backups" / f"ingest_extracted_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for g in new:
        if g.exists(): q = b / g.relative_to(R); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(g, q)
    M = V / "recovered-sources/MANIFEST.csv"; shutil.copy2(M, b / "recovered_MANIFEST.csv"); L = []
    for sid, j, k in priv:
        d = V / "recovered-sources" / sid; d.mkdir(parents=True, exist_ok=True); t = (W / j["text"]).read_text(errors="ignore"); (d / "extracted_text.txt").write_text(t, encoding="utf-8"); L.append([sid, "", f"recovered-sources/{sid}/extracted_text.txt", f"{j['url']} | {j['file']}", hashlib.sha256(Path(j["file"]).read_bytes()).hexdigest(), "good"])
    with open(M, "a", newline="", encoding="utf-8") as fh: csv.writer(fh, quoting=csv.QUOTE_ALL).writerows(L)
    for g, d in new.items(): g.parent.mkdir(parents=True, exist_ok=True); g.write_bytes(d)
    for x, y in copy: y.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(x, y)
    print("COMMITTED; backups", b)
if __name__ == "__main__": main()
