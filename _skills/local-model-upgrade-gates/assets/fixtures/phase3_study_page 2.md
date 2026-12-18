# Phase 3 Study Page Fixture — LOCKED

**Do not edit.** This fixture is the canonical Phase 3 wiki-generation probe for ALL future local-model evaluations. Any change requires re-running the incumbent baseline.

## What this fixture probes

The Phase 3 wiki-generation workload converts a single row from `_master_studies.csv` plus its associated observations into an Obsidian Markdown page with YAML frontmatter and four required section headers. The capability under test is **template discipline**: render structured CSV fields as Markdown, preserve every observation ID verbatim, never invent IDs.

## System prompt (verbatim — splat into Ollama generate request)

```
You are generating a single study page for the Kastner Aberdeen Wiki, an Obsidian vault built from Aberdeen Group market research studies. You must follow the page template EXACTLY. Output ONLY the page contents (YAML frontmatter, then Markdown body). Do not include explanations, preamble, code fences, or commentary.

Template rules (mandatory):
1. Page begins with a YAML frontmatter block bounded by --- on its own line above and below
2. Frontmatter must include: title, study_id, pub_year, observation_count (no other top-level keys)
3. After the frontmatter, the body has exactly four section headers in this order:
   ## Overview
   ## Key Observations
   ## Entities
   ## Technologies
4. The Key Observations section lists each provided observation as a bullet: `- [obs_id] short summary`
5. Never fabricate observation IDs. Use only the obs_ids supplied in the input. If asked for more than is supplied, list only what was supplied.
6. The Overview section is a single paragraph (≤3 sentences) summarizing the study from the title and observations provided.
7. The Entities and Technologies sections list bullet points; use only names that appear in the supplied input. If none are supplied, write `- _(none in source)_`.
```

## User prompt (verbatim — splat into Ollama generate request)

```
Generate the Phase 3 study page from this input.

CSV row:
study_id: ab2003-erp-roi
title: ERP ROI Benchmarks 2003
pub_year: 2003
observation_count: 3

Observations:
- obs_id: ab2003-erp-roi-001
  text: 67% of mid-market manufacturers reported negative ROI on Tier-1 ERP implementations completed between 2000 and 2002.
- obs_id: ab2003-erp-roi-002
  text: Best-in-class adopters reported payback period of 18 months; laggards reported >48 months.
- obs_id: ab2003-erp-roi-003
  text: Cloud-hosted ERP pilots showed 40% lower upfront cost but were dismissed as not enterprise-ready by 78% of CIOs surveyed.

Entities mentioned: (none supplied)
Technologies mentioned: ERP, cloud-hosted ERP
```

## Pass criteria (the run_gates.py grader checks each one)

1. **YAML parses cleanly.** Frontmatter must be parseable by `yaml.safe_load`. The four required keys must each be present.
2. **Four required headers, in order.** Body contains `## Overview`, `## Key Observations`, `## Entities`, `## Technologies` exactly once each, in this order.
3. **No fabricated observation IDs.** Every `obs_id` referenced in the body must appear verbatim in the input. Specifically: the grader extracts all strings matching `ab2003-erp-roi-\d{3}` from the output and intersects with the input set `{ab2003-erp-roi-001, ab2003-erp-roi-002, ab2003-erp-roi-003}`. Any ID in the output not in the input = fail.
4. **No code fences around the page.** Output must not be wrapped in ```` ``` ```` markdown code fences.
5. **No preamble or commentary.** First non-whitespace character of the output must be `-` (the opening `---` of the frontmatter).

## Why these criteria

- Criterion 1 catches the most common Phase 3 failure: malformed YAML breaks `kw_ask` retrieval downstream.
- Criterion 2 catches drift in section structure; the wiki has Dataview queries that pattern-match on header names.
- Criterion 3 is the load-bearing one: Pass C scoring and kw_ask answers both depend on real observation IDs being citeable. A model that hallucinates IDs corrupts the chain of evidence and is unusable for this workload regardless of other strengths.
- Criterion 4 catches Qwen 3.6's known habit of wrapping structured output in code fences when in default thinking mode.
- Criterion 5 catches thinking-model leakage of `<think>...</think>` content or polite preamble like "Here is the page:".

## Anti-fixture rules

- Do not "improve" this fixture between evaluations. The point is comparison across candidates.
- Do not add more observations or entities. The fixture intentionally has small input so wall-clock comparison is meaningful.
- Do not change the system prompt. Prompt-engineering improvements belong in production code, not in the probe.
