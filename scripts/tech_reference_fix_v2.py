#!/usr/local/bin/python3
# v2 (2027-01-01, by Claude, archive handoff): backups go to Claude-Only instead of Perplexity_Only. It skips the Claude-Only folder too. Replaces tech_reference_fix_v1.py, which is kept unchanged.
"""tech_reference_fix_v2.py - step 1 of the masters reference check: technology links.

1. Resets master technology records whose fields describe a different subject from their
   own id (placeholder ids from old ingests were merged across studies).
2. Compares each observation's technology with the same observation in its study file and
   re-links the ones that name a different technology, including ids missing from the master.
3. Fixes the last company links found the same way.

It stops if it meets a mismatch that is not in the reviewed map below. Running it twice is
safe: a corrected link no longer mismatches. Dry-run by default; --commit backs up, writes.
Study packages are not changed.
"""
import argparse, collections, csv, datetime as dt, os, re, shutil, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from hp_entity_merge_v1 import load, dump, ENT, JOIN, OBS, LINKS
from audit_reference_truth_v1 import rd, same, flat
TECH, TJOIN, TKNOWN = "_master_technologies.csv", "_master_tech_studies.csv", "_known_technologies.csv"

# id -> name, category, vendor for records that described something else
RESET = {
    "ca-ingres": ("CA-Ingres", "rdbms", "Computer Associates"),
    "cognos-impromptu": ("Cognos Impromptu", "query-and-reporting", "Cognos Corp."),
    "db2": ("IBM DB2", "rdbms", "IBM"),
    "digital-unix-tru64": ("Digital UNIX / Tru64 UNIX", "operating-system", "Digital Equipment Corporation"),
    "groupware": ("Groupware / Workgroup Collaboration", "enterprise-collaboration", "Lotus, Microsoft"),
    "hp-3000": ("HP 3000 (MPE)", "midrange-system", "Hewlett-Packard"),
    "lotus-approach": ("Lotus Approach", "personal-database", "Lotus Development"),
    "macintosh-os": ("Macintosh OS (Classic Mac OS)", "operating-system", "Apple Computer"),
    "massively-parallel-processing": ("Massively Parallel Processing (MPP)", "computer-architecture", "Multiple"),
    "metadata-management": ("Metadata Management", "data-management", "Multiple"),
    "microsoft-access": ("Microsoft Access", "personal-database", "Microsoft"),
    "motif-x-window-gui": ("Motif / X Window GUI", "user-interface", "Open Software Foundation"),
    "openvms": ("OpenVMS", "operating-system", "Digital Equipment Corporation / VSI"),
    "predictive-analytics": ("Predictive Analytics", "analytics", "Multiple"),
    "unix-servers": ("Unix Servers", "server-hardware", "Multiple"),
    "webex-support-center": ("WebEx Support Center", "web-conferencing", "WebEx Communications"),
    "windows-3-1": ("Windows 3.1", "operating-system", "Microsoft Corporation"),
    "windows-95": ("Windows 95", "operating-system", "Microsoft Corporation"),
}
NOTE = "Record reset 2026-12-23: its fields had described a different technology."
# name in the study file -> master id. "+id" = create it.
TARGET = {
    "10 Mbps Ethernet": "ethernet-10mbps", "150 MHz processor": "+processor-150mhz", "486 processor": "intel-486",
    "ACDSee": "+acdsee", "ALLBASE RDBMS": "hp-allbase-rdbms", "AS/400": "as400", "AS/400e Model S40": "as400e-series",
    "AlphaServer 8400 (TurboLaser)": "alphaserver", "AlphaStation 600 Series": "+alphastation-600",
    "Association Rules": "+association-rules", "Audio Conferencing": "+audio-conferencing",
    "Audio conferencing": "+audio-conferencing", "Brooktrout BOSTON": "+brooktrout-boston",
    "BusinessObjects": "business-objects-businessobjects", "CA OPENROAD": "ca-openroad",
    "CMG Short Message Service Center": "+cmg-short-message-service-center", "COM/ActiveX/DCOM": "activex-com-dcom",
    "CRT Monitor": "crt-monitor", "CT Media": "+ct-media", "Celeron": "intel-celeron", "DB2/400": "db2-400",
    "DEC LinkWorks": "digital-linkworks", "Data Center Consolidation": "server-consolidation",
    "Data Mining": "+data-mining", "Data Warehousing": "data-warehousing", "Data warehousing": "data-warehousing",
    "Decision Trees": "+decision-trees", "Dell Asset Recovery Services (ARS)": "dell-ars", "Dell Exchange": "dell-exchange",
    "Denormalization": "+denormalization", "Digital Unix (Tru64 UNIX)": "digital-unix-tru64",
    "Digital cameras (consumer)": "digital-camera", "Distributed Object Framework": "TECH-DOT-001",
    "E-Waste De-Manufacturing": "+e-waste-de-manufacturing", "ETI•EXTRACT Tool Suite": "+eti-extract",
    "ETL (Extract Transform Load)": "etl", "End-to-End High Availability": "+end-to-end-high-availability",
    "Enterprise Resource Planning (ERP)": "erp", "Enterprise Service Bus (ESB)": "enterprise-service-bus",
    "Fault Tolerance on NT": "+fault-tolerance-on-nt", "Five Nines (99.999%)": "+five-nines-availability",
    "Flash (Macromedia/Adobe)": "adobe-flash", "HP 3000": "hp-3000", "HP 9000 V2200": "t2-01",
    "HP C315 Digital Camera": "hp-c315-camera", "HP PA-8000 (PA-RISC)": "hp-pa8000", "HP-UX": "tech-hp-ux",
    "Hard Drive Data Overwriting": "+hard-drive-data-overwriting",
    "High Availability Observatory": "+hp-high-availability-observatory", "Holos (Holistic Systems)": "+holos",
    "IBM AIX": "ibm-aix", "IBM AS/400e": "as400e-series", "IBM ClinWare": "+ibm-clinware",
    "IBM DB2 Parallel Edition (PE)": "db2-parallel-edition", "IBM DB2 for MVS": "+ibm-db2-mvs",
    "IBM DB2/6000 (AIX)": "db2-6000", "IBM Health Data Network": "+ibm-health-data-network",
    "IBM Information Integration Family": "+ibm-information-integration-family", "IBM RS/6000 (PowerPC)": "rs6000",
    "IBM Visual Warehouse": "t5-02", "ISDN": "isdn", "IT Budget Process Tools": "+it-budget-process-tools",
    "Informix OnLine 7": "TECH-SGI-001", "Informix OnLine 8 (XPS)": "TECH-INF-XPS-001",
    "Intel Itanium 64-bit processor": "itanium", "Intel LaGrande Technology (LT)": "lagrange-technology",
    "Internet Commerce Workbench (ICW)": "+internet-commerce-workbench", "Internet Explorer 5.0": "ie-5",
    "Jasmine (CA)": "jasmine", "Java": "JAVA", "Java (JAVA)": "JAVA", "Java / JavaBeans": "JAVA",
    "Kenan Arbor/BP": "+kenan-arbor-bp", "LT Platform": "consumer-lt-platform", "LinkWorks WebWorker": "+linkworks-webworker",
    "Lotus Notes / Domino": "lotus-notes", "MC/ServiceGuard": "+hp-mc-serviceguard", "MPE/iX": "hp-mpe-ix",
    "Marathon Endurance": "marathon-endurance", "Metadata Management": "metadata-management", "MicroVAX": "microvax",
    "Microsoft BackOffice": "backoffice", "Microsoft BackOffice Server": "backoffice",
    "Microsoft Cluster Server (MSCS / Wolfpack)": "ms-cluster-server", "NC Card (Smart Card)": "nc-card",
    "NCI NC Software Suite": "+nci-nc-software-suite", "NUMA (Non-Uniform Memory Access)": "numa-architecture",
    "NetBEUI": "netbeui", "NetPC": "netpc", "Neural Networks": "+neural-networks", "NonStop VLDB": "+digital-nonstop-vldb",
    "NuTCRACKER": "+nutcracker", "OLTP": "oltp-systems", "Office 2000": "microsoft-office-2000",
    "Oracle RDBMS 7.3": "oracle-7", "Oracle8": "oracle8", "Outsourcing Management": "outsourcing-services",
    "PCS 1900 (Personal Communications Service)": "+pcs-1900", "PDA (personal digital assistant)": "pda",
    "POSIX": "posix-1003", "Pablo (Andyne Computing)": "+andyne-pablo", "Parallel-scalable RDBMS": "RDBMS-PARALLEL",
    "Partitioning": "+database-partitioning", "Pentium II 233 MHz": "intel-pentium-ii",
    "Pentium II 400 MHz": "intel-pentium-ii", "Pentium III": "intel-pentium-iii", "RFID": "rfid",
    "RISC/Unix Server": "tech-risc-unix", "Relational OLAP (ROLAP)": "rolap", "SCORM": "scorm",
    "SGI Origin2000": "TECH-SGI-002", "Server Clustering": "server-clustering",
    "Service-Oriented Architecture (SOA)": "service-oriented-architecture", "Sun UltraEnterprise 6000": "sun-ultrae6000",
    "Sun UltraSPARC": "+sun-ultrasparc", "Sun UltraSPARC Server CPU Family": "+sun-ultrasparc",
    "TAPI (Telephony API)": "microsoft-tapi", "TCP/IP": "tcpip", "TPC-A benchmark": "tpc-a", "TPC-B benchmark": "tpc-b",
    "TPC-C benchmark": "tpc-c-benchmark", "Tandem NonStop": "tandem-nonstop",
    "TruCluster (Memory Channel)": "trucluster-server", "Trusted Platform Module (TPM)": "tpm",
    "UCF (Universal Communications Format)": "ucf", "UNIX (generic)": "unix-os",
    "Unix Porting Toolkit": "+unix-porting-toolkit", "Unix RISC Workstation": "unix-workstation",
    "VAX (DEC VAX)": "vax", "VAX VMS (OpenVMS)": "openvms", "Video conferencing (room-based)": "video-conferencing",
    "Vienna IP Voice/Fax Gateway": "+vienna-ip-voice-fax-gateway", "VoIP (Voice over IP)": "voip",
    "WebEx Mediatone": "mediatone", "WebEx Training Center": "+webex-training-center",
    "Western Digital Caviar HDD": "western-digital-caviar-8gb", "Windows 95": "windows-95", "Windows NT": "windows-nt",
    "Windows NT 5.0": "windows-nt-5", "Windows NT Server": "windows-nt-server", "XML": "xml",
    "Year 2000 (Y2K) Conversion": "y2k-remediation",
    # filed under the old names of the reset records
    "ALR Revolution": "+alr-revolution", "Commercial Data Mining Platforms": "+commercial-data-mining-platforms",
    "Customer Behavior Analysis": "+customer-behavior-analysis", "DEC AlphaServer 8400 5/635": "alphaserver",
    "ERP (Enterprise Resource Planning)": "erp", "ERP (SAP/Oracle/PeopleSoft/Baan)": "erp",
    "IT Asset Lifecycle Management": "+it-asset-lifecycle-management",
    "Intel Trusted Execution Technology (TXT)": "txt-lagrande", "Internet serving / web hosting": "web-hosting",
    "Microsoft SQL Server 7": "microsoft-sql-server-7", "Sybase Navigation Server": "sybase-navigation-server",
}
# same thing under another name: leave alone
VARIANT = {("data-warehouse", "Data Warehousing"), ("data-warehouse", "Data warehousing"), ("wifi", "WiFi (generic)"),
           ("wifi", "WiFi (WiFi-x)"), ("ai-expert-systems", "Expert Systems"), ("assembler", "IBM Assembler"),
           ("api", "APIs / Microservices"), ("enterprise-software", "Enterprise Software")}
SKIP_STUDY = {"dct-access-pc-deals-2002-2003"}   # its study file is older than the master
# company links
ENTFIX = {
    ("1997-ibm’s-network-computing-solution----e74e8a", "ENT-S4-001"): "ibm",
    ("1997-ibm’s-nt-strategy-strat-pr-b93817", "ENT-S3-003"): "compaq",
    ("1997-ibm’s-nt-strategy-strat-pr-b93817", "dialogic-corporation"): "hewlett-packard",
    ('1997-dev-expanding-universes-for-busines-c42c71', 'ENT-BO-002'): "sap-ag",
    ('aberdeen-1995-sun-microsystems-computer-company', 'ENT-SAP'): "sap-ag",
}
# company ids that were put in the technology column
ENT_AS_TECH = {"aol", "dec", "informix-software", "aberdeen-group"}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--archive", default=str(Path.home() / "Archive/aberdeen-group-archive"))
    p.add_argument("--backups", default=str(Path.home() / "Archive/Claude-Only/backups"))
    p.add_argument("--commit", action="store_true")
    a = p.parse_args()
    csv.field_size_limit(10**9)
    arc = Path(a.archive).expanduser()
    data = {n: load(arc / n) for n in (TECH, TJOIN, TKNOWN, OBS, LINKS, JOIN)}
    ents = {r["entity_id"] for r in rd(arc / ENT)}
    before = {n: len(d[1]) for n, d in data.items()}
    print(f"Mode: {'COMMIT' if a.commit else 'DRY-RUN'}")

    th, trows, _ = data[TECH]
    ti = {c: i for i, c in enumerate(th)}
    tech = {r[0]: r for r in trows}
    kh, krows, _ = data[TKNOWN]
    ki = {c: i for i, c in enumerate(kh)}
    n = 0
    for i, (name, cat, vendor) in RESET.items():
        r = tech[i]
        if r[ti["tech_name"]] != name:
            print(f"Reset {i}: {r[ti['tech_name']]!r} -> {name!r}")
            r[ti["tech_name"]], r[ti["category"]], r[ti["vendor"]], r[ti["notes"]] = name, cat, vendor, NOTE
            r[ti["era"]] = r[ti["lifecycle_at_study"]] = r[ti["lifecycle_current"]] = ""
            for k in krows:
                if k[ki["tech_id"]] == i:
                    for c in th[1:]:
                        k[ki[c]] = r[ti[c]]
            n += 1
    print(f"Records reset: {n}")

    # study files
    oh, orows, _ = data[OBS]
    I = {c: i for i, c in enumerate(oh)}
    sids = {r[I["study_id"]] for r in orows}
    pobs, names, info = {}, collections.defaultdict(lambda: collections.defaultdict(set)), {}
    for root, dirs, files in os.walk(arc):
        if Path(root) == arc:
            dirs[:] = [d for d in dirs if d not in (".git", "reports", "Claude-Only", "Perplexity_Only", "Perplexity_Reference", "Pete_Only", "_skills")]
        if "observations.csv" in files and "technologies.csv" in files:
            po = rd(Path(root) / "observations.csv")
            for r in po:
                for c in ("obs_id", "legacy_obs_id"):
                    if r.get(c):
                        pobs[r.get("study_id"), r[c]] = r
            ts = rd(Path(root) / "technologies.csv")
            for s in {r.get("study_id") for r in po} & sids:
                for r in ts:
                    if r.get("tech_id") and r.get("tech_name"):
                        names[s][r["tech_id"]].add(r["tech_name"])
                        info.setdefault(r["tech_name"], (r.get("category", ""), r.get("vendor", "")))
    matched = {r[I["study_id"]] for r in orows
               if (r[I["study_id"]], r[I["obs_id"]]) in pobs or (r[I["study_id"]], r[I["legacy_obs_id"]] or "-") in pobs}
    new_ids = {v[1:]: k for k, v in reversed(list(TARGET.items())) if v[0] == "+"}
    bad = sorted({v for v in TARGET.values() if v[0] != "+" and v not in tech})
    if bad:
        sys.exit(f"ERROR: targets missing from master: {bad}; nothing written")
    clash = sorted(i for i in new_ids if i in tech and NOTE_NEW not in tech[i][ti["notes"]])
    if clash:
        sys.exit(f"ERROR: ids to create already exist: {clash}; nothing written")

    moved, tally, unmapped, untest = {}, collections.Counter(), collections.Counter(), collections.Counter()
    left = collections.defaultdict(set)
    etally = collections.Counter()
    for r in orows:
        s, t, o = r[I["study_id"]], r[I["tech_id"]], r[I["obs_id"]]
        k = (s, r[I["entity_id"]])
        if k in ENTFIX:
            etally[k] += 1
            moved.setdefault(o, {})["entity"] = (k[1], ENTFIX[k])
            r[I["entity_id"]] = ENTFIX[k]
        if t in ENT_AS_TECH and t not in tech:
            tgt = ""
            if not r[I["entity_id"]] and t in ents:
                r[I["entity_id"]] = t
            tally[t, "(company, not a technology)", tgt] += 1
            moved.setdefault(o, {})["tech"] = (t, tgt)
            r[I["tech_id"]] = tgt
        elif t and s not in SKIP_STUDY:
            po = pobs.get((s, o)) or pobs.get((s, r[I["legacy_obs_id"]] or "-"))
            ns = names[s].get(po.get("tech_id") or "-") if po else (names[s].get(t) if s not in matched else None)
            mn = tech[t][ti["tech_name"]] if t in tech else ""
            if not ns:
                if t in RESET or t not in tech:
                    untest[t] += 1
            elif not (mn and any(same(mn, x) for x in ns)) and not any((t, x) in VARIANT for x in ns):
                x = sorted(ns)
                hit = [TARGET[y] for y in x if y in TARGET]
                if len(x) > 1 or not hit:
                    unmapped[t, " / ".join(x), s] += 1
                else:
                    tgt = hit[0].lstrip("+")
                    if tgt != t:
                        tally[t, x[0], tgt] += 1
                        moved.setdefault(o, {})["tech"] = (t, tgt)
                        r[I["tech_id"]] = tgt
                    elif t not in tech:
                        tally[t, x[0], t + " (record created)"] += 1
        left[s].add(r[I["tech_id"]])
    for (t, x, g), c in sorted(tally.items(), key=lambda z: (-z[1], z[0])):
        print(f"  {c:>3} {t} -> {g or '(none)'}   [{x}]")
    if unmapped:
        print("UNMAPPED:")
        for k, c in unmapped.most_common():
            print("  ", c, *k, sep=" | ")
        sys.exit("ERROR: unreviewed mismatches; nothing written")
    print(f"Technology links corrected: {sum(tally.values())} observations")
    print(f"Company links corrected: {sum(etally.values())} observations")
    if untest:
        print(f"Could not be tested (no study file entry): {dict(untest)}")

    used = {g.split(" ")[0] for (_, _, g) in tally if g}
    made = 0
    for i, name in sorted(new_ids.items()):
        if i in used and i not in tech:
            c, v = info.get(name, ("", ""))
            row = {"tech_id": i, "tech_name": name, "category": c, "vendor": v, "notes": NOTE_NEW}
            trows.append([row.get(x, "") for x in th])
            tech[i] = trows[-1]
            if not any(k[ki["tech_id"]] == i for k in krows):
                krows.append([row.get(x, "") for x in kh])
            made += 1
    print(f"Technology records created: {made}")

    lh, lrows, _ = data[LINKS]
    n = 0
    for x in ("prediction", "outcome"):
        oi = lh.index(f"{x}_obs_id")
        for r in lrows:
            for kind, (old, new) in moved.get(r[oi], {}).items():
                c = lh.index(f"{x}_{kind}_id")
                if r[c] == old:
                    r[c] = new
                    n += 1
    print(f"Prediction-outcome link cells updated: {n}")

    def rejoin(fn, col, pairs_moved, still):
        h, rows, _ = data[fn]
        ci, si = h.index(col), h.index("study_id")
        drop = {(s, old) for s, old, _ in pairs_moved if old not in still[s]}
        keep = [r for r in rows if (r[si], r[ci]) not in drop]
        have = {(r[si], r[ci]) for r in keep}
        add = sorted({(s, new) for s, _, new in pairs_moved if new} - have)
        for s, new in add:
            r = [""] * len(h)
            r[si], r[ci] = s, new
            keep.append(r)
        print(f"{fn}: {len(rows) + len(add) - len(keep)} wrong links removed, {len(add)} right links added")
        rows[:] = keep
    so = {r[I["obs_id"]]: r[I["study_id"]] for r in orows if r[I["obs_id"]] in moved}
    rejoin(TJOIN, "tech_id", {(so[o], *m["tech"]) for o, m in moved.items() if "tech" in m}, left)
    eleft = collections.defaultdict(set)
    for r in orows:
        eleft[r[I["study_id"]]].add(r[I["entity_id"]])
    rejoin(JOIN, "entity_id", {(so[o], *m["entity"]) for o, m in moved.items() if "entity" in m}, eleft)

    print("Rows before -> after: " + "; ".join(f"{n} {before[n]:,} -> {len(d[1]):,}" for n, d in data.items()))
    if not a.commit:
        print("DRY-RUN - no files written.")
        return
    b = Path(a.backups).expanduser()
    b.mkdir(parents=True, exist_ok=True)
    stamp = f"{dt.datetime.now(dt.timezone.utc):%Y%m%dT%H%M%SZ}"
    wrote = 0
    for name, d in data.items():
        out, dst = dump(*d), arc / name
        if out == dst.read_bytes():
            continue
        shutil.copy2(dst, b / f"{name}.bak_tech_reference_v1_{stamp}")
        t = arc / f"{name}.tmp_tech_reference_v1"
        t.write_bytes(out)
        shutil.copymode(dst, t)
        os.replace(t, dst)
        wrote += 1
        print(f"Wrote {name}")
    print(f"Backups: {b}/*.bak_tech_reference_v1_{stamp}" if wrote else "Already applied; nothing written.")


NOTE_NEW = "Added 2026-12-23 when misfiled observations were moved here."

if __name__ == "__main__":
    main()
