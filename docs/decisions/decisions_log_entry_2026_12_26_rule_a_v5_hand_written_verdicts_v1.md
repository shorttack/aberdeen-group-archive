# Decisions log entry — 2026-12-26 (Rule A applied to 257 hand-written verdicts)

**Decision:** Pete approved applying the December 25 prescience thresholds to the 257 studies whose hand-written verdicts disagreed with them.

- **Rule:** average of scored records, leaving out 0 and -1. High is 4.2 or more, medium 3.0 or more, with at least 5 usable scores.
- **Effect:** 67 studies went down, 61 went up, and 129 became not-applicable for having fewer than 5 usable scores.
- **Archive totals:** high 141 to 65, medium 533 to 581, low 149 to 49, not-applicable 736 to 864.
- **Kept:** each old verdict and its reasoning, word for word, in `prescience_rationale`. One study with a rebuttal on file keeps its hand-written "high." No scores were changed.

**Script:** `scripts/write_study_verdict_rule_a_v5.py --all --include-authored`

**GitHub integrity check (same day):** the workflow ran the v4 audit, which still used the old rule, so the December 25 push failed. With Pete's approval it now runs `audit_master_integrity_v5.py`, and the baseline was re-frozen. Rating mismatches are locked at zero. The 652 studies missing from `_collection_stats.csv` are accepted as a known gap.
