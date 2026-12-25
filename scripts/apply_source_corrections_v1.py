#!/usr/local/bin/python3
"""apply_source_corrections_v1.py - correct observations that the 2026-12-23 source check found at odds with their own source.

Every value was read against the original page, chart image or source text on 2026-12-24. Three kinds of error:
chart numbers filed under the wrong group or bar, numbers cut at the comma ("$2" for "$2,000"), and statements the source does not make.
FIX: obs_id suffix -> (old value must match, new value or None to keep, new metric name or None, new note or None to keep).
The old value is kept in notes. Same change in the study folder's data/observations.csv. No rows, columns or scores change.
UNPROVEN: records with nothing in the source to correct them from. Dry-run by default; --commit backs up first.
"""
import argparse, datetime as dt, re, shutil, sys
from pathlib import Path
sys.dont_write_bytecode = True
import source_check_v1 as c
from study_files_sync_v1 import table, out
DAY = "2026-12-24"; N = None
W, O, C, E = "soa-aon-webinar-022206a-125e6b", "outsourcing-adm-864c88", "ra-composite-apps-289c2f", "ra-enterprise-apps-312ba4"
B, I, S = "ra-bpm-2006-f5a558", "kastner-ie-v-andersen-expert-report-3de98a", "soa-in-it-e5b373"
A = "dct-amd-athlon-weekly-prices-2002-03"; IBM = "1997-ibm-when-a-pc-is-simply-platform-ov-5e9364"
def web(old, new, band, when): return (old, new, N, f"{new} predicted {band} SOA adoption in {when} years (slide 9)")
FIX = {W: {"009": web("19%", "2%", "no", 2), "010": web("38%", "19%", "1-10%", 2), "011": web("29%", "38%", "11-25%", 2), "012": web("8%", "29%", "26-50%", 2),
  "013": web("12%", "0%", "no", 5), "014": web("29%", "2%", "1-10%", 5), "015": web("19%", "29%", "26-50%", 5), "051": web("37%", "12%", "11-25%", 5)},
 O: {"019": ("~0%", "2%", N, "Figure 4: Laggards 2%"), "020": ("2%", "49%", N, "Figure 4: BIC 49%, Industry Average 22%, Laggard 5%"), "021": ("5%", "22%", N, N), "022": ("49%", "5%", N, "Figure 4: lowest of the three groups"),
  "024": ("22%", "51%", N, N), "025": ("51%", "26%", N, N),
  "047": ("46%", N, N, "Text: 46% of respondents outsource the majority of application development to India. Figure 6, from North America: India 45%, North America 42%, other Asia 13%"),
  "048": ("30%", N, N, "Text: U.S. picks up 30% overall. Figure 6: 42% of work from North American companies stays in North America"),
  "054": ("36%", N, N, "Figure 9: 36% all, 38% NA, 36% rest of world"), "058": ("15%", "41%", N, "Figure 7: Small 41%, Mid-Size 68%, Large 15%"), "060": ("41%", "15%", N, "Figure 7: strikingly low vs mid-size 68%"),
  "061": ("74%", "67%", N, N), "063": ("67%", "74%", N, N), "079": ("42%", N, N, "Figure 6: From rest-of-world companies, 42% goes to India vs 19% North America, 15% Europe, 12% China")},
 "outsourcing-application-development-and--59d651": {"021": ("42% of NA outsourcing to India", "45% of NA outsourcing to India", N, "From North America specifically: 42% stays in North America, 45% goes to India, 13% to other Asia (Figure 6)."),
  "035": ("65% of NA companies sensitive to language/culture gaps", N, N, "65% of North American respondents say it's important to have provider whose customer-facing personnel know your language and culture (vs. 48% of all respondents, 38% rest of world).")},
 C: {"020": ("52%", "41%", N, N), "021": ("41%", "25%", N, N), "022": ("48%", "24%", N, N), "023": ("25%", "28%", N, N), "024": ("24%", "48%", N, N), "047": ("28%", "25%", N, N), "048": ("25%", "28%", N, N)},
 E: {"071": ("48% (approx)", "16%", N, N), "072": ("52%", "35%", N, N), "074": ("41%", "40%", N, N), "075": ("63% (approx)", "63%", N, N), "076": ("75%", "63%", N, N), "077": ("35%", "48%", N, N), "078": ("50% (approx)", "48%", N, N)},
 B: {"063": ("17%", "13%", N, "Figure 1: improve sales and revenue: BIC 13%, Industry Avg 16%, Laggard 23%, Overall 17%"), "064": ("17%", N, N, "Figure 1: long supply chain: BIC 17%, Industry Avg 13%, Laggard 17%, Overall 15%"),
  "065": ("5%", "13%", N, "Figure 1: volatility in customer demand: BIC 13%, Avg 5%, Laggard 5%, Overall 7%"), "070": ("47%", "17%", N, "Figure 2: Limited in-house IT skills: Enterprise 17%, Mid-size 47%, Small 31%, Overall 36%"),
  "071": ("50%", "33%", N, "Figure 2: Data in too many places: Enterprise 33%, Mid-size 12%, Small 50%, Overall 31%"), "072": ("50%", N, N, "Figure 2: Limited support from business/executive leadership: Enterprise 50%, Mid-size 35%, Small 19%, Overall 31%")},
 "ra-bam-bpm-37679c": {"026": ("BIC 26% vs Laggard 17%", "BIC 26% vs Laggard 11%", N, "Figure 1: BIC 26%, Overall 17%, Industry Average 17%, Laggard 11%")},
 "ra-bpm-2007-890201": {"041": ("57%", N, N, "Figure 9: Mid-size 57%, Small 38%, Large 41%"), "042": ("41%", "31%", N, "Figure 9: Mid-size 31%, Small 19%, Large 12%")},
 S: {"089": ("69%", "66%", N, N), "090": ("66%", "69%", N, N), "093": ("58%", "53%", N, N), "094": ("58%", "51%", N, N)},
 "esb-0617-5cc5fa": {"010": ("BEA Systems (AquaLogic): 57% primary ESB vendor for BIC; 14% primary SOA vendor overall", "BEA Systems (AquaLogic): 57% primary SOA vendor; 14% ESB vendor installed", N, "Figure 7: top choice as primary SOA vendor"),
  "011": ("IBM WebSphere: 37% primary ESB vendor for BIC; 22% primary SOA vendor overall", "IBM WebSphere: 37% primary SOA vendor; 22% ESB vendor installed", N, "Figure 7: second as primary SOA vendor; highest ESB installed"),
  "022": ("3/5 (61% BIC, 36% all) creating composite applications supporting web services", "3/5 (61% all, 36% BIC) creating composite applications supporting web services", N, N),
  "032": ("64% BIC and 27% overall considered BPM/BPI alongside ESB in selection", "64% overall and 27% BIC considered BPM/BPI alongside ESB in selection", N, N)},
 IBM: {"002": ("$2", "$2,000 (often exceeds)", N, N), "003": ("$4", "$4,000-$15,000", N, N)},
 "erppsp~1-31f088": {"011": ("2", "over 2,000", N, N)},
 "sequent-s-numa-q-2000-solutions-77a77c": {"003": ("Simulation of up to 10", "Simulation of up to 10,000 user login sessions at 35% CPU utilization", N, N)},
 "1993-hercules-sap-28344a": {"010": ("Production yields mostly 133-200 MHz; unable to produce 200 MHz in quantities; first-generation chip with no proven next-gen", "Production yields mostly 133-150 MHz; unable to produce 200 MHz in quantities; first-generation chip with no proven next-gen", N, N)},
 "hp-smart-contact-b3c359": {"005": ("HP's CCM is the most important element; partner software integrated around HP's proprietary middleware layer", "Aberdeen calls HP's ability to bring a complete solution, acting as umbrella integrator of partner software, the most important element; CCM is HP's own middleware within it", N, "Aberdeen puts HP's integrator role, not CCM, first")},
 "ncr-system-3000-model-3550-brochure-1992-b15aed": {"001": ("200 MB/sec aggregate bandwidth at 25 MHz", "200 MB/sec peak per bus, 400 MB/sec total for two 64-bit buses at 25 MHz", N, N)},
 "intel-infiband-wp--edit-psk-5-22f-a2c551": {"003": ("532 MB/second (parallel PCI)", "500 MB/second, shared by all devices", N, "The paper gives PCI bus bandwidth as 500MB/s."),
  "012": ("IBA will replace PCI-X as next-generation I/O interconnect", "IBA is not intended to replace PCI for board-level components; it will coexist with PCI and extend server I/O, first in 2002 through adapters in PCI slots", N, "The paper says InfiniBand will coexist with PCI; it names 3GIO as the touted PCI replacement.")},
 "technology-news-chips-amd-s-semprons-spa-21b184": {"003": ("Insight 64 analyst Dean McCarron frames AMD's split-branding strategy as clearly separating the mainstream segment where people are willing to pay more from the low-cost market where products are purchased on price.", "Mercury Research president Dean McCarron frames AMD's split-branding strategy as clearly separating the mainstream segment where people are willing to pay more from the low-cost market where products are purchased on price.", N, N)},
 "conflicting-trends-computational-chemistry-fe5c31": {"027": ("August 1988 IBM began installing vector facilities adding Mflops to top-of-the-line 3090 mainframes", "In August 1988 IBM's installed base of 3090 Vector Facilities passed Cray Research in both units installed and number of customers", N, N)},
 "adl-ase-asep-two-way-power-communications-1979-b8c001": {"003": ("Florida Power Corp piloted dynamic rate system charging customers peak rates only when peak levels actually reached, polling meters as often as every 30 minutes", "Florida Power Corp will soon begin testing a dynamic rate system charging customers peak rates only when peak levels actually reached, polling meters as often as every 30 minutes", N, N)},
 "aberdeen-training-book-day-3-03cfc1": {"026": ("Typically 4-8 pages; executive summary 1 page", "6-8 pages, approximately 2,500-3,000 words", N, N)},
 "aberdeen-1996-omnibox-interactive-broadcasting-network": {"005": ("$300 retail PC add-in board (1998 estimate)", "$300 retail CD-ROM recorder (1998 estimate)", "CD-ROM recorder retail price", "One of two key enablers Aberdeen names for the network")},
 "safeway-damages-report-draft-b502f4": {"003": ("40-node Teradata system; grown from original 28 nodes (1997) to 34 (2000) to 40 (2002)", "40-node Teradata system by February 2002; original 28 nodes bought January 2000, 6 added July 2001, 4 more bought October 2001", N, N)},
 "2001-ca-s-etrust-directory-a-cornerstone-of-e-business--194413": {"007": ("CA is staking its claim as the dominant enterprise-class, one-stop security supplier", "CA is staking its claim as one of the only suppliers that can realistically be considered a trusted, one-stop, enterprise-class supplier of security solutions", "CA as one-stop enterprise security supplier", "Aberdeen's assessment of CA's position; the source does not predict dominance")},
 "1997-datafocus'-nutcracker--enterprise-c-bfc11e": {"004": ("less_than_1_day", N, "typical_port_time_unix_app", N)},
 "aberdeen-1996-advanced-planning-engines-white-paper": {"023": ("build_to_order_not_stock", N, "key_success_factor_3", N), "024": ("reduced_wip_inventory", N, "key_success_factor_7", N)},
 I: {"019": ("MSD was IE's core distribution system — RPG-based on AS/400; functional but aging and difficult to extend", "MSD was IE's order management system on the HP 3000, a highly modified and largely undocumented version of an MTI package, in a poor state of construction and disrepair", N, N),
  "020": ("MSD upgrade (Issue 1) was a reasonable interim step — keeping legacy operational while building new system was standard practice", "Upgrading MSD (Issue 1) was not the right course: building a new system on so poor a foundation was an enormous business risk, and Option 2, the interim CDF/1 and CDF/2 systems, was the right option to pursue", N, "Kastner defended Andersen's advice against upgrading MSD"),
  "043": ("McKinsey had advised IE on strategic options — the consulting engagement preceded and informed the Andersen IT engagement", "McKinsey's late-1996 report, commissioned by IE, saw the PC channel dividing in two, with no role for the hybrid company IE was trying to build in 1995", N, "The McKinsey report came after Andersen's 1994-95 work, not before it"),
  "044": ("Aberdeen's assessment drew on proprietary research including QA benchmarks across 7 major SI firms and extensive PC distribution industry analysis", "Aberdeen's assessment drew on proprietary research including QA benchmarks across 8 major SI firms and extensive PC distribution industry analysis", N, N)},
 A: {k: (o, n, N, "Two source rows carry the wrong year (2003-12-22 is 2002-12-22; 2002-01-05 is 2003-01-05); recomputed in date order.") for k, o, n in [
  ("007", "$600 on 2002-01-05 → $600 on 2003-12-22 (delta $+0)", "$700 on 2002-07-07 → $600 on 2003-03-23 (delta $-100)"), ("008", "$750 on 2002-01-05 → $900 on 2003-12-22 (delta $+150)", "$1200 on 2002-07-07 → $600 on 2003-04-06 (delta $-600)"),
  ("010", "$900 on 2002-01-05 → $750 on 2003-12-22 (delta $-150)", "$1200 on 2002-08-25 → $600 on 2003-04-06 (delta $-600)"), ("011", "$1050 on 2002-01-05 → $750 on 2003-04-06 (delta $-300)", "$1050 on 2002-10-28 → $750 on 2003-04-06 (delta $-300)"),
  ("012", "$1600 on 2002-12-29 → $900 on 2003-12-22 (delta $-700)", "$900 on 2002-12-22 → $900 on 2003-04-06 (delta $+0)")]},
}
UNPROVEN = {"cab199-1-2-0cb163": {"051": "the slide's table has no IBM/DB2 column", "056": "the slide's table has no IBM/DB2 column"},
 "aberdeen-1996-digital-leading-nt-across-enterprise-charge": {"029": "not in this source, which says 1,400+; figures are from the Digital Personal Workstation study"}}
def main():
    p = argparse.ArgumentParser(); p.add_argument("--commit", action="store_true"); a = p.parse_args(); R = c.R; new = {}; want = {(s, k) for d in (FIX, UNPROVEN) for s, v in d.items() for k in v}
    for f in [R / "_master_observations.csv"] + sorted(x for x in R.rglob("data/observations.csv") if x.parent.parent.name in FIX or x.parent.parent.name in UNPROVEN):
        rows, fmt, rt = table(f.read_bytes()); h = rows[0]; o, s, v, nt, mn, cf = map(h.index, ("obs_id", "study_id", "metric_value", "notes", "metric_name", "confidence")); hit = set(); first = f.parent == R; bad = 0
        if not rt: sys.exit(f"ERROR: writing {f} would reformat other rows; nothing written")
        for r in rows[1:]:
            if not r: continue
            k = r[o][-3:]
            if k in FIX.get(r[s], {}):
                old, nv, nm, note = FIX[r[s]][k]
                if r[v] != old:
                    if first: sys.exit(f"ERROR: {r[o]} is {r[v]!r}, expected {old!r}")
                    print("   differs in study folder:", r[o], repr(r[v][:80])); bad += 1; continue
                was = "; ".join(x for x in (f"value was '{old}'" if nv is not None else "", f"metric was '{r[mn]}'" if nm else "", "note was wrong" if nv is None and not nm else "") if x)
                r[nt] = f"{(note if note is not None else r[nt]).strip()} [corrected {DAY} from the source: {was}]".strip(); r[v] = nv if nv is not None else r[v]; r[mn] = nm or r[mn]; hit.add((r[s], k))
            elif k in UNPROVEN.get(r[s], {}):
                r[nt] = f"{r[nt]} [unproven {DAY}: {UNPROVEN[r[s]][k]}; confidence was '{r[cf]}']".strip(); r[cf] = "unproven"; hit.add((r[s], k))
        print(f"{f.relative_to(R)}: rows {len(rows) - 1} -> {len(rows) - 1}, changed {len(hit)}"); new[f] = out(rows, fmt)
        if first and hit != want: sys.exit(f"ERROR: not found in master: {sorted(want - hit)}")
    sc = [r for r in c.rows(R / "_master_prescience_scores.csv") if (r["study_id"], r["obs_id"][-3:]) in want and r["prescience_score"] not in ("-1", "0", "-1.0", "0.0")]
    print("changed records with a live long-range score:", len(sc)); [print("   ", r["obs_id"], r["prescience_score"]) for r in sc]
    if not a.commit: print("DRY-RUN"); return
    b = R.parent / "Perplexity_Only/backups" / f"source_corrections_v1_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    for f, d in new.items(): q = b / f.relative_to(R); q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, q); f.write_bytes(d)
    print("COMMITTED; backups", b)
if __name__ == "__main__": main()
