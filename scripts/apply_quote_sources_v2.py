#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. Replaces apply_quote_sources_v1.py, which is kept unchanged.
"""apply_quote_sources_v2.py - fill or correct publication, headline and date in _master_quotations_prescience.csv from the original
articles Pete saved as Safari web archives (/Volumes/Misc/PSK content/Quotes). Each quotation was matched word for word to its article.
Only those three columns change; the quoted words, scores, rows and columns do not. Dry-run by default; --commit backs up first.
"""
import argparse, csv, datetime as dt, io, shutil, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; F = R / "_master_quotations_prescience.csv"
EC, MW, CRN = "E-Commerce Times", "MarketWatch", "CRN"
SRC = {
 "1101": ("Edupage", "2002-12-04", "IDC Study Says Windows Could Be Cheaper than Linux"),
 "1102": ("Wired News", "2004-06-14", "Apple Makes Its Case for Security"),
 "1103": ("PC Advisor", "2002-10-29", "3GHz P4 launch date set for 14 November"),
 "1104 1105": ("The New York Times", "2006-03-04", "A Growing Anger Over Unpaid Rebates"),
 "1106": ("ComputerWeekly.com", "2002-11-07", "AMD expected to announce job cuts"),
 "1108": ("CNN/Money", "2003-11-17", "Apple faces the music"),
 "1109": (MW, "2003-04-26", "Apple to answer rumors with facts"),
 "1110": (MW, "2004-01-06", "Apple unveils smaller personal music player"),
 "1111": (EC, "2003-08-18", "Apple's Power Mac G5 Hits the Street"),
 "1113 1114": ("Electronic News", "2003-11-14", "Australia Ponders the Future of WiFi and 3G"),
 "1116": ("Computerworld", "2002-11-18", "Blade Servers: Wait 'Til Next Year"),
 "1117": ("PR Newswire", "", "Blyth Software Announces Strategic Partnership with Informix Software"),
 "1119": (CRN, "1999-04-23", "CA Division Eyes Business-Process Management"),
 "1120": ("eWEEK", "2001-09-03", "CA Team Victorious"),
 "1124": ("The New York Times", "2003-04-17", "Customers Tire of Excuses for Rebates That Never Arrive"),
 "1127 1128": (MW, "2003-08-15", "Dell gets a lift following growth report"),
 "1129": ("Multichannel Merchant", "2003-12-01", "Dell Mixes Business with Pleasure"),
 "1130": ("Austin Business Journal", "2004-04-09", "Dell seeks more money from computer castoffs"),
 "1131 1132": (MW, "2003-08-14", "Dell's second-quarter profit rises 24%"),
 "1133 1134": (EC, "2004-05-24", "Cisco Readies Huge Fast Router"),
 "1135": (EC, "2004-05-13", "US Aims for Fastest Supercomputer Title"),
 "1136 1137 1138": (EC, "2004-06-08", "Microsoft Vows To Appeal EU Ruling"),
 "1140 1141": (EC, "2002-05-16", "Microsoft Judge Stakes Out Scope of Settlement"),
 "1145": (EC, "2003-04-10", "What Windows Server 2003 Will Mean for IT"),
 "1146": (EC, "2004-01-29", "New IE Flaw Piles on Pressure for Microsoft Patch"),
 "1147": ("CRM Buyer", "2002-07-30", "Does Dell's Build-to-Order Model Still Work?"),
 "1148 1149": (EC, "2001-11-19", "E-Commerce Getting Ready for a Lean, Mean 2002"),
 "1150": (EC, "2002-09-30", "How Future Computers Will Change E-Commerce"),
 "1151": (EC, "2002-06-25", "Microsoft Passport: Like It or Not?"),
 "1152": (EC, "2003-06-13", "The Fine Print of IT Rebates"),
 "1153 1154": (EC, "2002-10-03", "The Future Microchip Marketplace"),
 "1155": (EC, "2002-11-20", "Will Microsoft Play Nice Now?"),
 "1156": (EC, "2004-06-21", "IBM Dominates Supercomputer List"),
 "1157": ("Telephony", "2001-09-24", "Early hopes quickly dashed"),
 "1158": (EC, "2002-06-20", "Microsoft Says No to Compromise"),
 "1159 1160": ("CDW.com", "2004-06", "Editorials: Hardware (64-bit computing article)"),
 "1161": ("PR Newswire", "2004-01-30", "Gateway Debuts Industry's Only Wireless Connected DVD With Media Center Support"),
 "1162": (MW, "2004-01-30", "Gateway gains 15% on $235 million eMachines deal"),
 "1163": (MW, "2003-08-28", "Gateway gets in the digital camera picture"),
 "1164 1165": (MW, "2004-06-28", "Gateway refines target with new PCs"),
 "1166 1167": ("The Washington Post", "2004-04-25", "Here, There, WiFi Anywhere"),
 "1170 1171": (CRN, "2003-02-26", "HP Shares Sink On Revenue Shortfall, Cautious Outlook"),
 "1172": ("Advisor.com", "2002-12-19", "IBM and Linux: A Murky Future Ahead?"),
 "1173": (MW, "2003-07-16", "IBM reports earnings, sales boost"),
 "1174": ("AMD.com", "", "Industry Analyst Visionaries"),
 "1175": ("PC World", "2002-10-28", "Intel Pushes Pentium 4 Past 3 GHz"),
 "1176 1178": ("NewsFactor", "2008-09-23", "Intel Targets SMBs With Revamped vPro"),
 "1179": ("ZDNet UK", "2002-03-27", "Intel, Aberdeen attack AMD speed ratings"),
}
def main():
    p = argparse.ArgumentParser(); p.add_argument("--commit", action="store_true"); a = p.parse_args()
    raw = F.read_bytes(); nl = "\r\n" if b"\r\n" in raw[:3000] else "\n"; rd = csv.DictReader(io.StringIO(raw.decode("utf-8"), newline="")); H = rd.fieldnames; rows = list(rd)
    def dump():
        o = io.StringIO(newline=""); w = csv.DictWriter(o, H, quoting=csv.QUOTE_ALL, lineterminator=nl); w.writeheader(); w.writerows(rows); return o.getvalue().encode("utf-8")
    print("rewrite with no edits is byte-identical:", dump() == raw)
    by = {r["row_id"]: r for r in rows}; n = 0
    for ids, (pub, date, head) in SRC.items():
        for i in ids.split():
            r = by.get(i) or sys.exit(f"row {i} missing"); old = (r["publication"], r["date"], r["headline"])
            r["publication"], r["headline"] = pub, head; r["date"] = date or r["date"]
            if old != (r["publication"], r["date"], r["headline"]): n += 1; print(i, old[0] or "(blank)", old[1] or "(no date)", "->", pub, r["date"] or "(no date)", "|", head)
    print("rows", len(rows), "->", len(rows), "| rows changed", n)
    if not a.commit: print("DRY-RUN"); return
    b = R.parent / "Claude-Only/backups" / f"quote_sources_v2_{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"; b.mkdir(parents=True); shutil.copy2(F, b / F.name); F.write_bytes(dump()); print("COMMITTED; backup", b)
if __name__ == "__main__": main()
