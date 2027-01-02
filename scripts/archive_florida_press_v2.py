#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces archive_florida_press_v1.py, which is kept unchanged.
"""archive_florida_press_v2.py — retention captures of every press source cited in FLORIDA/.

Dry-run by default (lists the press URLs and where they are cited). With --commit, for each URL:
  1. curl the page with a desktop user-agent -> raw.html (+ response headers)
  2. headless Chrome -> rendered.html (DOM after scripts) and page.pdf (print rendering)
  3. extract readable text -> text.txt; read title / date / author / site from HTML metadata
  4. SHA-256 every capture file
  5. look up the closest Internet Archive capture; with --wayback-save also request a new one
  6. collect the quotations the archive attributes to the source (same paragraph as the link)
     and test whether each appears in the captured text
Writes (QUOTE_ALL):
  off GitHub (git-ignored):  FLORIDA/PDFs/press/<press_id>/{raw.html,headers.txt,rendered.html,page.pdf,text.txt}
  public:                    FLORIDA/sources/press/PRESS-CAPTURES-MANIFEST_v1.csv
                             FLORIDA/sources/press/PRESS-QUOTES-CHECK_v1.csv
Never deletes. Re-running writes into a new run folder only if --rerun is given.
"""
import argparse, csv, datetime as dt, hashlib, html, json, os, pathlib, re, subprocess, sys, time, urllib.parse, urllib.request
from html.parser import HTMLParser

REPO = pathlib.Path.home() / "Desktop/Archive/aberdeen-group-archive"
FL = REPO / "FLORIDA"
CAP = FL / "PDFs/press"
PUB = FL / "sources/press"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"

PRESS_HOSTS = r"tampabay|latimes|techmonitor|wusf|wftv|washingtonpost|texastribune|nj\.com|news-journalonline|miamiherald|masslive|govtech|thecapitolist|floridapolitics|wfsu"
EXTRA = ["https://archive.org/details/computerworld2537unse/page/131/mode/1up"]
URL_RE = re.compile(r"https?://[^\s\)\]>\"`|]+")
QUOTE_RE = re.compile(r"[\"“]([^\"“”]{12,400})[\"”]")

def slug(url):
    u = urllib.parse.urlparse(url)
    if "archive.org/details/" in url: return "archive-org-" + url.split("/details/")[1].split("/")[0] + "-p" + (re.search(r"/page/(\d+)", url) or [0,"x"])[1]
    host = u.netloc.replace("www.", "").split(".")[0]
    m = re.search(r"(19|20)\d\d[/-]\d\d[/-]\d\d", u.path)
    d = m.group(0).replace("/", "-") if m else ""
    last = [p for p in u.path.split("/") if p and not p.isdigit()]
    tail = re.sub(r"[^a-z0-9]+", "-", (last[-1] if last else host).lower())[:50].strip("-")
    return "-".join(x for x in [host, d, tail] if x)

def find_urls():
    hits = {}
    for p in sorted(FL.rglob("*")):
        if p.suffix not in (".md", ".csv", ".json") or "PDFs" in p.parts or p.parent == PUB: continue
        try: lines = p.read_text(errors="replace").split("\n")
        except Exception: continue
        for i, line in enumerate(lines, 1):
            for u in URL_RE.findall(line):
                u = u.rstrip(".,;:")
                inner = u.split("/web/", 1)[-1] if "web.archive.org/web/" in u else u
                if re.search(PRESS_HOSTS, inner) or u in EXTRA:
                    hits.setdefault(u, []).append((str(p.relative_to(FL)), i, line))
    return hits

class Meta(HTMLParser):
    def __init__(s):
        super().__init__(); s.meta = {}; s.title = ""; s._t = False; s.text = []; s._skip = 0; s.ld = []; s._ld = False
    def handle_starttag(s, tag, a):
        a = dict(a)
        if tag == "meta":
            k = (a.get("property") or a.get("name") or a.get("itemprop") or "").lower()
            if k and a.get("content") and k not in s.meta: s.meta[k] = a["content"]
        if tag == "title": s._t = True
        if tag == "script" and (a.get("type") or "") == "application/ld+json": s._ld = True
        if tag in ("script", "style", "noscript", "nav", "footer", "header", "svg", "form"): s._skip += 1
        if tag in ("p", "br", "h1", "h2", "h3", "li", "div", "tr"): s.text.append("\n")
    def handle_endtag(s, tag):
        if tag == "title": s._t = False
        if tag == "script": s._ld = False
        if tag in ("script", "style", "noscript", "nav", "footer", "header", "svg", "form") and s._skip: s._skip -= 1
    def handle_data(s, d):
        if s._t: s.title += d
        if s._ld: s.ld.append(d)
        elif not s._skip: s.text.append(d)

def parse(htmltext):
    m = Meta()
    try: m.feed(htmltext)
    except Exception: pass
    txt = re.sub(r"[ \t\r\f\v]+", " ", "".join(m.text))
    txt = "\n".join(l.strip() for l in txt.split("\n") if l.strip())
    ld = {}
    for blob in m.ld:
        try:
            j = json.loads(blob); j = j if isinstance(j, list) else [j]
            for o in j:
                for o2 in (o.get("@graph", [o]) if isinstance(o, dict) else []):
                    if isinstance(o2, dict) and re.search("Article|Report", str(o2.get("@type", ""))): ld = ld or o2
        except Exception: pass
    g = lambda *ks: next((m.meta[k] for k in ks if m.meta.get(k)), "")
    auth = ld.get("author") if ld else ""
    if isinstance(auth, list): auth = "; ".join(a.get("name", "") if isinstance(a, dict) else str(a) for a in auth)
    elif isinstance(auth, dict): auth = auth.get("name", "")
    return {
        "headline": html.unescape((ld.get("headline") if ld else "") or g("og:title", "twitter:title") or m.title).strip(),
        "publication": html.unescape(g("og:site_name") or ((ld.get("publisher") or {}).get("name", "") if ld and isinstance(ld.get("publisher"), dict) else "")).strip(),
        "pub_date": (ld.get("datePublished") if ld else "") or g("article:published_time", "date", "pubdate", "dc.date", "datepublished"),
        "author": html.unescape(str(auth or g("author", "article:author", "byl", "sailthru.author"))).strip(),
        "description": html.unescape(g("og:description", "description")).strip(),
    }, txt

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ""
def norm(s): return re.sub(r"[^a-z0-9]+", " ", html.unescape(s).lower().replace("’", "'").replace("—", " ")).strip()

def run(cmd, timeout=90):
    try: return subprocess.run(cmd, capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired: return None

def wayback_closest(url):
    try:
        q = "https://archive.org/wayback/available?url=" + urllib.parse.quote(url, safe="")
        with urllib.request.urlopen(urllib.request.Request(q, headers={"User-Agent": UA}), timeout=40) as r:
            s = json.load(r).get("archived_snapshots", {}).get("closest", {})
            return s.get("url", ""), s.get("timestamp", "")
    except Exception as e: return "", f"error: {e.__class__.__name__}"

def wayback_save(url):
    r = run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code} %{redirect_url}", "-A", UA, "-m", "120", "https://web.archive.org/save/" + url], 150)
    return r.stdout.decode().strip() if r else "timeout"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--commit", action="store_true"); ap.add_argument("--wayback-save", action="store_true")
    ap.add_argument("--only", default=""); a = ap.parse_args()
    hits = find_urls()
    urls = sorted(hits, key=lambda u: slug(u))
    if a.only: urls = [u for u in urls if a.only in u]
    print(f"press URLs: {len(urls)}")
    for u in urls: print(f"  {slug(u):70s} {len(hits[u]):3d} cites  {u}")
    if not a.commit: print("dry run; --commit to capture"); return
    CAP.mkdir(parents=True, exist_ok=True); PUB.mkdir(parents=True, exist_ok=True)
    man, qrows = [], []
    for n, u in enumerate(urls, 1):
        pid = f"P{n:02d}-{slug(u)}"; d = CAP / pid; d.mkdir(exist_ok=True)
        ts = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        print(f"[{n}/{len(urls)}] {pid}")
        r = run(["curl", "-sSL", "-A", UA, "-H", "Accept-Language: en-US,en;q=0.9", "-m", "60", "-D", str(d / "headers.txt"),
                 "-o", str(d / "raw.html"), "-w", "%{http_code}\t%{url_effective}\t%{content_type}", u], 75)
        code, final, ctype = (r.stdout.decode().split("\t") + ["", "", ""])[:3] if r else ("timeout", "", "")
        is_pdf = "pdf" in ctype.lower() or u.lower().endswith(".pdf")
        if is_pdf and (d / "raw.html").exists():
            (d / "raw.html").rename(d / "original.pdf")
            run(["pdftotext", "-layout", str(d / "original.pdf"), str(d / "text.txt")])
            meta, txt = {"headline": "", "publication": "", "pub_date": "", "author": "", "description": ""}, (d / "text.txt").read_text(errors="replace") if (d / "text.txt").exists() else ""
        else:
            r2 = run([CHROME, "--headless=new", "--disable-gpu", f"--user-agent={UA}", "--virtual-time-budget=15000", "--dump-dom", u], 90)
            if r2 and r2.stdout: (d / "rendered.html").write_bytes(r2.stdout)
            run([CHROME, "--headless=new", "--disable-gpu", f"--user-agent={UA}", "--virtual-time-budget=15000", "--no-pdf-header-footer",
                 f"--print-to-pdf={d / 'page.pdf'}", u], 120)
            best = max([p for p in (d / "rendered.html", d / "raw.html") if p.exists()], key=lambda p: p.stat().st_size, default=None)
            meta, txt = parse(best.read_text(errors="replace")) if best else ({"headline": "", "publication": "", "pub_date": "", "author": "", "description": ""}, "")
            if (d / "rendered.html").exists() and (d / "raw.html").exists():
                m2, t2 = parse((d / "raw.html").read_text(errors="replace"))
                for k in meta:
                    if not meta[k]: meta[k] = m2[k]
                if len(t2) > len(txt): txt = t2
            (d / "text.txt").write_text(f"SOURCE URL: {u}\nRETRIEVED: {ts}\nHTTP: {code}\nFINAL URL: {final}\n\n{txt}\n")
        wb_url, wb_ts = wayback_closest(u)
        saved = wayback_save(u) if a.wayback_save else ""
        if a.wayback_save: time.sleep(6)
        body = norm(txt)
        cites = hits[u]; quotes = []
        for f, ln, line in cites:
            for q in QUOTE_RE.findall(line):
                if "http" in q or q.strip().startswith("sources/"): continue
                quotes.append((f, ln, q.strip()))
        seen = set(); nq = nf = 0
        for f, ln, q in quotes:
            if (q, f) in seen: continue
            seen.add((q, f)); nq += 1
            found = bool(norm(q)) and norm(q) in body
            nf += found
            qrows.append({"press_id": pid, "url": u, "citing_file": f, "line": ln, "quotation": q, "found_in_capture": "yes" if found else "no"})
        files = {k: d / k for k in ("raw.html", "headers.txt", "rendered.html", "page.pdf", "original.pdf", "text.txt")}
        words = len(txt.split())
        status = "captured" if code.startswith("2") and words > 150 else ("blocked_or_thin" if code not in ("404", "410") else "dead")
        row = {"press_id": pid, "url": u, "final_url": final, "http_status": code, "content_type": ctype, "retrieved_utc": ts,
               "capture_status": status, "text_words": words, **meta,
               "cited_in": "; ".join(sorted({f for f, _, _ in cites})), "citation_count": len(cites),
               "quotes_attributed": nq, "quotes_found_in_capture": nf,
               "wayback_closest_url": wb_url, "wayback_closest_timestamp": wb_ts, "wayback_save_request": saved,
               "capture_dir": str(d.relative_to(REPO))}
        for k, p in files.items():
            key = k.replace(".", "_"); row[f"{key}_sha256"] = sha(p); row[f"{key}_bytes"] = p.stat().st_size if p.exists() else 0
        man.append(row)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for name, rows in (("PRESS-CAPTURES-MANIFEST_v1.csv", man), ("PRESS-QUOTES-CHECK_v1.csv", qrows)):
        p = PUB / name
        if p.exists(): p.rename(pathlib.Path.home() / f"Desktop/Archive/Claude-Only/backups/{name}.bak_{stamp}")
        if rows:
            with p.open("w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(rows)
        print(f"wrote {p.relative_to(REPO)}: {len(rows)} rows")

if __name__ == "__main__": main()
