#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces archive_florida_mirrors_v1.py, which is kept unchanged.
"""archive_florida_mirrors_v2.py — capture the non-press sources whose SOURCES.md "mirrored:" files are missing.

Same method as the press set (archive_florida_press_v1.py + pass2_v2): raw page + headers, headless-Chrome DOM and
print PDF (HTML) or the original PDF, extracted article text, SHA-256 per file, Internet Archive fallback when the
live site is blocked or thin, and a quotation check against the captured text.

Dry-run by default (lists the sources). --commit captures. --wayback-save runs only the slow, throttled pass that asks
the Internet Archive for a new capture of each URL and records the result in the manifest.
Writes: FLORIDA/PDFs/mirrors/<id>/... (git-ignored); FLORIDA/sources/mirrors/MIRROR-CAPTURES-MANIFEST_v1.csv,
MIRROR-QUOTES-CHECK_v1.csv. Never deletes; a re-run backs up the CSVs to Claude-Only/backups/.
"""
import argparse, csv, datetime as dt, hashlib, importlib.util, json, os, pathlib, re, subprocess, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
HERE = pathlib.Path(__file__).parent
def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
v1 = load("v1", "archive_florida_press_v1.py"); p2 = load("p2", "archive_florida_press_pass2_v2.py")
REPO, FL, UA, CHROME = v1.REPO, v1.FL, v1.UA, v1.CHROME
CAP = FL / "PDFs/mirrors"; PUB = FL / "sources/mirrors"
BK = pathlib.Path.home() / "Desktop/Archive/Claude-Only/backups"
csv.field_size_limit(10**9)
PRESS = r"tampabay|latimes|techmonitor|wusf|wftv|washingtonpost|texastribune|nj\.com|news-journalonline|miamiherald|masslive|govtech\.com/magazines|wfsu"

def targets():
    out = []
    for l in (FL / "SOURCES.md").read_text().split("\n"):
        for m in re.finditer(r"mirrored: \[`(sources/[^`]+)`\]", l):
            path = m.group(1)
            if (FL / path).exists(): continue
            urls = re.findall(r"\]\((https?://[^)\s]+)\)", l[:m.start()])
            if not urls or re.search(PRESS, urls[-1]): continue
            label = re.sub(r"\s+", " ", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", l.split("|")[1] if l.startswith("|") else l)).strip()
            out.append({"mirror_path": path, "url": urls[-1], "sources_label": label[:600]})
    return out

def cites(url):
    hits = []
    for p in sorted(FL.rglob("*.md")):
        if "PDFs" in p.parts or "mirrors" in p.parts or "press" in p.parts: continue
        for i, line in enumerate(p.read_text(errors="replace").split("\n"), 1):
            if url in line: hits.append((str(p.relative_to(FL)), i, line))
    return hits

def wayback_fetch(url, d):
    ts = ""
    for attempt in range(3):
        try:
            q = "https://web.archive.org/cdx/search/cdx?" + urllib.parse.urlencode({"url": url, "filter": "statuscode:200", "output": "json", "limit": "-1"})
            with urllib.request.urlopen(urllib.request.Request(q, headers={"User-Agent": UA}), timeout=60) as r: rows = json.load(r)
            ts = rows[-1][1] if len(rows) > 1 else ""; break
        except Exception: time.sleep(15)
    if not ts: return "", ""
    for attempt in range(3):
        r = v1.run(["curl", "-sSL", "--compressed", "-A", UA, "-m", "120", "-o", str(d / "wayback.bin"), "-w", "%{http_code}",
                    f"https://web.archive.org/web/{ts}id_/{url}"], 130)
        if r and r.stdout.decode().startswith("2") and (d / "wayback.bin").stat().st_size > 3000: break
        time.sleep(20)
    else: return "", ts
    b = d / "wayback.bin"
    b.rename(d / ("wayback.pdf" if b.read_bytes()[:5] == b"%PDF-" else "wayback.html"))
    return f"https://web.archive.org/web/{ts}/{url}", ts

def text_of(d):
    """best article text and how it was obtained"""
    for name in ("original.pdf", "wayback.pdf"):
        if (d / name).exists():
            r = v1.run(["pdftotext", "-layout", str(d / name), "-"], 180)
            t = r.stdout.decode(errors="replace") if r else ""
            if len(t.split()) > 50: return t, f"pdftotext:{name}"
    best = p2.best_body([d / "rendered.html", d / "raw.html"])
    live = (best or {}).get("body", "")
    blocked = re.search(r"verify you are human|access denied|enable javascript|just a moment|request unsuccessful|captcha|too many requests", live[:3000], re.I)
    if len(live.split()) >= 150 and not blocked: return live, (best or {}).get("via", "")
    if (d / "wayback.html").exists():
        w = p2.best_body([d / "wayback.html"])
        if w and len(w["body"].split()) > len(live.split()): return w["body"], "wayback:" + w["via"]
    return live, (best or {}).get("via", "")

def capture(job):
    t, n = job["t"], job["n"]
    mid = f"M{n:02d}"; d = CAP / f"{mid}-{pathlib.Path(t['mirror_path']).stem[:70]}"; d.mkdir(parents=True, exist_ok=True)
    u = t["url"]; ts = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    r = v1.run(["curl", "-sSL", "--compressed", "-A", UA, "-H", "Accept-Language: en-US,en;q=0.9", "-m", "120", "-D", str(d / "headers.txt"),
                "-o", str(d / "raw.bin"), "-w", "%{http_code}\t%{url_effective}\t%{content_type}", u], 135)
    code, final, ctype = (r.stdout.decode().split("\t") + ["", "", ""])[:3] if r else ("timeout", "", "")
    raw = d / "raw.bin"
    if raw.exists() and raw.stat().st_size:
        is_pdf = raw.read_bytes()[:5] == b"%PDF-"
        raw.rename(d / ("original.pdf" if is_pdf else "raw.html"))
    else: is_pdf = False; raw.unlink(missing_ok=True)
    if not is_pdf:
        r2 = v1.run([CHROME, "--headless=new", "--disable-gpu", f"--user-agent={UA}", "--virtual-time-budget=15000", "--dump-dom", u], 120)
        if r2 and r2.stdout: (d / "rendered.html").write_bytes(r2.stdout)
        v1.run([CHROME, "--headless=new", "--disable-gpu", f"--user-agent={UA}", "--virtual-time-budget=15000", "--no-pdf-header-footer",
                f"--print-to-pdf={d / 'page.pdf'}", u], 150)
    txt, via = text_of(d)
    ok = code.startswith("2") and len(txt.split()) >= 150 and not via.startswith("wayback")
    wurl = wts = ""
    if not ok:
        wurl, wts = wayback_fetch(u, d); txt, via = text_of(d)
    words = len(txt.split())
    status = ("captured_live_pdf" if via == "pdftotext:original.pdf" else "captured_live" if ok else
              "captured_wayback" if via.startswith(("wayback", "pdftotext:wayback")) and words >= 150 else "thin_or_blocked")
    (d / "article.txt").write_text(f"SOURCE URL: {u}\nINTENDED MIRROR (SOURCES.md): {t['mirror_path']}\nSOURCES.md ENTRY: {t['sources_label']}\n"
                                   f"RETRIEVED: {ts} HTTP {code} {ctype}\nFINAL URL: {final}\nTEXT FROM: {via}{' ' + wurl if wurl else ''}\n\n{txt}\n")
    return {"mid": mid, "d": d, "t": t, "code": code, "final": final, "ctype": ctype, "ts": ts, "status": status, "via": via,
            "words": words, "wurl": wurl, "wts": wts, "txt": txt}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--commit", action="store_true"); ap.add_argument("--wayback-save", action="store_true")
    ap.add_argument("--workers", type=int, default=4); a = ap.parse_args()
    T = targets(); print(f"missing-mirror non-press sources: {len(T)}")
    if a.wayback_save: return wayback_save_pass()
    if not a.commit:
        for n, t in enumerate(T, 1): print(f"  M{n:02d} {t['mirror_path'][8:70]:62s} {t['url'][:90]}")
        print("dry run; --commit to capture"); return
    CAP.mkdir(parents=True, exist_ok=True); PUB.mkdir(parents=True, exist_ok=True)
    jobs = [{"t": t, "n": n} for n, t in enumerate(T, 1)]
    res = []
    with ThreadPoolExecutor(a.workers) as ex:
        for r in ex.map(capture, jobs):
            print(f"{r['mid']} {r['status']:18s} {r['words']:7d}w HTTP {r['code']:7s} {r['t']['url'][:80]}", flush=True); res.append(r)
    man, qrows = [], []
    for r in sorted(res, key=lambda x: x["mid"]):
        u, d = r["t"]["url"], r["d"]; hits = cites(u)
        alltext = r["txt"]
        for p in (d / "raw.html", d / "rendered.html", d / "wayback.html"):
            if p.exists(): alltext += "\n" + v1.parse(p.read_text(errors="replace"))[1]
        if (d / "page.pdf").exists():
            x = v1.run(["pdftotext", str(d / "page.pdf"), "-"], 120); alltext += "\n" + (x.stdout.decode(errors="replace") if x else "")
        bt = p2.toks(alltext); nq = ne = nn = 0; seen = set()
        for f, ln, line in hits:
            sent = p2.sentence_of(line, u)
            for q in v1.QUOTE_RE.findall(line):
                q = q.strip()
                if "http" in q or q.startswith("sources/") or (q, f) in seen: continue
                seen.add((q, f)); kind, score = p2.match(q, bt)
                if kind == "skip": continue
                nq += 1; ne += kind == "exact"; nn += kind == "near"
                qrows.append({"mirror_id": r["mid"], "url": u, "citing_file": f, "line": ln, "scope": "in-sentence" if q in sent else "paragraph",
                              "quotation": q, "match": kind, "token_overlap": score})
        meta = {}
        for p in (d / "rendered.html", d / "raw.html", d / "wayback.html"):
            if p.exists():
                m, _ = v1.parse(p.read_text(errors="replace"))
                for k, v in m.items(): meta.setdefault(k, v) if v else None
        row = {"mirror_id": r["mid"], "intended_mirror_path": r["t"]["mirror_path"], "sources_md_entry": r["t"]["sources_label"],
               "url": u, "final_url": r["final"], "http_status": r["code"], "content_type": r["ctype"], "retrieved_utc": r["ts"],
               "capture_status": r["status"], "text_via": r["via"], "text_words": r["words"],
               "page_title": meta.get("headline", ""), "page_date": meta.get("pub_date", ""), "page_author": meta.get("author", ""),
               "wayback_used_url": r["wurl"], "wayback_used_timestamp": r["wts"], "wayback_save_request": "",
               "cited_in": "; ".join(sorted({f for f, _, _ in hits})), "citation_count": len(hits),
               "quotes_checked": nq, "quotes_exact": ne, "quotes_near": nn, "quotes_not_found": nq - ne - nn,
               "capture_dir": str(d.relative_to(REPO))}
        for fn in ("raw.html", "headers.txt", "rendered.html", "page.pdf", "original.pdf", "wayback.html", "wayback.pdf", "article.txt"):
            p = d / fn; row[fn.replace(".", "_") + "_sha256"] = hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ""
            row[fn.replace(".", "_") + "_bytes"] = p.stat().st_size if p.exists() else 0
        man.append(row)
    write(man, "MIRROR-CAPTURES-MANIFEST_v1.csv"); write(qrows, "MIRROR-QUOTES-CHECK_v1.csv")

def write(rows, name):
    p = PUB / name
    if p.exists(): p.rename(BK / f"{name}.bak_{dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')}")
    with p.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(rows)
    print(f"wrote {p.relative_to(REPO)}: {len(rows)} rows")

def wayback_save_pass():
    p = PUB / "MIRROR-CAPTURES-MANIFEST_v1.csv"; rows = list(csv.DictReader(p.open()))
    for r in rows:
        if r["wayback_save_request"].startswith("302"): continue
        for attempt in range(3):
            x = v1.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code} %{redirect_url}", "-A", UA, "-m", "150", "https://web.archive.org/save/" + r["url"]], 170)
            res = x.stdout.decode().strip() if x else "timeout"
            if not res.startswith("429"): break
            time.sleep(90)
        r["wayback_save_request"] = res; print(r["mirror_id"], res[:100], flush=True)
        time.sleep(20)
    write(rows, "MIRROR-CAPTURES-MANIFEST_v1.csv")

if __name__ == "__main__": main()
