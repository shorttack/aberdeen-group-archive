#!/usr/local/bin/python3
# v7 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces ingest_harvest_v6.py, which is kept unchanged.
"""ingest_harvest_v7.py - add harvested documents, already read and quote-checked, to the masters (ingest skill v22).

v6 (2027-01-01): needs WORK/held_check.csv from check_held_text_v1.py, and will not add a document as a new study when its text or address is already held, unless the "approved" column says why.
v5 (2027-01-01): a document found on another web site (page_url) is labelled with that site in the license, README and collection stats, not "Internet Archive".
v4 (2026-12-31): pages of a paper that a web site split into several files are listed as "further page", not "second copy".
v3 (2026-12-31): name rules that pointed at merged ids now point at the kept record, and a rule naming an id the masters lack stops the run. (In v1 "Digital" fell back to PathWorks.)
v2 (2026-12-30): works for any later batch. It adds to data_sources/internet_archive_links.csv instead of requiring that it not exist; reads any item names;
accepts documents that are not at the Internet Archive (page_url in decided.json); takes dates and authors already settled in the answers; marks machine-read scans;
and, for a document that replaces a thinner held study, carries that study's rating until merge_duplicate_studies_v3.py joins the two.

Rules agreed with Pete on 2026-12-29:
  - The masters and study folders hold metadata, claims and the short quotation behind each claim. The document itself stays at its
    Internet Archive address, which goes in source_file. No document text or file is written to this repo.
  - New studies carry no prescience rating until searched, cited evidence is scored.
  - A document the archive already holds adds an address to data_sources/internet_archive_links.csv. Its claims and scores are not touched.
  - A fuller copy of a held study becomes the study; "replaces" in decided.json names the held one. Run merge_duplicate_studies_v3.py afterwards.
  - Companies and technologies are matched to the masters and alias maps first. A new company is added only if a claim is about it, a new
    technology only if a claim is about it and the document names its vendor. Everything else is named in notes.
  - Date and author: what the document shows, else Aberdeen's own publications list, else the harvest's date.
--work is the folder holding decided.json, final/ and (after --commit) ingest_map.csv. --root lets a test run on a copy of the masters.
Dry-run by default: writes the proposed rows to WORK/dryrun/ only. --commit backs up first.
"""
import argparse, collections as C, csv, datetime as dt, glob, io, json, re, shutil, sys
from difflib import SequenceMatcher
from pathlib import Path
sys.dont_write_bytecode = True
from study_files_sync_v1 import table, out, norm
HERE = Path(__file__).resolve().parent.parent
LIC = "Metadata: CC-BY-4.0. Document: Internet Archive terms of use, research only; copyright remains with its owner"
site = lambda d: re.sub(r"^www\.", "", d["page_url"].split("/")[2]) if d.get("page_url") else "Internet Archive"
TYPES = dict(forecast=["viability-prediction"], advice=["strategic-recommendation"], judgment=["technology-assessment", "competitive-assessment", "market-assessment", "expert-opinion"],
    fact=["market-data", "survey-finding", "benchmark-result", "product-launch", "corporate-action", "technical-claim"])
WHO = {"aberdeen": "aberdeen-group", "aberdeen group": "aberdeen-group", "digital": "digital-equipment-corporation", "digital equipment": "digital-equipment-corporation", "digital equipment corporation": "digital-equipment-corporation", "dec": "digital-equipment-corporation", "hp": "hewlett-packard", "hewlett packard": "hewlett-packard", "sap": "sap-ag",
    "sap america": "sap-america", "at&t": "att-corp", "ca": "computer-associates", "computer associates": "computer-associates", "computer associates international": "computer-associates", "sun": "sun-microsystems", "sgi": "silicon-graphics", "ibm": "ibm", "vantive": "vantive-corporation",
    "peter kastner": "peter-s-kastner", "bay": "bay-networks", "tandem": "tandem-computers", "wang labs": "wang-laboratories", "unisys": "unisys", "cabletron": "cabletron-systems", "ernst and young": "ernst-and-young",
    "sni": "siemens-nixdorf", "iss": "internet-security-systems", "dynasoft": "ENT-DYS-001", "kodak": "eastman-kodak", "paradyne": "paradyne-networks", "software americas": "software-ag", "deloitte and touche consulting group/ics": "deloitte-consulting",
    "magic solutions": "", "organization": "", "hvac": "", "flowers": "", "century": "", "walker financial solutions": "", "compaq services": "compaq", "sunservice": "sun-microsystems", "data general": "data-general-corporation", "microsoft": "microsoft", "oracle": "oracle-corporation", "aol": "aol", "america online": "aol"}
WHAT = {"as/400": "as400-advanced-series", "as/400e": "as400e-series", "system/390": "ibm-s390", "system/390 enterprise server": "ibm-s390", "os/390": "os390", "java": "JAVA", "nt": "windows-nt", "windows nt": "windows-nt", "microsoft nt": "windows-nt", "nt server": "nt-server", "nt 5.0": "windows-nt-5", "nt server 5.0": "windows-nt-5", "nt server 4.0": "nt-server-40",
    "merced": "ia-64", "p7 merced": "ia-64", "ios": "cisco-ios", "pcs": "personal-computer", "sql server": "microsoft-sql-server", "sql server 7.0": "microsoft-sql-server-7", "sql server 6.5": "ms-sql-server-65", "microsoft windows 95": "windows-95", "r/3": "sap-r3", "sap r/3 system": "sap-r3", "numa": "numa-architecture", "oltp": "oltp-systems",
    "activedirectory": "active-directory", "active directory": "active-directory", "public key infrastructures": "pki", "netware": "novell-netware", "netware 5": "novell-netware-5", "netware 5.0": "novell-netware-5", "origin2000": "TECH-SGI-002", "origin2000 servers": "TECH-SGI-002", "origin servers": "sgi-origin", "os/2 warp server": "os2-warp-server", "nds": "novell-nds",
    "tivoli management environment 10 framework": "tivoli-tme", "tme 10": "tivoli-tme", "praesidium": "hp-praesidium", "exchange": "exchange-server", "microsoft component object model": "com-component-object-model", "microsoft com architecture": "com-component-object-model", "alpha platform": "alpha", "protean": "marcam-protean", "openroad": "ca-openroad", "visual age for java": "t4-02", "analytic applications": "analytical-apps", "systems application architecture": "ibm-saa", "ingres/dbms": "ca-ingres-dbms",
    "network computing architecture": "oracle-nca", "open enterprise desktop": "lawson-oed", "c++ softbench 5.0": "softbench-5", "business intelligence family": "TECH-S4-001", "information integration family": "ibm-information-integration-family", "lawson web service center": "lawson-web-service-centers", "proliant": "compaq-proliant-servers", "uniface": "uniface",
    "dynamics": "great-plains-dynamics", "solaris": "solaris", "customer order management": "", "java development kit": "", "caching": "", "access": "", "intel mp workstation technologies": "", "eba": ""}
VEN = "ibm|microsoft|oracle|sap|hp|hewlett packard|digital|dec|compaq|sun|novell|sybase|informix|intel|ca|silicon graphics|sgi|cisco|tivoli|sequent|tandem|data general|dg|lotus|lawson|marcam|software ag|attachmate|baan|unisys|ncr|stratus|borland|netscape|peoplesoft|symantec|progress|great plains|hyperion|citrix".split("|")
rd = lambda p: list(csv.DictReader(open(p, newline="", encoding="utf-8-sig")))
slug = lambda s: re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s.lower().replace("'", "").replace("\u2019", ""))).strip("-")
def loose(s): return " ".join(w for w in norm(s, False).split() if w not in {"group", "systems", "software", "computer", "computers", "technologies", "technology", "international", "communications", "solutions"})
def bare(s):
    s = norm(re.sub(r"[\u00ae\u2122]", "", s), False); v = next((v for v in sorted(VEN, key=len, reverse=True) if s.startswith(v + " ")), ""); return s[len(v) + 1:] if v and len(s) > len(v) + 3 else s
def finder(R, kind, rows, used):
    """name -> id: exact name, name without Inc./Corp., alias-map names, then the core word(s) if only one record has them."""
    i, n = f"{kind}_id", f"{kind}_name"; ids = {r[i] for r in rows}; ex = C.defaultdict(set); lo = C.defaultdict(set); br = C.defaultdict(set)
    for r in rows: ex[norm(r[n])].add(r[i]); ex[norm(r[n], False)].add(r[i]); lo[loose(r[n])].add(r[i]); br[bare(r[n])].add(r[i])
    for f in glob.glob(str(R / "alias-maps/*.csv")):
        for r in rd(f):
            if r.get("disposition") == "MERGE_INTO" and f"canonical_{kind}_id" in r and r[f"canonical_{kind}_id"] in ids: ex[norm(r[f"alias_{kind}_name_as_stored"], False)].add(r[f"canonical_{kind}_id"])
    def pick(c):
        c = sorted(c, key=lambda z: -used[z]); return c[0] if len(c) == 1 or used[c[0]] > used[c[1]] else ""
    def get(x):
        """'' = not in the masters; None = known to be ambiguous or not a company or product, so name it in notes only"""
        x = re.sub(r"[\u00ae\u2122]", "", x)
        for y in (norm(x), norm(x, False)):
            z = (WHO if kind == "entity" else WHAT).get(y)
            if z in ids: return z
            if z == "": return None
        for d, y in ((ex, norm(x)), (ex, norm(x, False))) + (((lo, loose(x)),) if kind == "entity" else ((br, bare(x)),)):
            if y and d.get(y): return pick(d[y]) or None
        m = re.search(r"\(([A-Za-z0-9/.+-]{2,12})\)", x)
        if m and kind == "tech" and len(m[1]) > 3 and len(ex.get(norm(m[1]), ())) == 1: return next(iter(ex[norm(m[1])]))
        s = slug(x); return s if s in ids else ""
    return get, ex, ids
def main():
    p = argparse.ArgumentParser(); p.add_argument("--work", required=True); p.add_argument("--final", default="final"); p.add_argument("--root", default=str(HERE)); p.add_argument("--commit", action="store_true"); a = p.parse_args()
    R = Path(a.root).resolve(); W = Path(a.work).resolve(); D = {x["id"]: x for x in json.load(open(W / "decided.json"))}; ANS = {f.stem: json.load(open(f))["ans"] for f in sorted((W / a.final).glob("*.json"))}
    def load(n):
        rows, f, ok = table((R / n).read_bytes())
        if not ok: sys.exit(f"ERROR: writing {n} would reformat other rows; nothing written")
        return rows, f
    if (W / "names.json").exists():  # this batch's own rulings: name in the document -> id in the masters, "" = leave unlinked
        o = json.load(open(W / "names.json")); WHO.update({norm(k): v for k, v in o.get("entity", {}).items()}); WHAT.update({norm(k): v for k, v in o.get("tech", {}).items()})
    M = {n: load(f"_master_{n}.csv") for n in ("studies", "observations", "entities", "technologies", "entity_studies", "tech_studies", "codes")}; H = {n: v[0][0] for n, v in M.items()}
    S = {r[0]: dict(zip(H["studies"], r)) for r in M["studies"][0][1:]}; EN = [dict(zip(H["entities"], r)) for r in M["entities"][0][1:]]; TN = [dict(zip(H["technologies"], r)) for r in M["technologies"][0][1:]]
    dead = {k: v for A, L, c in ((WHO, EN, "entity_id"), (WHAT, TN, "tech_id")) for k, v in A.items() if v and v not in {r[c] for r in L}}
    if dead: sys.exit(f"ERROR: name rules point at ids that are not in the masters: {dead}")
    ent, eex, eids = finder(R, "entity", EN, C.Counter(r[H["observations"].index("entity_id")] for r in M["observations"][0][1:])); tec, tex, tids = finder(R, "tech", TN, C.Counter(r[H["observations"].index("tech_id")] for r in M["observations"][0][1:])); PUB = {}
    for r in rd(R / "data_sources/aberdeen_publications_1988_1998.csv"):
        if r["status"].startswith("harvested"):
            for h in r["harvest_item"].split("; "): PUB.setdefault(h, r)
    url = lambda x: x.get("page_url") or f"https://web.archive.org/web/{x['capture_ts']}/{x['original_url']}"; n = C.Counter(); links = []; imap = []; held = []; newS = []; newO = []; newE = {}; newT = {}; pair = {"entity": [], "tech": []}; warn = []; pk = {}; sid = {}
    have = {k: {tuple(r[:2]) for r in M[m][0][1:]} for k, m in (("entity", "entity_studies"), ("tech", "tech_studies"))}; top = C.Counter(); old = C.defaultdict(list); io_, is_, iv = map(H["observations"].index, ("obs_id", "study_id", "metric_value"))
    for r in M["observations"][0][1:]:
        old[r[is_]].append(r[iv]); m = re.search(r"-OBS-(\d+)", r[io_]); top[r[is_]] = max(top[r[is_]], int(m[1]) if m else 0)
    dec = {r["item"]: r for r in rd(W / "decisions.csv")}
    if not (W / "held_check.csv").exists(): sys.exit("ERROR: no held_check.csv. Run check_held_text_v2.py check --work WORK first; nothing written")
    chk = {r["sha1"]: r for r in rd(W / "held_check.csv")}; stop = []
    for i in ANS:  # a fuller copy of a held study is expected to match it
        if i not in dec or i not in D: stop.append(f"{i}: has an answer but is not in decisions.csv and decided.json"); continue
        if dec[i]["decision"] == "better copy" or D[i].get("replaces"): continue
        c = chk.get(D[i]["sha1"])
        if not c: stop.append(f"{i}: not in held_check.csv")
        elif c["verdict"] != "new" and not c["approved"].strip(): stop.append(f"{i}: {c['verdict']}, {c['held_study'] or c['address_study']} {c['share']} {c['why']}")
    if stop: sys.exit("ERROR: already held, or not checked; nothing written\n  " + "\n  ".join(stop))
    for i, x in ANS.items():
        d, q = D[i], dec[i]; pub = PUB.get(i); y = re.match(r"\d{4}(-\d\d)?", x.get("date") or ""); lst = pub["date"] if pub else ""
        if not y and not lst and "REVIEW" in d["date_source"]: d["date"] = d["date"][:4]; n["year only, from the capture date"] += 1
        date = y[0] if y else lst or d["date"]; src = "document" if y else "publications list" if lst else "harvest"
        if y and lst and len(y[0]) == 4 and lst[:4] == y[0]: date, src = lst, "document and publications list"
        if y and lst and abs(int(y[0][:4]) - int(lst[:4])) > 1: warn.append((i, "date", f"document {y[0]}, list {lst}", x["title"]))
        n["date from " + src] += 1; au = [z for z in x["authors"] if not re.search(r"aberdeen", z, re.I)]
        if not au and pub and pub["author"]: au = [" ".join(reversed([w.strip() for w in pub["author"].split(",")]))] if "," in pub["author"] else [pub["author"]]; n["author from publications list"] += 1
        better = q["decision"] == "better copy"; title = re.sub(r"\s+", " ", x["title"]).strip()
        if better: s = q["matching_study"]; assert s in S, s; n["fuller copies of held studies"] += 1
        else:
            s = f"{slug(title)[:40].strip('-')}-{d['sha1'][:6]}"; (s in S or s in pk) and sys.exit(f"ERROR: {s} is already in the masters; this batch looks ingested"); n["new studies"] += 1; n["date known to the year only"] += len(date) == 4
            row = dict(study_id=s, title=title, author=", ".join(au) or "Aberdeen Group", date=date + "-01" if len(date) == 7 else date + "-01-01", type=x["study_type"], subject_domain=slug(x["subject_domain"]), methodology="industry-analysis, quote-checked-extraction" + (", date-known-to-year-only" if len(date) == 4 else ""), source_file=url(d), abstract=re.sub(r"\s+", " ", x["abstract"]).strip(),
                license=(LIC if not d.get("page_url") else f"Metadata: CC-BY-4.0. Document: found at {site(d)}, for research; copyright remains with its owner") if not d.get("museum") else "Metadata: CC-BY-4.0. Document: Computer History Museum online collection, for research; copyright remains with its owner", importance=x["importance"], importance_rationale=x["importance_why"], relevance=x["relevance"], relevance_rationale=x["relevance_why"], prescience="not-applicable", prescience_rationale="Rule A: no usable scored obs -> not-applicable. Not yet scored.")
            if d.get("ocr"): row["methodology"] += ", machine-read-scan"
            if d.get("replaces"):
                z = S[d["replaces"]]; n["replace a thinner held study"] += 1
                if z["prescience"] in ("high", "medium", "low"): row.update({h: z[h] for h in z if h.startswith("prescience")}); row["prescience_rationale"] = f"{z['prescience_rationale']} Carried from {d['replaces']}, an earlier or shorter version of the same publication."
            newS.append([row.get(h, "") for h in H["studies"]]); pk[s] = (row, x["complete"], url(d), d)
        sid[i] = s; links.append((s, "fuller copy" if better else "source", i)); imap.append((i, s)); E = {z["name"]: z for z in x["entities"]}; T = {z["name"]: z for z in x["technologies"]}
        for o in x["observations"]:
            t = re.sub(r"\s+", " ", o["claim"]).strip(); w = set(re.findall(r"[a-z0-9]+", t.lower()))
            if better and any(len(w & v) / max(1, min(len(w), len(v))) > .7 for v in (set(re.findall(r"[a-z0-9]+", k.lower())) for k in old[s])): n["claims the held study already has"] += 1; continue
            e = t_ = ""; cn, tn = (o.get("company") or "").strip(), (o.get("technology") or "").strip(); extra = ""
            if cn:
                e = ent(cn); skip = e is None; e = e or newE.get(slug(cn), {}).get("entity_id", "")
                if not e and not skip and E.get(cn, {}).get("type") in ("company", "agency", "institution"):
                    k = next((v["entity_id"] for v in newE.values() if loose(v["entity_name"]).replace(" a/s", "") == loose(cn).replace(" a/s", "")), "")
                    if k: e = k
                    else:
                        z = E[cn]; e = slug(cn); e = "ent-" + e if e in tids or e in newT else e; newE[slug(cn)] = dict(entity_id=e, entity_name=cn, entity_type=z["type"], sector=slug(z.get("sector") or ""), status="unknown", successor="", years_active="", notes=f"Added {dt.date.today()} from {s}")
                if not e: extra += f" About: {cn}."
            if tn:
                t_ = tec(tn); skip = t_ is None; t_ = t_ or newT.get(bare(tn), {}).get("tech_id", ""); z = T.get(tn, {})
                if not t_ and not skip and z.get("vendor") and re.search(r"[A-Z0-9]", tn) and not re.search(r"-based |technologies$|architecture-based", tn): # a name all in lower case is a kind of product, not a product
                    t_ = slug(tn); t_ = t_ + "-product" if t_ in eids or any(v["entity_id"] == t_ for v in newE.values()) else t_
                    newT[bare(tn)] = dict(tech_id=t_, tech_name=tn, category=z.get("category") or "", vendor=z["vendor"], era="", lifecycle_at_study=z.get("stage") or "", lifecycle_current="unknown", notes=f"Added {dt.date.today()} from {s}")
                if not t_: extra += f" Technology: {tn}."
            ty = o["type"] if o["type"] in TYPES[o["kind"]] else TYPES[o["kind"]][0]; n["claim type corrected"] += ty != o["type"]; top[s] += 1; yr = re.match(r"(19|20)\d\d", str(o.get("year") or "")); n[o["kind"]] += 1; n["linked to a company"] += bool(e); n["linked to a technology"] += bool(t_)
            nt = 'Source words: "' + re.sub(r"\s+", " ", o["quote"]).strip() + '"' + extra + (f" Due: {o['by_when']}." if o["kind"] == "forecast" and o.get("by_when") else "") + (" Quotation needs a check against the page." if o.get("needs_review") else "") + (" Machine-read scan: check the page image before printing." if d.get("ocr") else "") + (f" From {url(d)}" if better else "")
            v = dict(obs_id=f"{s}-OBS-{top[s]:03d}", study_id=s, entity_id=e, tech_id=t_, observation_type=ty, year_observed=yr[0] if yr else date[:4], metric_name=o["item"].strip(), metric_value=t, confidence="medium" if o.get("needs_review") else "high", verification_method="ingest-extraction", methodology_code="industry-analysis", source_page=(o.get("section") or "").strip() or "web page", notes=nt, section=(o.get("section") or "").strip())
            newO.append([v.get(h, "") for h in H["observations"]])
            for k, z in (("entity", e), ("tech", t_)):
                if z and (z, s) not in have[k]: have[k].add((z, s)); pair[k].append([z, s])
    for i, q in dec.items():
        if i in ANS: continue
        s = q["matching_study"]; r = i; g = 0
        while not s and dec[r]["repeat_of"] and g < 5: r = dec[r]["repeat_of"]; s = sid.get(r) or dec[r]["matching_study"]; g += 1
        rel = "contents page" if q["decision"].startswith("contents") else "further page" if q["decision"] == "further page" else "second copy"
        if q["decision"] in ("new", "related, different text", "better copy"): held.append((i, "no claims found", q["title"], s)); continue
        if s and (s in S or s in pk): links.append((s, rel, i)); n["addresses added to held or new studies"] += 1
        else: held.append((i, q["decision"], q["title"], s))
    LK = [dict(study_id=s, relation=rel, title=re.sub(r"\s+", " ", D[i]["title2"]).strip(), internet_archive_url="" if D[i].get("page_url") else url(D[i]), captured=f"{D[i]['capture_ts'][:4]}-{D[i]['capture_ts'][4:6]}-{D[i]['capture_ts'][6:8]}", original_url=D[i]["original_url"], sha1=D[i]["sha1"], harvest_item=i) for s, rel, i in links]
    lf = R / "data_sources/internet_archive_links.csv"; L0, lfmt = load("data_sources/internet_archive_links.csv"); hs = {r[L0[0].index("sha1")] for r in L0[1:]}; again = [r for r in LK if r["sha1"] in hs]
    if again: sys.exit(f"ERROR: {len(again)} of these files are already in the links file; this batch looks ingested")
    assert list(LK[0]) == L0[0], "links file columns changed"
    near = []
    for k, new, ex, nm in (("entity", newE, eex, "entity_name"), ("tech", newT, tex, "tech_name")):
        for v in new.values():
            b = max(((SequenceMatcher(None, norm(v[nm], False), y).ratio(), y, z) for y, z in ex.items() if y), key=lambda q: q[0])
            if b[0] > .84: near.append(dict(kind=k, new_id=v[k + "_id"], name=v[nm], looks_like=b[1], existing_id="; ".join(sorted(b[2])), score=round(b[0], 2)))
    have_codes = {r[0] for r in M["codes"][0][1:]}; miss = sorted({r[H["observations"].index("observation_type")] for r in newO} - have_codes)
    X = {"studies": newS, "observations": newO, "entities": [[v.get(h, "") for h in H["entities"]] for v in newE.values()], "technologies": [[v.get(h, "") for h in H["technologies"]] for v in newT.values()], "entity_studies": pair["entity"], "tech_studies": pair["tech"], "codes": []}
    oh = H["observations"]; oi = {h: oh.index(h) for h in ("study_id", "entity_id", "tech_id", "observation_type")}; per = C.defaultdict(list); [per[r[oi["study_id"]]].append(r) for r in newO]; seen = {k: C.defaultdict(list) for k in pair}; [seen[k][z].append(s) for k in pair for z, s in pair[k]]
    XC = {n_: load(n_) for n_ in ("_known_entities.csv", "_known_technologies.csv", "_collection_stats.csv")}; xh = {k: v[0][0] for k, v in XC.items()}; XA = {}
    for fn, new, k in (("_known_entities.csv", newE, "entity"), ("_known_technologies.csv", newT, "tech")): XA[fn] = [[{**v, "source_studies": "; ".join(sorted(seen[k][v[k + "_id"]]))}.get(h, "") for h in xh[fn]] for v in new.values()]
    XA["_collection_stats.csv"] = []; i_ = xh["_collection_stats.csv"].index; cnt = lambda L, c: len({r[oi[c]] for r in L} - {""})
    for s, (row, *_z) in pk.items():
        v = {**row, "collection": "Computer History Museum" if _z[2].get("museum") else "Other web site" if _z[2].get("page_url") else "Internet Archive", "n_entities": cnt(per[s], "entity_id"), "n_technologies": cnt(per[s], "tech_id"), "n_observations": len(per[s]), "n_codes": cnt(per[s], "observation_type")}; XA["_collection_stats.csv"].append([str(v.get(h, "")) for h in xh["_collection_stats.csv"]])
    for r in XC["_collection_stats.csv"][0][1:]:
        if r[i_("study_id")] in per: r[i_("n_observations")] = str(len(old[r[i_("study_id")]]) + len(per[r[i_("study_id")]]))
    print("Rows before -> after"); [print(f"  {k}: {len(XC[k][0]) - 1:,} -> {len(XC[k][0]) - 1 + len(v):,}") for k, v in XA.items()]; [print(f"  _master_{k}.csv: {len(M[k][0]) - 1:,} -> {len(M[k][0]) - 1 + len(v):,}") for k, v in X.items()]; print(f"  data_sources/internet_archive_links.csv: {len(L0) - 1:,} -> {len(L0) - 1 + len(LK):,}")
    print(dict(n)); print("types missing from the codes master:", miss); print("held out:", len(held), held); print("new names close to an existing one:", len(near)); print("date conflicts:", warn)
    def cs(hd, rows): b = io.StringIO(newline=""); w = csv.writer(b, quoting=csv.QUOTE_ALL, lineterminator="\r\n"); w.writerow(hd); w.writerows(rows); return b.getvalue().encode()
    y = W / "dryrun"; y.mkdir(exist_ok=True); [(y / f"new_{k}.csv").write_bytes(cs(H[k], v)) for k, v in X.items() if v]; (y / "links.csv").write_bytes(cs(list(LK[0]), [list(r.values()) for r in LK])); (y / "ingest_map.csv").write_bytes(cs(["harvest_item", "study_id"], imap)); near and (y / "near_names.csv").write_bytes(cs(list(near[0]), [list(r.values()) for r in near]))
    if not a.commit: print("DRY-RUN; proposed rows in", y); return
    if any(s in S for s in pk): sys.exit("ERROR: these studies are already in the masters")
    if miss: sys.exit("ERROR: add the missing codes first")
    b = (R.parent / "Claude-Only/backups" if R == HERE else W / "test_backups") / f"ingest_harvest_v7_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"; b.mkdir(parents=True)
    for k, v in X.items():
        if v: f = R / f"_master_{k}.csv"; shutil.copy2(f, b / f.name); f.write_bytes(out(M[k][0] + v, M[k][1]))
    for k, v in XA.items(): shutil.copy2(R / k, b / k); (R / k).write_bytes(out(XC[k][0] + v, XC[k][1]))
    shutil.copy2(lf, b / lf.name); lf.write_bytes(out(L0 + [list(r.values()) for r in LK], lfmt))
    AE = {r["entity_id"]: r for r in EN + list(newE.values())}; AT = {r["tech_id"]: r for r in TN + list(newT.values())}; ob = C.defaultdict(list); [ob[r[is_]].append(r) for r in newO]; ie, it = H["observations"].index("entity_id"), H["observations"].index("tech_id")
    for s, (row, comp, u, d) in pk.items():
        f = R / ("kastner-author" if "kastner" in row["author"].lower() else "other-authors") / s; (f / "data").mkdir(parents=True); L = ob[s]; (f / "data/studies.csv").write_bytes(cs(H["studies"], [[row.get(h, "") for h in H["studies"]]])); (f / "data/observations.csv").write_bytes(cs(H["observations"], L))
        for nm, A, j, h in (("entities", AE, ie, H["entities"]), ("technologies", AT, it, H["technologies"])): (f / f"data/{nm}.csv").write_bytes(cs(h + ["study_id"], [[A[z].get(c, "") for c in h] + [s] for z in sorted({r[j] for r in L} - {""})]))
        srcs = [r for r in LK if r["study_id"] == s]
        (f / "datapackage.json").write_text(json.dumps(dict(name=s, title=row["title"], description=row["abstract"], created=str(dt.date.today()), licenses=[dict(name="CC-BY-4.0", title="Applies to this metadata, not to the document")], sources=[dict(title=r["title"], path=r["internet_archive_url"] or r["original_url"], sha1=r["sha1"]) for r in srcs], resources=[dict(name=z, path=f"data/{z}.csv") for z in ("studies", "entities", "technologies", "observations")]), indent=2) + "\n")
        what = {"abstract": "Aberdeen's short web abstract of the publication, not the full report", "excerpt": "part of a longer publication", "full": "the full text"}[comp]
        (f / "README.md").write_text(f"# {row['title']}\n\n| Field | Value |\n|---|---|\n| Author | {row['author']} |\n| Date | {row['date']} |\n| Type | {row['type']} |\n| Source | [{'Computer History Museum' if d.get('museum') else site(d)}]({u}) |\n| What was read | {what} |\n\n{row['abstract']}\n\n## Records\n\n`data/observations.csv` has {len(L)} claims. Each rests on words quoted from the source, given in `notes` and checked by script. {'They have not been scored for prescience.' if not d.get('replaces') else 'Claims carried from the earlier version keep their scores; the rest have not been scored.'}\n\n## Rights\n\nThe document is not in this archive. It is at the address above, under that site's terms of use, and its copyright remains with its owner. This metadata is CC-BY-4.0.\n", encoding="utf-8")
    (W / "ingest_map.csv").write_bytes(cs(["harvest_item", "study_id"], imap)); print("COMMITTED; backups", b)
if __name__ == "__main__": main()
