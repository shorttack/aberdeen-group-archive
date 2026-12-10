# Release v2.2.4 — FLORIDA court file (Leon County Reel 2573), the Kalmes deposition, and the 1996 settlement

**December 10, 2026**

A content release. It ships the FLORIDA work of December 7–10, 2026: the OCR text of the Leon County Clerk's microfilm Reel 2573, the court file of *E.D.S. Federal Corporation v. HRS*, Case No. 92-3618. Under the archive's sweep rule, new evidence is logged in `FLORIDA/PENDING-CHANGES.md` and applied to the papers in scheduled sweeps. **No paper was edited in this release.**

## Sources added

- **`FLORIDA/sources/courts/eds-v-hrs-1992CA003618-reel-2573-ocr.md`**: searchable OCR text of Reel 2573 (1,968 pages). Page numbers are PDF pages of the reel. Quotations are uncorrected OCR unless a PENDING-CHANGES row marks them image-checked.
- The reel PDF (750 MB) and its OCR PDF (3.0 GB) are too large for GitHub. They are kept on the Mac and recorded in `OFF-GITHUB-MANIFEST.md`.

## Findings added

- **`FLORIDA/REEL-2573-EDS-v-HRS-FINDINGS.md`**: first-pass findings from the reel. They cover the Final Judgment of March 22, 1996, the judgment figures, the procedural chronology, the special master's benchmark finding, and the exhibits.
- **`FLORIDA/KALMES-DEPOSITION-1995-FINDINGS.md`** and **`KALMES-DEPOSITION-1995-FIGURES.xlsx`**: the deposition of EDS capacity planner Gary Kalmes, February 25, 1995. It covers the SNAP/SHOT model rates set against the RFP workload, the March 13, 1992 benchmark day, and the MAXIMUS volume arithmetic.

## The pending-changes register

`FLORIDA/PENDING-CHANGES.md` now has 69 pending items. New since v2.2.3 (rows 128–148) include:

- **The 1996 outcome was a judgment followed by a settlement** (rows 128, 129, 142, 148).
  - The Final Judgment of March 22, 1996 awarded EDS a net \$55,042,069.
  - The Settlement Agreement of April 30, 1996 paid EDS \$42,800,000: \$38,271,735 plus \$4,528,265 in negotiated costs. The State's warrant is dated July 11, 1996.
  - The First District Court of Appeal dismissed HRS's appeal (No. 96-01375) on July 24, 1996.
  - The archive's "\$32.6 million" is Counts I and II (equipment) of Auditor General Report 13043's itemization, not a separate settlement figure. The six counts sum exactly to the Agreement's \$38,271,735.
- **A December 1992 Capacity Review of the FLORIDA System**, new to the archive (rows 140, 143).
- **EDS's Amended Complaint ¶15 and the Kalmes deposition** (rows 144–146), including an open question on whether the benchmark day was representative.
- **Response-time standards** (row 147).
  - The contract measured response time at the terminal, in six categories at 95 percent, with liquidated damages.
  - The parties set those categories aside on October 4, 1991, and never agreed a replacement.
  - The March 1992 benchmark measured both internal and end-to-end time. Its "95 percent under 7 seconds" is an end-to-end figure, judged against EDS's own proposed criteria.
- **Corrections to `AG-12581-13043-FINDINGS.md`** (row 148). The file was written by the AI agent in August 2026, not by Kastner, and the errors are the agent's.
  - The \$1,517,000 in Count VI was liquidated damages HRS had withheld and the settlement returned to EDS. It was not a recovery by the State.
  - The contract did contain quantified response-time, availability and utilization standards.

## Housekeeping

- `.gitignore` now excludes the Reel 2573 PDF and the dated backups of `PENDING-CHANGES.md`.
- `OFF-GITHUB-MANIFEST.csv` and `.md` have been regenerated.
