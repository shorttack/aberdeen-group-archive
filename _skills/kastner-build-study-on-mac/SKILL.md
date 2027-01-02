---
name: kastner-build-study-on-mac
description: "Build a longitudinal study for Pete Kastner's Aberdeen archive with Mac-local writing. Use when the user asks to build, draft, or run a longitudinal study on the Mac, hybrid, locally, offline, credit-light, or explicitly names this skill. Cloud orchestrates; Ollama Qwen 3.6-35B writes Kastner-voice narrative on the Mac. For the cloud-drafted variant, use kastner-longitudinal-study-builder instead."
license: MIT
metadata:
  author: pete-kastner
  version: '1.1'
---

# Build a Kastner Longitudinal Study on the Mac (Hybrid)

> **Who runs this.** Since January 1, 2027, Claude runs the archive, working directly on Pete's Mac. This skill was first written for Perplexity. Where an older passage still says `pc bash -- '...'`, run the command itself; for `pc push` or `pc pull`, copy the file; "sandbox", "workspace" and "bridge" all mean this Mac. Work files go in `~/Archive/Claude-Only/work/`, backups in `~/Archive/Claude-Only/backups/`. `~/Archive/Perplexity_Only/` holds older material: read it, do not add to it. What needs Pete's approval has not changed.

## When to Use This Skill

Load when the user asks to build a longitudinal study for the Aberdeen archive with **Mac-local writing**: "build the X study on the Mac", "hybrid longitudinal study", "run it locally", "draft it on Ollama", "keep it credit-light", "use Qwen for the writing", or explicit reference to this skill.

For the **cloud-drafted** variant of the same three-phase flow (Mode A: dossier → v2 → narrative), use `kastner-longitudinal-study-builder`. The two skills share evidence discipline, alias-map protocol, and safety rules; they differ only in who writes.

**Do not load** for ordinary queue ingest, PDF extraction, Pass C scoring, generic DuckDB lookups, or Mode B archive/wiki integration.

## Runtime Split (this is what makes this skill different)

Three actors, one deliverable. Never blur their roles.

| Actor | Runtime | Does | Does NOT do |
|---|---|---|---|
| **Cloud (you, Claude)** | Frontier cloud model | Plan the study; issue task briefs to Mac workers; retrieve external material (web + `kastner-restricted-sources`); assimilate worker outputs; QA before Pete review | Write Kastner-voice prose; touch `_master_*.csv` |
| **Ollama on Mac** | `qwen3.6:35b-mlx` (ranked 1st of 5 in the 2026-09-06 bakeoff) | Author the Phase 3 Kastner-voice narrative; run local `kw ask` synthesis; extract long verbatim quotes | Web retrieval; any dossier assembly requiring external material |
| **Hybrid / PPLX** (optional; only if Pete runs it) | PPLX Qwen 3.6 35B via Perplexity Mac app | Bounded interactive reads over a single local file; fallback for `kw ask` when the sandbox blocks localhost; dossier-chunk retrieval | Any writing (Kastner-voice or otherwise); Pass C scoring |

**The rule:** Ollama writes. Cloud and PPLX do everything else. If a step doesn't clearly belong to one actor, stop and ask before improvising.

Authority for the underlying runtime doctrine is `local-model-upgrade-gates` Gate 6 in `_skills/` of `shorttack/aberdeen-group-archive`. This skill's split resolves Gate 6 workload 4 (Kastner-voice narrative drafting) in favor of Ollama Qwen 3.6-35B as of Pete's 2026-09-06 five-model bakeoff.

## Non-Negotiable Safety Rules

Inherited verbatim from `kastner-longitudinal-study-builder`:

1. Do not change the number of master CSV files without Pete's explicit permission.
2. Do not change the number of columns in any master CSV without Pete's explicit permission.
3. Do not change the Mac or repo locations of any master CSV without Pete's explicit permission.
4. Value-only row edits still require dry-run, explicit review, backup, and audit.
5. Default to read-only evidence gathering. Do not write archive files until Pete approves the specific write plan.

Canonical paths:

- Archive repo / masters: `/Users/scott/Desktop/Archive/aberdeen-group-archive`
- Wiki repo / query target: `/Users/scott/Repos/kastner-aberdeen-wiki`
- DuckDB: `/Users/scott/Repos/kastner-aberdeen-wiki/db/kastner.duckdb`

## Required Reading

Before dispatching any work to the Mac, ensure you have:

- **Voice spec** — `Perplexity_Reference/kastner_voice_prompt_v1.md` in the archive repo folder on the Mac (git-ignored, not on GitHub). Read it there if not already in context. Include the full spec text in every Ollama write brief (the Mac worker cannot load Perplexity skills).
- **Alias maps** — reuse `alias-maps/entity_alias_map_v1_<cluster>_only.csv` per the `kastner-longitudinal-study-builder` "Entity Alias Map" section. Do not rebuild clusters from scratch. Honor `KEEP_SEPARATE` judgment flags.
- **Evidence discipline** — the parent skill's rules on synthetic-study marking, Pete-supplied v2 material, and citation format apply unchanged. Read the parent skill if you need the specifics.

## The Three-Phase Flow (Mode A)

Same three phases as the parent skill. What changes is which actor does each phase.

### Phase 1 — Dossier (unchanged from parent, cloud-executed)

Goal: chapter-mapped read-only dossier. **You (cloud) do this** exactly as the parent skill describes — SQL extraction, alias resolution, chapter inventories, prescience layer, gaps note. The Mac provides the SQL runner; you provide the assembly.

Include external material fetched during this phase:
- **Public web** — cloud retrieval, cited normally
- **`kastner-restricted-sources`** — cloud reads via GitHub (private repo, credentialed access), cited to the vault path

Share the dossier as `<TOPIC>_DOSSIER_v1.md`. **Pause.** Pete may return an enriched v2.

### Phase 2 — v2 ingest (unchanged, cloud-executed)

Read Pete's returned `_v2` in full. Verify new `study_id`s resolve; flag unverified. Treat Pete-supplied biographical facts as authoritative.

### Phase 3 — Narrative on the Mac (the hybrid difference)

**Ollama `qwen3.6:35b-mlx` authors the narrative.** Use this exact tag; `qwen3.6:35b-a3b` ranked second and is not the default. You dispatch, receive, and QA.

Numbered protocol:

1. **Assemble the write brief.** One markdown file, saved as `~/Archive/Claude-Only/work/write_brief_<TOPIC>_<TIMESTAMP>.md` on the Mac. It contains:
   - The complete `kastner_voice_prompt_v1.md` text (Ollama has no skill loader)
   - The v2 dossier as the sole factual source
   - The thesis Pete specified
   - Citation-tag rule: `[study-<id>]` inline immediately after each sentence carrying that evidence
   - Explicit "do not invent study_ids" and "do not paraphrase Pete-supplied facts"
   - Target: full-length draft, no length cap unless Pete set one
2. **Run the writing pass** with Ollama on this Mac, in the background:
   ```bash
   ollama run qwen3.6:35b-mlx < ~/Archive/Claude-Only/work/write_brief_<TOPIC>_<TIMESTAMP>.md > ~/Archive/Claude-Only/work/narrative_<TOPIC>_v1.md
   ```
3. **Wait for it to finish.** Large narratives may take a long time. Do not poll.
4. **Assimilate.** Read `~/Archive/Claude-Only/work/narrative_<TOPIC>_v1.md`. Then QA against the Ollama-Output Audit Checklist below.
5. **Convert citations.** Run `references/convert_citations.py` from the parent skill on the inline-tag draft to produce Unicode-superscript numbers and an end `## Citations` section. Do not renumber by hand.
6. **Share the narrative** as `<TOPIC>_NARRATIVE_v1.md`. Reuse the same `share_file` `name` on rewrites for version history.

**Rewrites** (voice, citation format, length) repeat steps 1-6 with an incremented brief version.

## Ollama-Output Audit Checklist (Phase 3 assimilation)

Before sharing the narrative, verify:

- [ ] Every `[study-<id>]` tag resolves in `v_studies` (or is a Pete-supplied v2 fact that Pete accepted as authoritative without a citation)
- [ ] No fabricated study_ids — grep the draft for `study-` and diff against the dossier's study_id index
- [ ] Voice-spec compliance: first-person throughout; correct we/I split; thesis stated in a prologue and returned to; at least one "what I got wrong" reckoning
- [ ] No hedge-diction leakage ("somewhat," "perhaps," "it could be argued")
- [ ] Concrete numbers where the dossier supplies them
- [ ] Synthetic studies (`2026-*`, `volume-1-*`) cited as scaffolding, not period-primary
- [ ] Temporal calibration: period sections use period vocabulary
- [ ] No cloud-model tells (Ollama Qwen 3.6-35B occasionally emits "As an AI" prefaces or refuses on ambiguous prompts; strip on assimilation, do not silently patch — flag to Pete)

Failed check → return to Ollama with a targeted rewrite brief citing the failed item, not a full regen.

## Escalation Rules

Return the workload to cloud drafting (parent skill Phase 3) only if:

- Ollama fails the audit checklist twice in a row on the same criterion after targeted rewrites
- The dossier exceeds Ollama's practical context window and chunked writing produces incoherent chapter transitions Pete rejects
- Pete explicitly says to switch runtimes

Every escalation is a decision-log entry in the archive repo. Do not silently fall back.

## Companion Skills

Load alongside as needed:

- `kastner-longitudinal-study-builder` — parent skill; reuse its Phase 1 SQL patterns, alias-map section, six-gate flow, and worked Databases example
- `duckdb-queries` — read-only SQL and `kw ask`
- `kastner-archive-pipeline` — rebuild implications, phase discipline
- `local-model-upgrade-gates` — Gate 6 authority, workload-4 verdict record
- `kastner-github` — for committing narratives or dossiers back to the archive

## Example Prompts

- "Build the SAP study on the Mac using this skill."
- "Do a hybrid longitudinal build for HP — cloud dossier, Ollama narrative."
- "Rerun the narrative locally; the cloud draft is too hedge-y."
- "Give me a credit-light build for the Compaq/Dell longitudinal."
