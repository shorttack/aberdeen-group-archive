#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): reports go to Claude-Only instead of Perplexity_Only. Links into Claude-Only count as private too. Replaces check_florida_consistency_v1.py, which is kept unchanged.
"""check_florida_consistency_v2.py — read-only FLORIDA consistency checker (v1).

Deterministic, standard library only, no LLM. Reads the FLORIDA papers, the archive
README, SOURCES.md, PENDING-CHANGES.md, the 5b4524 / ch. 9 study packages and the
masters; writes ONLY report.md + findings.csv (csv.QUOTE_ALL) into
~/Desktop/Archive/Claude-Only/audits/florida_consistency_<UTC>/.

Checks
  1 facts      key-fact consistency driven by FLORIDA/consistency_facts_v1.csv
  2 ocr        OCR-sourced quotations with no image-check marker
  3 citations  reel/page citation form and bounds; local source paths
  4 studies    README vs study-package (5b4524, memoir ch. 9) mismatches
  5 pending    open PENDING-CHANGES § 2 rows not yet reflected in their targets

Usage
  cd ~/Desktop/Archive/aberdeen-group-archive
  /usr/local/bin/python3 scripts/check_florida_consistency_v2.py
Options: --archive PATH  --facts PATH  --out-root PATH
Report only. Fixes go to Pete and into PENDING-CHANGES via the florida-changes workflow.
"""
import argparse
import csv
import datetime as dt
import hashlib
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

VERSION = "1.0"
HOME = Path.home()
ALLOWED_OUT_ROOT = HOME / "Desktop/Archive/Claude-Only"

PAPERS = [
    ("main", "The FLORIDA System  EDS, IBM, and the Collapse of a Landmark State Procurement (1).md"),
    ("unisys", "The Unisys Protests of RFP 88-74-BC  What Was Alleged, What Was Testified, and What Fifteen Years Proved (2).md"),
    ("empty", "The Empty Center  Federal Welfare-Systems Policy, 1986–1999, and the FLORIDA System.md"),
    ("workable", "Making It Workable  FLORIDA System Remediation Measures, 1991–1997.md"),
    ("capacity", "FLORIDA System — Processor Capacity Over Time, 1988–1998.md"),
    ("addendum", "Addendum  The Webster Report and the 1988 RFP Performance Requirements (1).md"),
    ("onebad", "One Bad RFP Away  Federal Rules on State Benefit Systems, 1996–2026.md"),
    ("onemodel", "One Model, Forty Years — Lessons Learned and Scored Prescience, 1986–2028.md"),
]
README = ("readme", "README — The FLORIDA System Archive (2).md")
SOURCES = ("sources", "SOURCES.md")

# Target aliases used in PENDING-CHANGES "Targets" cells -> paper keys
TARGET_ALIASES = [
    (r"main report|main paper|\bD2\b", "main"),
    (r"unisys protests? paper|unisys protests|unisys paper", "unisys"),
    (r"empty center", "empty"),
    (r"making it workable|remediation paper", "workable"),
    (r"processor capacity over time", "capacity"),
    (r"addendum|webster report addendum", "addendum"),
    (r"one bad rfp|post-2000 paper", "onebad"),
    (r"one model", "onemodel"),
    (r"\breadme\b", "readme"),
]

MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
WORDNUM = {"eleven": "11", "twelve": "12", "thirteen": "13", "fourteen": "14",
           "fifteen": "15", "sixteen": "16", "one": "1", "eight": "8"}
DEFAULT_EXEMPT = (r"(?i)\b(earlier versions?|earlier drafts?|previously|superseded|retired|was wrong|"
                  r"no longer|corrected|correction|formerly|until this correction|replaced)\b")

ABBR_END = re.compile(
    r"(?:\b(?:p|pp|No|Nos|Exh|Compl|Tr|Vol|Inc|Corp|Fla|Mr|Ms|Dr|St|Jr|Sr|vs|v|cf|e\.g|i\.e|App|Att|"
    r"Dept|Co|Rep|Sec|Gen|al|ed|eds|Jan|Feb|Mar|Apr|Aug|Sept|Sep|Oct|Nov|Dec|U\.S)\.|\b[A-Z]\.)$")

FIELDS = ["finding_id", "check", "severity", "file", "line", "item", "found", "expected", "excerpt", "note"]


# ----------------------------------------------------------------- helpers
def read_text(p):
    with open(p, "r", encoding="utf-8", errors="replace") as f:
        return f.read()


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def sentences(line):
    """Split a line into (start, text) sentences, protecting common abbreviations."""
    out, start = [], 0
    for m in re.finditer(r"[.;?!][\"”)*\]]*\s+", line):
        head = line[start:m.start() + 1]
        if ABBR_END.search(head.rstrip("\"”)*]")):
            continue
        nxt = line[m.end():m.end() + 1]
        if nxt and nxt.islower():
            continue
        out.append((start, line[start:m.end()].strip()))
        start = m.end()
    if start < len(line):
        out.append((start, line[start:].strip()))
    return [s for s in out if s[1]]


def norm(v):
    v = (v or "").lower().replace("*", "").replace(",", "")
    v = v.replace("–", "-").replace("—", "-")
    v = re.sub(r"\s+to\s+", "-", v)
    for w, n in WORDNUM.items():
        v = re.sub(rf"\b{w}\b", n, v)
    v = re.sub(r"\s*-\s*", "-", v)
    return re.sub(r"\s+", " ", v).strip()


def first_group(m):
    for g in m.groups():
        if g is not None:
            return g
    return m.group(0)


def excerpt(s, n=240):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


class Findings:
    def __init__(self):
        self.rows = []

    def add(self, check, severity, file, line, item, found, expected, ex, note=""):
        self.rows.append(dict(check=check, severity=severity, file=file, line=line, item=item,
                              found=found, expected=expected, excerpt=excerpt(ex), note=note))

    def finalize(self):
        order = {"facts": 1, "ocr": 2, "citations": 3, "studies": 4, "pending": 5}
        sev = {"high": 0, "medium": 1, "low": 2, "info": 3}
        self.rows.sort(key=lambda r: (order[r["check"]], sev[r["severity"]], r["file"],
                                      int(r["line"] or 0), r["item"], r["found"]))
        for i, r in enumerate(self.rows, 1):
            r["finding_id"] = f"FC{i:04d}"
        return self.rows


# ----------------------------------------------------------------- check 1
def load_facts(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        for k in ("scope_regex", "value_regex", "exempt_regex"):
            r[k + "_c"] = re.compile(r[k]) if r[k] else None
        r["require_c"] = [re.compile(x) for x in r["require_regex"].split(";;") if x] if r["require_regex"] else []
        r["allowed_n"] = {norm(x) for x in r["allowed"].split("|") if x}
        r["retired_n"] = {norm(x) for x in r["retired"].split("|") if x}
        if not r["exempt_regex_c"]:
            r["exempt_regex_c"] = re.compile(DEFAULT_EXEMPT)
    return rows


def check_facts(docs, facts, F, stats):
    for key, name, lines in docs:
        for ln, line in enumerate(lines, 1):
            if not line.strip():
                continue
            sents = sentences(line)
            for r in facts:
                kind = r["kind"]
                if kind == "paired":
                    if not r["scope_regex_c"].search(line):
                        continue
                    if r["exempt_regex_c"].search(line) and not r["value_regex_c"].search(line):
                        continue
                    vals = sorted({norm(first_group(m)) for m in r["value_regex_c"].finditer(line)})
                    bad = [v for v in vals if v.isdigit() and v not in r["allowed_n"]]
                    for v in bad:
                        F.add("facts", "medium", name, ln, f"{r['rule_id']} {r['label']}", v, r["expected"], line)
                    missing = [rx.pattern for rx in r["require_c"] if not rx.search(line)]
                    if missing:
                        F.add("facts", "medium", name, ln, f"{r['rule_id']} {r['label']}", ",".join(vals) or "(count)",
                              r["expected"], line, "count given without the other / its attribution in the same paragraph")
                    stats["facts_checked"] += 1
                    continue
                for _, s in sents:
                    if r["scope_regex_c"] and not r["scope_regex_c"].search(s):
                        continue
                    exempt = bool(r["exempt_regex_c"].search(s))
                    if kind == "forbidden":
                        m = r["value_regex_c"].search(s)
                        if m:
                            stats["facts_checked"] += 1
                            if exempt:
                                stats["facts_exempt"] += 1
                                continue
                            F.add("facts", "high", name, ln, f"{r['rule_id']} {r['label']}", m.group(0),
                                  r["expected"], s, "retired or contradicted claim outside a correction note")
                        continue
                    if kind == "context":
                        if r["value_regex_c"].search(s):
                            stats["facts_checked"] += 1
                            if exempt or any(rx.search(line) for rx in r["require_c"]):
                                continue
                            F.add("facts", "medium", name, ln, f"{r['rule_id']} {r['label']}", "DB2", r["expected"], s,
                                  "DB2 named without bid-era or 2012 context in the same paragraph")
                        continue
                    for m in r["value_regex_c"].finditer(s):
                        v = norm(first_group(m))
                        stats["facts_checked"] += 1
                        if exempt:
                            stats["facts_exempt"] += 1
                            continue
                        if v in r["retired_n"]:
                            F.add("facts", "high", name, ln, f"{r['rule_id']} {r['label']}", m.group(0).strip("* "),
                                  r["expected"], s, "retired value outside a correction note")
                        elif r["allowed_n"] and v not in r["allowed_n"]:
                            F.add("facts", "medium", name, ln, f"{r['rule_id']} {r['label']}", m.group(0).strip("* "),
                                  r["expected"], s, "value differs from the registry")


# ----------------------------------------------------------------- check 2
QUOTE_RX = re.compile(r"“([^”\n]+?)”|\"([^\"\n]+?)\"")
OCR_SRC = re.compile(
    r"Reel 257[34]|\breel p|Compl\.|\bExh\. [A-D]\b|complaint OCR|[Pp]resentment|sources/courts|"
    r"\b(?:AG |Report No\. |Report )?(?:11178|11619|12061|12581|12583|12656|12886|13043|13256|13287)\b|"
    r"\bTr\. \d|Kalmes|Wewerka|Final Report|archive OCR|agent's OCR|PDF p\. \d")
SRC_KIND = [(r"Reel 257[34]|\breel p|Final Report|Kalmes|Wewerka|\bTr\. \d", "court reel"),
            (r"Compl\.|\bExh\. [A-D]\b|complaint OCR", "1992 complaint"),
            (r"[Pp]resentment|sources/courts/leon", "1993 presentment"),
            (r"11178|11619|12061|12581|12583|12656|12886|13043|13256|13287", "Auditor General report")]
VERIFIED = re.compile(r"(?i)Kastner image-checked|image-checked by Kastner|Kastner's (?:image )?readings?|"
                      r"image read by Kastner|Kastner's confirmation|Kastner's spot-check|confirmed by Kastner|"
                      r"Kastner's image check|Kastner read the")
PARTIAL = re.compile(r"(?i)pilot-checked")
UNVER_MARK = re.compile(r"(?i)archive OCR|agent's OCR|not yet image-checked|OCR readings?|two-engine agreement|"
                        r"Tesseract|image check pending|†")
BLOCK_NOTE = re.compile(r"(?i)Kastner image-checked (?:the items below|both passages|these)|"
                        r"rest on the archive OCR[^.]*with Kastner's image readings")
REEL_PAGE = re.compile(r"Reel (257[34]),? pp?\. ?(\d{1,4})")


def load_ledger(path):
    led = set()
    if path.exists():
        with open(path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                m = re.match(r"r(\d+)-p(\d+)", r.get("cand_id", ""))
                if m:
                    led.add((m.group(1), int(m.group(2))))
    return led


def check_ocr(docs, ledger, F, stats):
    for key, name, lines in docs:
        # block notes: "below" applies forward to the next heading; others backward to the previous heading
        covered = set()
        sec_start = 0
        bounds = []
        for i, l in enumerate(lines):
            if l.startswith("#"):
                bounds.append((sec_start, i))
                sec_start = i
        bounds.append((sec_start, len(lines)))
        for a, b in bounds:
            for i in range(a, b):
                if BLOCK_NOTE.search(lines[i]):
                    rng = range(i, b) if "below" in lines[i] else range(a, i + 1)
                    covered.update(rng)
        for i, line in enumerate(lines):
            if line.startswith("#") or not line.strip():
                continue
            sents = sentences(line)
            for m in QUOTE_RX.finditer(line):
                q = m.group(1) or m.group(2)
                if len(q) < 15 or len(q.split()) < 3:
                    continue
                idx = next((k for k, (st, _) in enumerate(sents) if st <= m.start() < st + len(sents[k][1]) + 2), 0)
                seg = " ".join(s for _, s in sents[idx: idx + 2]) if sents else line
                if line.lstrip().startswith("|"):
                    seg = line
                own = sents[idx][1] if sents else line
                if re.search(r"(?i)\b(earlier versions?|previously read|it previously|earlier drafts?|formerly read|used to read)\b", own):
                    stats["ocr_self_quote"] += 1
                    continue
                if not (OCR_SRC.search(seg) or (REEL_PAGE.search(line) and re.search(r"\bpp?\. \d{3,4}", seg))):
                    continue
                stats["ocr_quotes"] += 1
                kind = next((k for rx, k in SRC_KIND if re.search(rx, seg)), "other OCR")
                pages = {(a, int(b)) for a, b in REEL_PAGE.findall(seg)}
                if VERIFIED.search(line):
                    stats["ocr_verified"] += 1
                    continue
                if pages and pages <= ledger:
                    stats["ocr_verified"] += 1
                    continue
                if i in covered:
                    stats["ocr_verified_block"] += 1
                    continue
                if PARTIAL.search(line):
                    F.add("ocr", "low", name, i + 1, f"OCR quotation ({kind})", q[:120], "Kastner image check",
                          seg, "partly checked (pilot-checked)")
                    stats["ocr_partial"] += 1
                    continue
                marked = bool(UNVER_MARK.search(line))
                F.add("ocr", "medium", name, i + 1, f"OCR quotation ({kind})", q[:120], "Kastner image check", seg,
                      "marked as OCR, not image-checked" if marked else "no verification marker")
                stats["ocr_unverified"] += 1


# ----------------------------------------------------------------- check 3
REEL_CITE = re.compile(r"(?P<kw>[Rr]eels?)(?P<sp>\s*)(?P<num>\d{3,5})(?P<sep>,?\s*)"
                       r"(?P<pk>pp\.|p\.|pages?|page)?\s*(?P<pg>\d+(?:\s*(?:[,–—\-]|\band\b)\s*\d+)*)?")
BARE_RANGE = re.compile(r"\bpp?\. ?(\d{1,4})-(\d{1,4})\b")
MD_LINK = re.compile(r"\]\(<([^<>]+)>\)|\]\(([^)<>\s]+)\)")
TICK = re.compile(r"`([^`\s][^`]*?)`")


def parse_pages(s):
    s = s.strip().rstrip(",").strip()
    items = [x.strip() for x in re.split(r",|\band\b", s) if x.strip()]
    out = []
    for it in items:
        m = re.fullmatch(r"(\d+)\s*([–—\-])\s*(\d+)", it)
        if m:
            out.append((int(m.group(1)), int(m.group(3)), m.group(2)))
        elif re.fullmatch(r"\d+", it):
            out.append((int(it), int(it), ""))
        else:
            out.append((None, None, it))
    return out


def check_citations(docs, archive, reel_max, offgh_names, tracked, F, stats):
    fl = archive / "FLORIDA"
    for key, name, lines in docs:
        for ln, line in enumerate(lines, 1):
            for m in REEL_CITE.finditer(line):
                stats["reel_cites"] += 1
                kw, num, pk, pg = m.group("kw"), m.group("num"), m.group("pk"), m.group("pg") or ""
                txt = m.group(0).strip()
                if num not in reel_max:
                    if kw == "reel" and int(num) <= max(reel_max.values()):
                        F.add("citations", "low", name, ln, "reel cite form", txt, "Reel 2573/2574 p. N", line,
                              f"'reel {num}' reads as a reel page; write the reel number and p. {num}")
                    else:
                        F.add("citations", "medium", name, ln, "unknown reel", txt, "Reel 2573 or 2574", line)
                    continue
                if not m.group("sp"):
                    F.add("citations", "medium", name, ln, "reel cite form", txt, f"Reel {num}", line, "no space")
                if kw == "reel" and m.start() > 0 and not re.search(r"[.(]\s*$|^\s*$", line[:m.start()]):
                    pass  # lowercase mid-sentence is acceptable prose ("the reel 2573 index")
                if not pk:
                    continue
                if pk.startswith("page"):
                    F.add("citations", "medium", name, ln, "reel cite form", txt, f"Reel {num} p./pp. N–N", line,
                          "'pages' instead of p./pp.")
                pages = parse_pages(pg)
                multi = len(pages) > 1 or any(a != b for a, b, _ in pages if a is not None)
                if pk == "p." and multi:
                    F.add("citations", "low", name, ln, "reel cite form", txt, "pp. for a range or list", line)
                if pk == "pp." and not multi and pages and pages[0][0] is not None:
                    F.add("citations", "low", name, ln, "reel cite form", txt, "p. for a single page", line)
                for a, b, d in pages:
                    if a is None:
                        continue
                    if d in ("-", "—"):
                        F.add("citations", "low", name, ln, "reel cite form", txt, "en-dash (–) in page ranges", line)
                    if b < a:
                        F.add("citations", "medium", name, ln, "reel page range reversed", txt, f"{a}–{b} ascending", line)
                    if a < 1 or b > reel_max[num]:
                        F.add("citations", "high", name, ln, "reel page out of range", txt,
                              f"1–{reel_max[num]} for Reel {num}", line)
            for m in BARE_RANGE.finditer(line):
                F.add("citations", "low", name, ln, "page range form", m.group(0), "en-dash (–) in page ranges", line)
            # source paths
            cands = [(m.group(1) or m.group(2), "link") for m in MD_LINK.finditer(line)] + \
                    [(m.group(1), "path") for m in TICK.finditer(line)]
            seen = set()
            for raw, how in cands:
                p = raw.strip().split("#")[0].strip()
                if p in seen:
                    continue
                seen.add(p)
                if not p or p.startswith(".") and "/" not in p or re.match(r"(?i)^(https?|mailto|ftp):", p) or "*" in p or "<" in p or " " in p and how == "path":
                    continue
                if re.match(r"(?i)^(www\.)?[\w-]+(\.[\w-]+)*\.(com|org|gov|net|edu|us|io)(/|$)", p):
                    continue  # bare URL in backticks, not a local path
                if how == "path" and not ("/" in p or re.search(r"\.(md|pdf|csv|txt|json|jsonl|xlsx|py|sh)$", p, re.I)):
                    continue
                stats["paths"] += 1
                pp_ = Path(os.path.expanduser(p))
                cands_p = [pp_] if pp_.is_absolute() else [fl / pp_, archive / pp_, fl / "sources" / pp_]
                hit = next((c for c in cands_p if c.exists()), None)
                base = Path(p.rstrip("/")).name
                if hit is None:
                    if base in offgh_names:
                        continue
                    if re.search(r"(?i)(not|none is) held in this archive", line):
                        stats["paths_declared_not_held"] += 1
                        continue
                    sev = "high" if how == "link" else "medium"
                    F.add("citations", sev, name, ln, "source path missing", p, "existing file under FLORIDA/ or the repo",
                          line, "not on disk and not in docs/OFF-GITHUB-MANIFEST.md")
                    continue
                try:
                    rel = hit.resolve().relative_to(archive.resolve()).as_posix()
                except ValueError:
                    continue
                if hit.is_file() and tracked is not None and rel not in tracked and base not in offgh_names \
                        and not rel.startswith(("Claude-Only/", "Perplexity_Only/", "Perplexity_Reference/", "Pete_Only/")):
                    F.add("citations", "low", name, ln, "source path not tracked", p, "tracked in git or registered off-GitHub",
                          line, "exists on the Mac but is not in git and not in docs/OFF-GITHUB-MANIFEST.md")


# ----------------------------------------------------------------- check 4
FLORIDA_STUDY_IDS = ["unisys-florida-hrs-expert-witness-tallah-5b4524",
                     "volume-1-ch09-expert-witness-technology-on-trial-1992-2015"]
DB2_DENIAL = re.compile(r"(?i)no contemporaneous proposal document establishes DB2|never (?:was )?a DB2 design|"
                        r"was never (?:a )?DB2|DB2 on (?:the )?mainframe")
OLD_DATES = re.compile(r"(?i)c\.\s?1990[–-]1991|early 1990s|1990[–-]1991")
TESTIMONY = re.compile(r"(?i)testimon|testif|expert witness|Senate Chamber")


def find_package(archive, sid):
    for root in ("kastner-author", "kastner-memoir"):
        for p in sorted((archive / root).rglob("data/studies.csv")):
            try:
                with open(p, newline="", encoding="utf-8") as f:
                    if any(r.get("study_id") == sid for r in csv.DictReader(f)):
                        return p.parent.parent
            except Exception:
                continue
    return None


def check_studies(archive, readme_lines, F, stats):
    readme_txt = "\n".join(readme_lines)
    readme_db2 = bool(re.search(r"DB/2|DB2FILE", readme_txt))
    ts = defaultdict(set)
    with open(archive / "_master_tech_studies.csv", newline="", encoding="utf-8") as f:
        for r in csv.reader(f):
            if len(r) >= 2:
                ts[r[1].strip()].add(r[0].strip())
    for sid in FLORIDA_STUDY_IDS:
        pkg = find_package(archive, sid)
        if pkg is None:
            F.add("studies", "medium", sid, 0, "package not found", sid, "study package folder", "")
            continue
        stats["studies"] += 1
        relpkg = pkg.relative_to(archive).as_posix()
        texts = [pkg / "README.md"] + sorted((pkg / "source").glob("*.md"))
        for t in texts:
            if not t.exists():
                continue
            for ln, line in enumerate(read_text(t).splitlines(), 1):
                for _, s in sentences(line):
                    dm = DB2_DENIAL.search(s)
                    quoted = dm and re.search(r"[\"“]\s*$", s[:dm.start()])
                    if readme_db2 and dm and not quoted and not re.search(r"(?i)earlier versions? of this package described", s):
                        F.add("studies", "high", f"{relpkg}/{t.relative_to(pkg).as_posix()}", ln, "DB2 claim vs README § 5",
                              DB2_DENIAL.search(s).group(0), "README § 5 records DB/2 (Pace memo) and DB2FILE in the 1988 bid record",
                              s, "PENDING row 166 lists this package note as remaining")
                    if OLD_DATES.search(s) and TESTIMONY.search(s) and not re.search(DEFAULT_EXEMPT, s):
                        F.add("studies", "medium", f"{relpkg}/{t.relative_to(pkg).as_posix()}", ln, "testimony date",
                              OLD_DATES.search(s).group(0), "December 1988 – early 1989 (row 120)", s)
        # technologies: package vs master
        tp = pkg / "data/technologies.csv"
        if tp.exists():
            with open(tp, newline="", encoding="utf-8") as f:
                pk_tech = {r["tech_id"] for r in csv.DictReader(f) if r.get("tech_id")}
            ms = ts.get(sid, set())
            if pk_tech != ms:
                F.add("studies", "low", f"{relpkg}/data/technologies.csv", 0, "tech set package vs master",
                      "pkg-only: " + ",".join(sorted(pk_tech - ms)) + " | master-only: " + ",".join(sorted(ms - pk_tech)),
                      "_master_tech_studies.csv matches package", "", "may reflect pipeline alias normalization; check before acting")
            if readme_db2 and "ibm-ims" in pk_tech and "ibm-db2" not in pk_tech and "5b4524" in sid:
                F.add("studies", "low", f"{relpkg}/data/technologies.csv", 0, "ibm-db2 association",
                      "ibm-ims only", "decision: whether the 1988 bid's DB2 warrants an ibm-db2 association",
                      "", "judgment call for Pete (rows 49, 166); not an error by itself")
        # observation years for testimony
        op = pkg / "data/observations.csv"
        if op.exists():
            with open(op, newline="", encoding="utf-8") as f:
                for k, r in enumerate(csv.DictReader(f), 2):
                    label = f"{r.get('metric_name', '')} {r.get('metric_value', '')[:200]}"
                    y = (r.get("year_observed") or "").strip()
                    fl_rel = "5b4524" in sid or re.search(r"(?i)florida|\bHRS\b|unisys|tallahassee", label)
                    if fl_rel and TESTIMONY.search(r.get("metric_name", "")) and not re.search(r"(?i)outcome", r.get("metric_name", "")) \
                            and y and y not in ("1988", "1989"):
                        F.add("studies", "medium", f"{relpkg}/data/observations.csv", k, "testimony observation year",
                              f"{r.get('obs_id', '')[-7:]} year {y}", "1988 or 1989 (row 120)", label)


# ----------------------------------------------------------------- check 5
def parse_pending(text):
    """Return list of (row_no, line_no, change, source, targets, priority) for § 2 tables."""
    lines = text.splitlines()
    out, on = [], False
    for i, l in enumerate(lines, 1):
        if l.startswith("## 2."):
            on = True
            continue
        if on and l.startswith("## ") and not l.startswith("## 2."):
            break
        if on and re.match(r"^\|\s*\d+[a-z]?\s*\|", l):
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            if len(cells) < 5:
                continue
            out.append((cells[0], i, "|".join(cells[1:-3]), cells[-3], cells[-2], cells[-1]))
    return out


def map_targets(text):
    keys = []
    t = text.lower()
    if re.search(r"\ball\b", text):
        return [k for k, _ in PAPERS] + ["readme"]
    for rx, k in TARGET_ALIASES:
        if re.search(rx, t) and k not in keys:
            if k == "readme" and "5b4524 readme" in t:
                continue
            keys.append(k)
    return keys


def cite_set(text):
    """(reel, page) pairs from a text, expanding ranges and carrying the reel into bare p./pp."""
    pairs, cur = set(), None
    for m in re.finditer(r"Reel (257[34])|\bpp?\. ?(\d[\d\s,–\-]*)", text):
        if m.group(1):
            cur = m.group(1)
        elif cur:
            for a, b, _ in parse_pages(m.group(2)):
                if a is not None and b is not None and 0 < b - a < 200:
                    pairs.update((cur, x) for x in range(a, b + 1))
                elif a is not None:
                    pairs.add((cur, a))
    return pairs


def check_pending(pending_text, docmap, F, stats):
    rows = parse_pending(pending_text)
    stats["pending_open"] = len(rows)
    doc_cites = {k: cite_set(" ".join(v)) for k, v in docmap.items()}
    doc_norm = {k: re.sub(r"\s+", " ", " ".join(v)).lower().replace("“", '"').replace("”", '"') for k, v in docmap.items()}
    for no, ln, change, source, targets, prio in rows:
        part = re.search(r"\[Partly applied[^\]]*\]", change)
        remain_txt = ""
        if part:
            for seg in re.split(r";", part.group(0)):
                if re.search(r"\bremains?\b", seg):
                    remain_txt += " " + seg
        tkeys = map_targets(remain_txt) if part else map_targets(targets)
        if part and not tkeys:
            stats["pending_no_target"] += 1
            F.add("pending", "info", "PENDING-CHANGES.md", ln, f"row {no}", "partly applied", "-",
                  remain_txt or part.group(0), "remaining targets are not among the eight papers or README (e.g. Annals manuscript, concept pages)")
            continue
        if not tkeys:
            stats["pending_no_target"] += 1
            F.add("pending", "info", "PENDING-CHANGES.md", ln, f"row {no}", targets[:120], "-", change[:200],
                  "targets are not among the eight papers or README")
            continue
        body = re.sub(r"\[Partly applied[^\]]*\]", "", change) + " " + source
        cites = cite_set(body)
        quotes = [re.sub(r"\s+", " ", q).lower() for q in re.findall(r"[“\"]([^”\"]{20,160})[”\"]", body)
                  if len(q.split()) >= 4]
        if not cites and not quotes:
            stats["pending_unassessable"] += 1
            F.add("pending", "info", "PENDING-CHANGES.md", ln, f"row {no}", ",".join(tkeys), "-", change[:200],
                  "no reel citation or quotation to test against; review by hand")
            continue
        for k in tkeys:
            hit_c = cites & doc_cites.get(k, set())
            hit_q = [q for q in quotes if q in doc_norm.get(k, "")]
            stats["pending_pairs"] += 1
            if hit_c or hit_q:
                stats["pending_some_evidence"] += 1
                continue
            name = dict(PAPERS + [README]).get(k, k)
            F.add("pending", "medium", name, 0, f"row {no} ({prio[:4].strip()})",
                  f"{len(cites)} reel pages, {len(quotes)} quotations from the row", "at least one present in target",
                  change[:240], "none of the row's citations or quotations appear in this target (heuristic)")


# ----------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--archive", default=str(HOME / "Desktop/Archive/aberdeen-group-archive"))
    ap.add_argument("--facts", default=None)
    ap.add_argument("--out-root", default=str(ALLOWED_OUT_ROOT / "audits"))
    a = ap.parse_args()

    archive = Path(a.archive).expanduser().resolve()
    fl = archive / "FLORIDA"
    facts_p = Path(a.facts).expanduser() if a.facts else fl / "consistency_facts_v1.csv"
    out_root = Path(a.out_root).expanduser().resolve()
    if ALLOWED_OUT_ROOT.resolve() not in [out_root, *out_root.parents]:
        sys.exit(f"refusing to write outside {ALLOWED_OUT_ROOT}: {out_root}")
    utc = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    out = out_root / f"florida_consistency_{utc}"

    inputs = [fl / n for _, n in PAPERS + [README, SOURCES]] + [fl / "PENDING-CHANGES.md", facts_p]
    for p in inputs:
        if not p.exists():
            sys.exit(f"missing input: {p}")

    load = lambda key, n: (key, n, read_text(fl / n).splitlines())
    papers = [load(k, n) for k, n in PAPERS]
    readme = load(*README)
    sources_doc = load(*SOURCES)
    pending_text = read_text(fl / "PENDING-CHANGES.md")
    facts = load_facts(facts_p)

    reel_max = {}
    for r in ("2573", "2574"):
        p = fl / f"sources/courts/eds-v-hrs-1992CA003618-reel-{r}-ocr.md"
        reel_max[r] = len(re.findall(r"(?m)^## Page \d+", read_text(p))) if p.exists() else 9999
    offgh = archive / "docs/OFF-GITHUB-MANIFEST.md"
    offgh_names = set(re.findall(r"(?m)^### (.+?)\s*$", read_text(offgh))) if offgh.exists() else set()
    try:
        lsf = subprocess.run(["git", "-C", str(archive), "ls-files", "-z"], capture_output=True, check=True).stdout
        tracked = {x.decode("utf-8") for x in lsf.split(b"\0") if x}  # -z: no octal escaping of non-ASCII names
    except Exception:
        tracked = None
    ledger = load_ledger(fl / "rfp-reconstruction/image-checks_v1.csv")

    F, stats = Findings(), Counter()
    check_facts(papers + [readme], facts, F, stats)
    check_ocr(papers + [readme], ledger, F, stats)
    check_citations(papers + [readme, sources_doc], archive, reel_max, offgh_names, tracked, F, stats)
    check_studies(archive, readme[2], F, stats)
    check_pending(pending_text, {k: l for k, _, l in papers + [readme]}, F, stats)
    rows = F.finalize()

    out.mkdir(parents=True, exist_ok=False)
    with open(out / "findings.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, quoting=csv.QUOTE_ALL)
        w.writeheader()
        w.writerows(rows)

    by = Counter((r["check"], r["severity"]) for r in rows)
    checks = ["facts", "ocr", "citations", "studies", "pending"]
    titles = {"facts": "1. Key-fact consistency", "ocr": "2. Unverified OCR quotations",
              "citations": "3. Citation format and source paths", "studies": "4. README / study mismatches",
              "pending": "5. Open PENDING items not reflected"}
    md = [f"# FLORIDA consistency check — {utc}", "",
          f"`check_florida_consistency_v{VERSION}` · read-only · {len(rows)} findings · registry `{facts_p.name}` ({len(facts)} rules)",
          "", "Report only. Every fix goes to Kastner for approval and into `FLORIDA/PENDING-CHANGES.md` via the florida-changes workflow.",
          "", "## Summary", "", "| Check | high | medium | low | info | total |", "|---|---|---|---|---|---|"]
    for c in checks:
        n = [by[(c, s)] for s in ("high", "medium", "low", "info")]
        md.append(f"| {titles[c]} | " + " | ".join(map(str, n)) + f" | {sum(n)} |")
    md += ["", "## Coverage", "",
           f"- Fact mentions tested: {stats['facts_checked']} (exempt as correction notes: {stats['facts_exempt']})",
           f"- OCR-sourced quotations: {stats['ocr_quotes']} — verified by marker or ledger {stats['ocr_verified']}, "
           f"by block note {stats['ocr_verified_block']}, archive self-quotes skipped {stats['ocr_self_quote']}, partly checked {stats['ocr_partial']}, unverified {stats['ocr_unverified']}",
           f"- Reel citations parsed: {stats['reel_cites']}; local source paths tested: {stats['paths']} (declared not held: {stats['paths_declared_not_held']}); reel page bounds {reel_max}",
           f"- Study packages checked: {stats['studies']}",
           f"- Open PENDING § 2 rows: {stats['pending_open']} — target pairs tested {stats['pending_pairs']}, "
           f"with some evidence {stats['pending_some_evidence']}, non-paper targets {stats['pending_no_target']}, "
           f"not assessable {stats['pending_unassessable']}", "",
           "Heuristics: OCR verification markers are read at paragraph level (lenient); check 5 tests only whether "
           "a row's reel pages or quotations appear in each target, not whether the change itself was made.", ""]
    for c in checks:
        rs = [r for r in rows if r["check"] == c and r["severity"] != "info"]
        md += [f"## {titles[c]}", ""]
        if not rs:
            md += ["None above info level.", ""]
            continue
        grp = Counter((r["severity"], r["item"], r["file"][:60]) for r in rs)
        md += ["Grouped:", ""] + [f"- {n} × {sv} · {it} · {fi}" for (sv, it, fi), n in
                                  sorted(grp.items(), key=lambda kv: (-kv[1], kv[0]))[:25]] + [""]
        lim = 60
        md += ["| ID | Sev | File | Line | Item | Found | Expected |", "|---|---|---|---|---|---|---|"]
        for r in rs[:lim]:
            cell = lambda s: str(s).replace("|", "\\|").replace("\n", " ")[:110]
            md.append(f"| {r['finding_id']} | {r['severity']} | {cell(r['file'][:48])} | {r['line']} | {cell(r['item'])} | "
                      f"{cell(r['found'])} | {cell(r['expected'])} |")
        if len(rs) > lim:
            md.append(f"\n…{len(rs) - lim} more in findings.csv.")
        md.append("")
    md += ["## Inputs (SHA-256)", ""] + [f"- `{p.relative_to(archive) if archive in p.parents else p}` {sha256(p)[:16]}"
                                         for p in inputs]
    with open(out / "report.md", "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print(f"wrote {out}/report.md and findings.csv ({len(rows)} findings)")
    for c in checks:
        print(f"  {c:<10} " + "  ".join(f"{s}={by[(c, s)]}" for s in ("high", "medium", "low", "info")))


if __name__ == "__main__":
    main()
