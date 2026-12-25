#!/usr/local/bin/python3
"""label_unproven_v2.py - Pete's ruling of 2026-12-24: claims still unsupported after a search for better sources become "unproven".

LABEL (confidence -> "unproven"; the old value and the reason go in notes):
  a. claims twice not found in the filed source, and not found in a fuller original where one turned up;
  b. later-outcome records the check flagged that name no source at all.
Left alone: pointers between studies, Pete's own recollections, and records already corrected from the source on this date.
CLEAR (label from label_unproven_v1.py removed, old confidence restored): records of the no-source-text studies that passed
against an original Office file now readable. Those studies lose the "unproven-no-source-text" tag; their other records keep the
label with the reason changed to "claim not found in source".
No columns, rows, values or scores change. Dry-run by default; --commit backs up first.
"""
import argparse, collections, datetime as dt, json, re, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
DAY = "2026-12-24"; W = c.R.parent / "Perplexity_Only/source_check_20261223"; TAG = "unproven-no-source-text"
OLD = re.compile(r"\s*\[unproven 2026-12-23: no readable source text; confidence was '([^']*)'\]")
POINTER = re.compile(r"cross-?ref|exemplar|obs_id=|(preceding|following) section|companion|related artifacts|version evolution|wiki page location|limitation #|memoir trigger", re.I)
CITES = re.compile(r"https?://|www\.|\bdoi\b|\b(?!Salesforce|Amazon|Crossroads|Dot)[A-Za-z0-9-]+\.(com|org|gov|edu)\b|[Ww]ikipedia|\b[Ss]ources?\s*[:=(]|\b[Pp]er (the )?[A-Z]\w|[Aa]ccording to|reported (by|in)|\b(10-K|SEC filing|press release|annual report|New York Times|NYT|WSJ|Wall Street Journal|Computerworld|InfoWorld|InformationWeek|Reuters|Bloomberg|CRN|CNET|ZDNet|TechCrunch|Forbes|BusinessWeek|Statista|Britannica|FundingUniverse|EDGAR|Computer History Museum)\b")
VAGUE = re.compile(r"source:?\s*(general|industry|common|public|historical|market|well[- ]known)[^.;|]*(history|knowledge|record|trends?)", re.I)
lines = lambda f: [json.loads(x) for x in open(W / f)]
def main():
    p = argparse.ArgumentParser(); p.add_argument("--keep", default="", help="comma list of obs_ids to leave alone"); p.add_argument("--commit", action="store_true"); a = p.parse_args(); R = c.R
    O = {r["obs_id"]: r for r in c.rows(R / "_master_observations.csv")}; k = collections.Counter(); why = {}; keep = set(filter(None, a.keep.split(",")))
    good = lambda r: r["passes"] or (r.get("fact") == "supported" and r["quote_real"])
    hand = {x.strip() for x in open(W / "hand_supported_v1.txt") if x.strip() and x[0] != "#"}; hand |= {i for i in O if any(i.endswith(x) for x in hand)}
    found = {r["id"] for f in ("recheck_v1.jsonl", "recheck_pairs_v1.jsonl") for r in lines(f) if good(r)} | hand
    conv = lines("recheck_conv_v1.jsonl"); okc = {r["id"] for r in conv if good(r)} | hand; cs = {r["study"] for r in conv}
    for b in json.load(open(W / "flags_by_cause_v1.json")):
        r = O.get(b["id"]); g = b["cause"][0]
        if not r or g not in "IDE" or r["confidence"] == "unproven": continue
        body = " | ".join((r["notes"], r["metric_value"], r["source_page"]))
        if b["id"] in keep: k["kept by hand"] += 1
        elif f"corrected {DAY}" in r["notes"]: k["corrected today"] += 1
        elif g == "E": k["later outcome, names a source: left"] += 1 if CITES.search(VAGUE.sub("", body)) else 0; why.update({} if CITES.search(VAGUE.sub("", body)) else {b["id"]: "later outcome, no source cited"})
        elif POINTER.search(r["metric_name"] + " " + r["metric_value"]): k["pointer, not a claim"] += 1
        elif r["observation_type"] == "personal-recollection": k["Pete's recollection"] += 1
        elif b["id"] in found: k["found in fuller original"] += 1
        else: why[b["id"]] = "claim not found in source" if g == "I" else "filed source is only a stub or a different document"
    print("left alone:", dict(k)); print("to label:", dict(collections.Counter(why.values())), "| old confidence", dict(collections.Counter(O[i]["confidence"] for i in why)))
    ids = {O[i]["study_id"] for i in why} | cs; new = {}
    for f in [R / "_master_observations.csv", R / "_master_studies.csv"] + sorted(x for n, i in (("observations", ids), ("studies", cs)) for x in R.rglob(f"data/{n}.csv") if x.parent.parent.name in i):
        rows, fmt, rt = table(f.read_bytes()); h = rows[0]; n = collections.Counter()
        if not rt: sys.exit(f"ERROR: writing {f} would reformat other rows; nothing written")
        for r in rows[1:]:
            if not r: continue
            if "observations" in f.name:
                o, ci, ni = h.index("obs_id"), h.index("confidence"), h.index("notes"); m = OLD.search(r[ni])
                if r[o] in why and r[ci] != "unproven": r[ni] = f"{r[ni]} [unproven {DAY}: {why[r[o]]}; confidence was '{r[ci]}']".strip(); r[ci] = "unproven"; n["labeled"] += 1
                elif m and r[o] in okc: r[ci] = m.group(1); r[ni] = OLD.sub("", r[ni]); n["cleared"] += 1
                elif m and r[h.index("study_id")] in cs: r[ni] = OLD.sub(f" [unproven {DAY}: claim not found in source; confidence was '{m.group(1)}']", r[ni]); n["reason changed"] += 1
            elif "methodology" in h and r[h.index("study_id")] in cs and TAG in r[h.index("methodology")]:
                mi = h.index("methodology"); r[mi] = re.sub(rf",?\s*{TAG}", "", r[mi]).strip(", "); n["tag removed"] += 1
        if f.parent == R: print(f"{f.name}: rows {len(rows) - 1} -> {len(rows) - 1}", dict(n))
        if n: new[f] = out(rows, fmt)
    print("files to change:", len(new))
    if not a.commit: print("DRY-RUN"); return
    b = R.parent / "Perplexity_Only/backups" / f"label_unproven_v2_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for f, d in new.items(): q = b / f.relative_to(R); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, q); f.write_bytes(d)
    print("COMMITTED; backups", b)
if __name__ == "__main__": main()
