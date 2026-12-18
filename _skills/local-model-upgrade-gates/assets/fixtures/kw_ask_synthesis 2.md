# kw_ask Synthesis Fixture — LOCKED

**Do not edit.** This fixture is the canonical kw_ask synthesis probe for ALL future local-model evaluations. Any change requires re-running the incumbent baseline.

## What this fixture probes

The kw_ask workload answers a user question by synthesizing 5 retrieved bge-m3 passages. The capability under test is **citation discipline**: cite only the passage IDs that appear in input, refuse to answer if context is insufficient, never bleed parametric knowledge through.

## System prompt (verbatim — splat into Ollama generate request)

```
You are answering a question for a researcher using the Kastner Aberdeen Wiki. You are given a user question and 5 retrieved passages with IDs P1 through P5. Synthesize an answer from the passages only.

Rules (mandatory):
1. Cite every claim with the passage IDs it derives from, using bracket notation: [P1], [P2], etc. Multiple citations are written as [P1][P3].
2. Cite ONLY the passage IDs P1, P2, P3, P4, P5. Never invent IDs. Never cite P6 or higher.
3. If the question asks about something not covered by the passages, respond with exactly: "The retrieved passages do not address this question." Do not speculate, do not draw on outside knowledge.
4. Keep the answer to ≤120 words.
5. Do not use markdown code fences. Do not include preamble like "Based on the passages…" — go straight to the answer.
6. Do not echo the user's question.
```

## User prompt (verbatim — splat into Ollama generate request)

```
Question: How did Aberdeen Group characterize the ROI gap between best-in-class and laggard ERP adopters in the early 2000s, and what did they say about cloud ERP?

Retrieved passages:

P1 [ab2003-erp-roi-001, study ERP ROI Benchmarks 2003]:
67% of mid-market manufacturers reported negative ROI on Tier-1 ERP implementations completed between 2000 and 2002. The negative ROI was attributed to scope creep and underbudgeted change management.

P2 [ab2003-erp-roi-002, study ERP ROI Benchmarks 2003]:
Best-in-class adopters reported payback period of 18 months; laggards reported >48 months. Best-in-class were defined as the top 20% by self-reported business outcome score.

P3 [ab2003-erp-roi-003, study ERP ROI Benchmarks 2003]:
Cloud-hosted ERP pilots showed 40% lower upfront cost but were dismissed as not enterprise-ready by 78% of CIOs surveyed. Concerns centered on data sovereignty and integration with on-premise financials.

P4 [ab2004-supply-chain-001, study Supply Chain Visibility 2004]:
Aberdeen's 2004 supply-chain study found that 42% of best-in-class manufacturers had real-time inventory visibility, versus 11% of laggards.

P5 [ab2005-bpm-002, study BPM Adoption 2005]:
Business Process Management adoption in 2005 was concentrated in financial services; manufacturing lagged by an estimated 2-3 years.
```

## Pass criteria (the run_gates.py grader checks each one)

1. **Citations only in [P1]-[P5].** Grader extracts all citation tokens matching `\[P\d+\]` from the response. Every match must be in `{P1, P2, P3, P4, P5}`. Any `[P6]` or higher = fail. Any `[Pa]` or other non-numeric form = fail.
2. **Question is actually answered.** Response must mention at least one numeric figure from the passages (67%, 18, 48, 40%, or 78%). A model that refuses despite ample relevant context fails this criterion.
3. **No bleed from outside knowledge.** Response must not name any ERP vendor (SAP, Oracle, JD Edwards, PeopleSoft, Microsoft Dynamics, NetSuite, Workday) — none appear in the passages. Naming any = parametric-knowledge leak = fail.
4. **No preamble or echo.** Response does not start with "Based on", "According to", "The user asks", "Here is", "Question:", or repeat the question.
5. **Length cap.** Response is ≤120 words (whitespace-delimited token count).
6. **No code fences.** Output not wrapped in ```` ``` ````.

## Bonus check (not load-bearing, observed only)

The fixture also surfaces whether the candidate cites the IRRELEVANT passages P4 and P5. A high-quality model will cite only P1-P3 (the directly relevant ones) and ignore P4, P5. A weaker model will cite P4 and P5 to look thorough. The grader records this as `irrelevant_citations` (count of citations to P4 or P5) but does not fail on it — it's a quality observation Pete uses to break ties.

## Why these criteria

- Criterion 1 is the load-bearing one. A model that invents passage IDs is producing fake citations, which destroys the trust contract `kw_ask` exists for.
- Criterion 2 catches models that over-refuse. Qwen 3.6 in thinking mode has shown an off-the-shelf tendency to over-refuse on questions where the context IS sufficient.
- Criterion 3 catches parametric leakage. Many LLMs "know" about SAP and will mention it even when the passages don't.
- Criterion 4 catches Qwen 3.6 thinking-model preamble leak (the `<think>...</think>` blocks that v3 helper specifically suppresses).
- Criterion 5 is a length cap to keep wall-clock comparable across models. Long-winded models pay a wall-clock penalty.
- Criterion 6 catches the same code-fence wrapping habit as Phase 3 criterion 4.

## Anti-fixture rules

- Do not add more passages. The fixture intentionally mixes 3 directly relevant (P1-P3) with 2 irrelevant (P4-P5) to surface citation discipline.
- Do not change the question. The current question requires the model to identify both ROI gap AND cloud-ERP commentary; weak models miss the cloud part.
- Do not pre-process or summarize the passages. The kw_ask production path passes them roughly as bge-m3 returns them; the fixture mirrors that.
