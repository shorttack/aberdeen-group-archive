#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): reports go to Claude-Only instead of Perplexity_Only. Replaces inventory_florida_sources_v1.py, which is kept unchanged.
"""inventory_florida_sources_v2.py — read-only sweep of FLORIDA material on Pete's Mac.

Walks the archive's FLORIDA/ folder plus every other place FLORIDA files were found
(Downloads, Memoirs, OCR work folders), hashes each file (sha256), groups byte-identical
copies, and labels each file by collection (trial, grand jury, DOAH, Auditor General ...)
and kind (source, derived text, analysis, correspondence, working).

Writes ONLY to ~/Desktop/Archive/Claude-Only/audits/florida_source_sweep_<UTC>/:
  inventory.csv   one row per file (QUOTE_ALL)
  zip_members.csv names inside any .zip found (not extracted)
  summary.md      counts and the files that exist only outside the archive
Moves, copies and deletes nothing. Deterministic: same inputs, same rows.
"""
from __future__ import annotations
import csv, hashlib, os, re, subprocess, sys, zipfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

HOME = Path.home()
REPO = HOME / "Desktop/Archive/aberdeen-group-archive"
ROOTS = [  # (label, path)
    ("archive", REPO / "FLORIDA"),
    ("archive-5b4524", REPO / "kastner-author/memoirs/unisys-florida-hrs-expert-witness-tallahassee-5b4524"),
    ("archive-loose", HOME / "Desktop/Archive/FLORIDA"),
    ("memoirs-docs", HOME / "Desktop/Memoirs/FLORIDA-documents"),
    ("memoirs-uie", HOME / "Desktop/Memoirs/Unisys, IBM, EDS Florida"),
    ("memoirs-adls", HOME / "Desktop/Memoirs/ADLS cases"),
    ("memoirs-ocr2574", HOME / "Desktop/Memoirs/OpenCode/reel2574_20261214"),
    ("perplexity-memoirs", HOME / "Perplexity/Perplexity Memoirs/FLORIDA-update-review"),
    ("downloads", HOME / "Downloads/FLORIDA"),
]
SINGLES = [
    HOME / "Downloads/FLORIDA-SESSION-HANDOFF-2026-09-06.md",
    HOME / "Downloads/FLORIDA Baselines that are not there.docx",
    HOME / "Downloads/Florida-ocr-processing.md",
    HOME / "Desktop/Memoirs/Scanning Memoirs/Aberdeen Group/Unisys Florida expert witness.md",
    HOME / "Desktop/Memoirs/Jar/Memoirs PHI-ADL 1969-79/Florida Health IT Disaster_ Kastner's Prediction.docx",
    HOME / "Desktop/Archive/incoming-bucket-A/SIPP_speech_Florida_06_30_03.pdf",
    HOME / "Documents/WHS server/Aberdeen/SIPP_speech_Florida_06_30_03.ppt",
]
SKIP_NAMES = {".DS_Store"}
SKIP_PARTS = ("__pycache__", "_files/")  # saved-web-page asset folders

# collection rules: first match wins (lowercased relative path)
COLLECTION_RULES = [
    ("rfp-reconstruction", r"rfp-reconstruction/|image-checks_v1"),
    ("trial-reels", r"reel[-_ ]?257[34]|reel 3573|reel2574"),
    ("trial-complaint", r"complaint"),
    ("trial-docket", r"docket(?!.*88002942)|1992ca003618_docket"),
    ("trial-depositions", r"kalmes|wewerka"),
    ("appellate", r"631-so2d|state-v-mitchell|state-dhrs-v-eds"),
    ("grand-jury", r"presentment|grand[- ]jury"),
    ("doah", r"doah|88002942|88-2942|89-0003|record_disposition"),
    ("auditor-general", r"auditor-general|auditor general|/ag/|\bag-|(^|/)1[123]\d{3}[^/]*\.(pdf|md)$|13256|12581|13043"),
    ("records-requests", r"records-request|records request|dcf-p257878|dcs p257878|dcs-analysis|fns-07231|leon-county-clerk|leon county clerk|leon_county|leon-county-letters|judy_mitchell|viann_hardy|carlton|foia|requests-awaiting|gmail-status"),
    ("ibm", r"ibm|g320-9705|processor model numbers"),
    ("gartner", r"gartner"),
    ("kastner-testimony", r"5b4524|expert witness|expert-witness|kastner's prediction|sipp_speech"),
    ("papers", r"the florida system|one model, forty|empty center|unisys protests|one bad rfp|making it workable|processor capacity over time|addendum the webster|readme — the florida|remembered by auditors|from bid to bottom|operating conditions|as-built topology|whose model|primary source arrives|what the auditor general|federal reform|federal legislation|historical importance|ohio-systems"),
]
# kind rules
SOURCE_EXT = {".pdf", ".ppt", ".pptx", ".xls", ".xlsx", ".docx", ".doc", ".tif", ".tiff", ".png", ".jpg"}

def kind_of(rel: str, ext: str, coll: str) -> str:
    r = rel.lower()
    n = r.rsplit("/", 1)[-1]
    if n.startswith("~$") or ext in {".pyc", ".webloc", ".html", ".js", ".css", ".svg"}:
        return "working"
    if ext in {".py", ".sh", ".diff", ".patch", ".log", ".cmd", ".stdout", ".stderr", ".sha256", ".tsv"} or n in {"-o"} \
       or ".local-" in n or "close-out script" in n or n.endswith(".zip") or "run_manifest" in n or "/validation/" in r:
        return "working"
    if "_ocr.pdf" in n or n.endswith((".sidecar.txt", ".layout.md")) or n.endswith("-ocr.md") or "ocr transcript" in n \
       or "/ocr/" in r or "/work/pages/" in r or (coll == "rfp-reconstruction" and ext in {".jsonl", ".md", ".csv"}) \
       or re.search(r"(^|/)(ag-[\w-]+|1[123]\d{3}|presentment_-_08-18-1993|88002942docket|record_disposition_documents)\.md$", r) \
       or n.endswith("final-response.txt") or n.startswith("ibm-enus190-125") and ext == ".txt" or "docket_ocr.txt" in n \
       or (coll == "appellate" and ext == ".md") or n == "original_text.md":
        return "derived-text"
    if re.search(r"findings|brief|plan|pending|sources|manifest|readme|analysis|chronology|consistency|review|handoff|"
                 r"register|dossier|to do|repair-plan|bid_dispute|intake-receipt|finalized|baselines|figures", n) \
       or coll == "papers":
        return "analysis"
    if re.search(r"draft|letter-|letters-|records request|requests —|request —|carlton|abstract", n) and ext in {".md", ".docx", ".txt"}:
        return "correspondence"
    if ext in SOURCE_EXT or ext in {".json"} and "gmail" in n:
        return "source"
    if coll == "kastner-testimony" and ext in {".md", ".txt"}:
        return "source"
    return "analysis" if ext in {".md", ".txt", ".csv", ".json"} else "working"

def coll_of(rel: str) -> str:
    r = rel.lower()
    for name, pat in COLLECTION_RULES:
        if re.search(pat, r):
            return name
    return "other"

def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()

def git_tracked() -> set[str]:
    out = subprocess.run(["git", "-C", str(REPO), "ls-files", "-z"], capture_output=True, check=True).stdout
    return {str(REPO / x) for x in out.decode("utf-8", "surrogateescape").split("\0") if x}

def main() -> int:
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = HOME / f"Desktop/Archive/Claude-Only/audits/florida_source_sweep_{ts}"
    out.mkdir(parents=True, exist_ok=False)
    tracked = git_tracked()
    files: list[tuple[str, Path, str]] = []
    for label, root in ROOTS:
        if not root.exists():
            print(f"missing root: {root}"); continue
        for dp, dns, fns in os.walk(root):
            dns.sort()
            for fn in sorted(fns):
                p = Path(dp) / fn
                rel = str(p.relative_to(root))
                if fn in SKIP_NAMES or any(s in rel + ("/" if p.is_dir() else "") for s in SKIP_PARTS):
                    continue
                files.append((label, p, rel))
    for p in SINGLES:
        if p.exists():
            files.append(("single", p, str(p.relative_to(HOME))))
    rows, zips = [], []
    for i, (label, p, rel) in enumerate(files, 1):
        if i % 100 == 0:
            print(f"  hashed {i}/{len(files)}", flush=True)
        ext = p.suffix.lower()
        coll = coll_of(rel if label != "archive-5b4524" else "5b4524/" + rel)
        rows.append({"sha256": sha256(p), "bytes": p.stat().st_size, "root": label, "rel_path": rel,
                     "abs_path": str(p), "ext": ext, "git_tracked": "yes" if str(p) in tracked else "no",
                     "collection": coll, "kind": kind_of(rel, ext, coll)})
        if ext == ".zip":
            try:
                with zipfile.ZipFile(p) as z:
                    for zi in z.infolist():
                        if not zi.is_dir():
                            zips.append({"zip": str(p), "member": zi.filename, "bytes": zi.file_size})
            except zipfile.BadZipFile:
                zips.append({"zip": str(p), "member": "<bad zip>", "bytes": 0})
    by_hash = defaultdict(list)
    for r in rows:
        by_hash[r["sha256"]].append(r)
    for r in rows:
        grp = by_hash[r["sha256"]]
        r["copies"] = len(grp)
        r["in_archive"] = "yes" if any(g["root"].startswith("archive") for g in grp) else "no"
    cols = ["collection", "kind", "root", "rel_path", "ext", "bytes", "git_tracked", "in_archive", "copies", "sha256", "abs_path"]
    rows.sort(key=lambda r: (r["collection"], r["kind"], r["root"], r["rel_path"]))
    with (out / "inventory.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(rows)
    with (out / "zip_members.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["zip", "member", "bytes"], quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(zips)
    # summary
    uniq = {r["sha256"]: r for r in rows}
    lines = [f"# FLORIDA source sweep — {ts}", "", f"Files scanned: {len(rows)}; distinct contents: {len(uniq)}.", "",
             "## Distinct files by collection and kind", "", "| Collection | source | derived-text | analysis | correspondence | working |", "|---|---:|---:|---:|---:|---:|"]
    tab = defaultdict(lambda: defaultdict(int))
    for r in uniq.values():
        tab[r["collection"]][r["kind"]] += 1
    for c in sorted(tab):
        lines.append(f"| {c} | " + " | ".join(str(tab[c][k]) for k in ["source", "derived-text", "analysis", "correspondence", "working"]) + " |")
    lines += ["", "## Source and derived-text files held only outside the archive", "",
              "| Collection | Kind | Size | Copies | Example path |", "|---|---|---:|---:|---|"]
    for h, r in sorted(uniq.items(), key=lambda kv: (kv[1]["collection"], kv[1]["rel_path"])):
        if r["in_archive"] == "no" and r["kind"] in {"source", "derived-text"}:
            lines.append(f"| {r['collection']} | {r['kind']} | {r['bytes']:,} | {r['copies']} | `{r['abs_path'].replace(str(HOME), '~')}` |")
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    print(f"rows {len(rows)}  distinct {len(uniq)}  zips-members {len(zips)}\n-> {out}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
