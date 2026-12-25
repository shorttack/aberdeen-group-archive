#!/usr/bin/env python3
"""
05_compute_embeddings_v5.py - Phase 5: bge-m3 page embeddings, only for pages that changed.

Same text, model and six-column parquet as v3 (v4 was the qwen3-embedding trial). New: each page's text is hashed, and a page
whose hash and model match the last run keeps its stored vector. Hashes sit in data/embeddings_hashes.json, so the parquet
contract that kw_ask.py reads does not change. --full embeds everything. A page that fails is retried once with half the text;
if any page still has no vector the run exits 1 after writing.

Usage: python3 05_compute_embeddings_v5.py --wiki ~/Repos/kastner-aberdeen-wiki [--full]
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime, timezone
from pathlib import Path

try:
    import pandas as pd
except ImportError:
    sys.exit("ERROR: pandas required.")


OLLAMA_BASE = os.environ.get("OLLAMA_BASE", "http://localhost:11434")
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n(.*)$", re.DOTALL)
TITLE_RE = re.compile(r'^title:\s*"?(.*?)"?\s*$', re.MULTILINE)
PAGE_TYPE_RE = re.compile(r'^page_type:\s*"?(.*?)"?\s*$', re.MULTILINE)


def embed(text: str, model: str) -> list[float] | None:
    payload = json.dumps({"model": model, "prompt": text}).encode("utf-8")
    req = urllib.request.Request(
        f"{OLLAMA_BASE}/api/embeddings", data=payload,
        headers={"Content-Type": "application/json"}, method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            res = json.loads(resp.read().decode("utf-8"))
        return res.get("embedding")
    except Exception as e:
        print(f"  [warn] embed failed: {e}")
        return None


def parse_frontmatter_field(fm_raw: str, pattern: re.Pattern) -> str:
    """Extract a single field value from raw YAML frontmatter text.
    Returns empty string if not found. Strips surrounding quotes if present.
    """
    m = pattern.search(fm_raw)
    if not m:
        return ""
    val = m.group(1).strip()
    # Strip surrounding quotes if the value still has them
    if val.startswith('"') and val.endswith('"'):
        val = val[1:-1]
    return val


def collect_pages(vault: Path) -> list[dict]:
    pages = []
    for p in vault.rglob("*.md"):
        text = p.read_text(encoding="utf-8", errors="replace")
        m = FRONTMATTER_RE.match(text)
        if m:
            fm_raw, body = m.group(1), m.group(2)
        else:
            fm_raw, body = "", text
        # Trim to ~500 tokens of body (rough: 2000 chars)
        body_trim = body[:2000]
        embed_input = (fm_raw + "\n" + body_trim).strip()
        # Pull display metadata from frontmatter (v3 addition)
        title = parse_frontmatter_field(fm_raw, TITLE_RE)
        page_type = parse_frontmatter_field(fm_raw, PAGE_TYPE_RE)
        pages.append({
            "page_path": str(p.relative_to(vault.parent)),
            "page_type": page_type,
            "slug": p.stem,
            "title": title,
            "embed_input": embed_input,
        })
    return pages


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wiki", required=True)
    ap.add_argument("--model", default="bge-m3")
    ap.add_argument("--limit", type=int, default=0,
                    help="Cap pages embedded (0 = all)")
    ap.add_argument("--full", action="store_true", help="Embed every page, ignoring stored vectors")
    args = ap.parse_args()

    wiki = Path(args.wiki).resolve()
    vault = wiki / "wiki"
    data = wiki / "data"
    data.mkdir(parents=True, exist_ok=True)

    pages = collect_pages(vault)
    if args.limit:
        pages = pages[:args.limit]
    print(f"Embedding {len(pages)} pages using {args.model}...")

    # Quick frontmatter-coverage audit (helps catch silent extraction failures)
    titled = sum(1 for p in pages if p["title"])
    typed = sum(1 for p in pages if p["page_type"])
    print(f"  Frontmatter coverage: title={titled}/{len(pages)}, "
          f"page_type={typed}/{len(pages)}")

    rows = []
    t0 = time.time()
    out, hpath = data / "embeddings.parquet", data / "embeddings_hashes.json"
    old, stored = {}, {}
    if not args.full and out.exists() and hpath.exists():
        h = json.loads(hpath.read_text())
        if h.get("model") == args.model:
            old = h["pages"]
            stored = {r.page_path: r.vector for r in pd.read_parquet(out).itertuples() if r.dim}
    hashes, reused = {}, 0
    for i, p in enumerate(pages, 1):
        key = hashlib.sha256(p["embed_input"].encode("utf-8")).hexdigest()
        if old.get(p["page_path"]) == key and p["page_path"] in stored:
            vec = [float(x) for x in stored[p["page_path"]]]
            reused += 1
        else:
            vec = embed(p["embed_input"], args.model) or embed(p["embed_input"][:len(p["embed_input"]) // 2], args.model)
        if vec:
            hashes[p["page_path"]] = key
        rows.append({
            "page_path": p["page_path"],
            "page_type": p["page_type"],
            "slug": p["slug"],
            "title": p["title"],
            "vector": vec or [],
            "dim": len(vec) if vec else 0,
        })
        if i % 100 == 0:
            print(f"  [{i}/{len(pages)}] {time.time()-t0:.1f}s elapsed")

    df = pd.DataFrame(rows)
    df.to_parquet(out, index=False)
    if not args.limit:
        hpath.write_text(json.dumps({"model": args.model, "pages": hashes}, indent=0, sort_keys=True))
    print(f"Wrote {out} — {len(df)} rows; {reused} reused, {len(df) - reused} embedded")

    # Manifest
    manifest_path = wiki / "build_manifest.json"
    with open(manifest_path) as f:
        manifest = json.load(f)
    manifest["phase_5"] = {
        "phase": 5,
        "phase_name": "embeddings",
        "ran_at": datetime.now(timezone.utc).isoformat(),
        "model": args.model,
        "schema_version": "v3",
        "pages_reused": reused,
        "schema_columns": ["page_path", "page_type", "slug", "title", "vector", "dim"],
        "pages_embedded": len(df),
        "pages_with_vector": int((df["dim"] > 0).sum()),
        "pages_with_title": int((df["title"] != "").sum()),
        "pages_with_page_type": int((df["page_type"] != "").sum()),
        "elapsed_sec": round(time.time() - t0, 1),
    }
    tmp = manifest_path.with_suffix(".json.tmp")
    with open(tmp, "w") as f:
        json.dump(manifest, f, indent=2, sort_keys=True, default=str)
    os.replace(tmp, manifest_path)
    missing = int((df["dim"] == 0).sum())
    print(f"Phase 5 complete. Pages with no vector: {missing}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
