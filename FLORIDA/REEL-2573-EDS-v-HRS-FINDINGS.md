# EDS v. HRS (1992 CA 003618) — Leon County Clerk Microfilm Reel 2573: Findings

**Status: first-pass findings, December 8, 2026. Logged as PENDING-CHANGES rows 128–136. No paper edits until the sweep.** Every quotation below comes from uncorrected OCR text unless marked *image-checked*; per the archive standard, rows citing it carry † and need an image check before sweep.

**Document.** Leon County Clerk microfilm Reel 2573, scanned to PDF (`Reel_2573.pdf`, 1,968 pages, 750,083,006 bytes; PDF metadata: created December 4, 2026 with Adobe Acrobat Pro 2020, printed via Microsoft Print to PDF; landscape letter frames). It is the circuit-court file of *E.D.S. Federal Corporation (later Electronic Data Systems Corporation) v. State of Florida, Department of Health and Rehabilitative Services, and the Comptroller*, Case No. 92-3618, from the 1992 pleadings through the March 22, 1996 Final Judgment and the 1996 appeal papers. Some frames carry Official Records stamps (p. 983: "880 PG 1500").

**Page numbers** are PDF pages of `Reel_2573.pdf` (pp. 1–1968), not the printed page numbers of individual filings.

## How to read and cite this note

1. **Pleadings, memoranda and exceptions are advocacy.** Statements in EDS's or HRS's papers are that party's allegations or arguments. Cite them as "HRS argued (Reel 2573 p. N)".
2. **Testimony quoted inside a memorandum is the party's excerpt**, not the transcript itself. Where a memorandum quotes trial-transcript pages ("TT 2383", "Tr. 2410"), cite the transcript page and the reel page, and note that the excerpt was chosen by the filer. EDS's memorandum (p. 1141) accuses HRS of selective quotation from the same testimony; both excerpts are recorded below.
3. **Orders, the special master's recommended order, and the final judgment are adjudications.** They can be cited as findings of the tribunal.
4. **Resolved December 16, 2026: the Final Report is on Reel 2574, pp. 1677–1741 (see REEL-2574-EDS-v-HRS-FINDINGS.md).** Earlier text: the special master's Final Report and Recommendation (August 14, 1995) has not been located in the reel in this first pass. The reel holds the recommended order and many quotations from the report ("Webster at p. 17"). It remains a collection target.

## Provenance

| Item | Value |
|---|---|
| Source | `/tmp/Leon/Reel_2573.pdf` (Leon County Clerk production, received early December 2026) |
| OCR run | `ocr_scan_v3.sh`, run by Kastner in Terminal on December 7, 2026 (folder `ocr_reel_2573_20261207T203942`): ocrmypdf with forced OCR, deskew, and oversampling; 1,968 pages in, 1,968 out |
| Searchable PDF | `reel_2573_ocr.pdf`, 3,031,772,582 bytes (optimization disabled; too large for GitHub; record in OFF-GITHUB-MANIFEST) |
| Text | `reel_2573.md` (page-marked, built from the Tesseract sidecar on December 8, 2026) |
| Quality | Median dictionary-word ratio 0.79 per page. 212 pages scored below 0.55, mostly line-printer listings and SNAP/SHOT reports filmed sideways, plus small-print invoices; 102 pages are near-empty (targets, blank frames, signature pages). The 212 pages were re-read on December 8 at four rotations (`reocr_rotations_v1.py`), and the better read replaced the original on 168 pages in `reel_2573.v2.md` (each marked in place; log in `reocr/_merge_report.csv`). Only 14 of those reach a ratio of 0.70. Most of the sideways line-printer listings remain poor at any rotation and need a vision-model or human pass |
| Citation verification | **not performed**, except p. 983, which was image-checked December 8, 2026 |

## 1. What the court actually entered

**The outcome was a court judgment, not a settlement.** The Final Judgment for Plaintiff (pp. 982–984) recites that the issues "were tried before a special master by agreement of EDS and HRS and order of this court", that the special master "entered summary and final reports supported by detailed findings", and that the court ruled on all exceptions "by written order dated January 29, 1996" (p. 982). It was ordered by Circuit Judge William L. Gary "this 22nd day of March, 1996" (p. 984).

| Component | Amount | Reel page |
|---|---|---|
| Count I, district equipment | $19,446,676 | 983 (*image-checked*) |
| Count II, CPC equipment, after $3,329,737 set-off for HRS Count V (breach of implied warranty / system design and performance) | $13,188,325 | 983 (*image-checked*) |
| Count III, federal certification | $3,270,545 | 983 (*image-checked*) |
| Count IV, CSR computer usage charges | $1,078,602 | 983 (*image-checked*) |
| Count V, CSE programming work, net of set-off for HRS Count I (breach of express warranty / CSE work) | ($229,413) | 983 (*image-checked*) |
| Count VI, liquidated damages | $1,517,000 | 983 (*image-checked*) |
| **Principal** | **$38,271,735** | 983 (*image-checked*) |
| Prejudgment interest (table total) | $14,470,334 | 983 (*image-checked*) |
| Attorney's fees and costs, "as stipulated to by HRS as reasonable" | $2,300,000 | 983 (*image-checked*) |
| **Total judgment** | **$55,042,069 plus $13,523 per day** | 984 |

**An inconsistency in the judgment itself.** Paragraph 3 states prejudgment interest "in the sum of $14,212,795", but its own table sums to $14,470,334 ($8,770,291 + $3,008,615 + $1,334,248 + $520,693 + $836,487), and the decretal paragraph on p. 984 uses $14,470,334 (*image-checked*, p. 983). The OCR reads the Count VI interest as "6,487"; the image reads $836,487. The archive should quote the decretal total and note the discrepancy rather than resolve it.

**The special master's recommended order** (pp. 1363–1366), "as amended nunc pro tunc", signed by William H. Webster on September 5, 1995, recommends judgment for EDS on Counts I–VI (Count II at $16,518,062 gross, subject to the $3,329,737 set-off; Count V at $246,356, subject to HRS's $475,769), and for HRS on EDS Counts VII (acceleration), VIII (extra work), and IX (declaratory judgment) and the Dispute Resolution Claim. On HRS's counterclaims it recommends judgment for HRS on Counts I ($475,769) and V ($3,329,737), and for EDS on Counts II (error-rate penalties), III (workstation availability), and IV (implied warranty, system and application software) (p. 1365).

**Reconciling the press figures (arithmetic, analyst's).** The *Tampa Bay Times* (Aug. 16, 1995) figure of "$42 million" for EDS matches the gross of the recommended Counts I–VI before set-offs: $42,077,241. The paper's "$4.7 million" for HRS does not match the recommended order's $3,805,506 ($3,329,737 + $475,769). HRS's exceptions describe the report as finding "only $4,241,228.50" in damages on the two warranty counts (p. 998). The press figure may reflect the August 14 report before the September 5 nunc pro tunc correction; that is unconfirmed.

**The Order Denying Exceptions** (pp. 1361–1362), signed by Judge Gary, denies all exceptions "except as to EDS's exception in reference to a mathematical error already corrected by the Special Master in his nunc pro tunc recommended order", records oral argument on October 25 and 30, 1995, and approves the recommended order "so that EDS shall recover $38,271,735, plus interest".

**Whether the judgment was later paid on settlement terms is open.** The docket records notices of appeal on March 24, 1995, October 17, 1995, and April 3, 1996, and the case was not closed until January 16, 2014. The archive's "1996 settlement" wording (sourced to Auditor General Report 13043) may describe a post-judgment payment agreement. The court record establishes the judgment; it does not by itself rule out a later settlement of it.

## 2. The capacity error, in the testimony

The archive currently relies on press accounts (via Report 12581 and the *Tampa Bay Times*) for the special master's finding that EDS knew by March 1991 that its capacity assumptions were off by a factor of two and did not tell HRS. The reel holds the underlying testimony as both parties quoted it.

- **The modelling assumption.** EDS's Broadbent, questioned by HRS counsel (TT 2382–2384, quoted by HRS at pp. 1217–1218): in March 1990, when EDS ran its SNAP/SHOT model, it did not know that "the CRIS-E system was generating more than one internal transaction per primary transaction." Asked whether the problem was inherited from CRIS-E, he told Special Master Webster: "It was inherent in the CRIS-E transfer syst[em]" (p. 1218).
- **The size of the error.** Broadbent (TT 2390, quoted at p. 1222): "the amount of internal complexity that we modeled in the SNAP/SHOT was understated by approximately a factor of two … that resulted in an under-sized central site capacity host." Earlier (TT 2389–2391, p. 1220), he agreed that the result was a system "too small by a factor of two" only "as an indirect result of that mistaken assumption". Elsewhere he called it "an estimating problem on our side", not a design problem (p. 1145).
- **When EDS learned it.** HRS counsel put it to Broadbent that the finding "certainly surprised Mr. Kalmes in March of 1991"; Broadbent: "I think it surprised a number of us" (p. 1217). HRS counsel's own phrasing elsewhere is "discovered in March or April of 1991" (p. 1145).
- **What EDS told HRS.** Broadbent (Tr. 2410, quoted by EDS at p. 1141): "At the end of July, we had a meeting in which we told HRS that we expected that the size that we had proposed was not adequate." Asked whether EDS told HRS the reason (its two-to-one error), he answered "No." EDS's memorandum argues this was candour, not concealment (pp. 1140–1141). HRS's memorandum calls EDS's later position "a fraudulent attempt to mislead this Court" (p. 1217).
- **HRS's own consultant.** By EDS's account (memorandum, p. 1159, citing Pl. Exh. 22C–22D), in February 1991 HRS had its consultant Maximus, Inc. build a "Crystal Model" from Ohio data. On March 21, 1991 Maximus reported to HRS in writing that the IBM 300J "would have to be upgraded to an IBM 400J", which EDS attributes to caseload growth beyond the contract specifications. On August 6, 1991 Maximus delivered a "STATE OF FLORIDA CAPACITY MANAGEMENT REPORT" (pp. 1129, 1159).

**What this changes (inference, labeled).** The press-derived sentence "EDS discovered … and did not disclose it" is supported in direction but is imprecise in two ways. First, EDS told HRS by the end of July 1991 that the system was undersized. What it withheld, on its own witness's testimony, was the cause: its own two-to-one modelling error, inherited from the Ohio CRIS-E transfer. Second, in March 1991 HRS was separately receiving its own consultant's advice that the central processor needed upgrading. The case for "the state paid to enlarge the machine without knowing why" survives. The case for "without knowing it was too small" does not.

## 3. Other material in the reel worth propagating

- **The benchmark finding.** HRS's exceptions quote the special master's finding that EDS's benchmark "revealed that the system, on average, responded to 95 percent of the transactions in 7 seconds or less", and call it "clearly erroneous" (p. 998). Benchmark statistics exhibits ("FLORIDA Benchmark Statistics – NPM Realtime Monitor") are at pp. 1355–1360. The finding is the special master's; the challenge is HRS's.
- **Federal certification.** HRS argued that the federal Level Two review in the week of May 4, 1992 covered only the AFDC portion, and that, as found by the special master, "the Child Support Enforcement component has yet to receive either conditional or full certification (Webster at p. 17)" (p. 997).
- **The ADR structure.** The parties stipulated to binding ADR before a special master, Judge William H. Webster, under the Florida Rules of Civil Procedure, with the circuit court to "enter judgement based upon the Special Master's final award as accepted or accepted with modifications" (pp. 1001–1011, 1184–1193). The court approved the ADR agreement on August 19, 1994 (p. 1363). The reel also holds Webster's biography and the Milbank, Tweed fee letter (pp. 1012–1015). "Arbitration", the archive's current word, is a fair shorthand but not the instrument's own term.
- **HRS Secretary Towey to the Speaker, August 3, 1994** (pp. 1198–1200): explains the ADR decision by noting that Judge Steinmeyer "could not set a trial date in the case until the summer of 1995, if then."
- **Joint Legislative Auditing Committee transcript, September 13, 1993** (pp. 1202–1209, filed as an exhibit): Newstrom is questioned by Senator Boczar and Representative McAndrews. To the suggestion that the proposed centralized system "is severely undersized", Newstrom answers "That is incorrect" (p. 1206). Newstrom's affiliation is not established in this pass.
- **EDS's August 19, 1991 capacity letter** (p. 985; second copy pp. 1302–1304, where p. 1302 is page 1, p. 1303 page 3 and p. 1304 page 4; page 2 not yet located): from **David A. Netzer**, EDS, to HRS Secretary Robert B. Williams, "Proposal For Solving Capacity and Other Contract Issues Referenced in Our August 2, 1991, Letter." It treats HRS's request for a "corrective action plan" as a change-order request under paragraph 7.3. Page 4 (p. 1304; read December 9, 2026 by two local models and by the agent from the page image; Kastner spot-check pending) reads: "My staff will be prepared to meet with your staff to discuss these matters, including the short-term capacity shortfall, and to resolve them on a win/win basis as quickly and as often as needed to expedite resolution." It names Joe Wewerka as the EDS contact. "Short-term capacity shortfall" is EDS's own wording; that it concedes a shortfall in the delivered configuration is inference, since page 3 points to caseload growth. *Updated December 15, 2026: earlier text gave the signer only as OCR "Netzer" and said the whole letter needed an image read; that caveat now applies to pp. 985 and 1302–1303 only.*
- **A December 1992 capacity review, new to the archive:** the December 1992 "Capacity Review of the FLORIDA System" (Reel 2573 pp. 904–927): cover page "HRS / Technology Centre / Capacity Review of the FLORIDA System / December 1992" (p. 905, image-checked by the agent and confirmed by Kastner); body footer "FLORIDA Capacity Report, December 19, 1992" (Kastner's reading); baseline model of December 4, 1992. **Who measured:** a Cutler/Williams cover letter to Lucy D. Hadi, HRS Deputy Secretary for Management Systems, signed by John O. Ethridge, says the "capacity modelling effort conducted by myself and John Morais" is reflected in the review (p. 904; signer and "myself" read by Kastner). Attribute its figures to Ethridge and Morais (Cutler-Williams engagement), not to HRS alone. It describes two mainframes, the ES9021/900 ("FLIH") and the 3090-600J ("FLIF") (p. 909), and recommends acquiring the 900 (p. 927). Kastner read pp. 909–927 from the images on December 9, 2026: the review states a goal of "five seconds for 95% of all their transactions" for the FLIH workloads (p. 911; the archive OCR's "98%" is wrong), finds that "the response-time service level will undoubtedly fail to be met" (p. 912), and says its response-time charts are processor times only, with telecommunications adding "another 1.5 to 2 seconds per transaction" (p. 918). The 5 s / 95% goal is the review's own and is not the contract standard. Pp. 928–941 are a separate Advanced Computer Services assessment of the June 1992 IBM SNAP/SHOT process. *Added December 15, 2026.*
- **EDS's proposal capacity assumptions** (pp. 1255–1285): "ASSUMPTIONS … determining the capacity requirements FLORIDA", statewide message-volume tables, DASD tables, transaction characteristics, and a sample SNAP/SHOT report. This is the closest the archive has come to the 1988 bid sizing itself. Much of it is sideways or degraded; it is the first candidate for a vision-model or human transcription.
- **First DCA, Case No. 95-3774**: Order on Motions, opinion filed December 14, 1995 (p. 1369); mandate issued January 2, 1996 (p. 1368).
- **Special-master hearing transcripts** (about pp. 1372–1968, early 1995): include witnesses Schaden (HRS damage-assessment study) and Broadbent, with Special Master Webster questioning. A witness index is still to be built.

## 4. Open items

1. Locate the special master's Final Report and Recommendation (August 14, 1995) and Summary Report: either further in this reel or on another reel. Ask the Clerk which reels hold case 92-3618.
2. Establish how the March 22, 1996 judgment was satisfied (payment, appeal outcome, post-judgment agreement), and reconcile it with Auditor General Report 13043's account.
3. Identify Newstrom, Kalmes, and Broadbent by employer and role from the transcripts.
4. Build a full document register and witness index (the first-pass caption index is `filing_starts.tsv`, 131 caption frames).
5. Image-check every † quotation before the sweep, and run a vision pass on the sideways SNAP/SHOT and listing pages (pp. 783–853, 1279–1299, and the others in `bad_pages.txt`).
