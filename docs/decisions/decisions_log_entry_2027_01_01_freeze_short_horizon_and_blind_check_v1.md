# Decisions, January 1, 2027: 3- and 5-year scores frozen; blind check for each scored batch

*Version 1. Decided by Peter Kastner.*

## 3- and 5-year scores are frozen

- No study gets a new 3- or 5-year score. The last were made on June 29, 2026.
- Existing scores stay as they are: 16,315 claim rows, and 3-year verdicts for 748 of 1,888 studies (498 high, 247 medium, 3 low).
- The README, the scoring guide and the study pages now say they are frozen and come from an older method.
- Why: they came from the retired Perplexity Sonar scorer, they do not rest on checked quotations, and they separate studies poorly. The evidence-based method has no 3- or 5-year version.

## Blind check for each scored batch

- After a batch is scored, Pete grades up to 30 of its claims without seeing any score. `scripts/grade_claims_page_v1.py` makes the page.
- Pete's comments become public `kw note` pages, word for word. `scripts/grades_to_notes_v1.py` compares the grades and saves the notes.
- The grades do not change any score or rating.

## GPT-6.2 Sol stays

- Pete graded 29 claims blind. Pete's average was 4.55, Sol's 4.62 and Claude Opus's 4.07 on the same claims. Claim by claim, Sol and Opus were equally close to Pete.
- The sample was small, drawn from studies Sol had rated high, and ten claims came from Pete's own papers. It does not show that Sol is right everywhere.
- The scoring method and all ratings stay as they are.
