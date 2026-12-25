**SAP R/3 to S/4HANA and the Platforms Beneath It**

**An Aberdeen Longitudinal, Told in Kastner's Voice, 1991–2026 (v3)**

*A synthetic longitudinal study drawn from the Kastner Aberdeen Archive. First-person narration is Peter S. Kastner. Every factual claim carries a numbered citation to an archive study_id / obs_id (see References) or is flagged as author testimony. Nothing here is invented; where the archive is silent, I say so.*

**Abstract**

For a dozen years the most consequential question in enterprise IT was not "should we buy SAP R/3?" — by 1995 that argument was largely over — but "what do we run it on, and whose database sits underneath?" This study walks the R/3 platform war as the Aberdeen archive recorded it, from 1993 Hercules recommendation of the HP 9000 through the Sequent SMP high-water mark, the DEC and Sun campaigns, the AS/400 and RS/6000 flanking maneuvers, the Wintel mid-range breakout, and finally the 2004 Dell/Oracle/Linux "nail in the coffin" for proprietary Unix. Threaded through all of it is the Oracle relationship — the single strangest coopetition in the industry, where Oracle's database was R/3's proven reference port while Oracle's applications division was SAP's most dangerous rival. The arc closes where the archive itself did not expect it to: with SAP walking away from every third-party database to build HANA, the one move I explicitly advised against in 2001.

**Research question**

What does the Kastner archive, read end to end, actually say about (a) SAP R/3's ascent, (b) the hardware platforms that competed to run it, (c) the RDBMS layer beneath it, and (d) where Aberdeen — and I — were early, right, or plainly wrong?

**Scope and method**

Read-only DuckDB extraction against the live archive (`v_studies`, `v_observations`, \~1,450 studies). Scope held tight to SAP-core, the R/3-hosting platforms, and the RDBMS layer; the whole-company IBM, Oracle, and HP meta-arcs are excluded except where they touch R/3 directly. Author testimony (the Denis George conversation; the Hasso Plattner / John Logan meeting) is included, clearly marked, and is *not* in the archive — it is my own recollection, offered as primary source.

**Chronological arc**

**1991–1992: The database that made R/3 possible**

R/3 was not born on Unix; it was born *for* Unix, and it could not have shipped without a portable relational database underneath it. The archive's earliest relevant marker is our 1991 NCR-funded white paper, *Open Online Transaction Processing: An Enterprise Manager's Guide* (the companion edition was translated into Korean by NCR Korea).<sup>[1](#ref1)</sup> We were arguing, before R/3 was a household name, that open OLTP on commodity Unix and a commercial RDBMS would displace the proprietary mainframe transaction monitor. That is precisely the bet R/3 made.

By 1992 the *Sapiens International* technology review had me thinking about metadata-driven application generation — the same instinct that made R/3's data dictionary and its "10,000 switches" of configuration both its genius and its curse.<sup>[2](#ref2)</sup>

**1993: Hercules, and the first platform verdict**

The cleanest single document in this whole arc is 1993 consulting report, *HP 9000 Series 800 for SAP R/3 at Hercules, Inc.* (signed out by John R. Logan as VP). Read the observations and you can watch the platform war being fought in miniature:

- Primary recommendation: implement R/3 on the **HP 9000 Series 800 as sole supplier**.<sup>[3](#ref3)</sup>

- **HP was the RISC/Unix reference port for both SAP and Oracle**, and Oracle's single most important multiuser platform by revenue.<sup>[4](#ref4)</sup> That one fact decided more R/3 deals in the mid-1990s than any benchmark.

- **DEC: strongly recommend Hercules NOT select**.<sup>[5](#ref5)</sup>

- **IBM RS/6000: viable but a relatively poor choice** versus the HP 9000.<sup>[6](#ref6)</sup>

- The mainframe had to go — Hercules wanted it gone by Q1 1996<sup>[7](#ref7)</sup> — and moving R/3 to Unix **required adopting Oracle** because the proprietary mainframe database had to be rewritten.<sup>[8](#ref8)</sup>

And the forecast that ages best: applications would grow **30–40% per year for the first three years** after an R/3 go-live,<sup>[9](#ref9)</sup> and R/3 would become the **dominant ERP platform worldwide**.<sup>[10](#ref10)</sup> I was right about the arc even when I was recommending a specific box that history would obsolete.

**1995: SAP is no longer arguable — the platform fight is everything**

By 1995 SAP America was posting near-100% year-over-year growth, R/3 was **85% of North American revenues**, and SAP was the first ERP vendor to cross **$1 billion**.<sup>[11](#ref11)</sup> The question had fully shifted from *whether* to *on what*.

Our AS/400 study that year — *Making the Complex and Slow Both Simple and Fast* (112 observations) — is the flanking move. IBM was SAP's largest customer by 1994; R/3 on AS/400 shipped in 1996; IBM Redbooks documented *Implementing SAP R/3 on OS/400* by 2001.<sup>[12](#ref12)</sup> The AS/400 was never the top-end R/3 box, but it was the reliable mid-enterprise workhorse, and IBM knew it.

**1996: Sequent — the certifiable top of tier 3**

Here is where I want to give Sequent its due, because the archive does. Aberdeen ran a three-tier mental model of enterprise servers, and **Sequent sat at the certifiable top end of tier 3 — the class of SMP box you needed for the very largest R/3 installations.** The Sequent benchmark study makes the case in hard numbers:

| **Vendor**                | **R/3 SD benchmark users (1996)** | **Independently certified?**       |
|---------------------------|-----------------------------------|------------------------------------|
| IBM                       | 1,000[13](#ref13)                 | —                                  |
| HP                        | 900[13](#ref13)                   | —                                  |
| **Sequent Symmetry SE70** | **800**[13](#ref13)               | **Yes — the only one**[14](#ref14) |
| Sun / Cray                | 800[13](#ref13)                   | —                                  |

Sequent's differentiator was not raw seat count — IBM and HP posted higher — it was that Sequent ran the **only independently certified SAP R/3 SD benchmark on both NT and UNIX**, and Sequent operated SAP's **Competence Center for R/3 on Windows NT**.<sup>[14](#ref14)</sup> The SE70 configuration — R/3 2.2d, 20 application servers on an FDDI ring, RDBMS host at 51% CPU utilization<sup>[15](#ref15)</sup> — was a genuine large-enterprise topology, not a lab toy. Sequent's SMP (and its later NUMA-Q work) was the technically credible answer for the biggest single-image R/3 databases of the era. That it never converted engineering credibility into market dominance is the tragedy of the box: **IBM acquired Sequent in 1999 for $810M before it achieved enterprise dominance**.<sup>[16](#ref16)</sup> Tier-3 certifiable — and then absorbed.

The same year, HP kept extending the high end: the **Enterprise Parallel Servers** graceful-scaling story<sup>[17](#ref17)</sup> and the **64-bit PA-8000**.<sup>[18](#ref18)</sup> DEC, meanwhile, was pivoting to NT-across-the-enterprise<sup>[19](#ref19)</sup> even as its Unix and Alpha lines fought for R/3 relevance.

And 1996 is when I wrote the piece I'm still proudest of on the *human* side of R/3: *Taming SAP R/3 With Consultant-Led Enterprise Introspection*. The core finding: implementing R/3 across an enterprise is a **once-in-twenty-year project that transforms your operational infrastructure**, R/3 had **more functionality than any other client-server business application**, and outside professional services were **mandatory**.<sup>[20](#ref20)</sup> The failure mode was never the box or the database — it was organizations that never honestly assessed their *desire* for change before throwing the switches.<sup>[21](#ref21)</sup>

**Author testimony — Denis George, HP (not in archive).** Nothing captures that failure mode better than what Denis George, an HP executive, told me about HP's own R/3 install:

*"We totally misunderstood the magnitude and sequence of events needed for our own R3 install. First, we laid off 4,000 COBOL programmers to save money immediately. Then we started throwing the 10,000 switches that customize R3 to HP's business processes. We realized quickly that the enterprise process-knowledge we needed was in the heads of the laid off COBOL programmers. What a mess. And our customers had similar horror stories. SAP R3 was only for the foolhardy and well-funded."*

HP — the *reference platform vendor* — botched its own introspection. If the company whose iron was the R/3 gold standard could get the sequence that wrong, no wonder my "introspection first" sermon fell on so many deaf ears. The process knowledge lived in the people, not the switches.

**1997: Industrializing the implementation, and cracking the mid-range**

Three 1997 studies mark the year SAP tried to turn a once-in-twenty-year ordeal into a repeatable product.

- **AcceleratedSAP**: a six-step methodology targeting **4–10 month** implementations for **$200M–$2.5B** companies,<sup>[22](#ref22)</sup> explicitly pitched as a **Y2K remediation path** — rip out the legacy, drop in R/3 on a compressed timeline.<sup>[23](#ref23)</sup> I predicted ASAP would become the global mid-market standard;<sup>[24](#ref24)</sup> it did, and it lives on today as **SAP Activate for S/4HANA**.<sup>[25](#ref25)</sup>

- **TeamSAP**: SAP as coach across the full R/3 lifecycle, with >7,000 customers and >40% growth.<sup>[26](#ref26)</sup> Note the tell: Andersen already had **300 technicians** specialized in SAP/Siebel installs.<sup>[27](#ref27)</sup> The systems integrators were becoming a power center of their own.

-   **SAP R/3 on Wintel: To NT or Not to NT**. This is the mid-range breakout, and it is one of the more accurate forecasts in the whole archive:

    - By Q4 1996, **40% of all new R/3 licenses shipped on NT**; >2,000 R/3-on-NT systems by Q1 1997.<sup>[28](#ref28)</sup>

    - Wintel was a **viable enterprise platform for mid-range SAP** under ~500 users.<sup>[29](#ref29)</sup>

    - On the database war *inside* the Wintel tier: Oracle7 was the performance leader, but **SQL Server was within 20% and closing fast**<sup>[30](#ref30)</sup> — and I called that SQL Server would **become the leading database for SAP NT deployments**.<sup>[31](#ref31)</sup> It did.

**1999: R/3 as the option not taken — the IE v. Andersen record**

The single richest R/3-adoption document in the archive is not a product profile — it's my expert report in *Intelligent Electronics Inc. v. Andersen Consulting LLP* (45 observations). IE was a $3B PC distributor, third behind Ingram and Tech Data.<sup>[32](#ref32)</sup> Andersen laid out three IT options; **Option 3 was a full SAP R/3 package solution**.<sup>[33](#ref33)</sup> My verdict: R/3 was **too risky and too expensive for IE's survival window** — R/3 implementations ran 18–36 months in 1994, and IE didn't have that kind of time.<sup>[34](#ref34)</sup>

The prescience of that judgment is documented in the outcomes: IE went bankrupt in 1996;<sup>[35](#ref35)</sup> the PC-distribution consolidation to 2–3 players played out exactly as forecast (MicroAge 2000, Inacom 2001; Ingram and Tech Data/TD SYNNEX the survivors).<sup>[36](#ref36)</sup> And SAP? It **became the dominant global ERP, R/3 → ECC → S/4HANA**<sup>[37](#ref37)</sup> — a great product IE simply couldn't afford to wait for. R/3 was right for the industry and wrong for that company at that moment. Both things are true.

> **Included by request — the Katherine Jones report.** Bundled into the IE record is Dr. Katherine Jones's memo, *Availability of Client/Server WMS in 1994* (15 observations). Her core finding: **no commercially available client/server warehouse-management system existed in the US in mid-1994**;<sup>[38](#ref38)</sup> the two dominant modes were RF handhelds and **DEC VT100/200 terminals in emulation** — neither client/server by Aberdeen's formal definition.<sup>[39](#ref39)</sup> Manhattan Associates shipped the first true client/server WMS in 1995 and rode that first-mover lead to a **$6B+ market cap**.<sup>[40](#ref40)</sup> Jones's memo matters to the SAP story because it nails the exact technology moment R/3 was selling into: the enterprise was still host-and-terminal, and R/3's client/server architecture was the leading edge, not the norm.

**2001: "The Once and Future King" — and the coopetition trap**

By 2001, *SAP: The Once and Future King* had SAP not merely competitive but **the leader as an integrated suite**,<sup>[41](#ref41)</sup> expanding into CRM against Siebel, portals, and B2B exchanges against Commerce One and Ariba.<sup>[42](#ref42)</sup> The tell for what came next: **Siebel was acquired by Oracle in 2006**.<sup>[43](#ref43)</sup> Every direction SAP expanded, it eventually collided with Oracle.

Which brings me to the coopetition — the strangest two-body problem in enterprise software.

**The Oracle / SAP coopetition**

For most of R/3's life, **Oracle's database was the safest thing you could put under it.** The Hercules report already said so in 1993: HP was the reference port *for both SAP and Oracle*, and moving R/3 off the mainframe *meant* adopting Oracle.<sup>[8](#ref8), [4](#ref4)</sup> Oracle7 was the R/3-on-NT performance leader in 1997.<sup>[30](#ref30)</sup> If you were a CIO buying R/3, Oracle-the-database was the low-risk, proven, benchmark-topping choice.

But Oracle was never *only* a database company, and that is the conflict at the heart of the relationship:

- **Oracle sold applications that competed directly with R/3.** The archive's Oracle longitudinal documents ~50 observations on Oracle Applications / E-Business Suite from 1997 onward,<sup>[44](#ref44)</sup> the hostile 2003–2005 **PeopleSoft acquisition ($10.3B)** explicitly rationalized as *elimination of a primary applications competitor*,<sup>[45](#ref45)</sup> and by 2026 **Oracle Cloud ERP competing head-to-head with SAP S/4HANA Cloud**.<sup>[46](#ref46)</sup>

-   So the two field organizations were structurally at war. Oracle's database reps needed SAP to keep standardizing on Oracle; Oracle's applications reps were paid to rip SAP out. A CIO running R/3 on Oracle was simultaneously Oracle's customer and Oracle's takeover target. Those are **clear conflicts of interest between the two sales forces**, and every large account felt it.

- SAP saw the trap and moved to close it. The 2001 mySAP **"One Database" initiative** was explicitly *database consolidation competing with Oracle9i*.<sup>[47](#ref47)</sup> SAP wanted off the dependency.

The neatest summary of SAP's platform posture is my own line from the 2004 Dell study: **"SAP has to date been a server Switzerland, neutral to all comers"**.<sup>[48](#ref48)</sup> Neutral on iron — but the database was the one place SAP could not stay neutral forever, because its database vendor was also its apps rival.

**2001 — where I got it wrong, and why it matters**

The *Compaq Tru64 + Oracle9i* study (scored low) is the most instructive miss in the archive. My recommendation was blunt: **SAP should not resist the Compaq/Oracle partnership and should enthusiastically support Oracle9i for SAP workloads**.<sup>[49](#ref49)</sup> The logic was sound on the day — Tru64 was Oracle9i's primary development platform,<sup>[50](#ref50)</sup> the clustering economics were real.

`The archive's own outcome observation records the reversal: **SAP did NOT embrace Oracle9i as a strategic platform; instead it developed SAP HANA in-memory by 2010**.<sup>[51](#ref51)</sup> And Tru64 itself was gutted after the HP-Compaq merger.<sup>[52](#ref52)</sup> I advised SAP to lean *into* Oracle; SAP's entire long-term strategy was to lean *out*. That is the coopetition thesis proving itself against my own recommendation — the database dependency was a strategic vulnerability SAP was determined to eliminate, and I underweighted how badly they wanted independence.`

Here’s my 2026 rebuttal: I certainly knew that in-memory databases ran between one and two orders of magnitude faster than disk-bound relational database workloads. But memory at the time cost about $1 per megabyte, so a gigabyte was $1,000. Compaq 4-way servers could support 8-16 GB, so a 16 gigabyte server had $16,000 of memory cost. A lot of money in those days and not nearly enough computing power or memory to run Fortune 1000 enterprise workloads in memory. My mistake was not anticipating the competitor frictional advantage SAP would gain in replacing the cost of Oracle with the margin now going to SAP’s HANA. SAP had traditionally not been early to innovate. They were with HANA.

**2004: The nail in the coffin — Dell, Oracle, Linux, x86**

*Dell, Oracle & Linux: Your Next SAP Platform?* is the platform war's endgame, and it is one of the most accurate forecasts I ever put my name to. The setup: **10,000+ RISC-Unix EBA systems from the Y2K generation** were wearing out,<sup>[53](#ref53)</sup> and 2004 would be a **banner replacement year**.<sup>[54](#ref54)</sup> The disruptor: Dell clustering **2-way/4-way Intel Xeon building blocks under Oracle 9i RAC**, delivering **9–16% better SAP SD performance than 8-way RISC/Itanium SMP at one-third the cost**.<sup>[55](#ref55)</sup>

The money quotes and their validated outcomes:

- **"While Unix is not dead, this announcement puts another nail in the coffin. Linux clusters have arrived for mission-critical EBA applications"**.<sup>[56](#ref56)</sup> Outcome: **Windows server revenue surpassed Unix for the first time in 2005** ($17.7B vs $17.5B per IDC), Linux+Windows displaced Unix as the dominant enterprise OS by 2005–2006.<sup>[57](#ref57)</sup>

- **Linux robust enough for mission-critical**.<sup>[58](#ref58)</sup> Outcome: 14 straight quarters of double-digit Linux server growth, $5.7B in 2005; SAP-on-Linux and Oracle-on-Linux went mainstream.<sup>[59](#ref59)</sup>

- Dell would take a fair share.<sup>[60](#ref60)</sup> Outcome: Dell's worldwide server revenue share rose 7.5% (2002) → 10.3% (2005).<sup>[61](#ref61)</sup>

And notice the coopetition again, quietly reasserting itself: the *winning* SAP platform of 2004 ran **Oracle 9i RAC**.<sup>[55](#ref55)</sup> Even as SAP plotted its database independence, the commodity-x86 future arrived on Oracle's database. The two companies could not quit each other.

**2010–2026: HANA closes the loop**

The archive's forward-looking observations converge on the ending. SAP built **HANA in-memory by 2010**;<sup>[51](#ref51)</sup> **S/4HANA reached general availability in 2015, built exclusively on HANA** as the successor to R/3 and ECC;<sup>[62](#ref62)</sup> AcceleratedSAP became **SAP Activate**.<sup>[25](#ref25)</sup> The platform question that consumed 1993–2004 — *whose box, whose database?* — SAP answered by making the database its own. The "server Switzerland" stayed neutral on hardware and declared independence on data.

**Author testimony — Hasso Plattner and John Logan, Boston, c. 1999 (not in archive).** The competitive dynamic that made SAP's rise possible is not in the observation tables, so let me put it on the record here.

John Logan and I met SAP co-founder and CEO Hasso Plattner at an event in Boston circa 1999. It was the end of the day, and as usual Aberdeen was near the end of the analyst list. Plattner started curtly: *"Why should I waste my time talking to analysts?"* A conversation show-stopper — he was tired and bored after a long day. I glanced at Logan and jumped off the cliff: *"Aberdeen has actionable intelligence and a plan for SAP to rapidly gain market share against your largest competitor, Oracle."* That got his attention, and raised his doubt that I had anything of value. When I told him **Oracle's employee turnover rate had reached 35%**, Harvard MBA John Logan took the cast, and we played the rod and reel like we'd rehearsed it. SAP had a measurable opportunity given Oracle's internal churn at all levels — especially sales. Plattner became far more congenial, and we ran over our time slot.

That conversation is the coopetition story in a single anecdote: I was pitching SAP on how to beat Oracle — the same Oracle whose database was running under half the R/3 installs in the world. The turnover intelligence mattered because a sales force in 35% churn cannot defend accounts. SAP's rise was as much about Oracle's internal weakness as about R/3's strengths.

**What the archive got right**

- **R/3's dominance, called in 1993** and never walked back.<sup>[10](#ref10), [37](#ref37)</sup>

- **HP as the reference platform** that would win the 1990s Unix R/3 tier.<sup>[4](#ref4)</sup>

- **Wintel + SQL Server taking the mid-range** — the 40%-of-new-licenses-on-NT read and the SQL-Server-closes-on-Oracle call both landed.<sup>[28](#ref28), [31](#ref31)</sup>

- **Linux + x86 killing proprietary Unix by 2005** — the 2004 Dell forecast validated almost line-for-line by IDC.<sup>[57](#ref57), [59](#ref59), [61](#ref61)</sup>

- **Implementation risk is organizational, not technical** — the introspection thesis, institutionalized industry-wide as ASAP/Activate.<sup>[25](#ref25)</sup>

**What the archive missed or underweighted**

- **HANA.** The 2001 recommendation to embrace Oracle9i<sup>[49](#ref49)</sup> sat exactly backwards to what SAP actually did. I read the database dependency as a convenience to optimize; SAP read it as a vulnerability to eliminate. The strongest coopetition signal in the whole archive is that my own advice ran against the grain of SAP's deepest strategic drive.

- **Sequent's conversion problem.** The archive correctly certified Sequent as the top of tier 3<sup>[13](#ref13), [14](#ref14)</sup> but didn't reckon with how quickly SMP engineering credibility could evaporate into an $810M IBM acquisition.<sup>[16](#ref16)</sup> Being technically best at the top end did not save the company.

- **The SI power shift.** TeamSAP's "300 Andersen technicians" detail<sup>[27](#ref27)</sup> was a footnote at the time; the systems integrators became a structural force in the R/3 economy that our vendor-and-platform framing under-modeled.

**Vendor / platform strategy implications (as they read now)**

1.  **The platform is a proxy war for the database and the OS.** Every "whose server?" R/3 decision in 1993–2004 was really a bet on a RISC/CISC architecture *and* an RDBMS. HP/Oracle/Unix won the '90s high end; Wintel/SQL Server took the mid-range; Linux/Oracle/x86 took the endgame.
2.  **Coopetition is unstable and resolves toward vertical integration.** SAP could not indefinitely depend on a database vendor that also sold competing applications. HANA was the inevitable resolution, telegraphed by the 2001 "One Database" initiative.
3.  **Certifiable top-of-tier is necessary but not sufficient.** Sequent had the certified benchmark and the SAP NT Competence Center and still got absorbed. Ecosystem gravity (HP/Oracle reference status; IBM's installed base; Dell's cost curve) beat point-technical superiority every time.

**Key evidence table**

| Year | Study                                | Platform / DB signal                                           | Prescience | Ref                        |
|------|--------------------------------------|----------------------------------------------------------------|------------|----------------------------|
| 1991 | Open OLTP Enterprise Manager's Guide | Open Unix + RDBMS displaces mainframe TP                       | medium     | [1](#ref1)                 |
| 1993 | HP 9000 for SAP R/3 at Hercules      | HP sole supplier; DEC out; RS/6000 weak; Oracle required       | high       | [3](#ref3)–[10](#ref10)    |
| 1995 | AS/400 and R/3                       | R/3 = 85% NA rev; first ERP to \$1B; AS/400 mid-tier           | high       | [11](#ref11), [12](#ref12) |
| 1996 | Sequent Strategic R/3                | Only independently certified SD benchmark, NT+UNIX; tier-3 top | medium     | [13](#ref13)–[16](#ref16)  |
| 1996 | Taming SAP R/3                       | Introspection; risk is organizational                          | high       | [20](#ref20), [21](#ref21) |
| 1997 | AcceleratedSAP                       | 4–10 mo mid-market method; → SAP Activate                      | high       | [22](#ref22)–[25](#ref25)  |
| 1997 | R/3 on Wintel                        | 40% new licenses on NT; SQL Server closes on Oracle7           | high       | [28](#ref28)–[31](#ref31)  |
| 1999 | IE v. Andersen                       | R/3 (Option 3) too risky/expensive for IE window               | high       | [32](#ref32)–[37](#ref37)  |
| 1999 | Jones WMS memo                       | No client/server WMS in 1994; host+terminal norm               | high       | [38](#ref38)–[40](#ref40)  |
| 2001 | SAP: Once & Future King              | Integrated-suite leader; collides with Oracle everywhere       | high       | [41](#ref41)–[43](#ref43)  |
| 2001 | Compaq Tru64 + Oracle9i              | Advised SAP to embrace Oracle9i — SAP built HANA instead       | low        | [49](#ref49)–[52](#ref52)  |
| 2004 | Dell/Oracle/Linux                    | x86+Linux+Oracle RAC; "nail in the coffin" for Unix            | high       | [53](#ref53)–[61](#ref61)  |

**Open questions and next work**

- **HANA has no first-party study in the archive.** The in-memory pivot is only visible as *outcome* observations inside older studies.<sup>[51](#ref51), [62](#ref62)</sup> A dedicated HANA / S/4HANA ingest would let this arc close on primary rather than retrospective evidence.

-   **The two author anecdotes (Denis George; Plattner/Logan) are not ingested.** If desired, they can be authored as archive observations with proper `study_id`s and prescience treatment (Path B), so future `kw ask` retrieval surfaces them.
-   **Sequent NUMA-Q** merits its own pull — the archive's NUMA rows are sparse and partly mislabeled, and the tier-3 story would be stronger with the NUMA-Q generation documented.
-   **A dedicated RDBMS-under-R/3 sub-study** (Oracle vs Informix vs Sybase vs DB2 vs SQL Server SD benchmarks) is latent in the observation set and could be extracted as a companion.

**References**

*All citations resolve to* study_id + observation IDs in the Kastner Aberdeen Archive. Where a claim is an author recollection rather than an archive observation, it is marked in-text as "Author testimony" and carries no numbered citation.

<a id="ref1"></a>1. `aberdeen-open-online-transaction-process-ea272f`; `aberdeen-open-oltp-enterprise-managers-k-3fc536` (1991) — *Open Online Transaction Processing: An Enterprise Manager's Guide* (NCR-funded; Korean edition by NCR Korea).

<a id="ref2"></a>2. `1992-sapiens-and-metadata-0608b6` (1992, high) — Sapiens International metadata-driven application generation review.

<a id="ref3"></a>3. `1993-hercules-sap-28344a` OBS-001 (1993, high) — Recommendation: HP 9000 Series 800 as sole supplier for SAP R/3.

<a id="ref4"></a>4. `1993-hercules-sap-28344a` OBS-018, OBS-023 (1993) — HP as RISC/Unix reference port for both SAP and Oracle; Oracle's most important multiuser platform by revenue.

<a id="ref5"></a>5. `1993-hercules-sap-28344a` OBS-012 (1993) — DEC: strongly recommend Hercules NOT select.

<a id="ref6"></a>6. `1993-hercules-sap-28344a` OBS-015 (1993) — IBM RS/6000 viable but a relatively poor choice vs HP 9000.

<a id="ref7"></a>7. `1993-hercules-sap-28344a` OBS-024 (1993) — Hercules mainframe retirement targeted for Q1 1996.

<a id="ref8"></a>8. `1993-hercules-sap-28344a` OBS-007 (1993) — Moving R/3 to Unix required adopting Oracle; proprietary mainframe DB rewritten.

<a id="ref9"></a>9. `1993-hercules-sap-28344a` OBS-008 (1993) — Applications growth forecast 30–40%/yr for first three years post go-live.

<a id="ref10"></a>10. `1993-hercules-sap-28344a` OBS-028 (1993) — R/3 to become dominant ERP platform worldwide.

<a id="ref11"></a>11. `aberdeen-1995-ibm-as400-sap-r3` OBS-005, OBS-111 (1995, high) — SAP ~100% YoY growth; R/3 = 85% of NA revenues; first ERP vendor past $1B.

<a id="ref12"></a>12. `aberdeen-1995-ibm-as400-sap-r3` OBS-108, OBS-112 (1995, high; 112 obs) — *Making the Complex and Slow Both Simple and Fast*; IBM largest SAP customer by 1994; R/3 on AS/400 shipped 1996; IBM Redbook *Implementing SAP R/3 on OS/400* (2001).

<a id="ref13"></a>13. `sequent-sap-sequen~1-7f70e4` OBS-001, OBS-004, OBS-005, OBS-006 (1996, medium) — 1996 R/3 SD benchmark user counts: IBM 1,000; HP 900; Sequent SE70 800; Sun/Cray 800.

<a id="ref14"></a>14. `sequent-sap-sequen~1-7f70e4` OBS-003, OBS-007, OBS-008 (1996) — Sequent: only independently certified R/3 SD benchmark on both NT and UNIX; operated SAP Competence Center for R/3 on Windows NT.

<a id="ref15"></a>15. `sequent-sap-sequen~1-7f70e4` OBS-002, OBS-010, OBS-011, OBS-012 (1996) — SE70 topology: R/3 2.2d, 20 app servers on FDDI ring, RDBMS host at 51% CPU.

<a id="ref16"></a>16. `sequent-sap-sequen~1-7f70e4` OBS-015 (1996; outcome) — IBM acquired Sequent 1999 for $810M.

<a id="ref17"></a>17. `aberdeen-1996-hp-enterprise-parallel-server-scalable-performance` (1996, medium) — HP Enterprise Parallel Servers graceful-scaling.

<a id="ref18"></a>18. `aberdeen-1996-hp-9000-enterprise-server-64bit-pa8000` (1996, medium) — HP 9000 64-bit PA-8000 enterprise server.

<a id="ref19"></a>19. `aberdeen-1996-digital-leading-nt-across-enterprise-charge` (1996, medium) — DEC pivot to NT across the enterprise.

<a id="ref20"></a>20. `aberdeen-1996-taming-sap-r3-consultant-led-introspection` OBS-001, OBS-002, OBS-003 (1996, high) — R/3 a once-in-twenty-year transformation; most functionality of any client-server business app; outside professional services mandatory.

<a id="ref21"></a>21. `aberdeen-1996-taming-sap-r3-consultant-led-introspection` OBS-004, OBS-012, OBS-016 (1996, high) — Failure mode: organizations not honestly assessing desire for change before configuring.

<a id="ref22"></a>22. `aberdeen-1997-acceleratedsap-strategy` OBS-001, OBS-002, OBS-004–OBS-009 (1997, high) — Six-step ASAP methodology; 4–10 month implementations for $200M–$2.5B companies.

<a id="ref23"></a>23. `aberdeen-1997-acceleratedsap-strategy` OBS-013 (1997, high) — ASAP as Y2K remediation path.

<a id="ref24"></a>24. `aberdeen-1997-acceleratedsap-strategy` OBS-019 (1997, high) — Forecast: ASAP becomes global mid-market standard.

<a id="ref25"></a>25. `aberdeen-1997-acceleratedsap-strategy` OBS-022 (1997, high; outcome) — ASAP lineage → SAP Activate for S/4HANA.

<a id="ref26"></a>26. `1997-teamsap-a3591b` OBS-001, OBS-002, OBS-004 (1997, high) — TeamSAP full-lifecycle coaching; >7,000 customers; >40% growth.

<a id="ref27"></a>27. `1997-teamsap-a3591b` OBS-012 (1997, high) — Andersen had 300 technicians specialized in SAP/Siebel installs.

<a id="ref28"></a>28. `sap-r-3-on-wintel-servers-712986` OBS-005, OBS-006 (1997, high) — 40% of new R/3 licenses on NT by Q4 1996; >2,000 R/3-on-NT systems by Q1 1997.

<a id="ref29"></a>29. `sap-r-3-on-wintel-servers-712986` OBS-020 (1997, high) — Wintel viable for mid-range SAP under ~500 users.

<a id="ref30"></a>30. `sap-r-3-on-wintel-servers-712986` OBS-009, OBS-013 (1997, high) — Oracle7 performance leader; SQL Server within 20% and closing.

<a id="ref31"></a>31. `sap-r-3-on-wintel-servers-712986` OBS-022, OBS-023 (1997, high; outcome) — Forecast (validated): SQL Server becomes leading DB for SAP NT deployments.

<a id="ref32"></a>32. `kastner-ie-v-andersen-expert-report-3de98a` OBS-001 (1999, high; 45 obs) — IE a $3B PC distributor, #3 behind Ingram and Tech Data.

<a id="ref33"></a>33. `kastner-ie-v-andersen-expert-report-3de98a` OBS-009 (1999, high) — Andersen Option 3 = full SAP R/3 package solution.

<a id="ref34"></a>34. `kastner-ie-v-andersen-expert-report-3de98a` OBS-030 (1999, high) — R/3 too risky/expensive for IE's survival window; 18–36 month implementations in 1994.

<a id="ref35"></a>35. `kastner-ie-v-andersen-expert-report-3de98a` OBS-011 (1999, high; outcome) — IE bankruptcy 1996.

<a id="ref36"></a>36. `kastner-ie-v-andersen-expert-report-3de98a` OBS-012, OBS-013, OBS-033, OBS-034 (1999, high; outcome) — PC-distribution consolidation to 2–3 players (MicroAge 2000, Inacom 2001; Ingram + Tech Data/TD SYNNEX survivors).

<a id="ref37"></a>37. `kastner-ie-v-andersen-expert-report-3de98a` OBS-031 (1999, high; outcome) — SAP became dominant global ERP, R/3 → ECC → S/4HANA.

<a id="ref38"></a>38. `ie-appendix-jones-wms-memo-2e5d6c` OBS-001 (1999, high; 15 obs) — Dr. Katherine Jones, *Availability of Client/Server WMS in 1994*: no commercial client/server WMS in US mid-1994.

<a id="ref39"></a>39. `ie-appendix-jones-wms-memo-2e5d6c` OBS-002, OBS-003, OBS-012 (1999, high) — Dominant modes RF handhelds and DEC VT100/200 emulation; neither client/server by Aberdeen's definition.

<a id="ref40"></a>40. `ie-appendix-jones-wms-memo-2e5d6c` OBS-004, OBS-014 (1999, high; outcome) — Manhattan Associates first true client/server WMS (1995); rode lead to $6B+ market cap.

<a id="ref41"></a>41. `2001-sap-the-once-and-future-king-fe2827` OBS-004 (2001, high) — SAP the leader as an integrated suite.

<a id="ref42"></a>42. `2001-sap-the-once-and-future-king-fe2827` OBS-006, OBS-007, OBS-008 (2001, high) — SAP expanding into CRM (vs Siebel), portals, B2B exchanges (vs Commerce One, Ariba).

<a id="ref43"></a>43. `2001-sap-the-once-and-future-king-fe2827` OBS-013 (2001, high; outcome) — Siebel acquired by Oracle 2006.

<a id="ref44"></a>44. `2026-kastner-oracle-longitudinal` OBS-041 (1997; thread) — ~50 observations on Oracle Applications / E-Business Suite from 1997 onward.

<a id="ref45"></a>45. `2026-kastner-oracle-longitudinal` OBS-049, OBS-051 (2003–2005) — Hostile PeopleSoft acquisition ($10.3B, completed Jan 2005) rationalized as eliminating a primary applications competitor.

<a id="ref46"></a>46. `2026-kastner-oracle-longitudinal` OBS-086 (2026) — Oracle Cloud ERP (Fusion Financials) competing with SAP S/4HANA Cloud.

<a id="ref47"></a>47. `2001-compaq-tru64-unix-and-oracle9i-clusters-reduce-cos-17b4b2` OBS-005 (2001) — mySAP.com "One Database" initiative; DB consolidation competing with Oracle9i.

<a id="ref48"></a>48. `dell-sap-v6-d08820` OBS-023 (2004, high) — "SAP has to date been a server Switzerland, neutral to all comers."

<a id="ref49"></a>49. `2001-compaq-tru64-unix-and-oracle9i-clusters-reduce-cos-17b4b2` OBS-006, OBS-012 (2001, low) — Recommendation: SAP should support Oracle9i; Compaq/Oracle partnership predicted enduring.

<a id="ref50"></a>50. `2001-compaq-tru64-unix-and-oracle9i-clusters-reduce-cos-17b4b2` OBS-004 (2001, low) — Tru64 as Oracle9i's primary development platform.

<a id="ref51"></a>51. `2001-compaq-tru64-unix-and-oracle9i-clusters-reduce-cos-17b4b2` OBS-007 (2001, low; outcome) — SAP did NOT embrace Oracle9i strategically; developed SAP HANA in-memory by 2010.

<a id="ref52"></a>52. `2001-compaq-tru64-unix-and-oracle9i-clusters-reduce-cos-17b4b2` OBS-009 (2001, low; outcome) — Tru64 gutted after HP-Compaq merger.

<a id="ref53"></a>53. `dell-sap-v6-d08820` OBS-001 (2004, high) — 10,000+ RISC-Unix EBA systems from Y2K generation aging out.

<a id="ref54"></a>54. `dell-sap-v6-d08820` OBS-002 (2004, high) — 2004 a banner server-replacement year.

<a id="ref55"></a>55. `dell-sap-v6-d08820` OBS-007, OBS-010, OBS-011 (2004, high) — Dell 2-way/4-way Xeon under Oracle 9i RAC; 9–16% better SAP SD than 8-way RISC/Itanium SMP at ~one-third the cost.

<a id="ref56"></a>56. `dell-sap-v6-d08820` OBS-017 (2004, high) — "While Unix is not dead, this announcement puts another nail in the coffin…"

<a id="ref57"></a>57. `dell-sap-v6-d08820` OBS-018 (2004, high; outcome) — Windows server revenue surpassed Unix first time 2005 ($17.7B vs $17.5B, IDC); Linux+Windows displaced Unix by 2005–2006.

<a id="ref58"></a>58. `dell-sap-v6-d08820` OBS-019 (2004, high) — Linux robust enough for mission-critical EBA.

<a id="ref59"></a>59. `dell-sap-v6-d08820` OBS-020 (2004, high; outcome) — 14 straight quarters double-digit Linux server growth; $5.7B in 2005; SAP-on-Linux and Oracle-on-Linux mainstream.

<a id="ref60"></a>60. `dell-sap-v6-d08820` OBS-021 (2004, high) — Dell forecast to take fair server share.

<a id="ref61"></a>61. `dell-sap-v6-d08820` OBS-022 (2004, high; outcome) — Dell worldwide server revenue share 7.5% (2002) → 10.3% (2005).

<a id="ref62"></a>62. `1997-teamsap-a3591b` OBS-018 (1997; outcome) — S/4HANA GA 2015, built exclusively on HANA, successor to R/3 and ECC.

*Prepared read-only from the Kastner Aberdeen Archive. Author testimony sections are Peter S. Kastner's personal recollection and are not archive observations. No master CSVs, DuckDB tables, or wiki pages were modified in producing this draft.*
