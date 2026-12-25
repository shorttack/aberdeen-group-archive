#!/usr/local/bin/python3
"""fix_study_titles_v1.py - replace garbled or cut-off study titles, and placeholder dates, with what each document's own title page says.
Reads the source text itself: a title or date not found there stops the script. Also drops the garbled title from canned abstracts.
Changes title, date and abstract only, in the master and the study folder. Dry-run by default; --commit backs up first.
"""
import argparse, collections, datetime as dt, json, re, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
W = c.R.parent / "Perplexity_Only/source_check_20261223"
MORE = {
 "2004-voiptoc-472d11": ("What Works: Significant Voice Over IP Deployments of 2001", "2002-05"), "voiptoc-7206c3": ("What Works: Significant Voice Over IP Deployments of 2001", "2002-05"),
 "2004-fsmwebtoc-85b5dc": ("What Works: Ten Significant Implementations in Services Management", "2002-10"), "fsmwebtoc-e69049": ("What Works: Ten Significant Implementations in Services Management", "2002-10"),
 "callcenterstoc-46e10a": ("What Works: Ten Significant Implementations in CRM: Customer Call and Contact Centers", "2002-10"), "mobiledatatoc-5b5e85": ("What Works: Ten Significant Mobile Data Deployments", "2002-11"),
 "streamingmediatoc-d6b5cc": ("What Works: Ten Significant Streaming Implementations of 2001", "2002-04"),
 "junenews-fc15cc": ("Aberdeen Group newsletter, Volume 2, Number 2: June 2000", "2000-06"),
}
MON = "January February March April May June July August September October November December".split(); sq = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
def main():
    p = argparse.ArgumentParser(); p.add_argument("--commit", action="store_true"); a = p.parse_args(); R = c.R; T = dict(MORE); src = {}; new = {}; S = c.sources()
    for j in json.load(open(W / "jobs_redo_v1.json")): T[j["id"]] = (j["title"], j["date"]); src[j["id"]] = (W / j["text"]).read_text(errors="ignore")
    for i, (t, d) in T.items():
        x = src.get(i) or c.text(S[i]) or (W / "text" / f"{i}.txt").read_text(errors="ignore"); y, m = d[:4], MON[int(d[5:7]) - 1]; words = [w for w in re.findall(r"[a-z]{4,}", t.lower()) if w not in ("edition", "group", "newsletter", "volume", "number")]
        lost = [w for w in words if w not in sq(x[:6000])]
        if lost or not re.search(rf"{m}\s+(\d+,?\s+)?{y}", x): sys.exit(f"ERROR: {i}: not on the title page: {lost} {m} {y}")
    for f in [R / "_master_studies.csv"] + sorted(R.rglob("data/studies.csv")):
        if f.parent.name == "data" and f.parent.parent.name not in T: continue
        rows, fmt, rt = table(f.read_bytes()); h = rows[0]; si, ti, di, ab = map(h.index, ("study_id", "title", "date", "abstract")); n = 0
        if not rt: sys.exit(f"ERROR: writing {f} would reformat other rows; nothing written")
        for r in rows[1:]:
            if not r or r[si] not in T: continue
            t, d = T[r[si]]; o = (r[ti], r[di])
            if f.name == "_master_studies.csv": print(r[si], "|", o[0][:45], o[1], "->", t, d)
            r[ab] = r[ab].replace(r[ti], t); r[ti], r[di] = t, d; n += 1
        new[f] = out(rows, fmt)
        if f.parent == R: print("rows", len(rows) - 1, "->", len(rows) - 1, "changed", n, "of", len(T))
    if not a.commit: print("DRY-RUN"); return
    b = R.parent / "Perplexity_Only/backups" / f"fix_study_titles_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for f, d in new.items(): q = b / f.relative_to(R); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, q); f.write_bytes(d)
    print("COMMITTED; backups", b)
if __name__ == "__main__": main()
