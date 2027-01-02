#!/usr/bin/env python3
# v2 (2027-01-01, by Claude, archive handoff): the AGENTS.md text it writes names Claude instead of Perplexity. Replaces build.py, which is kept unchanged.
"""
Kastner Aberdeen Wiki — one-time builder.

Runs all six phases of the build pipeline. Inputs: an existing checkout of
shorttack/aberdeen-group-archive. Output: a new repo dir with Obsidian vault
+ Parquet + DuckDB + embeddings + agent docs.

Usage:
    python build_v2.py --archive /path/to/aberdeen-group-archive --output /path/to/kastner-aberdeen-wiki [--skip-llm] [--skip-embeddings]
"""
from __future__ import annotations
import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import sys
import textwrap
from collections import defaultdict, Counter
from datetime import datetime, timezone
from pathlib import Path

# --- third-party (ensured available in build env) ---
try:
    import duckdb
except ImportError:
    duckdb = None
try:
    import pyarrow as pa
    import pyarrow.csv as pacsv
    import pyarrow.parquet as papq
except ImportError:
    pa = None

# Increase CSV field size limit for long abstracts/observations
csv.field_size_limit(min(sys.maxsize, 2**31 - 1))

# ============================================================================
# Configuration
# ============================================================================

TIER1_ENTITY_THRESHOLD = 10  # min distinct studies
TIER1_TECH_THRESHOLD = 10
TIER1_OBS_PER_ENTITY = 20
TIER1_OBS_PER_TECH = 20
TIER1_OBS_PER_STUDY = 25
TIER1_OBS_PER_CHAPTER = 50

PAGE_CAPS_TOKENS = {
    "entity_tier1": 1500, "entity_stub": 500,
    "tech_tier1": 1500,   "tech_stub": 500,
    "study_tier1": 2000,  "study_stub": 500,
    "chapter": 3500,
    "collection": 2500, "theme": 2500, "decade": 2000,
    "index": 1500, "agents": 3000, "chat_starter": 5000, "readme": 2000,
}

THEMES = [
    ("personal-computers-os", "Personal Computers & OS"),
    ("databases", "Databases"),
    ("storage-hardware", "Storage & Hardware"),
    ("networking-internet", "Networking & Internet"),
    ("mainframes-midrange", "Mainframes & Midrange"),
    ("soa-bpm-integration", "SOA / BPM / Integration"),
    ("unix-open-systems", "Unix & Open Systems"),
    ("semiconductors-chips", "Semiconductors & Chips"),
    ("security-reliability", "Security & Reliability"),
    ("erp-enterprise-apps", "ERP & Enterprise Apps"),
    ("outsourcing-services", "Outsourcing & Services"),
    ("displays-peripherals", "Displays & Peripherals"),
    ("ai-analytics-emerging", "AI / Analytics & Emerging"),
    ("programming-dev-tools", "Programming & Dev Tools"),
]

DECADES = [(d, f"{d}s") for d in ("1960", "1970", "1980", "1990", "2000", "2010", "2020")]

# ============================================================================
# Utilities
# ============================================================================

def slugify(s: str) -> str:
    if not s: return ""
    s = re.sub(r"[^\w\s-]", "", str(s).lower())
    s = re.sub(r"[\s_]+", "-", s).strip("-")
    return s[:80]

def estimate_tokens(text: str) -> int:
    return max(1, len(text) // 4)

def yaml_list(items):
    if not items: return "[]"
    return "[" + ", ".join(f'"{str(i).replace(chr(34), chr(39))}"' for i in items if i) + "]"

def decade_of(date_str: str) -> str:
    if not date_str or len(date_str) < 4: return ""
    try:
        y = int(date_str[:4])
        return f"{(y // 10) * 10}s"
    except ValueError:
        return ""

def write_text(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

def log(phase: str, msg: str):
    print(f"[{phase}] {msg}", flush=True)

# ============================================================================
# Phase 1: Load + validate
# ============================================================================

REQUIRED_FILES = [
    "_master_studies.csv", "_master_entities.csv", "_master_technologies.csv",
    "_master_observations.csv", "_known_entities.csv", "_known_technologies.csv",
    "_collection_stats.csv",
]

def phase1_load(archive_dir: Path) -> dict:
    log("P1", f"Loading from {archive_dir}")
    for f in REQUIRED_FILES:
        if not (archive_dir / f).exists():
            raise FileNotFoundError(f"Missing required: {f}")
    out = {}
    for f in REQUIRED_FILES:
        key = f.replace("_master_", "").replace("_known_", "known_").replace("_collection_", "collection_").replace(".csv", "")
        with open(archive_dir / f, newline="", encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        log("P1", f"  {f}: {len(rows)} rows")
        out[key] = rows

    # Dedupe studies by study_id (archive has known path-merge duplicates)
    seen, deduped = set(), []
    for r in out["studies"]:
        if r["study_id"] in seen: continue
        seen.add(r["study_id"])
        deduped.append(r)
    drops = len(out["studies"]) - len(deduped)
    if drops:
        log("P1", f"  Deduped studies by study_id: dropped {drops}")
    out["studies"] = deduped

    if len(out["studies"]) < 500:
        raise RuntimeError(f"studies count {len(out['studies'])} below safety threshold")
    log("P1", f"OK. Unique studies: {len(out['studies'])}")
    return out

# ============================================================================
# Phase 2: Parquet + DuckDB
# ============================================================================

def phase2_data_layer(data: dict, output: Path):
    log("P2", "Emitting Parquet + DuckDB")
    data_dir = output / "data"
    db_dir = output / "db"
    data_dir.mkdir(parents=True, exist_ok=True)
    db_dir.mkdir(parents=True, exist_ok=True)
    (db_dir / "queries").mkdir(exist_ok=True)

    # CSV -> Parquet via PyArrow (preserves types as strings; safe and portable)
    files_map = {
        "studies": "studies",
        "entities": "entities",
        "technologies": "technologies",
        "observations": "observations",
        "known_entities": "known_entities",
        "known_technologies": "known_technologies",
        "collection_stats": "collection_stats",
    }
    if pa is None:
        raise RuntimeError("pyarrow not available; install pyarrow")
    for key, fname in files_map.items():
        rows = data[key]
        if not rows: continue
        cols = list(rows[0].keys())
        arrays = {c: pa.array([r.get(c, "") or "" for r in rows]) for c in cols}
        table = pa.table(arrays)
        out_path = data_dir / f"{fname}.parquet"
        papq.write_table(table, out_path, compression="zstd")
        log("P2", f"  data/{fname}.parquet ({len(rows)} rows)")

    if duckdb is None:
        raise RuntimeError("duckdb not available; install duckdb")
    db_path = db_dir / "kastner.duckdb"
    if db_path.exists(): db_path.unlink()
    con = duckdb.connect(str(db_path))
    # Use relative path so the .duckdb file is portable when shipped
    con.execute(f"SET file_search_path='{output.absolute()}';")
    for key in files_map.values():
        p = data_dir / f"{key}.parquet"
        if p.exists():
            con.execute(f"CREATE TABLE {key} AS SELECT * FROM read_parquet('{p.absolute()}');")
    # Views (from references/duckdb-views.md)
    con.execute("""
        CREATE VIEW studies_with_high_prescience AS
        SELECT study_id, title, author, date, prescience, prescience_rationale, importance
        FROM studies WHERE prescience = 'high' ORDER BY date;

        CREATE VIEW studies_by_decade AS
        SELECT
          CAST(SUBSTRING(date, 1, 3) || '0s' AS VARCHAR) AS decade,
          COUNT(*) AS study_count
        FROM studies WHERE date IS NOT NULL AND date <> ''
        GROUP BY decade ORDER BY decade;

        CREATE VIEW entities_with_observation_count AS
        SELECT
          e.entity_id, e.entity_name, e.entity_type, e.sector,
          COUNT(DISTINCT o.study_id) AS study_count,
          COUNT(o.obs_id) AS obs_count
        FROM known_entities e
        LEFT JOIN observations o ON o.entity_id = e.entity_id
        GROUP BY e.entity_id, e.entity_name, e.entity_type, e.sector
        ORDER BY obs_count DESC;

        CREATE VIEW technologies_with_observation_count AS
        SELECT
          t.tech_id, t.tech_name, t.vendor, t.category,
          COUNT(DISTINCT o.study_id) AS study_count,
          COUNT(o.obs_id) AS obs_count
        FROM known_technologies t
        LEFT JOIN observations o ON o.tech_id = t.tech_id
        GROUP BY t.tech_id, t.tech_name, t.vendor, t.category
        ORDER BY obs_count DESC;

        CREATE VIEW prescience_summary AS
        SELECT prescience, COUNT(*) AS study_count
        FROM studies GROUP BY prescience ORDER BY study_count DESC;

        CREATE VIEW importance_summary AS
        SELECT importance, COUNT(*) AS study_count
        FROM studies GROUP BY importance ORDER BY study_count DESC;

        CREATE VIEW top_vendors_by_mentions AS
        SELECT vendor, COUNT(*) AS tech_rows
        FROM technologies WHERE vendor IS NOT NULL AND vendor <> ''
        GROUP BY vendor ORDER BY tech_rows DESC LIMIT 50;

        CREATE VIEW volume_1_chapters AS
        SELECT * FROM studies WHERE study_id LIKE 'volume-1-%' ORDER BY study_id;

        CREATE VIEW kastner_authored_studies AS
        SELECT * FROM studies WHERE LOWER(author) LIKE '%kastner%';

        CREATE VIEW observations_by_year AS
        SELECT year_observed, COUNT(*) AS obs_count
        FROM observations WHERE year_observed IS NOT NULL AND year_observed <> ''
        GROUP BY year_observed ORDER BY year_observed;
    """)
    con.close()
    log("P2", f"  db/kastner.duckdb (10 views)")

    # Sample queries
    sample_queries = {
        "top-prescient-studies.sql": "SELECT * FROM studies_with_high_prescience LIMIT 25;\n",
        "kastner-corpus-summary.sql": "SELECT prescience, COUNT(*) FROM kastner_authored_studies GROUP BY prescience;\n",
        "entity-traffic.sql": "SELECT * FROM entities_with_observation_count LIMIT 50;\n",
        "tech-traffic.sql": "SELECT * FROM technologies_with_observation_count LIMIT 50;\n",
        "volume-1-by-chapter.sql": "SELECT study_id, title, date FROM volume_1_chapters;\n",
        "decade-tech-distribution.sql": (
            "SELECT t.tech_id, t.tech_name, t.vendor, "
            "CAST(SUBSTRING(s.date, 1, 3) || '0s' AS VARCHAR) AS decade, COUNT(*) c "
            "FROM technologies t JOIN studies s USING (study_id) "
            "WHERE s.date IS NOT NULL AND s.date <> '' "
            "GROUP BY 1,2,3,4 ORDER BY 1, 4;\n"
        ),
    }
    for fname, sql in sample_queries.items():
        write_text(db_dir / "queries" / fname, sql)
    log("P2", f"  db/queries/ ({len(sample_queries)} sql files)")

# ============================================================================
# Phase 3: Markdown vault
# ============================================================================

def compute_traffic(data: dict):
    """Return entity_traffic, tech_traffic, study_index dicts."""
    e_studies = defaultdict(set); e_obs = defaultdict(int)
    t_studies = defaultdict(set); t_obs = defaultdict(int)
    for o in data["observations"]:
        eid = (o.get("entity_id") or "").strip().lower()
        tid = (o.get("tech_id") or "").strip().lower()
        sid = o.get("study_id", "")
        if eid: e_studies[eid].add(sid); e_obs[eid] += 1
        if tid: t_studies[tid].add(sid); t_obs[tid] += 1
    entity_traffic = {eid: (len(s), e_obs[eid]) for eid, s in e_studies.items()}
    tech_traffic = {tid: (len(s), t_obs[tid]) for tid, s in t_studies.items()}
    return entity_traffic, tech_traffic

def entities_by_study(data):
    by = defaultdict(list)
    for e in data["entities"]:
        if e.get("study_id"):
            by[e["study_id"]].append(e)
    return by

def techs_by_study(data):
    by = defaultdict(list)
    for t in data["technologies"]:
        if t.get("study_id"):
            by[t["study_id"]].append(t)
    return by

def obs_by_entity(data):
    by = defaultdict(list)
    for o in data["observations"]:
        eid = (o.get("entity_id") or "").strip().lower()
        if eid: by[eid].append(o)
    return by

def obs_by_tech(data):
    by = defaultdict(list)
    for o in data["observations"]:
        tid = (o.get("tech_id") or "").strip().lower()
        if tid: by[tid].append(o)
    return by

def obs_by_study(data):
    by = defaultdict(list)
    for o in data["observations"]:
        sid = o.get("study_id", "")
        if sid: by[sid].append(o)
    return by

def studies_by_id(data):
    return {s["study_id"]: s for s in data["studies"]}

def safe(s, max_len=400):
    if not s: return ""
    s = str(s).replace("\r", " ").replace("\n", " ")
    if len(s) > max_len: s = s[:max_len].rstrip() + "…"
    return s.replace('"', '\\"')

def emit_entity_page(e, traffic, obs_for_entity, studies_idx, output_dir, tier):
    eid = e["entity_id"]
    obs_list = obs_for_entity.get(eid, [])
    study_ids = list({o["study_id"] for o in obs_list})
    studies_top = []
    for sid in study_ids[:10]:
        s = studies_idx.get(sid)
        if s:
            studies_top.append({"study_id": sid, "title": safe(s["title"], 120), "date": s.get("date", "")})
    studies_top.sort(key=lambda x: x["date"], reverse=True)

    sc, oc = traffic
    aliases = []
    if e.get("entity_name") and e["entity_name"].lower() != eid:
        aliases.append(e["entity_name"])

    summary = (
        f"{e.get('entity_name', eid)} is a {e.get('entity_type','')} "
        f"in {e.get('sector','')}. Active {e.get('years_active') or 'unspecified'}. "
        f"Status: {e.get('status','unknown')}."
    ).strip()

    md = []
    md.append("---")
    md.append(f'title: "{safe(e.get("entity_name") or eid, 200)}"')
    md.append(f"slug: {eid}")
    md.append("page_type: entity")
    md.append(f'entity_type: {e.get("entity_type","")}')
    md.append(f'sector: "{e.get("sector","")}"')
    md.append(f'status: "{e.get("status","")}"')
    md.append(f'successor: "{safe(e.get("successor",""), 200)}"')
    md.append(f'years_active: "{e.get("years_active","")}"')
    md.append(f"tier: {tier}")
    md.append(f"study_count: {sc}")
    md.append(f"obs_count: {oc}")
    md.append(f"aliases: {yaml_list(aliases)}")
    tags = ["type/entity"]
    if e.get("sector"): tags.append(f"sector/{slugify(e['sector'])}")
    if e.get("status"): tags.append(f"status/{slugify(e['status'])}")
    md.append(f"tags: [{', '.join(tags)}]")
    md.append("source_csv: known_entities.csv")
    md.append("---")
    md.append("")
    md.append(f"# {e.get('entity_name', eid)}")
    md.append("")
    md.append(summary)
    md.append("")
    md.append(f"**Appears in {sc} studies, {oc} observations.**")
    md.append("")
    if studies_top:
        md.append("## Studies citing this entity")
        md.append("")
        for s in studies_top:
            md.append(f"- [[{s['study_id']}|{s['title']}]] ({s['date']})")
        md.append("")
    # Top observations (for tier-1 we will rely on this; for stub keep brief)
    if obs_list and tier == 1:
        md.append("## Top observations")
        md.append("")
        # Pick diverse by year_observed
        seen_years = Counter()
        picked = []
        for o in sorted(obs_list, key=lambda x: x.get("year_observed",""), reverse=True):
            y = o.get("year_observed", "")
            if seen_years[y] >= 2: continue
            seen_years[y] += 1
            picked.append(o)
            if len(picked) >= TIER1_OBS_PER_ENTITY: break
        for o in picked:
            mn = safe(o.get("metric_name",""), 150)
            mv = safe(o.get("metric_value",""), 250)
            yr = o.get("year_observed", "")
            sid = o.get("study_id","")
            md.append(f"- **{yr}** — {mn}: {mv} ([[{sid}]])")
        md.append("")
    md.append("## DuckDB query for full data")
    md.append("")
    md.append("```sql")
    md.append(f"SELECT * FROM observations WHERE entity_id = '{eid}';")
    md.append("```")
    md.append("")
    write_text(output_dir / "wiki" / "entities" / f"{eid}.md", "\n".join(md) + "\n")

def emit_tech_page(t, traffic, obs_for_tech, studies_idx, output_dir, tier):
    tid = t["tech_id"]
    obs_list = obs_for_tech.get(tid, [])
    study_ids = list({o["study_id"] for o in obs_list})
    studies_top = []
    for sid in study_ids[:10]:
        s = studies_idx.get(sid)
        if s:
            studies_top.append({"study_id": sid, "title": safe(s["title"], 120), "date": s.get("date", "")})
    studies_top.sort(key=lambda x: x["date"], reverse=True)
    sc, oc = traffic
    aliases = [t.get("tech_name")] if t.get("tech_name") and t["tech_name"].lower() != tid else []

    summary = (
        f"{t.get('tech_name', tid)} is a {t.get('category','')} from "
        f"{t.get('vendor') or 'multiple vendors'} (era {t.get('era') or 'unspecified'}). "
        f"Current lifecycle: {t.get('lifecycle_current','unknown')}."
    ).strip()

    md = []
    md.append("---")
    md.append(f'title: "{safe(t.get("tech_name") or tid, 200)}"')
    md.append(f"slug: {tid}")
    md.append("page_type: technology")
    md.append(f'category: {t.get("category","")}')
    md.append(f'vendor: "{t.get("vendor","")}"')
    md.append(f'era: "{t.get("era","")}"')
    md.append(f'lifecycle_at_study: "{t.get("lifecycle_at_study","")}"')
    md.append(f'lifecycle_current: "{t.get("lifecycle_current","")}"')
    md.append(f"tier: {tier}")
    md.append(f"study_count: {sc}")
    md.append(f"obs_count: {oc}")
    md.append(f"aliases: {yaml_list(aliases)}")
    tags = ["type/technology"]
    if t.get("category"): tags.append(f"category/{slugify(t['category'])}")
    if t.get("vendor"): tags.append(f"vendor/{slugify(t['vendor'])}")
    md.append(f"tags: [{', '.join(tags)}]")
    md.append("source_csv: known_technologies.csv")
    md.append("---")
    md.append("")
    md.append(f"# {t.get('tech_name', tid)}")
    md.append("")
    md.append(summary)
    md.append("")
    md.append(f"**Appears in {sc} studies, {oc} observations.**")
    md.append("")
    if studies_top:
        md.append("## Studies citing this technology")
        md.append("")
        for s in studies_top:
            md.append(f"- [[{s['study_id']}|{s['title']}]] ({s['date']})")
        md.append("")
    if obs_list and tier == 1:
        md.append("## Top observations")
        md.append("")
        for o in obs_list[:TIER1_OBS_PER_TECH]:
            mn = safe(o.get("metric_name",""), 150)
            mv = safe(o.get("metric_value",""), 250)
            yr = o.get("year_observed", "")
            sid = o.get("study_id","")
            md.append(f"- **{yr}** — {mn}: {mv} ([[{sid}]])")
        md.append("")
    md.append("## DuckDB query for full data")
    md.append("")
    md.append("```sql")
    md.append(f"SELECT * FROM observations WHERE tech_id = '{tid}';")
    md.append("```")
    md.append("")
    write_text(output_dir / "wiki" / "technologies" / f"{tid}.md", "\n".join(md) + "\n")

def emit_study_page(s, entities_for_s, techs_for_s, obs_for_s, output_dir, tier):
    sid = s["study_id"]
    is_chapter = sid.startswith("volume-1-")
    subdir = "volume-1" if is_chapter else "studies"
    obs_cap = TIER1_OBS_PER_CHAPTER if is_chapter else TIER1_OBS_PER_STUDY
    md = []
    md.append("---")
    md.append(f'title: "{safe(s.get("title","")).replace(chr(34), chr(39))}"')
    md.append(f"slug: {sid}")
    md.append("page_type: " + ("chapter" if is_chapter else "study"))
    md.append(f'author: "{safe(s.get("author",""))}"')
    md.append(f'date: "{s.get("date","")}"')
    md.append(f'study_type: {s.get("type","")}')
    md.append(f'subject_domain: "{safe(s.get("subject_domain",""), 200)}"')
    md.append(f'methodology: "{safe(s.get("methodology",""), 300)}"')
    md.append(f"importance: {s.get('importance','medium')}")
    md.append(f'importance_rationale: "{safe(s.get("importance_rationale",""), 500)}"')
    md.append(f"relevance: {s.get('relevance','medium')}")
    md.append(f'relevance_rationale: "{safe(s.get("relevance_rationale",""), 500)}"')
    md.append(f"prescience: {s.get('prescience','not-applicable')}")
    md.append(f'prescience_rationale: "{safe(s.get("prescience_rationale",""), 500)}"')
    md.append(f"license: {s.get('license','CC-BY-4.0')}")
    md.append(f"tier: {tier}")
    md.append(f"entity_count: {len(entities_for_s)}")
    md.append(f"tech_count: {len(techs_for_s)}")
    md.append(f"obs_count: {len(obs_for_s)}")
    tags = ["type/" + ("chapter" if is_chapter else "study")]
    if s.get("importance"): tags.append(f"importance/{slugify(s['importance'])}")
    if s.get("prescience"): tags.append(f"prescience/{slugify(s['prescience'])}")
    d = decade_of(s.get("date",""))
    if d: tags.append(f"decade/{d}")
    md.append(f"tags: [{', '.join(tags)}]")
    md.append("source_csv: master_studies.csv")
    md.append("---")
    md.append("")
    md.append(f"# {s.get('title','')}")
    md.append("")
    if s.get("abstract"):
        md.append("> " + safe(s["abstract"], 1500))
        md.append("")
    md.append(
        f"**Author:** {s.get('author','')} · **Date:** {s.get('date','')} · "
        f"**Type:** {s.get('type','')}"
    )
    md.append(
        f"**Importance:** {s.get('importance','')} — *{safe(s.get('importance_rationale',''), 300)}*"
    )
    md.append(
        f"**Prescience:** {s.get('prescience','')} — *{safe(s.get('prescience_rationale',''), 300)}*"
    )
    md.append("")
    if entities_for_s:
        md.append(f"## Entities ({len(entities_for_s)})")
        md.append("")
        for e in entities_for_s[:30]:
            md.append(f"- [[{e['entity_id']}|{safe(e.get('entity_name',''), 120)}]]")
        md.append("")
    if techs_for_s:
        md.append(f"## Technologies ({len(techs_for_s)})")
        md.append("")
        for t in techs_for_s[:30]:
            md.append(f"- [[{t['tech_id']}|{safe(t.get('tech_name',''), 120)}]]")
        md.append("")
    if obs_for_s and tier == 1:
        md.append(f"## Key observations (top {obs_cap})")
        md.append("")
        for o in obs_for_s[:obs_cap]:
            mn = safe(o.get("metric_name",""), 150)
            mv = safe(o.get("metric_value",""), 250)
            yr = o.get("year_observed", "")
            md.append(f"- **{yr}** — {mn}: {mv}")
        md.append("")
    md.append("## DuckDB query for full observation set")
    md.append("")
    md.append("```sql")
    md.append(f"SELECT * FROM observations WHERE study_id = '{sid}' ORDER BY year_observed;")
    md.append("```")
    md.append("")
    write_text(output_dir / "wiki" / subdir / f"{sid}.md", "\n".join(md) + "\n")

def phase3_vault(data: dict, output: Path) -> dict:
    log("P3", "Generating Markdown vault")
    e_traf, t_traf = compute_traffic(data)
    studies_idx = studies_by_id(data)
    o_by_e = obs_by_entity(data)
    o_by_t = obs_by_tech(data)
    o_by_s = obs_by_study(data)
    e_by_s = entities_by_study(data)
    t_by_s = techs_by_study(data)

    counts = {"entities_tier1":0, "entities_stub":0, "techs_tier1":0, "techs_stub":0,
              "studies_tier1":0, "studies_stub":0, "chapters":0}

    # Studies (and chapters)
    for s in data["studies"]:
        sid = s["study_id"]
        is_chapter = sid.startswith("volume-1-")
        tier = 1 if (s.get("importance")=="high" or s.get("prescience")=="high" or is_chapter) else 2
        emit_study_page(s, e_by_s.get(sid,[]), t_by_s.get(sid,[]), o_by_s.get(sid,[]), output, tier)
        if is_chapter: counts["chapters"] += 1
        elif tier == 1: counts["studies_tier1"] += 1
        else: counts["studies_stub"] += 1
    log("P3", f"  studies: tier1={counts['studies_tier1']} stub={counts['studies_stub']} chapters={counts['chapters']}")

    # Entities
    for e in data["known_entities"]:
        eid = e["entity_id"]
        traf = e_traf.get(eid, (0, 0))
        tier = 1 if traf[0] >= TIER1_ENTITY_THRESHOLD else 2
        emit_entity_page(e, traf, o_by_e, studies_idx, output, tier)
        if tier == 1: counts["entities_tier1"] += 1
        else: counts["entities_stub"] += 1
    log("P3", f"  entities: tier1={counts['entities_tier1']} stub={counts['entities_stub']}")

    # Technologies
    for t in data["known_technologies"]:
        tid = t["tech_id"]
        traf = t_traf.get(tid, (0, 0))
        tier = 1 if traf[0] >= TIER1_TECH_THRESHOLD else 2
        emit_tech_page(t, traf, o_by_t, studies_idx, output, tier)
        if tier == 1: counts["techs_tier1"] += 1
        else: counts["techs_stub"] += 1
    log("P3", f"  technologies: tier1={counts['techs_tier1']} stub={counts['techs_stub']}")

    return counts

# ============================================================================
# Phase 4: Indices + Bases + overviews
# ============================================================================

def phase4_indices(data: dict, output: Path):
    log("P4", "Indices, decade/theme overviews, Bases")
    wiki = output / "wiki"
    # Vault home
    home = textwrap.dedent("""\
        ---
        title: Kastner Aberdeen Archive — Wiki Home
        slug: _index
        page_type: index
        tags: [type/index]
        ---

        # Kastner Aberdeen Archive — Wiki

        A local-first Obsidian + DuckDB research environment derived from
        [shorttack/aberdeen-group-archive](https://github.com/shorttack/aberdeen-group-archive).

        ## Start here
        - [[volume-1-introduction-physics-of-the-machine|Volume 1 — Introduction]]
        - [[kastner-technology-breadth-memoir-2026|Breadth memoir (2026)]]
        - See `AGENTS.md` for the LLM primer
        - See `chat-starter.md` for pre-warmed prompts

        ## Navigation
        - [[_index-studies|All studies]]
        - [[_index-entities|All entities]]
        - [[_index-technologies|All technologies]]
        - [[_index-volume-1|Volume 1 chapters]]
        - [[_index-themes|Themes]]
        - [[_index-decades|Decades]]

        ## High-prescience studies (Dataview)

        ```dataview
        TABLE date, author, prescience_rationale
        FROM "studies"
        WHERE prescience = "high"
        SORT date ASC
        ```
    """)
    write_text(wiki / "_index.md", home)

    # Sub-indices (Dataview-driven)
    write_text(wiki / "_index-studies.md", textwrap.dedent("""\
        ---
        title: All Studies
        slug: _index-studies
        page_type: index
        tags: [type/index]
        ---
        # All Studies

        ```dataview
        TABLE date, author, importance, prescience
        FROM "studies" OR "volume-1"
        SORT date ASC
        ```
    """))
    write_text(wiki / "_index-entities.md", textwrap.dedent("""\
        ---
        title: All Entities
        slug: _index-entities
        page_type: index
        tags: [type/index]
        ---
        # All Entities (tier 1)

        ```dataview
        TABLE sector, study_count, obs_count
        FROM "entities"
        WHERE tier = 1
        SORT study_count DESC
        ```
    """))
    write_text(wiki / "_index-technologies.md", textwrap.dedent("""\
        ---
        title: All Technologies
        slug: _index-technologies
        page_type: index
        tags: [type/index]
        ---
        # All Technologies (tier 1)

        ```dataview
        TABLE vendor, category, study_count, obs_count
        FROM "technologies"
        WHERE tier = 1
        SORT study_count DESC
        ```
    """))
    write_text(wiki / "_index-volume-1.md", textwrap.dedent("""\
        ---
        title: Volume 1 Chapters
        slug: _index-volume-1
        page_type: index
        tags: [type/index, volume/1]
        ---
        # Volume 1: *Arguments with Reality*

        ```dataview
        TABLE date, obs_count
        FROM "volume-1"
        SORT file.name ASC
        ```
    """))

    # Decade overviews
    for slug, label in DECADES:
        write_text(wiki / "decades" / f"decade-{slug}s.md", textwrap.dedent(f"""\
            ---
            title: "{label} Studies"
            slug: decade-{slug}s
            page_type: decade
            tier: 1
            tags: [type/decade, decade/{slug}s]
            ---
            # {label}

            ```dataview
            TABLE author, importance, prescience
            FROM "studies"
            WHERE contains(tags, "decade/{slug}s")
            SORT date ASC
            ```
        """))
    write_text(wiki / "_index-decades.md", textwrap.dedent("""\
        ---
        title: Decades
        slug: _index-decades
        page_type: index
        tags: [type/index]
        ---
        # By Decade

        - [[decade-1960s]]
        - [[decade-1970s]]
        - [[decade-1980s]]
        - [[decade-1990s]]
        - [[decade-2000s]]
        - [[decade-2010s]]
        - [[decade-2020s]]
    """))

    # Theme overviews (stubs; full content can be hand-curated later)
    for slug, label in THEMES:
        write_text(wiki / "themes" / f"theme-{slug}.md", textwrap.dedent(f"""\
            ---
            title: "Theme: {label}"
            slug: theme-{slug}
            page_type: theme
            tier: 1
            tags: [type/theme, theme/{slug}]
            ---
            # {label}

            One of fourteen thematic rollups from the [[kastner-technology-breadth-memoir-2026|breadth memoir]].

            ```dataview
            TABLE study_count, obs_count
            FROM "entities" OR "technologies"
            WHERE contains(tags, "theme/{slug}")
            SORT study_count DESC
            LIMIT 30
            ```
        """))
    theme_links = "\n".join(f"- [[theme-{s}|{l}]]" for s,l in THEMES)
    write_text(wiki / "_index-themes.md", f"""---
title: Themes
slug: _index-themes
page_type: index
tags: [type/index]
---
# Themes

{theme_links}
""")

    # Collections
    coll_rows = data.get("collection_stats", [])
    if coll_rows:
        for c in coll_rows:
            name = c.get("collection") or c.get("name") or "unknown"
            cslug = slugify(name)
            write_text(wiki / "collections" / f"collection-{cslug}.md", textwrap.dedent(f"""\
                ---
                title: "Collection: {name}"
                slug: collection-{cslug}
                page_type: collection
                tier: 1
                tags: [type/collection]
                ---
                # {name}

                Source rollup row from `_collection_stats.csv`:

                {chr(10).join(f'- **{k}**: {v}' for k,v in c.items())}

                ```dataview
                TABLE date, importance, prescience
                FROM "studies"
                SORT date ASC
                ```
            """))

    # Bases
    bases_dir = wiki / "bases"
    write_text(bases_dir / "all-studies.base", textwrap.dedent("""\
        filters:
          and:
            - file.path.startsWith("studies/")
        views:
          - type: table
            name: "All Studies"
            order:
              - file.name
              - title
              - date
              - author
              - importance
              - prescience
            sort:
              - field: date
                direction: asc
    """))
    write_text(bases_dir / "high-prescience.base", textwrap.dedent("""\
        filters:
          and:
            - file.path.startsWith("studies/")
            - prescience == "high"
        views:
          - type: table
            name: "High Prescience"
            order:
              - title
              - date
              - prescience_rationale
            sort:
              - field: date
                direction: asc
    """))
    write_text(bases_dir / "entities-by-traffic.base", textwrap.dedent("""\
        filters:
          and:
            - file.path.startsWith("entities/")
            - tier == 1
        views:
          - type: table
            name: "Top Entities"
            order:
              - title
              - sector
              - study_count
              - obs_count
            sort:
              - field: study_count
                direction: desc
    """))
    write_text(bases_dir / "technologies-by-traffic.base", textwrap.dedent("""\
        filters:
          and:
            - file.path.startsWith("technologies/")
            - tier == 1
        views:
          - type: table
            name: "Top Technologies"
            order:
              - title
              - vendor
              - category
              - study_count
              - obs_count
            sort:
              - field: study_count
                direction: desc
    """))
    write_text(bases_dir / "volume-1.base", textwrap.dedent("""\
        filters:
          and:
            - file.path.startsWith("volume-1/")
        views:
          - type: table
            name: "Volume 1"
            order:
              - title
              - date
              - obs_count
            sort:
              - field: file.name
                direction: asc
    """))
    log("P4", f"  bases: 5 .base files")

# ============================================================================
# Phase 5: Embeddings
# ============================================================================

def phase5_embeddings(output: Path, skip: bool):
    if skip:
        log("P5", "Skipped per flag; writing empty embeddings.parquet placeholder")
        if pa is None: return
        empty = pa.table({"page_path": pa.array([], type=pa.string()),
                          "page_type": pa.array([], type=pa.string()),
                          "slug": pa.array([], type=pa.string()),
                          "title": pa.array([], type=pa.string()),
                          "tier": pa.array([], type=pa.int32()),
                          "vector": pa.array([], type=pa.list_(pa.float32()))})
        papq.write_table(empty, output / "data" / "embeddings.parquet")
        return
    log("P5", "Computing embeddings (nomic-embed)")
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError:
        log("P5", "  sentence-transformers not installed; emitting placeholder")
        return phase5_embeddings(output, skip=True)
    model = SentenceTransformer("nomic-ai/nomic-embed-text-v1.5", trust_remote_code=True)
    pages = sorted((output / "wiki").rglob("*.md"))
    paths, types, slugs, titles, tiers, vecs = [], [], [], [], [], []
    import yaml
    BATCH = 64
    batch_texts, batch_meta = [], []
    def flush():
        nonlocal batch_texts, batch_meta
        if not batch_texts: return
        embs = model.encode(batch_texts, normalize_embeddings=True, show_progress_bar=False)
        for meta, vec in zip(batch_meta, embs):
            paths.append(meta["path"]); types.append(meta["type"])
            slugs.append(meta["slug"]); titles.append(meta["title"])
            tiers.append(meta["tier"]); vecs.append(vec.tolist())
        batch_texts, batch_meta = [], []
    for p in pages:
        text = p.read_text(encoding="utf-8")
        front = {}
        if text.startswith("---"):
            try:
                end = text.index("---", 3)
                front = yaml.safe_load(text[3:end]) or {}
                body = text[end+3:].strip()
            except Exception:
                body = text
        else:
            body = text
        emb_text = f"search_document: {front.get('title','')}\n\n{body[:1500]}"
        batch_texts.append(emb_text)
        batch_meta.append({
            "path": str(p.relative_to(output)),
            "type": front.get("page_type","unknown"),
            "slug": front.get("slug",""),
            "title": str(front.get("title","")),
            "tier": int(front.get("tier",2) or 2),
        })
        if len(batch_texts) >= BATCH: flush()
    flush()
    table = pa.table({
        "page_path": pa.array(paths),
        "page_type": pa.array(types),
        "slug": pa.array(slugs),
        "title": pa.array(titles),
        "tier": pa.array(tiers, type=pa.int32()),
        "vector": pa.array(vecs, type=pa.list_(pa.float32())),
    })
    papq.write_table(table, output / "data" / "embeddings.parquet", compression="zstd")
    log("P5", f"  embeddings.parquet ({len(paths)} pages)")

# ============================================================================
# Phase 6: scaffolding
# ============================================================================

def phase6_scaffolding(data: dict, counts: dict, output: Path):
    log("P6", "Scaffolding (README, AGENTS, chat-starter, Makefile, scripts)")
    n_studies = len(data["studies"])
    n_entities = len(data["known_entities"])
    n_techs = len(data["known_technologies"])
    n_obs = len(data["observations"])

    readme = f"""# Kastner Aberdeen Wiki

A local-first research environment derived from the Kastner Aberdeen Archive:
- **{n_studies} unique studies** spanning 1979 – 2026
- **{n_entities} entities** ({counts['entities_tier1']} tier-1 / {counts['entities_stub']} stub)
- **{n_techs} technologies** ({counts['techs_tier1']} tier-1 / {counts['techs_stub']} stub)
- **{n_obs} observations** indexed and queryable

## Quick start (Mac, Obsidian + DuckDB + Ollama)

```bash
# 1. Clone
git clone https://github.com/shorttack/kastner-aberdeen-wiki.git
cd kastner-aberdeen-wiki

# 2. Open the vault in Obsidian: File → Open Folder → ./wiki

# 3. Query DuckDB (CLI)
brew install duckdb
duckdb db/kastner.duckdb
# > .tables
# > SELECT * FROM studies_with_high_prescience LIMIT 10;

# 4. Local LLM via Ollama (recommended models)
ollama pull qwen3:32b
ollama pull qwen3:30b-a3b
ollama pull nomic-embed-text-v2-moe

# 5. Semantic search over the wiki
python scripts/semantic_search.py "What did Kastner predict about open source?"
```

## Repository layout

- `wiki/` — Obsidian vault (Markdown with `[[wikilinks]]`)
- `data/` — Parquet exports (DuckDB-native columnar)
- `db/kastner.duckdb` — pre-built DuckDB file with named views
- `db/queries/*.sql` — sample queries
- `scripts/` — utility scripts (semantic search, verification, rebuild)
- `AGENTS.md` — primer for any LLM working with this repo
- `chat-starter.md` — pre-warmed prompts (NL + SQL + Dataview)

## License
Content: CC-BY-4.0. Same as the source archive.

## Reproducibility
Built once from a snapshot of `shorttack/aberdeen-group-archive`. See
`build_manifest.json` for exact counts and timestamps.
"""
    write_text(output / "README.md", readme)

    agents = f"""# AGENTS.md — Kastner Aberdeen Wiki

You are an LLM (Claude, Ollama or other) working inside this repo.
Read this file first every session.

## What this repo is
A read-optimized snapshot of Peter S. Kastner's 50-year technology analysis archive,
shipped as three interlocking layers:

1. **Wiki (`wiki/`)** — Obsidian Markdown vault. {n_studies} study pages, {n_entities} entity pages, {n_techs} tech pages, plus overview pages.
2. **Data (`data/`)** — Parquet files. Same content as the wiki, queryable as columnar tables.
3. **DB (`db/kastner.duckdb`)** — Pre-built DuckDB with ~10 named views over the Parquet.

## How to navigate
- Every page is keyed by a slug. Entity slugs match `entity_id`, tech slugs match `tech_id`, study slugs match `study_id`.
- Obsidian wikilinks: `[[ibm]]`, `[[ibm-360-65]]`, `[[volume-1-ch07-founding-aberdeen-1988-1997]]`.
- YAML frontmatter on every page exposes structured fields (tier, study_count, obs_count, tags, etc.).
- Tier-1 pages have rich summaries + observations. Tier-2 pages are stubs pointing at DuckDB.

## How to query DuckDB
```python
import duckdb
con = duckdb.connect("db/kastner.duckdb")
con.execute("SELECT * FROM studies_with_high_prescience LIMIT 10").fetchall()
```

Named views available: `studies_with_high_prescience`, `studies_by_decade`,
`entities_with_observation_count`, `technologies_with_observation_count`,
`prescience_summary`, `importance_summary`, `top_vendors_by_mentions`,
`volume_1_chapters`, `kastner_authored_studies`, `observations_by_year`.

## When to use Claude vs local
- **Local (Ollama, qwen3:32b or 30b-a3b)**: routine lookups, navigation, summarizing 1-3 pages.
- **Claude**: cross-archive synthesis, fact-checking against external sources, writing.

## Naming conventions
- Slugs: lowercase, hyphenated, ASCII only.
- Study slugs often end in a 6-char hash (legacy).
- Volume 1 chapters: `volume-1-chNN-{{description}}-{{date-range}}`.

## Common retrieval recipes
1. **"Find all studies citing entity X"**:
   `SELECT DISTINCT study_id FROM observations WHERE entity_id = 'X';`
2. **"All high-prescience studies in the 1990s"**:
   `SELECT * FROM studies_with_high_prescience WHERE date LIKE '199%';`
3. **"Entities co-appearing with X in >= 3 studies"**: query the `entity_cooccurrence` derivable from observations.

## Embeddings
`data/embeddings.parquet` has one 768-dim vector per wiki page (nomic-embed-text-v1.5 family).
Use `scripts/semantic_search.py` for cosine-similarity retrieval.

## Build provenance
See `build_manifest.json` for exact build timestamp and source archive commit.
"""
    write_text(output / "AGENTS.md", agents)

    chat = """# Chat-Starter — Pre-Warmed Prompts

Each prompt is shown in three modes:
- **Natural language** — drop into an LLM
- **DuckDB SQL** — paste into `duckdb db/kastner.duckdb`
- **Dataview** — drop into an Obsidian note

## 1. What were Kastner's most prescient predictions?
- **NL**: "List the 15 studies rated prescience=high, chronologically, with their rationales."
- **SQL**: `SELECT date, title, prescience_rationale FROM studies_with_high_prescience;`
- **Dataview**:
```dataview
TABLE date, prescience_rationale FROM "studies" WHERE prescience = "high" SORT date ASC
```

## 2. Show me Kastner's writing about Stratus Computer
- **NL**: "Find all studies and observations referencing Stratus Computer."
- **SQL**: `SELECT s.* FROM studies s JOIN observations o USING (study_id) WHERE o.entity_id = 'stratus-computer';`
- **Dataview**:
```dataview
LIST FROM [[stratus-computer]]
```

## 3. Top 20 technologies by archive coverage
- **NL**: "Which technologies appear in the most studies?"
- **SQL**: `SELECT * FROM technologies_with_observation_count LIMIT 20;`
- **Dataview**:
```dataview
TABLE study_count, vendor FROM "technologies" WHERE tier = 1 SORT study_count DESC LIMIT 20
```

## 4. Volume 1 chapter map
- **NL**: "Summarize Volume 1 of the memoir in two sentences per chapter."
- **SQL**: `SELECT study_id, title, date FROM volume_1_chapters;`
- **Dataview**:
```dataview
TABLE date, obs_count FROM "volume-1" SORT file.name ASC
```

## 5. Press partnerships
- **NL**: "Where in the archive is Bill Bulkeley (WSJ) or Hiawatha Bray (Boston Globe) mentioned?"
- **SQL**: `SELECT * FROM observations WHERE LOWER(metric_value) LIKE '%bulkeley%' OR LOWER(metric_value) LIKE '%hiawatha%';`

## 6. 1990s open-source thesis
- **NL**: "Show me how Kastner's open-source thinking evolved 1995-2010."
- **SQL**: `SELECT s.date, s.title, o.metric_name, o.metric_value FROM studies s JOIN observations o USING (study_id) WHERE s.date BETWEEN '1995' AND '2010' AND LOWER(o.metric_value) LIKE '%open source%' ORDER BY s.date;`

## 7. Memoir cross-reference: Volume 1 ↔ breadth memoir
- **NL**: "Which entities appear in both Volume 1 Chapter 8 and the breadth memoir?"
- **SQL**: `SELECT DISTINCT a.entity_id FROM entities a JOIN entities b USING (entity_id) WHERE a.study_id = 'volume-1-ch08-aberdeen-go-go-years-1998-2006' AND b.study_id = 'kastner-technology-breadth-memoir-2026';`

## 8. Prescience-vs-importance scatter
- **SQL**:
```sql
SELECT importance, prescience, COUNT(*) FROM studies
GROUP BY importance, prescience ORDER BY 1,2;
```

## 9. The IE v. Andersen story
- **NL**: "Reconstruct the IE v. Andersen narrative from the archive."
- Open `[[ie-andersen-expert-report]]` and follow its links; or:
- **SQL**: `SELECT * FROM observations WHERE study_id LIKE '%ie-andersen%' ORDER BY year_observed;`

## 10. Career arc query
- **NL**: "What was Kastner doing in 1985 vs 1995 vs 2005?"
- **SQL**:
```sql
SELECT date, title, type FROM kastner_authored_studies
WHERE date LIKE '1985%' OR date LIKE '1995%' OR date LIKE '2005%'
ORDER BY date;
```

## 11. Decade overview
- **NL**: "What was the dominant technology focus of the 1990s in Kastner's archive?"
- See `[[decade-1990s]]`

## 12. Vendor leaderboard
- **SQL**: `SELECT * FROM top_vendors_by_mentions;`

## 13. Find the unverified predictions
- **SQL**: `SELECT * FROM observations WHERE observation_type = 'viability-prediction' AND confidence = '[DEFERRED]';`

## 14. Aberdeen co-founders
- **NL**: "Who co-founded Aberdeen Group with Kastner?"
- Open `[[volume-1-ch07-founding-aberdeen-1988-1997]]`

## 15. Semantic search starter
```bash
python scripts/semantic_search.py "What did Kastner predict about consumerization of IT?"
```

## 16. Methodologies inventory
- **SQL**: `SELECT methodology, COUNT(*) FROM studies GROUP BY methodology ORDER BY 2 DESC LIMIT 20;`

## 17. Find every TPC reference
- **SQL**: `SELECT * FROM observations WHERE LOWER(metric_value) LIKE '%tpc%';`

## 18. Studies that named ARM
- **SQL**: `SELECT s.title, s.date FROM studies s JOIN technologies t USING (study_id) WHERE LOWER(t.tech_name) LIKE '%arm%';`

## 19. Compare two entities
- **NL**: "Compare what the archive says about IBM and DEC in the 1980s."
- Open `[[ibm]]` and `[[dec]]` side by side; cross-reference Studies sections.

## 20. The big picture
- **NL**: "Read AGENTS.md, then summarize what this archive is for in one paragraph."
"""
    write_text(output / "chat-starter.md", chat)

    makefile = """# Kastner Aberdeen Wiki — common commands

.PHONY: duckdb verify clean rebuild

duckdb:
	@duckdb db/kastner.duckdb

verify:
	@python scripts/verify.py

semantic-search:
	@python scripts/semantic_search.py "$(Q)"

clean:
	@rm -rf wiki data db build_manifest.json
"""
    write_text(output / "Makefile", makefile)

    gitignore = """# Obsidian per-user state (not version-controlled)
.obsidian/workspace.json
.obsidian/workspace-mobile.json
.obsidian/graph.json
.obsidian/cache
.obsidian/plugins/*/data.json

# OS
.DS_Store
Thumbs.db

# Python
__pycache__/
*.pyc
.venv/
venv/
"""
    write_text(output / ".gitignore", gitignore)

    vscode = """{
  "files.associations": {"*.base": "yaml"},
  "markdown.preview.fontSize": 14,
  "editor.wordWrap": "on",
  "[markdown]": {"editor.quickSuggestions": {"comments": "off", "strings": "off", "other": "off"}}
}
"""
    write_text(output / ".vscode" / "settings.json", vscode)

    # Utility scripts
    write_text(output / "scripts" / "verify.py", VERIFY_SCRIPT)
    write_text(output / "scripts" / "semantic_search.py", SEM_SEARCH_SCRIPT)
    write_text(output / "scripts" / "rebuild.py", REBUILD_SCRIPT)

VERIFY_SCRIPT = '''#!/usr/bin/env python3
"""Self-test for kastner-aberdeen-wiki."""
import sys, os, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
errors = []
def check(cond, msg):
    if cond: print(f"  PASS: {msg}")
    else: print(f"  FAIL: {msg}"); errors.append(msg)
print("Verifying kastner-aberdeen-wiki...")
for f in ["data/studies.parquet","data/entities.parquet","data/technologies.parquet",
          "data/observations.parquet","db/kastner.duckdb","AGENTS.md",
          "chat-starter.md","README.md"]:
    check((ROOT/f).exists(), f"{f} exists")
try:
    import duckdb
    con = duckdb.connect(str(ROOT/"db/kastner.duckdb"))
    for v in ["studies_with_high_prescience","entities_with_observation_count",
              "technologies_with_observation_count","volume_1_chapters"]:
        n = con.execute(f"SELECT COUNT(*) FROM {v}").fetchone()[0]
        check(n > 0, f"view {v} returns rows ({n})")
    con.close()
except Exception as e:
    errors.append(f"duckdb error: {e}")
wiki_pages = list((ROOT/"wiki").rglob("*.md"))
check(len(wiki_pages) > 100, f"wiki has {len(wiki_pages)} pages")
sys.exit(1 if errors else 0)
'''

SEM_SEARCH_SCRIPT = '''#!/usr/bin/env python3
"""Cosine-similarity retrieval over the embeddings.parquet."""
import sys
from pathlib import Path
try:
    import duckdb
    from sentence_transformers import SentenceTransformer
except ImportError as e:
    print(f"Missing dependency: {e}")
    sys.exit(1)
ROOT = Path(__file__).resolve().parent.parent
query = " ".join(sys.argv[1:]) or "high prescience predictions about open source"
model = SentenceTransformer("nomic-ai/nomic-embed-text-v1.5", trust_remote_code=True)
qvec = model.encode(f"search_query: {query}", normalize_embeddings=True).tolist()
con = duckdb.connect()
con.execute(f"CREATE TABLE emb AS SELECT * FROM read_parquet('{ROOT/'data/embeddings.parquet'}');")
rows = con.execute("""
    SELECT page_path, page_type, title, tier,
           list_cosine_similarity(vector, ?) AS score
    FROM emb ORDER BY score DESC LIMIT 15
""", [qvec]).fetchall()
print(f"Top matches for: {query}\\n")
for r in rows:
    print(f"  {r[4]:.3f}  [{r[3]}] {r[0]:<55} {r[2]}")
'''

REBUILD_SCRIPT = '''#!/usr/bin/env python3
"""Rebuild stub. The full builder is the kastner-wiki-builder skill in your
agent skill library. Run that skill to regenerate from the source archive."""
print("Run the kastner-wiki-builder skill via your agent to regenerate.")
print("This wiki was generated as a one-time artifact; you almost certainly do not need to rerun.")
'''

# ============================================================================
# Orchestration
# ============================================================================

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--archive", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--skip-llm", action="store_true", help="Skip tier-1 LLM summarization")
    ap.add_argument("--skip-embeddings", action="store_true", help="Skip Phase 5 embeddings")
    args = ap.parse_args()

    archive = Path(args.archive).resolve()
    output = Path(args.output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    (output / "scripts").mkdir(exist_ok=True)

    started = datetime.now(timezone.utc).isoformat()
    data = phase1_load(archive)
    phase2_data_layer(data, output)
    counts = phase3_vault(data, output)
    phase4_indices(data, output)
    phase5_embeddings(output, skip=args.skip_embeddings)
    phase6_scaffolding(data, counts, output)

    manifest = {
        "build_started": started,
        "build_finished": datetime.now(timezone.utc).isoformat(),
        "source_archive": str(archive),
        "output": str(output),
        "studies": len(data["studies"]),
        "entities": len(data["known_entities"]),
        "technologies": len(data["known_technologies"]),
        "observations": len(data["observations"]),
        "tiering": counts,
        "skip_llm": args.skip_llm,
        "skip_embeddings": args.skip_embeddings,
    }
    write_text(output / "build_manifest.json", json.dumps(manifest, indent=2))
    log("DONE", json.dumps({k:v for k,v in manifest.items() if k not in ('source_archive','output')}, indent=2))

if __name__ == "__main__":
    main()
