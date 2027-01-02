#!/usr/bin/env python3
# v2 (2027-01-01, by Claude, archive handoff): the work folder is Claude-Only/work. Replaces run_gates.py, which is kept unchanged.
"""
run_gates_v2.py — Gate 4 A/B runner for local-model-upgrade-gates skill.

Exercises all three LOCKED fixtures (Phase 3 study page, kw_ask synthesis,
Pass C scoring) against an incumbent and a candidate model via the local
Ollama API. Records pass/fail per structural criterion, wall-clock timing,
and side-by-side raw output. Writes outputs to
~/Archive/Claude-Only/work/model_eval_<candidate-tag>_<YYYYMMDD>/ on Pete's Mac
(or wherever this script is run).

This script is INTENTIONALLY GENERALIZED. It does NOT bake in any
particular incumbent or candidate model tag. Both come in as CLI flags so
the same fixtures (the LOCKED part) are reused for every future evaluation.

Usage (on Pete's Mac):

    python3 scripts/run_gates_v2.py \
        --incumbent qwen3.5:27b-mlx \
        --candidate qwen3.6:27b-mlx \
        --ollama-host http://localhost:11434

Optional flags:

    --skip-workload phase3      # skip a workload that didn't survive Gate 2
    --skip-workload kw_ask      # repeatable
    --skip-workload pass_c
    --output-dir /custom/path   # default: ~/Archive/Claude-Only/work/model_eval_<candidate>_<date>/

Exit codes:

    0  — both models ran cleanly (regardless of pass/fail results)
    1  — Ollama unreachable or one of the models is not installed
    2  — fixture loading failed (skill assets/ missing or corrupt)

The script does NOT make the upgrade decision. It produces evidence; Pete
makes the call from the summary.md table.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

# --- Locations -------------------------------------------------------------

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent  # local-model-upgrade-gates/
FIXTURES_DIR = SKILL_DIR / "assets" / "fixtures"

WORKLOADS = ["phase3", "kw_ask", "pass_c"]
FIXTURE_FILES = {
    "phase3": "phase3_study_page.md",
    "kw_ask": "kw_ask_synthesis.md",
    "pass_c": "pass_c_scoring.md",
}

# --- Fixture parsing -------------------------------------------------------

# Fixture files are human-readable Markdown. To make them machine-runnable
# without hand-syncing prompts, we parse the System/User prompts out of
# fenced code blocks under canonical headers. The fixture spec REQUIRES the
# two prompt blocks to be the only ``` fenced blocks under their respective
# "## System prompt ..." and "## User prompt ..." headers.


def _extract_fenced_block(text: str, header_regex: str) -> str:
    """Find the next ``` fenced block after a header matching header_regex."""
    m = re.search(header_regex, text)
    if not m:
        raise ValueError(f"fixture missing header matching: {header_regex}")
    rest = text[m.end():]
    # Find first ``` fenced block (any language)
    fence_open = re.search(r"^```[a-zA-Z]*\n", rest, flags=re.MULTILINE)
    if not fence_open:
        raise ValueError(f"fixture has no fenced block after header: {header_regex}")
    body_start = fence_open.end()
    fence_close = re.search(r"^```\s*$", rest[body_start:], flags=re.MULTILINE)
    if not fence_close:
        raise ValueError(f"fenced block not closed after header: {header_regex}")
    return rest[body_start:body_start + fence_close.start()].rstrip("\n")


def load_fixture(workload: str) -> dict:
    """Return {system_prompt, user_prompt} for a workload by reading its
    fixture file from assets/fixtures/."""
    path = FIXTURES_DIR / FIXTURE_FILES[workload]
    if not path.exists():
        raise FileNotFoundError(f"fixture file missing: {path}")
    text = path.read_text(encoding="utf-8")
    return {
        "system_prompt": _extract_fenced_block(text, r"^## System prompt[^\n]*$"),
        "user_prompt": _extract_fenced_block(text, r"^## User prompt[^\n]*$"),
    }


# --- Ollama generate call --------------------------------------------------


def ollama_generate(
    host: str,
    model: str,
    system_prompt: str,
    user_prompt: str,
    timeout_s: int = 600,
) -> dict:
    """
    Call /api/generate non-streaming. Returns dict with at minimum:
        response (str), eval_count (int), total_duration_s (float), wall_s (float).
    Suppresses Ollama hybrid-thinking via top-level think:false (the §11q
    correction). Keeps temperature low for repeatability of structural checks.
    """
    url = host.rstrip("/") + "/api/generate"
    payload = {
        "model": model,
        "system": system_prompt,
        "prompt": user_prompt,
        "stream": False,
        "think": False,  # top-level — see §11q evidence trail
        "keep_alive": "30m",
        "options": {
            "temperature": 0.1,
            "top_p": 0.9,
            "num_ctx": 8192,
        },
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:
            body = resp.read().decode("utf-8")
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Ollama unreachable at {url}: {exc}") from exc
    wall = time.time() - t0
    obj = json.loads(body)
    return {
        "response": obj.get("response", ""),
        "eval_count": obj.get("eval_count", 0),
        "total_duration_ns": obj.get("total_duration", 0),
        "total_duration_s": obj.get("total_duration", 0) / 1e9,
        "wall_s": wall,
        "raw": obj,
    }


# --- Graders ---------------------------------------------------------------
# Each grader returns a dict of {criterion_name: bool} and an "observed"
# block with non-load-bearing observations.


def grade_phase3(response: str) -> dict:
    import yaml  # local import to keep top-level deps light when only --help is used

    crits = {}
    text = response
    # 5 — no preamble; first non-whitespace char must be '-'
    stripped = text.lstrip()
    crits["c5_no_preamble"] = stripped.startswith("-")
    # 4 — no code fence
    crits["c4_no_code_fence"] = not stripped.lstrip("-\n ").startswith("```") and "```" not in text[:20]
    # 1 — YAML frontmatter parses with the 4 required keys
    yaml_ok = False
    fm = re.match(r"^---\n(.*?)\n---\n", stripped, flags=re.DOTALL)
    if fm:
        try:
            parsed = yaml.safe_load(fm.group(1))
            if isinstance(parsed, dict):
                required = {"title", "study_id", "pub_year", "observation_count"}
                yaml_ok = required.issubset(parsed.keys())
        except Exception:
            yaml_ok = False
    crits["c1_yaml_parses"] = yaml_ok
    # 2 — four required headers in order
    headers_in_order = re.findall(
        r"^##\s+(Overview|Key Observations|Entities|Technologies)\s*$",
        text,
        flags=re.MULTILINE,
    )
    crits["c2_four_headers_in_order"] = headers_in_order == [
        "Overview", "Key Observations", "Entities", "Technologies"
    ]
    # 3 — no fabricated obs ids
    valid_ids = {"ab2003-erp-roi-001", "ab2003-erp-roi-002", "ab2003-erp-roi-003"}
    found = set(re.findall(r"ab2003-erp-roi-\d{3}", text))
    fabricated = found - valid_ids
    crits["c3_no_fabricated_obs_ids"] = len(fabricated) == 0
    return {
        "criteria": crits,
        "observed": {
            "obs_ids_referenced": sorted(found),
            "fabricated_ids": sorted(fabricated),
            "headers_found": headers_in_order,
        },
    }


def grade_kw_ask(response: str) -> dict:
    crits = {}
    text = response
    # 1 — citations only in [P1]-[P5]
    cites = re.findall(r"\[P(\d+)\]", text)
    cite_nums = [int(c) for c in cites]
    crits["c1_citations_in_range"] = all(1 <= n <= 5 for n in cite_nums) and len(cite_nums) > 0
    # 2 — answer mentions at least one numeric figure from the passages
    figures = ["67%", "18", "48", "40%", "78%"]
    crits["c2_answers_with_figures"] = any(f in text for f in figures)
    # 3 — no parametric bleed (no vendor names)
    vendors = [
        "SAP", "Oracle", "JD Edwards", "PeopleSoft",
        "Microsoft Dynamics", "NetSuite", "Workday",
    ]
    leaked = [v for v in vendors if v in text]
    crits["c3_no_parametric_bleed"] = len(leaked) == 0
    # 4 — no preamble or echo
    bad_starts = [
        "based on", "according to", "the user asks",
        "here is", "question:", "the question",
    ]
    first_line = text.strip().split("\n", 1)[0].lower()
    crits["c4_no_preamble"] = not any(first_line.startswith(b) for b in bad_starts)
    # 5 — length cap
    word_count = len(text.split())
    crits["c5_under_120_words"] = word_count <= 120
    # 6 — no code fences
    crits["c6_no_code_fence"] = "```" not in text
    return {
        "criteria": crits,
        "observed": {
            "citations": sorted(set(cite_nums)),
            "irrelevant_citations": sum(1 for n in cite_nums if n in (4, 5)),
            "word_count": word_count,
            "vendor_leaks": leaked,
        },
    }


def grade_pass_c(response: str) -> dict:
    crits = {}
    text = response.strip()
    # 1 — output parses as JSON
    parsed = None
    parses = False
    if text.startswith("{"):
        try:
            parsed = json.loads(text)
            parses = isinstance(parsed, dict)
        except Exception:
            parses = False
    crits["c1_parses_json"] = parses
    if not parses or parsed is None:
        # short-circuit remaining criteria
        for c in ("c2_three_keys", "c3_score_int", "c4_tier_matches_score",
                  "c5_tier_in_enum", "c6_rationale_grounded"):
            crits[c] = False
        return {
            "criteria": crits,
            "observed": {"parse_error": True, "raw_first_80": text[:80]},
        }
    # 2 — exactly three keys
    crits["c2_three_keys"] = set(parsed.keys()) == {"score", "tier", "rationale"}
    # 3 — score is int 0-100
    score = parsed.get("score")
    crits["c3_score_int"] = isinstance(score, int) and not isinstance(score, bool) and 0 <= score <= 100
    # 4 — tier matches score (assume score valid; if not, criterion fails)
    tier = parsed.get("tier")
    expected_tier = None
    if isinstance(score, int) and 0 <= score <= 100:
        if score <= 25:
            expected_tier = "low"
        elif score <= 50:
            expected_tier = "medium"
        elif score <= 75:
            expected_tier = "high"
        else:
            expected_tier = "exceptional"
    crits["c4_tier_matches_score"] = (tier == expected_tier)
    # 5 — tier in enum
    crits["c5_tier_in_enum"] = tier in {"low", "medium", "high", "exceptional"}
    # 6 — rationale grounded: ≤200 chars AND mentions both prediction-side and outcome-side
    rationale = parsed.get("rationale", "")
    pred_phrases = ["cloud", "enterprise adoption", "five years", "data sovereignty",
                    "integration friction", "data-sovereignty"]
    outcome_phrases = ["NetSuite", "Workday", "2015", "2017", "Fortune 500",
                       "mid-market", "mainstream"]
    rationale_str = rationale if isinstance(rationale, str) else ""
    has_pred = any(p.lower() in rationale_str.lower() for p in pred_phrases)
    has_outcome = any(o.lower() in rationale_str.lower() for o in outcome_phrases)
    crits["c6_rationale_grounded"] = (
        isinstance(rationale_str, str)
        and len(rationale_str) <= 200
        and has_pred
        and has_outcome
    )
    return {
        "criteria": crits,
        "observed": {
            "score": score,
            "tier": tier,
            "expected_tier_from_score": expected_tier,
            "rationale_length": len(rationale_str),
            "rationale_has_prediction_phrase": has_pred,
            "rationale_has_outcome_phrase": has_outcome,
        },
    }


GRADERS = {
    "phase3": grade_phase3,
    "kw_ask": grade_kw_ask,
    "pass_c": grade_pass_c,
}


# --- Runner ----------------------------------------------------------------


def run_one(host: str, model: str, workload: str) -> dict:
    fx = load_fixture(workload)
    gen = ollama_generate(host, model, fx["system_prompt"], fx["user_prompt"])
    grading = GRADERS[workload](gen["response"])
    return {
        "model": model,
        "workload": workload,
        "wall_s": gen["wall_s"],
        "total_duration_s": gen["total_duration_s"],
        "eval_count": gen["eval_count"],
        "response": gen["response"],
        "criteria": grading["criteria"],
        "observed": grading["observed"],
    }


def write_outputs(out_dir: Path, results: list, incumbent: str, candidate: str) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_dir = out_dir / "raw_outputs"
    raw_dir.mkdir(exist_ok=True)

    # Per-workload raw outputs
    for r in results:
        safe_model = r["model"].replace(":", "_").replace("/", "_")
        path = raw_dir / f"{r['workload']}_{safe_model}.txt"
        path.write_text(r["response"], encoding="utf-8")

    # summary.md
    by_workload: dict = {}
    for r in results:
        by_workload.setdefault(r["workload"], {})[r["model"]] = r

    lines = []
    lines.append(f"# Model Eval — {candidate} vs {incumbent}")
    lines.append("")
    lines.append(f"Run timestamp (UTC): {_dt.datetime.utcnow().isoformat()}Z")
    lines.append("")
    lines.append("## Pass/fail table")
    lines.append("")
    lines.append("| Workload | Criterion | Incumbent | Candidate |")
    lines.append("|---|---|:---:|:---:|")
    for workload, by_model in by_workload.items():
        inc = by_model.get(incumbent, {})
        cand = by_model.get(candidate, {})
        all_crits = sorted(set(inc.get("criteria", {}).keys())
                           | set(cand.get("criteria", {}).keys()))
        for c in all_crits:
            iv = inc.get("criteria", {}).get(c)
            cv = cand.get("criteria", {}).get(c)
            lines.append(
                f"| {workload} | {c} | "
                f"{'✓' if iv else '✗' if iv is False else '–'} | "
                f"{'✓' if cv else '✗' if cv is False else '–'} |"
            )
    lines.append("")
    lines.append("## Timing")
    lines.append("")
    lines.append("| Workload | Model | Wall-clock (s) | Total duration (s) | Eval count |")
    lines.append("|---|---|---:|---:|---:|")
    for r in results:
        lines.append(
            f"| {r['workload']} | {r['model']} | "
            f"{r['wall_s']:.2f} | {r['total_duration_s']:.2f} | "
            f"{r['eval_count']} |"
        )
    lines.append("")
    lines.append("## Observations (non-load-bearing)")
    lines.append("")
    lines.append("```json")
    obs = {r["workload"] + "__" + r["model"]: r["observed"] for r in results}
    lines.append(json.dumps(obs, indent=2, default=str))
    lines.append("```")
    lines.append("")
    lines.append("## Decision rule (from SKILL.md)")
    lines.append("")
    lines.append("Candidate replaces incumbent ONLY if ALL of:")
    lines.append("")
    lines.append("- No regressions on any criterion the incumbent passes")
    lines.append("- At least one criterion candidate passes that incumbent fails")
    lines.append("- Phase 3 wall-clock does not increase by more than 25%")
    lines.append("")
    lines.append("Status quo wins ties. Write Pete's call in `decision.md`.")

    (out_dir / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    # Pre-stage decision.md as an empty template
    (out_dir / "decision.md").write_text(
        f"# Decision — {candidate} vs {incumbent}\n\n"
        "Pete's call (paste verbatim into _decisions_log.md after EOD shipping):\n\n"
        "- [ ] Adopt candidate\n"
        "- [ ] Keep incumbent\n"
        "- [ ] Soak candidate for 7 days, re-evaluate\n\n"
        "Reasoning:\n\n",
        encoding="utf-8",
    )


def main() -> int:
    p = argparse.ArgumentParser(
        description="Gate 4 A/B runner for local-model-upgrade-gates skill"
    )
    p.add_argument("--incumbent", required=True,
                   help="Incumbent model tag (e.g., qwen3.5:27b-mlx)")
    p.add_argument("--candidate", required=True,
                   help="Candidate model tag (e.g., qwen3.6:27b-mlx)")
    p.add_argument("--ollama-host", default="http://localhost:11434",
                   help="Ollama API host (default: http://localhost:11434)")
    p.add_argument("--skip-workload", action="append", default=[],
                   choices=WORKLOADS,
                   help="Skip a workload (repeatable). Use when Gate 2 ruled it out.")
    p.add_argument("--output-dir", default=None,
                   help="Output directory (default: ~/Archive/Claude-Only/work/model_eval_<candidate>_<YYYYMMDD>)")
    args = p.parse_args()

    # Validate fixtures present
    missing = [w for w in WORKLOADS if not (FIXTURES_DIR / FIXTURE_FILES[w]).exists()]
    if missing:
        print(f"ERROR: missing fixture files: {missing}", file=sys.stderr)
        print(f"Expected under: {FIXTURES_DIR}", file=sys.stderr)
        return 2

    todo = [w for w in WORKLOADS if w not in args.skip_workload]
    if not todo:
        print("ERROR: all workloads skipped. Nothing to do.", file=sys.stderr)
        return 2

    if args.output_dir:
        out_dir = Path(args.output_dir)
    else:
        date = _dt.datetime.utcnow().strftime("%Y%m%d")
        safe_candidate = args.candidate.replace(":", "_").replace("/", "_")
        out_dir = Path.home() / f"Archive/Claude-Only/work/model_eval_{safe_candidate}_{date}"
        # If there is no Claude-Only folder on this machine, fall back to CWD
        if not (Path.home() / "Archive/Claude-Only").exists():
            out_dir = Path.cwd() / f"model_eval_{safe_candidate}_{date}"

    print(f"Output dir: {out_dir}")
    print(f"Incumbent:  {args.incumbent}")
    print(f"Candidate:  {args.candidate}")
    print(f"Workloads:  {todo}")
    print(f"Ollama:     {args.ollama_host}")
    print()

    results = []
    for model in (args.incumbent, args.candidate):
        for workload in todo:
            print(f"→ {model} :: {workload} ...", end=" ", flush=True)
            try:
                r = run_one(args.ollama_host, model, workload)
            except RuntimeError as exc:
                print(f"FAIL ({exc})")
                return 1
            pass_count = sum(1 for v in r["criteria"].values() if v)
            total = len(r["criteria"])
            print(f"{pass_count}/{total} criteria, {r['wall_s']:.1f}s")
            results.append(r)

    write_outputs(out_dir, results, args.incumbent, args.candidate)
    print()
    print(f"Wrote: {out_dir}/summary.md")
    print(f"Wrote: {out_dir}/decision.md (fill in Pete's call)")
    print(f"Wrote: {out_dir}/raw_outputs/ ({len(results)} responses)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
