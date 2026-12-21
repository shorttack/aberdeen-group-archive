#!/usr/local/bin/python3
"""archive_florida_press_pass2_v2.py (v2: uses article_cloudfetch.txt when present; no new Wayback fetch when a valid wayback.html exists; --no-wayback)
 — second pass over the captures made by archive_florida_press_v1.py.

No live-site refetch. For each capture in FLORIDA/sources/press/PRESS-CAPTURES-MANIFEST_v1.csv:
  1. extract the article body from the saved pages: Arc "Fusion.globalContent" JSON (Tampa Bay Times,
     LA Times, Washington Post), JSON-LD articleBody, then plain HTML text;
  2. if the live capture is blocked or thin, download the Internet Archive copy (raw, "id_") -> wayback.html
     and extract from that (a CDX search finds a 200 capture when the closest one is missing);
  3. write article.txt (metadata header + body) as the retention text;
  4. re-check every attributed quotation against all captured text: exact, near (>= 0.85 token overlap
     in a same-length window), or not found. A quotation is "in-sentence" when it sits in the same sentence
     as the link, otherwise "paragraph" (the paragraph may quote other sources too).
Dry-run by default; --commit writes article.txt / wayback.html and the v2 CSVs + PRESS-ARCHIVE.md.
"""
import argparse, csv, datetime as dt, hashlib, html, json, pathlib, re, subprocess, sys, urllib.parse, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import importlib.util
spec = importlib.util.spec_from_file_location("v1", pathlib.Path(__file__).parent / "archive_florida_press_v1.py")
v1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v1)

REPO, FL, PUB = v1.REPO, v1.FL, v1.PUB
UA = v1.UA
csv.field_size_limit(10**9)

def arc(htmltext):
    m = re.search(r"Fusion\.globalContent\s*=\s*", htmltext)
    if not m: return None
    try: obj, _ = json.JSONDecoder().raw_decode(htmltext[m.end():])
    except Exception: return None
    els = obj.get("content_elements") or []
    paras = []
    for e in els:
        if e.get("type") in ("text", "header") and e.get("content"): paras.append(re.sub(r"<[^>]+>", "", html.unescape(e["content"])).strip())
        elif e.get("type") == "list":
            for it in e.get("items", []):
                if it.get("content"): paras.append("- " + re.sub(r"<[^>]+>", "", html.unescape(it["content"])).strip())
    by = "; ".join(c.get("name", "") for c in (obj.get("credits", {}) or {}).get("by", []) if isinstance(c, dict))
    return {"headline": ((obj.get("headlines") or {}).get("basic") or "").strip(),
            "pub_date": obj.get("display_date") or obj.get("first_publish_date") or "",
            "author": by, "body": "\n\n".join(p for p in paras if p), "via": "arc-globalContent"}

def jsonld(htmltext):
    for blob in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', htmltext, re.S):
        try: j = json.loads(blob)
        except Exception: continue
        for o in (j if isinstance(j, list) else j.get("@graph", [j]) if isinstance(j, dict) else []):
            if isinstance(o, dict) and o.get("articleBody"):
                a = o.get("author"); a = a if isinstance(a, list) else [a]
                return {"headline": o.get("headline", ""), "pub_date": o.get("datePublished", ""),
                        "author": "; ".join((x.get("name", "") if isinstance(x, dict) else str(x or "")) for x in a).strip("; "),
                        "body": html.unescape(o["articleBody"]), "via": "jsonld-articleBody"}
    return None

def best_body(paths):
    cands = []
    for p in paths:
        if not p.exists(): continue
        t = p.read_text(errors="replace")
        for f in (arc, jsonld):
            r = f(t)
            if r and len(r["body"].split()) > 40: cands.append(r)
        meta, txt = v1.parse(t)
        cands.append({**meta, "body": txt, "via": f"html-text:{p.name}"})
    if not cands: return None
    structured = [c for c in cands if not c["via"].startswith("html-text")]
    return max(structured, key=lambda c: len(c["body"])) if structured else max(cands, key=lambda c: len(c["body"]))

def wayback_raw(url, closest_ts, d):
    ts = closest_ts if re.fullmatch(r"\d{14}", closest_ts or "") else ""
    if not ts:
        try:
            q = "https://web.archive.org/cdx/search/cdx?" + urllib.parse.urlencode({"url": url, "filter": "statuscode:200", "output": "json", "limit": "-1"})
            with urllib.request.urlopen(urllib.request.Request(q, headers={"User-Agent": UA}), timeout=60) as r:
                rows = json.load(r)
            if len(rows) > 1: ts = rows[-1][1]
        except Exception: pass
    if not ts: return "", ""
    wurl = f"https://web.archive.org/web/{ts}id_/{url}"
    r = v1.run(["curl", "-sSL", "-A", UA, "-m", "90", "-o", str(d / "wayback.html"), "-w", "%{http_code}", wurl], 100)
    return (wurl if r and r.stdout.decode().startswith("2") else ""), ts

def toks(s): return v1.norm(s).split()
def match(q, body_t):
    qt = toks(q)
    if not qt: return "skip", 0.0
    bs = " " + " ".join(body_t) + " "
    if " " + " ".join(qt) + " " in bs: return "exact", 1.0
    n = len(qt); best = 0.0; qs = set(qt)
    for i in range(0, max(1, len(body_t) - n + 1)):
        w = body_t[i:i + n]
        ov = sum(1 for x in w if x in qs) / n
        if ov > best: best = ov
        if best == 1: break
    return ("near" if best >= 0.85 else "not_found"), round(best, 2)

def sentence_of(line, url):
    i = line.find(url)
    if i < 0: return line
    a = max(line.rfind(". ", 0, i), line.rfind("; ", 0, i), line.rfind("| ", 0, i)); b = line.find(". ", i)
    return line[a + 1 if a >= 0 else 0: b if b >= 0 else len(line)]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--commit", action="store_true"); ap.add_argument("--no-wayback", action="store_true"); a = ap.parse_args()
    man = list(csv.DictReader((PUB / "PRESS-CAPTURES-MANIFEST_v1.csv").open()))
    hits = v1.find_urls()
    out, qout = [], []
    for row in man:
        u = row["url"]; d = REPO / row["capture_dir"]
        live = [d / "rendered.html", d / "raw.html"]
        b = best_body(live)
        body_words = len(b["body"].split()) if b else 0
        if d.joinpath("original.pdf").exists():
            t = (d / "text.txt").read_text(errors="replace"); b = {"headline": "", "pub_date": "", "author": "", "body": t, "via": "pdftotext"}; body_words = len(t.split())
        live_ok = row["http_status"].startswith("2") and body_words >= 150 and not re.search(r"subscribe to continue|verify you are human|access denied|enable javascript", (b or {}).get("body", "")[:2000], re.I)
        wurl = ""; wts = row.get("wayback_closest_timestamp", "")
        wvalid = (d / "wayback.html").exists() and (d / "wayback.html").stat().st_size > 5000
        if (d / "wayback.html").exists() and not wvalid: (d / "wayback.html").rename(d / "wayback_failed.html")
        if a.commit and not a.no_wayback and not wvalid and (not live_ok or not row.get("wayback_closest_url")):
            wurl, wts = wayback_raw(u.split("/web/", 1)[-1].split("/", 1)[-1] if "web.archive.org/web/" in u else u, wts, d)
        wb = best_body([d / "wayback.html"]) if (d / "wayback.html").exists() else None
        if "web.archive.org/web/" in u and b and body_words >= 150: wb = None
        cf = d / "article_cloudfetch.txt"
        if not live_ok and cf.exists():
            t = cf.read_text(); hdr, _, bd = t.partition("\n\n")
            hm = dict(l.split(": ", 1) for l in hdr.split("\n") if ": " in l)
            wb = {"headline": hm.get("HEADLINE", ""), "pub_date": hm.get("PUBLISHED", ""), "author": hm.get("AUTHOR", ""), "body": bd, "via": "perplexity-cloud-fetch"}
        chosen = b if live_ok or not wb or len((wb or {}).get("body", "").split()) <= body_words else wb
        src = "live" if chosen is b else ("cloudfetch" if (chosen or {}).get("via") == "perplexity-cloud-fetch" else "wayback")
        meta = {k: (chosen or {}).get(k) or (b or {}).get(k) or row.get(k, "") for k in ("headline", "pub_date", "author")}
        body = (chosen or {}).get("body", "")
        words = len(body.split())
        status = ("captured_live" if src == "live" and live_ok else "captured_wayback" if src == "wayback" and words >= 150 else "captured_cloudfetch" if src == "cloudfetch" and words >= 150 else
                  "captured_pdf" if d.joinpath("original.pdf").exists() else "thin_or_blocked")
        header = (f"SOURCE URL: {u}\nHEADLINE: {meta['headline']}\nPUBLICATION: {row.get('publication','')}\nPUBLISHED: {meta['pub_date']}\n"
                  f"AUTHOR: {meta['author']}\nRETRIEVED (live attempt): {row['retrieved_utc']} HTTP {row['http_status']}\n"
                  f"TEXT FROM: {src} ({(chosen or {}).get('via','')}){' ' + wurl if src == 'wayback' and wurl else ''}\n"
                  f"CITED IN: {row['cited_in']}\n\n")
        if a.commit: (d / "article.txt").write_text(header + body + "\n")
        # all captured text for quote checks
        alltext = body
        for p in (d / "text.txt", d / "wayback.html", d / "raw.html", d / "rendered.html", d / "article_cloudfetch.txt"):
            if p.exists():
                t = p.read_text(errors="replace")
                alltext += "\n" + (v1.parse(t)[1] if p.suffix == ".html" else t)
                for f in (arc, jsonld):
                    r = f(t) if p.suffix == ".html" else None
                    if r: alltext += "\n" + r["body"]
        if d.joinpath("page.pdf").exists():
            r = v1.run(["pdftotext", str(d / "page.pdf"), "-"], 60)
            if r: alltext += "\n" + r.stdout.decode(errors="replace")
        bt = toks(alltext)
        nq = ne = nn = 0; seen = set()
        for f, ln, line in hits.get(u, []):
            sent = sentence_of(line, u)
            for q in v1.QUOTE_RE.findall(line):
                q = q.strip()
                if "http" in q or q.startswith("sources/") or (q, f) in seen: continue
                seen.add((q, f)); kind, score = match(q, bt)
                if kind == "skip": continue
                scope = "in-sentence" if q in sent else "paragraph"
                nq += 1; ne += kind == "exact"; nn += kind == "near"
                qout.append({"press_id": row["press_id"], "url": u, "citing_file": f, "line": ln, "scope": scope,
                             "quotation": q, "match": kind, "token_overlap": score})
        r2 = {k: row[k] for k in ("press_id", "url", "final_url", "http_status", "retrieved_utc")}
        r2.update({"publication": row.get("publication", ""), **meta, "capture_status": status, "text_source": src,
                   "text_via": (chosen or {}).get("via", ""), "article_words": words,
                   "wayback_closest_url": row.get("wayback_closest_url", ""), "wayback_timestamp": wts, "wayback_raw_url": wurl,
                   "wayback_save_request": row.get("wayback_save_request", ""),
                   "cited_in": row["cited_in"], "citation_count": row["citation_count"],
                   "quotes_checked": nq, "quotes_exact": ne, "quotes_near": nn, "quotes_not_found": nq - ne - nn,
                   "capture_dir": row["capture_dir"]})
        for fn in ("raw.html", "headers.txt", "rendered.html", "page.pdf", "original.pdf", "wayback.html", "article_cloudfetch.txt", "article.txt"):
            p = d / fn; r2[fn.replace(".", "_") + "_sha256"] = hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ""
        out.append(r2)
        print(f"{row['press_id'][:60]:60s} {status:17s} {words:6d}w  quotes {nq}: {ne} exact, {nn} near, {nq-ne-nn} not found")
    if not a.commit: print("dry run"); return
    for name, rows in (("PRESS-CAPTURES-MANIFEST_v3.csv", out), ("PRESS-QUOTES-CHECK_v3.csv", qout)):
        with (PUB / name).open("w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(rows)
        print(f"wrote {name}: {len(rows)} rows")

if __name__ == "__main__": main()
