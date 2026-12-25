#!/usr/bin/env python3
"""Apply the Safeway corrections to Memoir Volume 1 and the records drawn from it (Pete approved 2026-12-23).

Source: Safeway v. Consonus, D. Utah 2:02-cv-01216; May 10, 2005 opinion. Covers the Volume 1 Markdown (repo copy and
the identical copy in ~/Archive), the EPUB, the Chapter 9 / About the Author / timeline study folders, and the masters.
Existing scores are not changed. Dry-run by default; --commit backs up to ../Perplexity_Only/backups and writes.
"""
import csv, datetime, io, re, shutil, sys, zipfile
from pathlib import Path
csv.field_size_limit(10**9)
ROOT = Path(__file__).resolve().parent.parent
MEM = ROOT / "kastner-memoir"
C9 = "volume-1-ch09-expert-witness-technology-on-trial-1992-2015"
AB, TL = "volume-1-about-the-author", "volume-1-appendix-career-timeline"
TEXT = [
 ("to antitrust claims in the storage market. Several", "to the damages owed for a ruined data warehouse. Several"),
 ("was a major antitrust and breach-of-contract dispute involving Safeway, one of the largest supermarket chains in North America, and a technology vendor. The dispute centered on data warehousing technology: what had been promised, what had been delivered, whether the competitive market analysis that had informed the deal was sound, and what damages were appropriate if it was not. i was second-seat",
  "was a breach-of-contract case, *Safeway v. Consonus*. Safeway, one of the largest supermarket chains in North America, kept its Teradata data warehouse in Consonus's Salt Lake City data center. On February 6, 2002, the fire suppression system went off there and damaged the machine. The question for us was what that loss was worth. I was second-seat"),
 ("what was the market value of the technology that was contracted for, how did it differ from what was delivered, and what was the economic consequence of that gap? In this case, Safeway's Teradata data warehouse machine was effectively",
  "what did it cost to recover the system, what would it cost to replace it, and what did the interruption cost the business? Safeway's Teradata machine was effectively"),
 ("The settlement terms were confidential. What I can say is that the case established the market value of enterprise data warehousing capabilities in terms that courts could understand and apply",
  "The jury found for Safeway, and in May 2005 the court added prejudgment interest. The case put a value on an enterprise data warehouse in terms a court could understand and apply"),
 ("storage market antitrust claims, and computer forensics", "data warehouse damages, and computer forensics"),
 ("software project forensics; storage antitrust; computer forensics", "software project forensics; computer forensics"),
 ("a major data-warehousing antitrust dispute involving Safeway and a Teradata machine", "a breach-of-contract case over damage to Safeway's Teradata data warehouse"),
]
def curly(s): return s.replace("'", "\u2019")
def variants():
    for a, b in TEXT:
        yield a, b
        if curly(a) != a: yield curly(a), curly(b)
N = "Corrected 2026-12-23 from the court record: Safeway v. Consonus, D. Utah 2:02-cv-01216, filed 2002; opinion May 10, 2005."
def ob(**k): return k
O = {
 f"{C9}-OBS-008": ob(metric_value="Cases ranged from database licensing disputes to software project failures to the damages owed for a ruined data warehouse."),
 f"{C9}-OBS-009": ob(year_observed="2002", metric_value="Most significant litigation engagement of Kastner\u2019s expert witness career: a breach-of-contract case, Safeway v. Consonus."),
 f"{C9}-OBS-010": ob(year_observed="2002", metric_value="Centered on what Safeway lost when the fire suppression discharge at Consonus\u2019s Salt Lake City data center damaged its Teradata data warehouse on February 6, 2002."),
 f"{C9}-OBS-011": ob(year_observed="2003"), f"{C9}-OBS-014": ob(year_observed="2002"),
 f"{C9}-OBS-015": ob(year_observed="2003", metric_value="Role was damages expert: built an analytical model of the cost to recover the system, the cost to replace it, and the cost of the business interruption."),
 f"{C9}-OBS-016": ob(year_observed="2003"), f"{C9}-OBS-017": ob(year_observed="2005"),
 f"{C9}-OBS-018": ob(year_observed="2005", metric_value="Jury found for Safeway; in May 2005 the court added prejudgment interest. Technical and economic analysis was admitted into evidence."),
 f"{C9}-OBS-019": ob(year_observed="2005", metric_value="Case put a value on an enterprise data warehouse in terms a court could understand and apply \u2014 described as the fundamental contribution of expert testimony."),
 f"{C9}-OBS-066": ob(metric_name="Data warehouse damages cases", metric_value="Kastner\u2019s expert witness work included damages for a ruined data warehouse as one of the case subject matter categories."),
 f"{AB}-OBS-046": ob(metric_value="Testified and advised in commercial technology disputes involving database licensing, software project failures, data warehouse damages, and computer forensics"),
 f"{TL}-OBS-050": ob(year_observed="2002"),
 f"{TL}-OBS-051": ob(metric_name="Expert witness specialties: software project forensics; computer forensics", metric_value="Expert witness practice covered software project forensics and computer forensics."),
}
def text(t, em=lambda s: s):
    n = 0
    for a, b in variants():
        n += t.count(a); t = t.replace(a, em(b))
    return t, n
def table(path, obs):
    raw = path.read_bytes().decode("utf-8"); nl = "\r\n" if "\r\n" in raw[:20000] else "\n"
    rows = list(csv.reader(io.StringIO(raw, newline=""))); h = rows[0]; new, n = [h], 0
    for r in rows[1:]:
        q = [text(c)[0] for c in r] if not obs else list(r)
        if obs and r[0] in O:
            for k, v in O[r[0]].items(): q[h.index(k)] = v
            i = h.index("notes"); q[i] = (q[i] + " " + N).strip() if N not in q[i] and "year_observed" in O[r[0]] else q[i]
        n += q != r; new.append(q)
    assert [len(x) for x in rows] == [len(x) for x in new]
    b = io.StringIO(newline=""); csv.writer(b, quoting=csv.QUOTE_ALL, lineterminator=nl).writerows(new)
    return b.getvalue().encode(), n, len(rows) - 1
def epub(path):
    b = io.BytesIO(); n = 0
    with zipfile.ZipFile(path) as z, zipfile.ZipFile(b, "w") as w:
        for i in z.infolist():
            d = z.read(i)
            if i.filename.endswith(".xhtml"):
                t, k = text(d.decode("utf-8"), lambda s: curly(re.sub(r"\*(.+?)\*", r"<em>\1</em>", s))); n += k; d = t.encode()
            w.writestr(i, d, compress_type=i.compress_type)
    return b.getvalue(), n
def main():
    commit = "--commit" in sys.argv; out = {}
    v1 = "Peter S Kastner Memoir, vol 1.md"
    fs = [ROOT.parent / v1, MEM / v1] + [p for d in (C9, AB, TL) for p in sorted((MEM / d).rglob("*")) if p.suffix in (".md", ".txt", ".json")]
    for p in fs:
        t = p.read_bytes().decode("utf-8"); u, n = text(t)
        if p.suffix == ".json": u, m = text(u.replace("\\u2019", "\u2019")); u = u.replace("\u2019", "\\u2019") if "\\u2019" in t else u; n += m
        if n: out[p] = u.encode(); print(f"{p.relative_to(ROOT.parent)}: {n} passages")
    p = MEM / "Peter-S-Kastner-Memoir-vol-1.epub"; d, n = epub(p); print(p.name, n, "passages")
    if n: out[p] = d
    for p, o in [(ROOT / "_master_studies.csv", 0), (ROOT / "_master_observations.csv", 1), (MEM / C9 / "data/studies.csv", 0)] + [(MEM / x / "data/observations.csv", 1) for x in (C9, AB, TL)]:
        d, n, k = table(p, o); print(f"{p.relative_to(ROOT)}: rows {k} -> {k}, changed {n}")
        if n: out[p] = d
    if not commit: print("DRY-RUN"); return
    bk = ROOT.parent / "Perplexity_Only/backups" / f"memoir_safeway_{datetime.datetime.now(datetime.timezone.utc):%Y%m%dT%H%M%SZ}"
    for p, d in out.items():
        q = bk / p.relative_to(ROOT.parent); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(p, q); p.write_bytes(d)
    print("COMMITTED; backups", bk)
if __name__ == "__main__": main()
