#!/usr/local/bin/python3
"""archive_florida_mirrors_pass2_v2.py (v2: also reads report_original.pdf, the full report behind a GAO product page) — re-derive text, status, hashes and the quotation check for the mirror
captures from the files on disk (no live refetch). Picks up Internet Archive files and article_cloudfetch.txt added
after the first run. Status:
  captured_live_pdf      the original PDF as served
  captured_live          the live page (curl or, where curl was refused, headless Chrome) with >= 150 words
  captured_live_short    a live page that is short by nature (a homepage cited as a portal)
  captured_wayback       Internet Archive copy (live site blocked, gone or timed out)
  captured_cloudfetch    text from a Perplexity cloud fetch (site blocks the Mac and has no Archive copy)
  thin_or_blocked        nothing usable
Dry-run default; --commit writes article.txt and MIRROR-CAPTURES-MANIFEST_v2.csv / MIRROR-QUOTES-CHECK_v2.csv."""
import argparse, csv, hashlib, importlib.util, pathlib, re
HERE = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("mv1", HERE / "archive_florida_mirrors_v1.py"); mv1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(mv1)
v1, p2, REPO, PUB = mv1.v1, mv1.p2, mv1.REPO, mv1.PUB
csv.field_size_limit(10**9)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--commit", action="store_true"); a = ap.parse_args()
    rows = list(csv.DictReader((PUB / "MIRROR-CAPTURES-MANIFEST_v1.csv").open()))
    out, qout = [], []
    for r in rows:
        d = REPO / r["capture_dir"]; u = r["url"]
        for junk in d.glob("wayback.bin"): junk.rename(pathlib.Path.home() / ".Trash" / f"{d.name}-wayback.bin")
        cf = d / "article_cloudfetch.txt"
        txt, via = mv1.text_of(d)
        if len(txt.split()) < 150 and cf.exists():
            txt, via = cf.read_text().partition("\n\n")[2], "perplexity-cloud-fetch"
        w = len(txt.split()); code = r["http_status"]
        if via == "pdftotext:original.pdf": st = "captured_live_pdf"
        elif via.startswith(("wayback", "pdftotext:wayback")) and w >= 150: st = "captured_wayback"
        elif via == "perplexity-cloud-fetch" and w >= 150: st = "captured_cloudfetch"
        elif w >= 150: st = "captured_live"
        elif code.startswith("2") and w >= 30 and urlparse_path_is_root(u): st = "captured_live_short"
        else: st = "thin_or_blocked"
        wurl = r["wayback_used_url"]
        m = re.search(r"/web/(\d{14})", wurl)
        if via.startswith(("wayback", "pdftotext:wayback")) and not wurl:
            wurl = "Internet Archive copy (timestamp in article.txt)"
        head = (f"SOURCE URL: {u}\nINTENDED MIRROR (SOURCES.md): {r['intended_mirror_path']}\nSOURCES.md ENTRY: {r['sources_md_entry']}\n"
                f"RETRIEVED: {r['retrieved_utc']} HTTP {code} {r['content_type']}\nFINAL URL: {r['final_url']}\nTEXT FROM: {via}{' ' + wurl if wurl and 'wayback' in via else ''}\n\n")
        rep = d / "report_original.pdf"
        if rep.exists():
            x = v1.run(["pdftotext", "-layout", str(rep), "-"], 180); rt = x.stdout.decode(errors="replace") if x else ""
            if len(rt.split()) > 200: txt += "\n\n===== FULL REPORT (report_original.pdf) =====\n\n" + rt; via += " + report_original.pdf"; w = len(txt.split())
        if a.commit: (d / "article.txt").write_text(head + txt + "\n")
        alltext = txt
        for p in (d / "raw.html", d / "rendered.html", d / "wayback.html"):
            if p.exists(): alltext += "\n" + v1.parse(p.read_text(errors="replace"))[1]
        for p in (d / "page.pdf", d / "wayback.pdf", d / "original.pdf", d / "report_original.pdf"):
            if p.exists():
                x = v1.run(["pdftotext", str(p), "-"], 180); alltext += "\n" + (x.stdout.decode(errors="replace") if x else "")
        bt = p2.toks(alltext); nq = ne = nn = 0; seen = set()
        for f, ln, line in mv1.cites(u):
            sent = p2.sentence_of(line, u)
            for q in v1.QUOTE_RE.findall(line):
                q = q.strip()
                if "http" in q or q.startswith("sources/") or (q, f) in seen: continue
                seen.add((q, f)); kind, score = p2.match(q, bt)
                if kind == "skip": continue
                nq += 1; ne += kind == "exact"; nn += kind == "near"
                qout.append({"mirror_id": r["mirror_id"], "url": u, "citing_file": f, "line": ln, "scope": "in-sentence" if q in sent else "paragraph",
                             "quotation": q, "match": kind, "token_overlap": score})
        r2 = dict(r); r2.update({"capture_status": st, "text_via": via, "text_words": w, "wayback_used_url": wurl,
                                 "quotes_checked": nq, "quotes_exact": ne, "quotes_near": nn, "quotes_not_found": nq - ne - nn})
        for fn in ("raw.html", "headers.txt", "rendered.html", "page.pdf", "original.pdf", "wayback.html", "wayback.pdf", "report_original.pdf", "article_cloudfetch.txt", "article.txt"):
            p = d / fn; r2[fn.replace(".", "_") + "_sha256"] = hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ""
            r2[fn.replace(".", "_") + "_bytes"] = p.stat().st_size if p.exists() else 0
        out.append(r2); print(f"{r['mirror_id']} {st:20s} {w:7d}w {via[:28]:28s} quotes {nq}: {ne} exact {nn} near")
    if a.commit:
        mv1.write(out, "MIRROR-CAPTURES-MANIFEST_v3.csv"); mv1.write(qout, "MIRROR-QUOTES-CHECK_v3.csv")
    else: print("dry run")

def urlparse_path_is_root(u):
    import urllib.parse
    return urllib.parse.urlparse(u).path in ("", "/")

if __name__ == "__main__": main()
