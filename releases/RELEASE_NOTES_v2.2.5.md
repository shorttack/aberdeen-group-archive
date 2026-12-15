# Release v2.2.5 — FLORIDA court file (Leon County Reel 2574), the Special Master's Final Report, and a P1 sweep

**December 15, 2026**

A content release. It ships the FLORIDA work of December 11–15, 2026: the OCR text of the Leon County Clerk's microfilm Reel 2574, which continues the court file of *E.D.S. Federal Corporation v. HRS*, Case No. 92-3618 (Reel 2573 shipped in v2.2.4), and a small sweep of four pending corrections into the papers.

## Sources added

- **`FLORIDA/sources/courts/eds-v-hrs-1992CA003618-reel-2574-ocr.md`**: searchable OCR text of Reel 2574 (2,491 pages). Page numbers are PDF pages of the reel. Quotations are uncorrected OCR unless a PENDING-CHANGES row or the findings note marks them image-checked.
- The reel PDF (1.1 GB) and its OCR PDF (1.5 GB) are too large for GitHub. They are kept on the Mac and recorded in `OFF-GITHUB-MANIFEST.md`.

## Findings added

- **`FLORIDA/REEL-2574-EDS-v-HRS-FINDINGS.md`** (written by the AI agent): first-pass findings from the reel. Its centre is the **Special Master's Final Report and Recommendation**, William H. Webster, August 14, 1995 (reel pp. 1677–1741), which the archive had not located before. Readings are Tesseract OCR except where image-checked by Kastner. The note covers the Special Master's finding that EDS's capacity model counted one internal transaction per screen when CRIS-E generated two, the benchmark volume and window, the 8.8 percent figure, and the response-time standard he set after trial.
- Two image checks recorded earlier on December 15 were corrected the same day and the corrections are stated in the note: the cover's typed case number is 92-3681, hand-corrected to 92-3618; reel p. 1702 does read "projected 1988 caseload plus 20 percent."

## Papers corrected (P1 sweep, December 15, 2026)

Pending rows 128, 129, 142 and 148 were applied. Each correction states what the earlier text said.

- **The FLORIDA System: EDS, IBM, and the Collapse of a Landmark State Procurement**: revision note; § 7, § 8a and Appendix A.2 now describe the 1996 outcome as a court judgment (March 22, 1996) followed by a $42.8 million settlement, with the judgment figures, the appeal, the warrant and the dismissal.
- **Making It Workable**: the "$42 million judgment" sentence corrected.
- **Addendum: The Webster Report and the 1988 RFP Performance Requirements**: Part I's "negotiated resolution rather than a contested final judgment" inference kept, followed by a dated correction.
- **README — The FLORIDA System Archive**: the AG-12581-13043 entry corrected.
- **`AG-12581-13043-FINDINGS.md`** (written by the AI agent in August 2026, not by Kastner; the errors are the agent's): dated corrections block; the count-by-count reading of the settlement and the contract's quantified performance standards.
- Press figures (the Tampa Bay Times's "$42 million", August 16, 1995) are left as attributed press.

## The pending-changes register

`FLORIDA/PENDING-CHANGES.md` now has 73 pending items and 88 applied. New since v2.2.4: rows 149–154 (Reel 2574 and the Final Report), rows 155–156 (follow-ups from the sweep), and § 3 open questions 7 (which lower-court case 1st DCA No. 95-03774 belongs to) and 8 (why the Final Report says "1988 caseload" on p. 24 and "1993" elsewhere).

## Housekeeping

- `.gitignore` now excludes the Reel 2574 PDF.
- `OFF-GITHUB-MANIFEST.csv` and `.md` gain the two Reel 2574 PDFs (entries added by hand, without a rescan).
- `_skills/`: updates to `local-model-upgrade-gates` (skill and the workload-4 model inventory) and `kastner-longitudinal-study-builder`, from December 11.
