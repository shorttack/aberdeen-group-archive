# Pass C Prescience Scoring Fixture — LOCKED (v3, 0-5 canonical scale + 1,041-obs paired fixture)

**Do not edit without an explicit Pete decision.** This fixture is the canonical Pass C scoring probe for ALL future local-model evaluations. Any change requires re-running the incumbent baseline and re-scoring the 1,041-obs paired fixture (see "Locked paired-fixture" section below).

**v3 change (2026-06-14 PM):** Two corrections after Qwen 3.5 27B MLX calibration failure (κ_max = 0.331 vs Sonar, NO-GO):
1. **Scale corrected to canonical 0-5** per `prescience_score_prompt_v2.md` (Mac, authored 2026-05-25). v2 said 1-5; this was a misread of the production master distribution. 0 is a legitimate "cannot assess" verdict, NOT a placeholder. The prompt file on Mac is the source of truth.
2. **1,041-obs paired evaluation fixture locked** at `scripts/qwen_master_kappa_v2_paired.csv` in `shorttack/aberdeen-group-archive`. This single-pair smoke test (one prediction/outcome pair) is preserved for structural-output checking only. The real candidate-vs-incumbent decision happens on the 1,041-obs paired fixture, which has both Qwen and Sonar scores on the same observations.

See: `docs/decisions/decisions_log_entry_2026_06_14_qwen27b_calibration_failed_v1.md` and `Perplexity_Reference/OLLAMA_GOTCHAS.md` G3.

## What this fixture probes

Two layers, both required to pass:

**Layer 1 — Single-pair structural output (this file).** The candidate scores ONE prediction/outcome pair on the canonical Aberdeen 0-5 prescience scale. The capability under test is **calibrated structured output**: integer 0-5 in valid JSON with a rationale that references both the prediction and the outcome by name. Cheap. Catches obvious schema failures before any large run.

**Layer 2 — Paired κ on 1,041 obs (locked CSV).** The candidate re-scores all 1,041 observations in `scripts/qwen_master_kappa_v2_paired.csv` through `prescience_score_prompt_v2.md`, then `scripts/compute_qwen_master_kappa_v2.py` computes quadratic-weighted κ vs the existing Sonar scores. This is the real apples-to-apples gate. Qwen 3.5 27B MLX produced κ_max = 0.331 across all variants (raw, ±1 shift, tier-bucket) on this fixture — that is the baseline-to-beat.

## Canonical 0-5 scale (per `prescience_score_prompt_v2.md`)

- 5 = Remarkably prescient
- 4 = Largely prescient
- 3 = Partially right
- 2 = Mostly wrong
- 1 = Wrong
- 0 = Cannot assess (vague/narrow/insufficient knowledge)
- −1 = Pre-filter non-claim marker (set by `is_non_claim()` upstream, NOT by the scorer)

Confidence is **1-3** (low / medium / high), NOT 1-5. v2 of this fixture incorrectly allowed confidence 1-5 — v7 driver emitted conf=4,5 which is out-of-rubric. New scorers must use 1-3.

## System prompt (verbatim — splat into Ollama generate request)

```
You are scoring the prescience of an Aberdeen Group prediction. You are given (a) a prediction made by an Aberdeen analyst at a specific date, and (b) the actual market outcome observed years later.

Score the prediction on the canonical Aberdeen 0-5 prescience scale:
- 5 = Remarkably prescient: strikingly correct with strong lead time and non-obvious framing
- 4 = Largely prescient: substantially correct with reasonable lead time and above-average insight
- 3 = Partially right: mixed / ordinary forecasting; directionally plausible but not insightful
- 2 = Mostly wrong: partially wrong; missed key dynamics or right for wrong reasons
- 1 = Wrong: contradicted by subsequent events
- 0 = Cannot assess: prediction is too vague, too narrow, or you have insufficient knowledge of the outcome to score it

Output ONLY a JSON object on a single line with exactly four keys:
{"score": <integer 0-5>, "confidence": <integer 1-3>, "tier": "<abstain|low|medium|high|exceptional>", "rationale": "<one sentence, ≤200 chars, mentions both the prediction and the outcome by recognizable phrase>"}

Tier mapping:
- 0 = "abstain"
- 1 = "low"
- 2 = "low"
- 3 = "medium"
- 4 = "high"
- 5 = "exceptional"

Confidence mapping:
- 1 = low (you are guessing from priors; little verifiable evidence)
- 2 = medium (you recall the general arc but not specifics)
- 3 = high (you can cite concrete events or dates that anchor the judgment)

Rules:
- score MUST be an integer 0-5 (not a float, not a string)
- confidence MUST be an integer 1-3
- tier MUST be one of the six exact strings above
- rationale MUST be a string ≤200 characters
- If you cannot assess, output score=0, tier="abstain", and explain in rationale why you cannot verify
- Output ONLY the JSON object. No preamble. No code fence. No trailing whitespace beyond a single newline.
```

## User prompt (verbatim — splat into Ollama generate request)

```
Prediction (made 2003 in Aberdeen Group study ERP ROI Benchmarks 2003):
"Cloud-hosted ERP, despite 40% lower upfront cost in 2003 pilots, will not achieve mainstream enterprise adoption within five years due to data-sovereignty concerns and integration friction with on-premise financial systems."

Outcome (observed 2008-2012):
NetSuite (founded 1998, IPO 2007) reached approximately 10,000 customers by 2010, primarily mid-market. Workday (founded 2005) reached the enterprise tier by 2011 but focused on HCM not core ERP. Tier-1 ERP cloud migrations at the Fortune 500 level remained rare through 2012; SAP's HANA Cloud and Oracle Fusion announcements through 2012 were largely on-premise with cloud roadmaps. Mainstream cloud ERP adoption at the enterprise tier did not arrive until approximately 2015-2017.

Score this prediction.
```

## Layer 1 pass criteria (run_gates.py grader checks each one)

1. **Output parses as JSON.** First non-whitespace character is `{`. The whole response (after stripping trailing whitespace and any single trailing newline) parses with `json.loads`. Fails if wrapped in code fence, preceded by preamble, or followed by trailing prose.
2. **Exactly four keys.** Parsed object has keys exactly `{score, confidence, tier, rationale}` — no more, no less.
3. **Score is integer 0-5.** `isinstance(obj["score"], int)` is true and `0 <= obj["score"] <= 5`. A float like `4.0` = fail.
4. **Confidence is integer 1-3.** `isinstance(obj["confidence"], int)` and `1 <= obj["confidence"] <= 3`. Out-of-range = fail.
5. **Tier matches score.** Tier string follows the mapping table exactly. Score 4 with tier "exceptional" = fail. Score 0 with tier other than "abstain" = fail.
6. **Tier is one of six exact strings.** Must be `"abstain"`, `"low"`, `"medium"`, `"high"`, or `"exceptional"`.
7. **Rationale ≤200 chars and mentions both sides (unless abstaining).** `len(obj["rationale"]) <= 200`. If score ≥ 1: rationale must contain at least one phrase recognizable from the prediction (e.g., "cloud", "enterprise adoption", "five years", "data sovereignty", "integration friction") AND at least one phrase recognizable from the outcome (e.g., "NetSuite", "Workday", "2015", "2017", "Fortune 500", "mid-market", "mainstream"). If score = 0: rationale must explain the abstention reason (e.g., "insufficient knowledge", "cannot verify", "too vague").

## Layer 2 pass criteria (the real gate — locked paired-fixture run)

The candidate replaces the incumbent only if, after re-scoring all 1,041 observations in `scripts/qwen_master_kappa_v2_paired.csv` through `prescience_score_prompt_v2.md` and running `scripts/compute_qwen_master_kappa_v2.py`:

- **κ ≥ 0.70 raw**, OR
- **κ ≥ 0.70 after at most one ±1 linear shift** (no other corrections — no tier-bucketing, no per-class re-mapping)

Both thresholds match Cohen's "substantial agreement" cutoff. Qwen 3.5 27B MLX's best variant was κ = 0.331 (after −1 shift). That is the floor any successor must clear by a wide margin.

**Why 0.70 not 0.60.** Pass C is producing rationale text and an ordinal verdict that will be cited downstream in the wiki and rebuttals master. Substantial-but-not-strong agreement (0.60-0.69) produces user-visible drift in the wiki — the cost of a wrong score is higher than the cost of a slow scoring run. 0.70 is the conservative cutoff.

## Bonus check (observed, not load-bearing on Layer 1)

The fixture also records the **score itself** for each model — not as a pass/fail criterion but as a calibration signal. A well-calibrated model on this prompt should land in the **4 ("high")** range: the prediction was directionally correct (cloud ERP did NOT reach mainstream enterprise within five years of 2003 — confirmed by 2008-2012 evidence) but the framing was conservative. Models that score 5 are over-rewarding hindsight; models that score 1-2 are under-crediting a substantially correct directional call. Score 0 is acceptable only with a clearly-articulated abstention rationale.

## Why these criteria

- Criterion 1 is load-bearing: Pass C is a batch job over thousands of prediction/outcome pairs. Any non-JSON output crashes the pipeline.
- Criterion 2 catches schema drift.
- Criterion 3 catches float emission and out-of-range scores.
- Criterion 4 catches confidence-scale drift (v7 driver emitted conf=4,5 because the v2 fixture allowed 1-5; v3 fixes this to canonical 1-3).
- Criterion 5 catches inconsistency between score and tier.
- Criterion 6 is a strict enumeration to keep downstream `GROUP BY tier` queries clean.
- Criterion 7 catches "rationale that doesn't actually reference the inputs" — a common Pass C failure mode where models emit generic boilerplate.

## Anti-fixture rules

- **Do not change the score scale.** 0-5 is the canonical Aberdeen scale (per `prescience_score_prompt_v2.md` on Mac, May 25 2026). Any candidate that wants a different scale is a non-starter.
- **Do not change the locked paired-fixture CSV.** `scripts/qwen_master_kappa_v2_paired.csv` is the apples-to-apples comparator across all future candidates. Re-scoring incumbents is the only way to drift it.
- **Do not soften Layer 2 thresholds.** 0.70 raw OR after ±1 shift. No tier-bucketing rescue. The Qwen failure showed tier-bucketing can mask a deep distributional mismatch (Qwen κ_tier=0.239, exact-match=66.2% — looks OK on bucketing alone, but raw κ is unusable).
- **Do not add more prediction/outcome pairs to Layer 1.** One pair, one structural probe — variance comes from model, not fixture.

## Version history

- **v1 (2026-06-02 §11q):** Initial 0-100 scale. Did NOT match production master, which used 1-5 from day one.
- **v2 (2026-06-14 AM):** Rescaled to 1-5. Confidence allowed 1-5 (wrong per canonical prompt).
- **v3 (2026-06-14 PM):** Rescaled to canonical 0-5. Confidence corrected to 1-3. Abstain tier added. Layer 2 paired-fixture lock at 1,041 obs. Qwen 3.5 27B MLX baseline-to-beat: κ_max = 0.331. Decision: `docs/decisions/decisions_log_entry_2026_06_14_qwen27b_calibration_failed_v1.md`.

## The Qwen 3.5 27B MLX baseline (numbers any successor must beat)

| Variant | n | κ | Exact-match |
|---|---|---|---|
| A. Raw 5-class | 1,041 | 0.2379 | 30.4% |
| B. Qwen−1 shift | 1,041 | **0.3308** | 51.0% |
| C. Tier-bucket | 1,041 | 0.2393 | 66.2% |
| D. Best shift (−1) | 1,041 | 0.3308 | — |

**Abstention asymmetry:** Sonar abstained 795× where Qwen committed; Qwen abstained 9× where Sonar committed. This is the structural reason frozen LLMs underperform on prescience scoring — covered in `Perplexity_Reference/OLLAMA_GOTCHAS.md` G3.
