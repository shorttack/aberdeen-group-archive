"""_llm_helper_v5.py - writes the summaries on wiki pages (Phase 3). Importable, not a command.

v5 (2026-12-24):
  - The model comes from ../local_models_v1.py ("wiki"), not from a string here.
  - All pages are written locally. Study pages used to go to a `pplx` command this Mac does not have, so none was written.
  - "think": False is a top-level field. Helper v1, which Phase 3 still imported, nested it under "options", where
    Ollama ignores it: the model spent its whole allowance thinking, and all 348 summaries came back blank.
  - A blank answer is a failure and is retried, not saved.
  - The prompts forbid inferring forecasts, and citations are checked against what was supplied.
  - Prescience scores and their rationales are no longer shown to the model; with them it reported hindsight as
    forecasts and recited scores. The pages still print the scores beside each observation.
_llm_helper_v4.py stays as it was: the scoring scripts take their provenance label from it.
"""
from __future__ import annotations
import json, re, sys, time, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import local_models_v1 as lm
WIKI_MODEL = lm.model("wiki")
OPTIONS = {"temperature": 0.3, "num_ctx": 16384, "num_predict": 1000}
LIMIT_GB = 40  # the model runner keeps old prompts in memory; unload it before the Mac swaps
calls = 0

def _post(path, d, t=300):
    return json.load(urllib.request.urlopen(urllib.request.Request(f"{lm.OLLAMA}/{path}", json.dumps(d).encode(), {"Content-Type": "application/json"}), timeout=t))

def _guard():
    global calls; calls += 1
    if calls % 10 == 0 and any(m["name"] == WIKI_MODEL and m["size"] > LIMIT_GB * 1e9 for m in lm.get("api/ps").get("models", [])):
        _post("api/generate", {"model": WIKI_MODEL, "keep_alive": 0}); time.sleep(3)

def summarize(prompt: str, system: str, retries: int = 2) -> dict:
    """Returns {ok, text, error, model}. Blank or cut-off text is not ok."""
    err = ""
    for i in range(retries + 1):
        try:
            _guard()
            r = _post("api/generate", {"model": WIKI_MODEL, "prompt": prompt, "system": system, "stream": False, "think": False, "keep_alive": "30m", "options": {**OPTIONS, "seed": i + 1}})
            t = (r.get("response") or "").strip()
            if t and r.get("done_reason") != "length": return {"ok": True, "text": t, "error": "", "model": WIKI_MODEL}
            err = "cut off" if t else "blank answer"
        except Exception as e: err = f"{type(e).__name__}: {e}"; time.sleep(2 ** i)
    return {"ok": False, "text": "", "error": err, "model": WIKI_MODEL}

def check_citations(text: str, allowed: dict[str, str]) -> tuple[str, int]:
    """allowed maps a citation as supplied ('OBS-003' or '7') to what the page should show. Anything else cited is removed and counted."""
    bad = 0; key = {k.lower(): v for k, v in allowed.items()}
    def fix(m):
        nonlocal bad; out = []
        for c in re.split(r"\s*[,;]\s*", m.group(1)):
            if c.lower() in key: out.append(key[c.lower()])
            else: bad += 1
        return " ".join(out)
    text = re.sub(r"\[((?:obs-\w+|\d{1,2})(?:\s*[,;]\s*(?:obs-\w+|\d{1,2}))*)\]", fix, text, flags=re.I)
    return re.sub(r"[ \t]+([.,;])", r"\1", text), bad

RULES = """ Ground every statement ONLY in the material supplied; add nothing from general knowledge. Cite the number or ID in [brackets] shown at the start of the observation for every specific fact, exactly as written. A forecast is a statement about the future made at the time. Hindsight is not one: a memoir or a later account that says how things turned out must not be described as predicting it. If the material contains no forecast, do not infer one, and leave the subject out entirely: never write that the material contains no forecasts. Mention later outcomes only where the material states them. No marketing language, no headings."""
SYSTEM_PROMPT_ENTITY = "You are a careful research analyst summarizing an entity (company, vendor, organization, or person) from Aberdeen Group's archive. Write 3-5 short paragraphs." + RULES
SYSTEM_PROMPT_TECH = "You are a careful research analyst summarizing a technology from Aberdeen Group's archive. Write 3-5 short paragraphs covering, where the material allows: what it is, when it first appears, key vendors, how it was adopted." + RULES
SYSTEM_PROMPT_STUDY = "You are a careful research analyst summarizing a specific Aberdeen Group study. Write 3-5 short paragraphs: what the study examined, its key findings and, only where the material states them, its forecasts and how they turned out." + RULES
