#!/usr/bin/env python3
# v8 (2027-01-01, by Claude, archive handoff): uses generate_archive_stats_v6 and shows the Claude-Only report folder; the checks are the same. Replaces audit_master_integrity_v7.py, which is kept unchanged.
"""
audit_master_integrity_v8.py — READ-ONLY integrity audit of the Kastner Aberdeen
(v7, 2027-01-01: imports generate_archive_stats_v5. The checks are identical to v6.)
(v6, 2026-12-28: half-point scores such as 3.5 are allowed (median of three scorers), and G1 needs
3 usable scores for studies rated by the evidence rule, 5 for all others. Otherwise identical to v5.)
(v5, 2026-12-25: imports generate_archive_stats_v3 so G7 checks the Rule A v4 counts, and
 G1 recomputes with Rule A v4: -1 and 0 left out, at least 5 usable scores, high >= 4.2,
 medium >= 3.0. Otherwise identical to v4.)
Archive master + cache CSVs (repo root of shorttack/aberdeen-group-archive).

What it checks (no LLM, deterministic):
  A. File format    — UTF-8, BOM, NUL bytes, CRLF, header uniqueness, row width,
                      QUOTE_ALL conformance (§16.5), blank rows.
  B. Primary keys   — unique, non-empty keys in every master; duplicate pairs in
                      the junction tables.
  C. Referential    — every foreign key resolves (obs→study/entity/tech, scores→obs,
                      SH→obs, junctions, prediction↔outcome links, rebuttals,
                      entity successor), and study_id agrees across obs/score rows.
  D. Coverage       — studies with no observations, orphan entities/techs, obs whose
                      entity/tech is missing from the study junction.
  E. Domains        — enums, score ranges, year_observed format/range, ISO dates.
  F. Markers        — [REVIEW], [DEFERRED], placeholder, nan/None/NULL strings,
                      leading/trailing whitespace.
  G. Cross-file     — Rule A recompute vs authored `prescience` (Path B rebuttals
                      excepted), _known_* caches vs masters, _collection_stats vs
                      live counts, and the published counts in ARCHIVE_STATS.md/.json
                      vs the masters (G7, an ERROR).
  H. Near-dupes     — entity/tech names that collide after normalisation.

Writes nothing except the report directory given by --out (default: prints only).
It never modifies a master.

Usage (Mac):
  cd ~/Desktop/Archive/aberdeen-group-archive
  /usr/local/bin/python3 scripts/audit_master_integrity_v8.py \
      --archive . --out ../Claude-Only/audits/master_integrity_$(date -u +%Y%m%dT%H%M%SZ)

Exit code (no --baseline): 0 = no ERROR findings, 1 = at least one ERROR finding.
Exit code (--baseline FILE): 0 = no regression, 1 = regression. A regression is any
ERROR/WARN check whose count rose above the baseline, any new ERROR/WARN check, or a
master row count that fell. Use --write-baseline FILE to (re)freeze the current state
after Pete approves it. v3 (2026-12-20) adds the baseline gate for CI.
"""
import argparse, csv, collections, datetime, json, re, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True
import generate_archive_stats_v6 as stats

csv.field_size_limit(sys.maxsize)
VERSION = "audit_master_integrity_v8"

FILES = [
    "_master_studies.csv", "_master_observations.csv", "_master_entities.csv",
    "_master_technologies.csv", "_master_codes.csv", "_master_entity_studies.csv",
    "_master_tech_studies.csv", "_master_prescience_scores.csv",
    "_master_prescience_short_horizon.csv", "_master_quotations_prescience.csv",
    "_master_player_rebuttals.csv", "_master_entity_field_conflicts.csv",
    "_prediction_outcome_links.csv", "_known_entities.csv",
    "_known_technologies.csv", "_collection_stats.csv",
]

STUDY_ENUM = {"high", "medium", "low", "not-applicable"}
SH_STUDY_ENUM = STUDY_ENUM | {""}
OBS_CONF = {"high", "medium", "low", "verified", "partially-verified", "refuted", "unproven"}
ROW_CLASS = {"scored", "prefiltered", "preseed_skip", "prefilter_skip", "parse_fail"}
MARKER_RE = re.compile(r"\[(REVIEW|DEFERRED|TODO|TBD|FIXME)\]", re.I)
NULLISH = {"nan", "none", "null", "n/a", "#n/a", "undefined"}
ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
YEAR4 = re.compile(r"^(1[89]\d\d|20\d\d)$")


class Findings:
    def __init__(self):
        self.rows = []          # detail rows
        self.summary = collections.OrderedDict()  # check_id -> dict

    def add(self, check_id, severity, file, title, details=None, sample_limit=25):
        details = details or []
        self.summary[check_id] = dict(check_id=check_id, severity=severity, file=file,
                                      title=title, count=len(details) if details else 0)
        for d in details[:max(sample_limit, 0) or len(details)]:
            self.rows.append(dict(check_id=check_id, severity=severity, file=file,
                                  key=str(d[0]) if isinstance(d, tuple) else str(d),
                                  detail=str(d[1]) if isinstance(d, tuple) and len(d) > 1 else ""))

    def count(self, check_id, severity, file, title, n, details=None):
        self.add(check_id, severity, file, title, details)
        self.summary[check_id]["count"] = n


def read_raw(path):
    return path.read_bytes()


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        r = csv.reader(fh)
        header = next(r)
        rows = [row for row in r]
    return header, rows


def dicts(header, rows):
    return [dict(zip(header, row)) for row in rows]


def split_ids(v):
    v = (v or "").strip()
    if not v:
        return []
    return [p.strip() for p in re.split(r"[;|]", v) if p.strip()]


def norm_name(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(inc|corp|corporation|co|ltd|llc|plc|company|the|group)\b", " ", s)
    return re.sub(r"[^a-z0-9]+", "", s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--archive", default=".", help="repo root holding the _master_*.csv files")
    ap.add_argument("--out", default=None, help="report directory (created). Omit = print only")
    ap.add_argument("--samples", type=int, default=25, help="detail rows kept per check")
    ap.add_argument("--baseline", default=None, help="JSON baseline; exit 1 only on regression")
    ap.add_argument("--write-baseline", default=None, help="write current counts as a baseline JSON")
    a = ap.parse_args()
    root = Path(a.archive).expanduser().resolve()
    F = Findings()
    S_LIMIT = a.samples

    # ---------------- A. file format ----------------
    data = {}
    line_style = {}
    for fn in FILES:
        p = root / fn
        if not p.exists():
            F.add(f"A0:{fn}", "ERROR", fn, "expected file is missing", [(fn, "missing")])
            continue
        raw = read_raw(p)
        issues = []
        if raw.startswith(b"\xef\xbb\xbf"):
            issues.append(("BOM", "file starts with UTF-8 BOM"))
        if b"\x00" in raw:
            issues.append(("NUL", "%d NUL bytes" % raw.count(b"\x00")))
        try:
            raw.decode("utf-8")
        except UnicodeDecodeError as e:
            issues.append(("encoding", str(e)[:120]))
        if issues:
            F.add(f"A1:{fn}", "WARN", fn, "encoding / line-ending issues", issues, S_LIMIT)
        header, rows = load(p)
        data[fn] = (header, rows)
        line_style[fn] = "CRLF" if raw.count(b"\r\n") >= len(rows) else "LF"
        dup_h = [h for h, c in collections.Counter(header).items() if c > 1]
        if dup_h:
            F.add(f"A2:{fn}", "ERROR", fn, "duplicate header names", [(h, "") for h in dup_h])
        bad_w = [(i + 2, f"{len(r)} fields vs {len(header)}") for i, r in enumerate(rows) if len(r) != len(header)]
        if bad_w:
            F.add(f"A3:{fn}", "ERROR", fn, "rows with wrong field count", bad_w, S_LIMIT)
        blank = [(i + 2, "") for i, r in enumerate(rows) if not any(c.strip() for c in r)]
        if blank:
            F.add(f"A4:{fn}", "WARN", fn, "blank rows", blank, S_LIMIT)
        # QUOTE_ALL conformance: every physical line's first field starts with a quote
        text = raw.decode("utf-8", "replace").lstrip("\ufeff")
        first = text.split("\n", 1)[0]
        if not first.startswith('"'):
            F.add(f"A5:{fn}", "WARN", fn, "not written with csv.QUOTE_ALL (header unquoted)",
                  [(fn, first[:80])])
        # whitespace in key-ish cells
        ws = []
        for i, r in enumerate(rows):
            for h, c in zip(header, r):
                if c != c.strip() and (h.endswith("_id") or h in ("type", "prescience", "confidence")):
                    ws.append((f"row {i+2}", f"{h}={c!r}"))
        if ws:
            F.count(f"A6:{fn}", "WARN", fn, "leading/trailing whitespace in id/enum cells", len(ws), ws[:S_LIMIT])

    styles = collections.Counter(line_style.values())
    if len(styles) > 1:
        F.count("A7", "INFO", "(all)", "record terminators differ across files (csv.writer default CRLF vs LF)",
                len(line_style), [(k, v) for k, v in sorted(line_style.items())])

    def D(fn):
        h, r = data.get(fn, ([], []))
        return dicts(h, r)

    S = D("_master_studies.csv"); O = D("_master_observations.csv")
    E = D("_master_entities.csv"); T = D("_master_technologies.csv")
    CODES = D("_master_codes.csv"); ES = D("_master_entity_studies.csv")
    TS = D("_master_tech_studies.csv"); P = D("_master_prescience_scores.csv")
    SH = D("_master_prescience_short_horizon.csv"); Q = D("_master_quotations_prescience.csv")
    RB = D("_master_player_rebuttals.csv"); L = D("_prediction_outcome_links.csv")
    KE = D("_known_entities.csv"); KT = D("_known_technologies.csv")
    CS = D("_collection_stats.csv"); EFC = D("_master_entity_field_conflicts.csv")

    # ---------------- B. primary keys ----------------
    def pk(fn, rows, cols, sev="ERROR"):
        keys = [tuple(r[c] for c in cols) for r in rows]
        empty = [(i + 2, "|".join(k)) for i, k in enumerate(keys) if any(not x.strip() for x in k)]
        dups = [(("|".join(k)), f"{c} copies") for k, c in collections.Counter(keys).items() if c > 1]
        tag = "+".join(cols)
        if empty:
            F.add(f"B1:{fn}:{tag}", sev, fn, f"empty key ({tag})", empty, S_LIMIT)
        if dups:
            F.count(f"B2:{fn}:{tag}", sev, fn, f"duplicate key ({tag})", len(dups), dups[:S_LIMIT])

    pk("_master_studies.csv", S, ["study_id"])
    pk("_master_observations.csv", O, ["obs_id"])
    pk("_master_entities.csv", E, ["entity_id"])
    pk("_master_technologies.csv", T, ["tech_id"])
    pk("_master_codes.csv", CODES, ["code_id"])
    pk("_master_entity_studies.csv", ES, ["entity_id", "study_id"], "WARN")
    pk("_master_tech_studies.csv", TS, ["tech_id", "study_id"], "WARN")
    pk("_master_prescience_scores.csv", P, ["obs_id"])
    pk("_master_prescience_short_horizon.csv", SH, ["obs_id"])
    pk("_master_quotations_prescience.csv", Q, ["row_id"])
    pk("_master_player_rebuttals.csv", RB, ["study_id"])
    pk("_prediction_outcome_links.csv", L, ["prediction_obs_id", "outcome_obs_id"], "WARN")
    pk("_known_entities.csv", KE, ["entity_id"], "WARN")
    pk("_known_technologies.csv", KT, ["tech_id"], "WARN")

    # case-insensitive id collisions (e.g. Oracle vs oracle)
    for fn, rows, col in [("_master_entities.csv", E, "entity_id"), ("_master_technologies.csv", T, "tech_id"),
                          ("_master_studies.csv", S, "study_id")]:
        grp = collections.defaultdict(set)
        for r in rows:
            grp[r[col].strip().lower()].add(r[col])
        coll = [(k, " / ".join(sorted(v))) for k, v in grp.items() if len(v) > 1]
        if coll:
            F.add(f"B3:{fn}", "WARN", fn, f"{col} values differing only by case/space", coll, S_LIMIT)

    study_ids = {r["study_id"] for r in S}
    ent_ids = {r["entity_id"] for r in E}
    tech_ids = {r["tech_id"] for r in T}
    obs_by_id = {r["obs_id"]: r for r in O}
    code_ids = {r["code_id"] for r in CODES}

    # ---------------- C. referential integrity ----------------
    def fk(check, fn, rows, col, target, label, multi=False, sev="ERROR", rowkey=None):
        bad = []
        for i, r in enumerate(rows):
            vals = split_ids(r[col]) if multi else ([r[col].strip()] if r[col].strip() else [])
            for v in vals:
                if v not in target:
                    bad.append((r.get(rowkey, f"row {i+2}") if rowkey else f"row {i+2}", f"{col}={v}"))
        if bad:
            F.count(check, sev, fn, f"{col} not found in {label}", len(bad), bad[:S_LIMIT])

    fk("C1", "_master_observations.csv", O, "study_id", study_ids, "_master_studies", rowkey="obs_id")
    fk("C2", "_master_observations.csv", O, "entity_id", ent_ids, "_master_entities", True, rowkey="obs_id")
    fk("C3", "_master_observations.csv", O, "tech_id", tech_ids, "_master_technologies", True, rowkey="obs_id")
    fk("C4", "_master_entity_studies.csv", ES, "entity_id", ent_ids, "_master_entities")
    fk("C5", "_master_entity_studies.csv", ES, "study_id", study_ids, "_master_studies")
    fk("C6", "_master_tech_studies.csv", TS, "tech_id", tech_ids, "_master_technologies")
    fk("C7", "_master_tech_studies.csv", TS, "study_id", study_ids, "_master_studies")
    fk("C8", "_master_prescience_scores.csv", P, "obs_id", set(obs_by_id), "_master_observations", rowkey="obs_id")
    fk("C9", "_master_prescience_scores.csv", P, "study_id", study_ids, "_master_studies", rowkey="obs_id")
    fk("C10", "_master_prescience_short_horizon.csv", SH, "obs_id", set(obs_by_id), "_master_observations", rowkey="obs_id")
    fk("C11", "_master_prescience_short_horizon.csv", SH, "study_id", study_ids, "_master_studies", rowkey="obs_id")
    fk("C12", "_master_player_rebuttals.csv", RB, "study_id", study_ids, "_master_studies")
    legacy = {r["legacy_obs_id"]: r["obs_id"] for r in O if r.get("legacy_obs_id")}
    for col in ("prediction_obs_id", "outcome_obs_id"):
        miss = [r[col] for r in L if r[col] and r[col] not in obs_by_id]
        res = [(m, f"-> {legacy[m]}") for m in miss if m in legacy]
        dang = [(m, "no current or legacy match") for m in miss if m not in legacy]
        if res:
            F.count(f"C13a:{col}", "WARN", "_prediction_outcome_links.csv",
                    f"{col} uses a pre-normaliser legacy id (remappable via legacy_obs_id)", len(res), res[:S_LIMIT])
        if dang:
            F.count(f"C13b:{col}", "ERROR", "_prediction_outcome_links.csv",
                    f"{col} dangling: matches no current or legacy obs_id", len(dang), dang[:S_LIMIT])
    for col, tgt, lab in [("prediction_study_id", study_ids, "_master_studies"),
                          ("outcome_study_id", study_ids, "_master_studies")]:
        fk(f"C13:{col}", "_prediction_outcome_links.csv", L, col, tgt, lab)
    SENT = {"", "[deferred]", "unknown", "[none]", "n/a", "none", "na"}
    succ = collections.Counter(r["successor"].strip() for r in E if r["successor"].strip().lower() not in SENT and r["successor"].strip() not in ent_ids)
    sent = collections.Counter(r["successor"].strip() for r in E if r["successor"].strip().lower() in SENT - {""})
    F.count("C14", "INFO", "_master_entities.csv", "successor is free text, not an entity_id (cannot be joined)", sum(succ.values()),
            [(k, f"{v} rows") for k, v in succ.most_common(S_LIMIT)])
    F.count("C14b", "INFO", "_master_entities.csv", "successor sentinel spellings (normalisation candidates)", sum(sent.values()),
            [(k, f"{v} rows") for k, v in sent.most_common()])
    # methodology_code: may be comma lists; check against code table only if codes look like ids
    mc_bad = []
    for r in O:
        for v in [x.strip() for x in re.split(r"[,;|]", r["methodology_code"]) if x.strip()]:
            if v not in code_ids:
                mc_bad.append(v)
    if mc_bad:
        cnt = collections.Counter(mc_bad)
        F.count("C15", "INFO", "_master_observations.csv",
                "methodology_code values not present in _master_codes.code_id", sum(cnt.values()),
                [(k, f"{v} obs") for k, v in cnt.most_common(S_LIMIT)])

    # study_id agreement between score/SH rows and their observation
    for chk, fn, rows in [("C16", "_master_prescience_scores.csv", P), ("C17", "_master_prescience_short_horizon.csv", SH)]:
        mism = [(r["obs_id"], f"score study={r['study_id']} obs study={obs_by_id[r['obs_id']]['study_id']}")
                for r in rows if r["obs_id"] in obs_by_id and obs_by_id[r["obs_id"]]["study_id"] != r["study_id"]]
        if mism:
            F.count(chk, "ERROR", fn, "study_id disagrees with the observation's study_id", len(mism), mism[:S_LIMIT])
    # link rows: study/entity/tech/year consistent with referenced obs
    lm = []
    for r in L:
        for side in ("prediction", "outcome"):
            o = obs_by_id.get(r[f"{side}_obs_id"])
            if not o:
                continue
            for c in ("study_id", "entity_id", "tech_id"):
                if r[f"{side}_{c}"] and r[f"{side}_{c}"] != o[c]:
                    lm.append((r[side + "_obs_id"], "%s_%s=%s obs=%s" % (side, c, r[side + "_" + c], o[c])))
    if lm:
        F.count("C18", "WARN", "_prediction_outcome_links.csv",
                "link row fields disagree with the referenced observation (stale denormalised copy)", len(lm), lm[:S_LIMIT])
    # obs_id prefix should embed its study_id (normaliser convention) — report
    pref = [(r["obs_id"], r["study_id"]) for r in O if not r["obs_id"].startswith(r["study_id"])]
    if pref:
        F.count("C19", "WARN", "_master_observations.csv", "obs_id does not start with its study_id", len(pref), pref[:S_LIMIT])
    obsfmt = [(r["obs_id"], "") for r in O if not re.search(r"-OBS-\d{3,}$", r["obs_id"])]
    if obsfmt:
        F.count("C20", "WARN", "_master_observations.csv", "obs_id not in <study_id>-OBS-NNN form", len(obsfmt), obsfmt[:S_LIMIT])

    # ---------------- D. coverage ----------------
    obs_per_study = collections.Counter(r["study_id"] for r in O)
    zero = [(s["study_id"], s["type"]) for s in S if obs_per_study[s["study_id"]] == 0]
    if zero:
        F.count("D1", "INFO", "_master_studies.csv", "studies with zero observations", len(zero), zero[:S_LIMIT])
    linked_e = {r["entity_id"] for r in ES} | {v for r in O for v in split_ids(r["entity_id"])}
    linked_t = {r["tech_id"] for r in TS} | {v for r in O for v in split_ids(r["tech_id"])}
    oe = sorted(ent_ids - linked_e); ot = sorted(tech_ids - linked_t)
    if oe:
        F.count("D2", "INFO", "_master_entities.csv", "entities referenced by no study or observation", len(oe), [(x, "") for x in oe[:S_LIMIT]])
    if ot:
        F.count("D3", "INFO", "_master_technologies.csv", "technologies referenced by no study or observation", len(ot), [(x, "") for x in ot[:S_LIMIT]])
    es_pairs = {(r["entity_id"], r["study_id"]) for r in ES}
    ts_pairs = {(r["tech_id"], r["study_id"]) for r in TS}
    miss_e = sorted({(e, r["study_id"]) for r in O for e in split_ids(r["entity_id"]) if (e, r["study_id"]) not in es_pairs})
    miss_t = sorted({(t, r["study_id"]) for r in O for t in split_ids(r["tech_id"]) if (t, r["study_id"]) not in ts_pairs})
    if miss_e:
        F.count("D4", "WARN", "_master_entity_studies.csv", "entity used by an observation but no entity_studies row for that study", len(miss_e), miss_e[:S_LIMIT])
    if miss_t:
        F.count("D5", "WARN", "_master_tech_studies.csv", "tech used by an observation but no tech_studies row for that study", len(miss_t), miss_t[:S_LIMIT])
    # scored obs coverage
    scored = {r["obs_id"] for r in P}
    na_studies = {s["study_id"] for s in S if s["prescience"] == "not-applicable"}
    unscored = [(r["obs_id"], r["study_id"]) for r in O if r["obs_id"] not in scored and r["study_id"] not in na_studies]
    F.count("D6", "INFO", "_master_prescience_scores.csv", "observations with no long-horizon score row (excluding not-applicable studies)", len(unscored), unscored[:S_LIMIT])

    # ---------------- E. domains ----------------
    def enum(check, fn, rows, col, allowed, sev="WARN", key=None):
        bad = collections.Counter(r[col] for r in rows if r[col] not in allowed)
        if bad:
            F.count(check, sev, fn, f"{col} outside allowed set {sorted(allowed)}", sum(bad.values()),
                    [(k if k else "<empty>", f"{v} rows") for k, v in bad.most_common(S_LIMIT)])

    enum("E1", "_master_studies.csv", S, "prescience", STUDY_ENUM, "ERROR")
    enum("E2", "_master_studies.csv", S, "prescience_3y_enum", SH_STUDY_ENUM)
    enum("E3", "_master_studies.csv", S, "prescience_5y_enum", SH_STUDY_ENUM)
    enum("E4", "_master_studies.csv", S, "importance", {"high", "medium", "low"})
    enum("E5", "_master_studies.csv", S, "relevance", {"high", "medium", "low"})
    enum("E6", "_master_observations.csv", O, "confidence", OBS_CONF)
    enum("E7", "_master_prescience_scores.csv", P, "row_class", ROW_CLASS)
    enum("E8", "_master_prescience_scores.csv", P, "prescience_score", {"-1", "0", "1", "1.5", "2", "2.5", "3", "3.5", "4", "4.5", "5", ""}, "ERROR")
    enum("E9", "_master_prescience_short_horizon.csv", SH, "prescience_3y", {str(i) for i in range(-2, 6)} | {""}, "ERROR")
    enum("E10", "_master_prescience_short_horizon.csv", SH, "prescience_5y", {str(i) for i in range(-2, 6)} | {""}, "ERROR")
    # row_class vs score consistency
    rc = [(r["obs_id"], f"row_class={r['row_class']} score={r['prescience_score']!r} parse_ok={r['parse_ok']}")
          for r in P if (r["row_class"] == "scored" and r["prescience_score"] in ("", "-1"))
          or (r["row_class"] == "parse_fail" and r["parse_ok"] == "true")
          or (r["row_class"] in ("preseed_skip", "prefiltered", "prefilter_skip") and r["prescience_score"] not in ("", "-1"))]
    if rc:
        F.count("E11", "WARN", "_master_prescience_scores.csv", "row_class inconsistent with score / parse_ok", len(rc), rc[:S_LIMIT])
    # provenance label inventory (INFO, for normalisation decision)
    prov = collections.Counter((r["source_pass"], r["scorer_version"]) for r in P)
    F.count("E12", "INFO", "_master_prescience_scores.csv", "source_pass × scorer_version combinations (label drift inventory)",
            len(prov), [(f"{a}|{b}", f"{n} rows") for (a, b), n in prov.most_common()])
    # observation_type sprawl
    ot_c = collections.Counter(r["observation_type"] for r in O)
    rare = [(k, f"{v} obs") for k, v in sorted(ot_c.items(), key=lambda x: x[1]) if v <= 2]
    F.count("E13", "INFO", "_master_observations.csv", f"observation_type vocabulary: {len(ot_c)} distinct; values used ≤2 times", len(rare), rare[:S_LIMIT])
    # year_observed
    yb = collections.Counter()
    ysamp = []
    for r in O:
        y = r["year_observed"].strip()
        if not y:
            yb["<empty>"] += 1
        elif YEAR4.match(y):
            if not (1940 <= int(y) <= 2035):
                yb["out-of-range"] += 1; ysamp.append((r["obs_id"], y))
        else:
            yb["non-YYYY"] += 1
            if len(ysamp) < S_LIMIT * 2:
                ysamp.append((r["obs_id"], y))
    if yb.get("non-YYYY") or yb.get("out-of-range"):
        F.count("E14", "WARN", "_master_observations.csv",
                f"year_observed not a plain 4-digit year in 1940–2035 (breakdown {dict(yb)})",
                yb.get("non-YYYY", 0) + yb.get("out-of-range", 0), ysamp[:S_LIMIT])
    # study dates
    bd = [(s["study_id"], s["date"]) for s in S if not ISO_DATE.match(s["date"].strip())]
    if bd:
        F.count("E15", "WARN", "_master_studies.csv", "date not ISO YYYY-MM-DD", len(bd), bd[:S_LIMIT])
    rng = [(s["study_id"], s["date"]) for s in S if ISO_DATE.match(s["date"]) and not ("1940" <= s["date"][:4] <= "2026")]
    if rng:
        F.count("E16", "WARN", "_master_studies.csv", "date year outside 1940–2026", len(rng), rng[:S_LIMIT])
    # obs year earlier than … nothing; but obs year > study year+? for non-prediction types — skip (semantic)
    # methodology formatting drift (", " vs ",")
    md = collections.Counter(s["methodology"] for s in S if re.search(r",\S", s["methodology"]))
    if md:
        F.count("E17", "INFO", "_master_studies.csv", "methodology lists using ',' without space (format drift)", sum(md.values()),
                [(k, f"{v} studies") for k, v in md.most_common(S_LIMIT)])
    # verification_method placeholder
    ph = [(r["obs_id"], r["metric_value"][:80]) for r in O if r["verification_method"] == "placeholder"]
    if ph:
        F.count("E18", "WARN", "_master_observations.csv", "verification_method = placeholder", len(ph), ph[:S_LIMIT])

    # ---------------- F. markers ----------------
    for fn in ["_master_studies.csv", "_master_observations.csv", "_master_entities.csv", "_master_technologies.csv"]:
        h, rows = data.get(fn, ([], []))
        hits = collections.Counter(); samp = []
        nul = collections.Counter()
        for i, r in enumerate(rows):
            for col, c in zip(h, r):
                m = MARKER_RE.search(c)
                if m:
                    hits[(col, m.group(0).upper())] += 1
                    if len(samp) < S_LIMIT:
                        samp.append((f"{r[0]}", f"{col}: {c[:90]}"))
                if c.strip().lower() in NULLISH:
                    nul[col] += 1
        if hits:
            F.count(f"F1:{fn}", "WARN", fn, "workflow markers left in data " +
                    "; ".join(f"{c}{t}={n}" for (c, t), n in hits.most_common()), sum(hits.values()), samp)
        if nul:
            F.count(f"F2:{fn}", "WARN", fn, "null-ish strings (nan/None/NULL/N/A) stored as text",
                    sum(nul.values()), [(k, f"{v} cells") for k, v in nul.most_common()])

    # ---------------- G. cross-file ----------------
    rebut = {r["study_id"] for r in RB}
    sc_by_study = collections.defaultdict(list)
    for r in P:
        if r["prescience_score"] not in ("", "-1", "0") and r["row_class"] == "scored":
            sc_by_study[r["study_id"]].append(float(r["prescience_score"]))
    div = []
    for s in S:
        used = sc_by_study.get(s["study_id"], [])
        if len(used) < stats.min_used(s["prescience_rationale"]):
            ruleA = "not-applicable"
        else:
            m = sum(used) / len(used)
            ruleA = "high" if m >= 4.2 else "medium" if m >= 3.0 else "low"
        if ruleA != s["prescience"] and s["study_id"] not in rebut:
            mean = f"{sum(used)/len(used):.2f}" if used else "-"
            div.append((s["study_id"], f"authored={s['prescience']} ruleA={ruleA} mean={mean} n={len(used)}"))
    F.count("G1", "WARN" if div else "INFO", "_master_studies.csv",
            "authored prescience differs from Rule A recompute (no player rebuttal on file)", len(div), div[:S_LIMIT * 4])
    dtally = collections.Counter(d[1].split(" mean")[0] for d in div)
    F.count("G1b", "INFO", "_master_studies.csv", "G1 divergence pattern tally", len(dtally),
            [(k, f"{v} studies") for k, v in dtally.most_common()])

    for chk, fn, cache, master, col in [("G2", "_known_entities.csv", KE, E, "entity_id"),
                                       ("G3", "_known_technologies.csv", KT, T, "tech_id")]:
        a_ = {r[col] for r in cache}; b_ = {r[col] for r in master}
        only_c = sorted(a_ - b_); only_m = sorted(b_ - a_)
        det = [(x, "in cache only") for x in only_c] + [(x, "in master only") for x in only_m]
        if det:
            F.count(chk, "WARN", fn, f"{fn} out of sync with master ({len(only_c)} cache-only, {len(only_m)} master-only)", len(det), det[:S_LIMIT])
        # field drift on shared ids
        shared_cols = [c for c in (cache[0].keys() if cache else []) if master and c in master[0] and c != col]
        mi = {r[col]: r for r in master}
        drift = [(r[col], c) for r in cache if r[col] in mi for c in shared_cols if r[c] != mi[r[col]][c]]
        if drift:
            F.count(chk + "b", "INFO", fn, "shared ids whose field values differ between cache and master", len(drift), drift[:S_LIMIT])

    cs_ids = {r["study_id"] for r in CS}
    miss = sorted(study_ids - cs_ids); extra = sorted(cs_ids - study_ids)
    stale = []
    for r in CS:
        if r["study_id"] in study_ids and r["n_observations"].isdigit() and int(r["n_observations"]) != obs_per_study[r["study_id"]]:
            stale.append((r["study_id"], f"stats={r['n_observations']} live={obs_per_study[r['study_id']]}"))
    if miss or extra or stale:
        F.count("G4", "WARN", "_collection_stats.csv",
                f"stale derived file: {len(miss)} studies missing, {len(extra)} unknown ids, {len(stale)} obs-count mismatches",
                len(miss) + len(extra) + len(stale),
                [(x, "missing from stats") for x in miss[:10]] + [(x, "not a study") for x in extra[:10]] + stale[:S_LIMIT])
    # numbers published on GitHub vs the masters
    pub = stats.mismatches(root)
    if pub:
        F.count("G7", "ERROR", "ARCHIVE_STATS.md", "published counts disagree with the masters; run generate_archive_stats_v6.py --commit", len(pub), pub[:S_LIMIT])
    # SH verdict columns vs SH score rows present
    sh_studies = {r["study_id"] for r in SH}
    shm = [(s["study_id"], "has 3y/5y verdict but no SH score rows") for s in S
           if s["prescience_3y_enum"] in ("high", "medium", "low") and s["study_id"] not in sh_studies]
    if shm:
        F.count("G5", "WARN", "_master_studies.csv", "SH verdict present without SH score rows", len(shm), shm[:S_LIMIT])
    # entity field conflicts reference real entities
    if EFC:
        bad = [(r["id"], r["field"]) for r in EFC if r["id"] not in ent_ids and r["id"] not in tech_ids]
        if bad:
            F.count("G6", "INFO", "_master_entity_field_conflicts.csv", "conflict rows whose id is neither an entity nor a tech", len(bad), bad[:S_LIMIT])

    # ---------------- H. near-duplicates ----------------
    for chk, fn, rows, idc, nc in [("H1", "_master_entities.csv", E, "entity_id", "entity_name"),
                                   ("H2", "_master_technologies.csv", T, "tech_id", "tech_name")]:
        g = collections.defaultdict(list)
        for r in rows:
            k = norm_name(r[nc])
            if k:
                g[k].append(r[idc])
        col_ = [(k, " | ".join(v)) for k, v in g.items() if len(v) > 1]
        if col_:
            F.count(chk, "INFO", fn, f"{nc} values colliding after normalisation (alias-map candidates; KEEP_SEPARATE flags apply)",
                    len(col_), sorted(col_, key=lambda x: -len(x[1]))[:S_LIMIT])

    # ---------------- report ----------------
    shape = {fn: len(data[fn][1]) for fn in data}
    sev_order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    items = sorted(F.summary.values(), key=lambda x: (sev_order[x["severity"]], x["check_id"]))
    n_err = sum(1 for x in items if x["severity"] == "ERROR")
    n_warn = sum(1 for x in items if x["severity"] == "WARN")
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    md = [f"# Master CSV integrity audit — {VERSION}", "",
          f"Run: {stamp}  ·  archive: `{root.name}`", "",
          f"**Result: {n_err} ERROR checks, {n_warn} WARN checks, {len(items)-n_err-n_warn} INFO checks.** Read-only; no master modified.", "",
          "## Row counts", "", "| File | Rows | Cols |", "|---|---:|---:|"]
    for fn in FILES:
        if fn in data:
            md.append(f"| `{fn}` | {len(data[fn][1]):,} | {len(data[fn][0])} |")
    md += ["", "## Findings", "", "| Sev | Check | File | Finding | Count |", "|---|---|---|---|---:|"]
    for x in items:
        md.append(f"| {x['severity']} | {x['check_id']} | `{x['file']}` | {x['title'].replace('|','/')} | {x['count']:,} |")
    md += ["", "## Samples (first rows per check)", ""]
    by = collections.defaultdict(list)
    for r in F.rows:
        by[r["check_id"]].append(r)
    for x in items:
        if by[x["check_id"]]:
            md.append(f"### {x['check_id']} — {x['title']}")
            md.append("")
            for r in by[x["check_id"]][:12]:
                md.append(f"- `{r['key']}` {r['detail']}")
            md.append("")
    report = "\n".join(md)
    if a.out:
        out = Path(a.out).expanduser()
        out.mkdir(parents=True, exist_ok=True)
        (out / "master_integrity_report.md").write_text(report, encoding="utf-8")
        with open(out / "master_integrity_findings.csv", "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=["check_id", "severity", "file", "key", "detail"], quoting=csv.QUOTE_ALL)
            w.writeheader(); w.writerows(F.rows)
        with open(out / "master_integrity_summary.json", "w") as fh:
            json.dump({"version": VERSION, "run": stamp, "shape": shape, "checks": items}, fh, indent=2)
        print(f"Report written to {out}")
    print("\n".join(md[:9 + len(FILES)]))
    for x in items:
        print(f"{x['severity']:5} {x['check_id']:<45} {x['count']:>7}  {x['title'][:110]}")
    cur = {x["check_id"]: {"severity": x["severity"], "count": x["count"]} for x in items}
    if a.write_baseline:
        Path(a.write_baseline).expanduser().write_text(json.dumps(
            {"version": VERSION, "frozen": stamp, "shape": shape, "checks": cur}, indent=2, sort_keys=True) + "\n")
        print(f"Baseline written: {a.write_baseline}")
    if a.baseline:
        base = json.loads(Path(a.baseline).expanduser().read_text())
        reg = []
        for cid, v in cur.items():
            if v["severity"] == "INFO":
                continue
            b = base["checks"].get(cid)
            if b is None and v["count"] > 0:
                reg.append(f"NEW {v['severity']} {cid}: {v['count']}")
            elif b is not None and v["count"] > b["count"]:
                reg.append(f"UP  {v['severity']} {cid}: {b['count']} -> {v['count']}")
        for fn, n in base.get("shape", {}).items():
            if shape.get(fn, 0) < n:
                reg.append(f"ROWS {fn}: {n} -> {shape.get(fn, 0)}")
        improved = [f"{cid}: {b['count']} -> {cur.get(cid, {'count': 0})['count']}" for cid, b in base["checks"].items()
                    if b["severity"] != "INFO" and cur.get(cid, {"count": 0})["count"] < b["count"]]
        print("\n== Baseline gate ==")
        for l in improved:
            print(f"  improved  {l}")
        for l in reg:
            print(f"  REGRESSION {l}")
        print("PASS — no regression vs baseline" if not reg else f"FAIL — {len(reg)} regression(s)")
        sys.exit(1 if reg else 0)
    sys.exit(1 if n_err else 0)


if __name__ == "__main__":
    main()
