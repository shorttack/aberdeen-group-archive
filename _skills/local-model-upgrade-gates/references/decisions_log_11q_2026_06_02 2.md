# §11q — Qwen 3.6 27B-MLX upgrade attempted, rolled back

**Date:** 2026-06-02
**Workstream:** local LLM upgrade for Phase 3 / kw_ask / Pass C
**Outcome:** rollback to Qwen 3.5 27B-MLX. Skill `local-model-upgrade-gates` created from the evidence trail.

This file is the load-bearing source for why the skill exists. Future agents reading the skill should be able to come here and see exactly what failure mode the gates are designed to prevent.

## Sequence of events

1. **Trigger.** A Perplexity Events notification fired (Pete had subscribed to "new Qwen models"). The notification announced Qwen 3.6 27B, claimed better benchmarks than 3.5.
2. **Decision (pre-gate).** Pete approved a 3-point plan: wait 7 days on the wiki side, pull the model today, ship a refactor pack EOD. No paper review of the model's behavior was performed at this point.
3. **Installer v1 shipped.** `change_local_model_v1.sh` shipped to repo. Pete ran it. It failed at pre-flight 3 with `curl exit 56` — the script's `curl -fsS ... | grep -q PATTERN` under `set -o pipefail` returned exit 1 even when the grep matched, because grep's downstream success doesn't override curl's pipefail-triggered abort when no data was actually written to grep's stdin.
4. **Installer v2 shipped.** Fixed the curl/grep/pipefail pattern by downloading to a tempfile first, then grepping the file. v2 ran clean through `ollama pull qwen3.6:27b-mlx` (about 20 GB).
5. **First smoke test.** Pete's v2 transcript showed the model pulled but the smoke test returned an empty `response` field with `eval_count: 64`. The model was generating 64 tokens then emitting empty visible content.
6. **Root cause diagnosed.** Qwen 3.6 is a hybrid-thinking model and defaults to thinking-on. In Ollama 0.24+, the `think` flag MUST be at the top level of the generate request payload:

   ```json
   {"model": "...", "prompt": "...", "stream": false, "think": false, "options": {...}}
   ```

   The v1 helper `_llm_helper.py` placed `think: false` inside `options`. Wrong nesting was silently ignored. The model generated 64 tokens entirely inside a `<think>...</think>` block, ending with an empty visible response.
7. **Hotfix shipped.** `_llm_helper_v3.py` separated `LOCAL_TOPLEVEL = {"think": False, "keep_alive": "30m"}` from `LOCAL_OPTIONS` (sampling params), splatting LOCAL_TOPLEVEL into the request body at the top level. Three consumer scripts bumped (v5/v3/v6) to import from v3. Installer also bumped to v3 to include the helper bump in the same pull cycle.
8. **Second smoke test passed.** Qwen 3.6 generated visible content with `think:false` correctly suppressing the thinking block.
9. **Pete asked for paper comparison.** At this point — after ~3 hours of installer + helper bug-chasing and a 20 GB download — Pete asked: "compare 3.5 and 3.6 in the skills we need for wiki building and using." This is the comparison that should have happened BEFORE the pull.
10. **Paper finding.** Researched 3.5 vs 3.6 27B via Kaitchup + Artificial Analysis + Unsloth + Reddit. Key finding from Benjamin Marie at Kaitchup:
    - Qwen 3.6 is "significantly worse than Qwen 3.5 at following instructions" as measured by IFBench
    - Qwen 3.6 is "significantly worse on GPQA Diamond"
    - Qwen 3.6 wins on: agentic coding, AIME math, MMLU Pro
    - All three Pete workloads (Phase 3, kw_ask, Pass C) are instruction-following and template-discipline workloads. None are agentic-coding, math, or MMLU-style domains.
    - Source: `https://kaitchup.substack.com/p/qwen36-27b-vs-qwen35-27b-vs-gemma`
11. **Rollback decision.** Per the evidence above, 3.6 offered no measurable upside for Pete's workloads and was actively worse at the primary capability needed. Rolled back: `_llm_helper_v4.py` pins `LOCAL_MODEL = "qwen3.5:27b-mlx"`, consumers bumped (v6/v4/v7) to import from v4.
12. **Skill creation.** Pete asked: "recommend a better upgrade scheme: how do we smoke test new models on paper or for real before burning significant credits for no real gain? Let this be a lesson to us." This skill is the answer.

## Cost of skipping the gates

Concrete cost of the §11q misadventure:

- **Time:** 3-4 hours of session time across installer debugging, helper debugging, paper review, rollback. (No exact wall-clock — accumulated across the session.)
- **Credits:** non-trivial agent session credits across multiple tool calls and subagent-free debugging.
- **Disk:** ~20 GB candidate model still installed on Pete's Mac (Pete chose to keep it for future re-evaluation, but it's not in active use).
- **Files shipped:** 5 commits to `shorttack/aberdeen-group-archive` (`09ffd653`, `404022a6`, `c9d173a8`, `d05dea1b`, `f40ad150`). 4 of the 5 are technical debt that exists only because we pulled before we checked.

What would Gate 1 have cost? 5 minutes of reading Kaitchup. The article's IFBench finding was right at the top.

## The lesson, distilled

**The notification fired.** That created urgency. Urgency is the lie. There was no actual deadline. The model would still be available next week, next month, next quarter. The only thing the notification did was push the decision tree toward "act now" when the right action was "read first."

The four gates are designed to absorb that urgency without losing optionality. Gate 1 is 5 minutes. Gate 2 is 3 minutes. Gate 3 is 10 minutes. Even Gate 4 is one model pull, not five — and only after the paper case is made.

## The two production bug-fixes encoded permanently

Even though 3.6 was rolled back, the §11q hot-fixes themselves are good engineering and are encoded in the current production scripts:

### 1. The curl/grep/pipefail trap

```bash
# WRONG — under `set -o pipefail`, this returns exit 1 even when grep matches
# if curl had to bail on a transient error before any data reached grep
curl -fsS "$URL" | grep -q "$PATTERN"

# RIGHT — separate the concerns
TMP=$(mktemp)
curl -fsS "$URL" -o "$TMP"
grep -q "$PATTERN" "$TMP"
rm -f "$TMP"
```

Encoded in `change_local_model_v3.sh` pre-flight checks.

### 2. The Ollama 0.24+ top-level `think:false` flag

```python
# WRONG — silently ignored; thinking model swallows visible tokens
payload = {"model": MODEL, "prompt": p, "stream": False,
           "options": {"think": False, "temperature": 0.1}}

# RIGHT — think is a top-level key, NOT inside options
payload = {"model": MODEL, "prompt": p, "stream": False,
           "think": False, "keep_alive": "30m",
           "options": {"temperature": 0.1}}
```

Encoded in `_llm_helper_v3.py` (and forward). The `LOCAL_TOPLEVEL` dict
separates request-level flags from sampling-level options.

These two fixes survive the rollback. They are the productive output of
§11q. The model swap itself was the wrong call.

## What the gates would have looked like for §11q

Replaying §11q against the gates skill:

| Gate | What we would have done | Outcome |
|---|---|---|
| 1 | Read Kaitchup head-to-head | STOP at Gate 1. IFBench regression + GPQA Diamond regression. Cost: 5 minutes. |
| 2 | (Not reached) | n/a |
| 3 | (Not reached) | n/a |
| 4 | (Not reached) | n/a |

Net savings: ~3 hours, 1 model pull, 4 unnecessary commits.

## Future re-evaluation note

Qwen 3.6 27B-MLX remains installed on Pete's Mac. If a future Qwen 3.6.x patch release addresses the IFBench regression, the gate process would re-trigger on the patch tag — Gate 1 would re-check Kaitchup for the patch-level head-to-head, Gate 2 would re-map capabilities to workloads, and so on. The candidate gets a clean re-evaluation regardless of any historical disposition. Status quo wins ties; the candidate has to earn its way through.
