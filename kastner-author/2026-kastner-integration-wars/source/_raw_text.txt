# The Integration Wars: TP Monitors, Brokers, Buses and the Plumbing That Never Goes Away, 1983–2026

A longitudinal study from the Aberdeen Group archive

Peter S. Kastner

## A Note on Who Paid

Everybody in the analyst business has to sell work, so there is nothing to hide here, but you should know it before you read. NCR paid for my 1991 guide to open transaction processing. Oracle sponsored two of the 2001 integration papers. Computer Associates was my largest client and Aberdeen's, and for two years Aberdeen trained CA's new-hire sales force. I was a strategic advisor to Katrina Garnett, the founder of Crossroads Software, spoke at Crossroads press events, and later served as an expert witness in her corporate-name case. I flag each of these again where the evidence appears.

## Prologue: Fix the Plumbing, Become the Plumbing

Here is my thesis:

Every generation of integration middleware — transaction processing (TP) monitors, object brokers, enterprise application integration (EAI) brokers, enterprise service buses (ESBs) — fixed its predecessor's plumbing and then became a maintenance layer of its own. Aberdeen called that pattern in each generation. We also bet on the wrong vendor as winner in almost every one.

The archive holds 111 period studies on this subject, from 1983 to 2007. Forty of them are mine, as author, co-author or presenter. The automated scorer that grades our forecasts gives the period evidence a mean of 3.48 on a five-point scale: 280 observations at 4 or 5, and 20 at 1. That is a respectable record on architecture. The 1s are mostly vendor bets.

I now call this pattern the integration tax: a permanent overhead that enterprises pay no matter how good each component becomes. I have used the phrase for a long time, but I cannot tell you when I first said it, and no document in the archive from the period uses it. It first appears in my 2026 memoir.¹ So read it as my 2026 name for something the period documents describe in other words. Here are those words.

## Chapter 1: Before Open Systems, 1983–1990

### The queue

In June 1983 I was at Stratus Computer, and I wrote a paper for an IEEE database journal on Stratus's fault-tolerant transaction environment.² Most of it was about hardware: pairs of Motorola 68000 processors checking each other on every board, at about $100 a chip, redundancy that "was not practical until VLSI." The part that matters for this story was the software. Stratus's Transaction Processing Facility (TPF) put a message queue between the programs that handled terminals and the programs that did the work. One queue could connect any number of requesters to any number of servers, and an administrator could redirect a queue to another module without recompiling the application.²

That is the requester/server pattern. Every middleware layer in this study is a version of it, scaled up and sold again.

### DEC's turn

By 1987 I was at Digital Equipment Corporation (DEC), chairing the DECtp Performance and Competition Task Force.³ In July 1988 DEC launched DECtp at the Plaza Hotel in New York, with claims of "up to 27 transactions per second on our large VAX 8830 systems."⁴ DEC's internal company memo that month drew the architecture as three parts: a front end for forms, a transaction server (the monitor), and a resource manager (the database), "fully distributed in network."⁵

On August 1, a month before I joined Aberdeen, I spoke on DEC's "Blue Monday" sales training broadcast. I put the TP market at $21 billion a year, growing at more than twice the rate of the computer market. I said DEC had less than 5% of it, and that "everyone projects" DEC would "more than triple its size in transaction processing in the next several years."⁶ Then I quoted Aberdeen's John Logan, who went further: "Digital may well become the vendor of choice for TP in the 1990s."⁶

Make no mistake, Logan's call was wrong, and I repeated it. DEC never got there; Compaq bought it in 1998. The scorer gives that call a 1, and it deserves it. My own forecast was about sales, and I have found no figures in the archive that settle it. I was too close to the vendor, because I was on its payroll, and I was reading an architecture as if it were a market.

The architecture part held up. At the same event a Paine Webber analyst said "the dinosaur mainframe approach is being challenged" by distributed TP, and DEC's Rick Case pointed out that converting to IBM's Systems Application Architecture (SAA) meant about 50,000 pages of documentation and a three-to-seven-year migration.⁶ (He was right: see the FLORIDA project in this archive.) Both points score 4. The mainframe stayed. The pressure on it was real.

### Sizing the high end

Aberdeen's first years paid the rent with OLTP (online transaction processing) market studies for hardware vendors that wanted a piece of IBM's business. For Encore Computer in January 1988 we sized the high-end market: $1.4 billion in 1989 for applications above 25 transactions per second (TPS), and $630 million in 1990 above 100 TPS. Our baseline was an IBM 3090-180J running CICS (IBM's Customer Information Control System, the dominant mainframe TP monitor) and DB2 at about 40 TPS, for $8 million over five years.⁷ For BBN Advanced Computers in 1989 we put OLTP spending at $14.1 billion on mainframes, $10 billion on minicomputers and $0.2 billion on microcomputers, growing 18% a year.⁸ In 1990 I delivered for Bull an audit of its Debit-Credit benchmarks on the DPS 9000 and DPS 7000 mainframes, plus a study of cooperative processing, for $77,000 and expenses.⁹

Turn the marketing into arithmetic: $8 million for 40 TPS is $200,000 per transaction per second of capacity. That number is why every minicomputer and Unix vendor in the country wanted into OLTP, and why they needed a TP monitor to get there.

## Interlude: The TPC as an Accelerator, 1988–1998

The Transaction Processing Performance Council (TPC) was founded in August 1988, and I helped. Our 1992 slide deck says so plainly: "Founded in 1988 with Aberdeen principal help."¹⁰ I committed Digital Equipment as founding member, starting the sign-ups of the founding members. Before the TPC, vendors fought over homemade benchmarks called ET1, TP1 and Debit-Credit, and the numbers meant whatever the vendor's marketing department wanted them to mean.¹¹

The TPC turned that fight into engineering. In March 1992 we wrote that TPC competition "has resulted in startling improvements in price-performance that buyers can literally take to the bank": price/performance had improved fivefold in two years, and 35% in the first months of 1992 alone. Most of the gain came from performance, not price cuts. "Faster software is effectively a free hardware upgrade."¹² The same quarter, price/performance leadership changed hands six times.¹² That year I wrote that the Unix database vendors had "sufficiently improved their software efficiencies to support the terminal user counts demanded by the high-end TPC-A throughput."¹³

The TPC never required a TP monitor. Most vendors used one anyway, and the published results show it.

- **1994–96.** Jim Gray's 1996 tabulation lists 81 TPC-C results. Sixty-nine of them, 85%, ran a TP monitor, and 63, 78%, ran Tuxedo, the Unix monitor that began at AT&T Bell Laboratories. TOP END, Encina, ACMS and Pathway account for six more. The 12 without a monitor were Microsoft SQL Server (8), IBM AS/400 (3) and one Informix result.¹⁴
- **1998.** Of the top 20 TPC-C results by price/performance as of February 1998, 18 used a TP monitor.¹⁵
- **After 2000.** The TPC's own file of 393 results from 2000 to 2025 still has a "TP Monitor" column, but the word changed meaning. Microsoft COM+ appears 304 times and Tuxedo 48; most of the rest are application servers and, lately, web servers.¹⁶

Why use a monitor that wasn't required? Jim Gray explained the arithmetic. The old Debit-Credit test needed 100 terminals per TPS, so "a transaction monitor was almost certainly required"; TPC-A needed only about 10 per TPS, not enough by itself to justify one.¹⁷ Vendors used monitors because a monitor that pooled database connections across thousands of terminals won on price/performance. And from February 1995, TPC-C required "a full featured transaction monitor" whenever transactions were routed, to stop vendors from faking the routing in the operating system.¹⁸

I can't give you the same count for TPC-A, 1990–95. The TPC no longer publishes those results, and I could not find a complete list. One I can name: Digital's VAX 9000 ran 69.4 TPS on TPC-A with ACMS, DEC's monitor.¹⁹

Bottom line: the benchmark made the monitor a competitive weapon. The monitor makers, Tuxedo above all, rode the TPC into the open-systems data center.

## Chapter 2: Open OLTP, 1991–1994

In 1991 I wrote *Open Online Transaction Processing: An Enterprise Manager's Guide*. NCR paid for it, and NCR Korea published a Korean edition. The arguments were mine.²⁰ I defined open OLTP as a "computer mechanism that changes the state of a business in real time while using industry standards that support interoperability across diverse computing systems."²¹ My conclusion was that open OLTP was technically mature enough for serious business consideration.²¹ The guide cited the product manuals for the three open monitors of the day: NCR's TOP END, Transarc's Encina and USL's Tuxedo 4.2.²⁰ I said the same thing to NCR Norge's customers in Oslo in September 1992, where I was the lead lecturer at a 22-city seminar NCR hosted.²²

Those calls score 4 and 5. The industry did move production work off proprietary systems onto Unix and standards over the next decade.

### Three tiers and too many standards

By 1993 the picture was three tiers. With John Logan and Tom Willmott I wrote that three classes of midrange server would be the building blocks: data center application servers, gateway servers and distributed production servers.²³ Our June 1993 study, *Distributed Open Production Systems*, drew one distributed business across five platform families: order processing on Stratus with Encina and the Distributed Computing Environment (DCE), credit on an IBM S/390 with CICS and DB2, resource planning on an HP 9000, and warehouse distribution on an RS/6000 with Informix.²⁴

Look at that diagram with 2026 eyes. Five platform families, four databases and two monitors, held together by a standard. It was the right picture of the problem. It was the wrong bet on the solution.

The bet was DCE, the Open Software Foundation's distributed computing standard. In August 1993 we wrote that midrange servers would move from TCP/IP to DCE within the next several years.²³ They didn't. TCP/IP and, soon, the web won, and DCE became a footnote. The scorer gives it a 1. By September 1994 I was hedging: the next three years would bring "an explosion of messaging-aware systems software, including Informix DSA, Sybase Navigation Server, CORBA, and DCE."²⁵ The explosion came. Most of the names on that list did not survive it.

## Chapter 3: Objects, Messages and the Web, 1995–1997

This is the chapter where I wrote least. Of 20 studies, two are mine. The rest are Aberdeen house profiles of vendor products, most of them commissioned.

In 1995 I wrote that the next big move in software was object-oriented development, and that the products were in place but the object request broker (ORB) infrastructure was missing.²⁶ The Object Management Group's CORBA (Common Object Request Broker Architecture) and Microsoft's OLE and later DCOM were the contenders.

Aberdeen's house work in these years was right about the plumbing and wrong about the platforms.

- **Right.** Commercial messaging was potentially on the verge of a big increase in strategic importance.²⁷ Web database applications needed "TP-monitor-like middleware" to scale.²⁸ IBM's MQSeries offered assured, once-and-only-once delivery.²⁹ MQSeries is still sold today, as IBM MQ.
- **Wrong.** Distributed objects would become the foundation for enterprise groupware.³⁰ Tandem's ServerWare would become the industry-standard platform for multi-tier, high-availability computing.³¹ Windows NT would not scale to enterprise workloads in this century.³¹ All three score 1.

The TP monitor didn't go away; it went to the web. In November 1996 Aberdeen credited Digital's low NT price on TPC-C to "an elegant Internet technology approach for transaction handling that eliminates an expensive Tuxedo-based front-end processor," while Compaq's fastest result still ran "a Sybase database and Tuxedo transaction monitor."³² In July 1997 "BEA's Tuxedo was once again validated as a performance enhancer."³³

By August 1997 Aberdeen's Jeanine Fournier was asking whether distributed object technology was a dead skunk or a live wire.³⁴ Fair question. The answer turned out to be neither. CORBA lived on inside telecom and finance, Microsoft went its own way, and the web routed around both.

## Chapter 4: EAI Becomes a Category, 1997–2004

### Crossroads

I was a strategic advisor to Crossroads' founder, Katrina Garnett, spoke at its press events, and later testified as an expert witness in her corporate-name case.

In 1997 Crossroads Software launched a new category: packaged integration between front-office and back-office applications. I was on the platform. The launch put the cost at $1–5 million to connect each pair of applications, and US in-house programmer spending on integration at $50–100 billion a year.³⁵ In the company's advertising I said, "this is a clear buy versus make decision. You don't want to be making these complex collaborations. They break easily, they cost a fortune to build, and they're really hard to maintain." I put the typical cost of tying two major applications together at $1.5–4 million, and said buying instead would cut it 40–60% over a five-to-seven-year life, "sometimes as much as 90 percent."³⁶ I also said that "there is no other company doing exactly what Crossroads is doing," and "It's basically plug and play."³⁷

Grade me. The diagnosis was right: hand-built point-to-point integration was fragile and expensive, and the market for packaged integration was real. "No other company" was ad copy, and it didn't stay true for long. "Plug and play" was not true then and is not true now. Crossroads changed its name to CrossWorlds Software and filed to go public on Nasdaq in March 2000.³⁸ In October 2001 it agreed to be bought by IBM for $4.65 a share in cash,³⁹ about $129 million.⁴⁰ The category succeeded. The company that launched it did not get to own it. But IBM and IBM services got to do all that 2000s integration.

### The category takes shape

In May 1998 Aberdeen's practice summaries said EAI was "to become critical and strategic."⁴¹ They also missed two things: that Microsoft would deliver production-quality COM+ on Unix,⁴² and that remote procedure calls were a "small and diminishing category."⁴³ Both score 1. RPC came back as web services and never left.

In December 1998, with Ed Black and Jeanine Fournier, I wrote our main EAI report. We opened by saying that while EAI had "received media attention, its popularly understood constituency and enterprise value remains, at best, misunderstood."⁴⁴ Our argument was that EAI differed from older middleware because it was a reusable architecture rather than a one-time fix for each application.⁴⁴ The study scores high. That was the promise. Chapter 5 is about what happened to it.

### Computer Associates

Disclosure again: CA was my largest client and Aberdeen's. For two years we trained its entire new-hire sales force, and its time-to-productivity improved. I spoke at CA's CIO conferences around the world, was quoted on the Jasmine CD-ROM sleeve, and was quoted in a CA annual report.

In January 1999 CA announced a Common Computing Infrastructure for its Harmony strategy, to be built on its Jasmine object database and its Unicenter TNG management platform. Computerworld quoted me likening the plan to Microsoft's Distributed Internet Architecture: "The vision is that, over time, CA will deliver products, beginning with Harmony, [that will help] to create a platform that lets programmers essentially plug and play their application logic."⁴⁵ Plug and play again. At CA World that year my session slide carried a warning that I should have read to myself: "Remember DCE, DME & OSI?"⁴⁶ Standards-based infrastructure frameworks had failed before. CA's framework did not become the industry's framework either.

Our relationship with CA was good while Charles Wang ran the company. It ended soon after Sanjay Kumar succeeded him as chief executive in August 2000.⁴⁷

### Life of its own

Then the bill came due. In February 2000 Aberdeen's Tom Dwyer forecast that the EAI market would consolidate under e-business demands.⁴⁸ It did; CrossWorlds was one of the companies consolidated.

In 2001 Oracle sponsored two Aberdeen papers on integration and return on investment. Oracle commissioned the June paper; Aberdeen released a vendor-neutral version in July. Those papers carry Aberdeen's best-known integration statistic: "on average 40%" of the enterprise IT budget went to application integration, "as much as 70% in certain situations."⁴⁹ It appears in the archive once, in 2001, in papers sponsored by a vendor that sold integrated suites. But the 40% number came from IT management surveys; they saw integration as a huge headache as departmental teams were constantly asking for integration of their latest shiny-ball application to the corporate application plumbing.

The sharper line came from Katherine Jones that May: "EAI platforms assume a life of their own in IT infrastructure, may add another layer of complexity to software selection, and create challenging maintenance problems in the very areas they were supposed to enhance."⁵⁰ The scorer gives it a 5. That sentence is the integration tax, written down twenty-five years before my memoir gave it a name. Four years after Crossroads promised to cut maintenance costs, the integration broker had become something to maintain. I saw the same thing at ITT Hartford: even vendors NCR, Sybase, and Microsoft together couldn't keep a customer-facing app, a database, and an OS at one product level that allowed consistent service levels.

After 2001 Aberdeen's integration coverage nearly stops. Between the dot-com bust and the SOA wave there is the 2003 report on enterprise information integration and my October 2003 *IT Technology Themes and Trends*, and little else.⁵¹ ⁵²

## Chapter 5: SOA and the Service Bus, 2005–2007

Service-oriented architecture (SOA) was the fourth generation: wrap applications as services, connect them through a standard bus, and stop writing point-to-point code. In 2006 I led Aberdeen's enterprise integration research agenda as we got ready to sell the company.

### What the buyers said

In my February 2006 webinar, over half of survey respondents predicted that 50% or more of their software would be SOA-based within five years.⁵³ That is their forecast, not mine, and it is unscored. Here is the contrarian number from the same survey. The top reason for adopting SOA, at 50%, was new business capabilities. Managing integration costs came sixth, at 24%.⁵³ The buyers were not buying SOA to cut the integration tax. They were buying it to build new things, which meant more integration.

### What I warned

In May 2006 I published *Achieving More Value from Enterprise Applications*, and an interview about it put my warnings in the plainest words I had. "There are siloed applications connected with the software equivalent of chewing gum and baling wire."⁵⁴ "SOA takes planning, lest IT fall into what we call an 'accidental architecture.'"⁵⁴ And the one I am proudest of: "Some SOA buyers believe they can upgrade to the SOA versions of their ERP applications and then use the result as their SOA toolset. We warn against that approach in our report — it is dangerous."⁵⁴

An accidental architecture is what you get when every project buys its own integration. It is chewing gum and baling wire with a standards badge on it.

In August 2006, writing on IBM's purchase of Webify, I said SOA services "will contain a composite of packaged and homegrown applications for the foreseeable future" — not a total rewrite.⁵⁵ That scores 5. In July, on HP's purchase of Mercury, I wrote that SOA reached across the whole design-code-test-deploy-maintain lifecycle and demanded new operational monitoring.⁵⁶ Twenty years later, that monitoring is a product category of its own.

### Where it stuck

The June 2006 ESB report found the bus itself was not the hard part. Building the metadata repository and registry — the catalog of what services exist and who may call them — stymied 50% of respondents and 73% of the Best-in-Class.⁵⁷ Remember that number. It comes back in the coda. And AI product developers take note.

The Composite Applications benchmark Rick Saia and I published in December 2006 found half of large companies taking an enterprise SOA approach, and 53% of small ones preferring "SOA Lite," given their resources.⁵⁸ In March 2007 we found that for 42% of companies SOA governance was an update to IT governance they already had, and half wanted SOA governance to apply policy uniformly across the organization.⁵⁹ Governance — who decides, who owns the catalog — was the new plumbing.

Not all the 2006 noise was ours. A SYS-CON editorial headlined our research "SOA Adoption at 90 Percent?!" and claimed nine of every ten companies were adopting SOA.⁶⁰ The scorer gives that a 1. silicon.com's headline, "SOA adoption eats up 40 per cent of IT resources," was closer to the point.⁶¹

### Process

Business process management (BPM) belongs here as the process layer on top of SOA, not as a story of its own. My August 2006 BPM benchmark surveyed more than 160 Global 5000 enterprises.⁶² The diagnosis was the same as for integration: "Business process management isn't integrated well with the rest of IT; the silos were never designed for cross-application communications, and it is expensive to re-plumb the IT infrastructure."⁵⁴ I return to the decisions BPM was supposed to own in *Nobody Owned the Decisions*, my ERP study in this memoir volume.⁶³

## Coda: The Fifth Generation, 2024–2026

On November 25, 2024, Anthropic open-sourced the Model Context Protocol (MCP), a standard for connecting AI assistants to the systems where data lives. Its pitch: "replacing fragmented integrations with a single protocol."⁶⁴ Every generation in this study made the same promise: DCE, CORBA, EAI and the ESB.

The rest of the story is moving quickly, and in a familiar order. In July 2025 MuleSoft, an integration vendor of the iPaaS (integration platform as a service) generation that followed SOA, made MCP support generally available, letting customers expose existing APIs and integrations to AI agents.⁶⁵ On December 9, 2025, Anthropic donated MCP to the Linux Foundation's new Agentic AI Foundation, which reported more than 10,000 published MCP servers.⁶⁶ In January 2026 MuleSoft announced a curated catalog of public MCP servers in its Agent Registry.⁶⁷

A registry. In 2006 the registry stymied 73% of the best companies building an ESB.⁵⁷ Twenty years later the vendors are selling one again, for agents.

I have no prescience scores for 2026, so here is a forecast, plainly labeled. First, I believe MCP will do for agents what TP monitors did for terminals: it will win, because a single protocol beats ten thousand custom connectors. And I believe that within five years the hard and expensive part will be the same as in 2006 — the catalog, the policies and the governance — not the protocol. Ten thousand servers is not an architecture. It is the next accidental one. Second, the MCP of 2026 will look laughably crude by 2030 standards. Hey, I learn from my mistakes, sometimes.

## What We Got Right, What We Got Wrong

### Right

- **The pattern.** From the Stratus queue in 1983 to the registry in 2006, the archive read the plumbing correctly: requester/server separation, messaging as strategic, TP-monitor-style middleware for the web, a reusable integration layer instead of one-off fixes.
- **The life of its own.** "EAI platforms assume a life of their own" (2001) and "accidental architecture" (2006) both called the maintenance burden of the new layer before buyers felt it.
- **Composite, not rewrite.** In 2006 I said SOA would be a mix of packaged and homegrown systems for the foreseeable future. It was.
- **The ERP trap.** Using an ERP vendor's SOA release as your integration toolset was dangerous. I said so, and I'd say it again.

### Wrong

- **Vendors.** DEC as the vendor of choice for transaction processing (Logan's, which I repeated, 1988). DCE replacing TCP/IP (mine and my co-authors', 1993). Distributed objects, LinkWorks and ServerWare (house profiles, 1995–96). COM+ on Unix (1998).
- **"Plug and play."** I said it about Crossroads in 1997 and about CA in 1999. Integration has never been plug and play, and I knew better.
- **Too close to the client.** The misses cluster where an employer or a sponsor was in the room: DEC in 1988, when I worked there, Crossroads in 1997, CA in 1999. The architecture calls held up; the calls on the sponsor's own prospects did not. That is the lesson I take from this study about my own trade.

## Bottom Line

Five generations, the same arithmetic. In 1988 an IBM mainframe cost $200,000 per TPS of capacity, and the monitor was the way off it. In 1997 Crossroads put the cost of connecting each pair of applications at $1–5 million, and the broker was the way out. In 2006 the bus was the answer, and the registry was the problem. In 2026 the protocol is today's answer.

Each fix was real. Each became the next thing to maintain. My advice to the IT executive deciding today is the advice I give in my memoir: treat integration as first-class infrastructure from the start, own the catalog and the governance yourself, and do not let any vendor — mine included — tell you it is plug and play.

— Peter S. Kastner, December 2026

## Citations

1. Chapter 10: The Long View — What Fifty Years of Technology Markets Teach (1966-2026) (2026). `study-volume-1-ch10-the-long-view-1966-2026`
2. A Fault-Tolerant Transaction Processing Environment (Stratus/32, IEEE Database Engineering, June 1983) (1983). `study-ieee-db-stratus-32-psk-1d4564`
3. Peter S. Kastner — Resume and Performance Review (DEC Application, c.1987) (1987). `study-dec-resume-performance-review-3-1f133b`
4. DECtp Press Conference Transcript and Benchmark Charts, Plaza Hotel NYC, July 1988 (1988). `study-dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836`
5. MGMT MEMO Volume 7, Number 5 — Digital's State of the Company Meeting (1988). `study-dec-mgmt-memo-v7n5-state-of-company-1988-6a9954`
6. DEC 'Blue Monday' Internal Sales Training: DECtp Strategy vs IBM and Tandem (1988). `study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc`
7. OLTP Market Transaction Processing Needs: A Vertical Market Analysis for Encore Computer (1988). `study-1988-encore-oltp-market-tps-needs-deee45`
8. OLTP Market Research for BBN Advanced Computers (1989). `study-bbn1989-1e6838`
9. Bull DPS 9000/7000 Debit-Credit Benchmark and Cooperative Processing Proposal (1989). `study-bull1990-d-c-benchmarks-8b5d9c`
10. TPC Benchmarks: Users Benefit From Competition (1992 Presentation Notes) (1992). `study-tpcbench92-139998`
11. A Primer on Comparing Debit Credit Tests (Kastner, DEC CSG, 1988) (1988). `study-dec-primer-comparing-debit-credit-tests--c30cfa`
12. Better Performance and Lower Prices Through TPC Benchmarks (1992). `study-1992-tpc-benchmarks-vp-745fa1`
13. Here Come the Hot Boxes: Unix/RDBMS TPC-A Performance Analysis (1992) (1992). `study-tpc2-92-c2a45c`
14. Jim Gray, "TPC-C Results – Revision 3.X", TPC_Performance.xls (August 1996) — https://jimgray.azurewebsites.net/WICS_96_TP/TPC_Performance.xls
15. David Ritter, "The Middleware Muddle", DBMS (May 1998), reprinted in SIGMOD Record 27:4 (December 1998) — https://dl.acm.org/doi/pdf/10.1145/306101.306141
16. Transaction Processing Performance Council, TPC-C Revision 5 results file (valid as of July 18, 2025) — https://www.tpc.org/downloaded_result_files/tpcc_results.xlsx
17. Jim Gray (ed.), "The Evolution of TPC Benchmarks: Why TPC-A and TPC-B are Obsolete" — https://jimgray.azurewebsites.net/papers/TPC_Evolution.doc
18. Jim Gray (ed.), The Benchmark Handbook, chapter 12, "TPC-C" — https://jimgray.azurewebsites.net/benchmarkhandbook/chapter12.pdf
19. Digital Technical Journal — Transaction Processing, Databases, and Fault-tolerant Systems (Volume 3, Number 1, Winter 1991) (1991). `study-dtj-v03-01-tp-and-fault-tolerant-1991-cf078c`
20. Open Online Transaction Processing: An Enterprise Manager's Guide (1991). `study-aberdeen-open-online-transaction-process-ea272f`
21. Open Online Transaction Processing: An Enterprise Manager's Guide — Korean (Hangul) Translation, c. 1991/1992 (1991). `study-aberdeen-open-oltp-enterprise-managers-k-3fc536`
22. NCR Norge AS Open OLTP/RDBMS Mini-Seminar, Oslo, 11 September 1992 — Kastner / Aamodt / Hansen (1992). `study-ncr-norge-open-oltp-rdbms-seminar-1992-0-7f5414`
23. Building Distributed Systems with Midrange Servers (1993). `study-nti-11-distributed-midrange-servers-1993-dedd19`
24. Aberdeen Group — Distributed Open Production Systems: The Next Generation Begins (1993) (1993). `study-aberdeen-dops-distributed-open-prod-syst-cbae77`
25. Surfing the Parallel Architectures (1994). `study-1994-surfing-the-parallel-architectures--c52d66`
26. Software Market Dynamics (1995). `study-software-market-safegu~1-ea7453`
27. Commercial Messaging: The Keystone Of Strategic Long-Term Distributed Computing (1995). `study-aberdeen-1995-commercial-messaging`
28. The Artful Web They Weave: Spider Technologies' NetDynamics (1996). `study-aberdeen-1996-spider-technologies-netdynamics`
29. IBM Extended Transaction Systems Family (1997). `study-1997-ibm-extended-transaction-systems-fa-0369fa`
30. Digital LinkWorks: Delivering Solutions to MIS and End-Users (1995). `study-aberdeen-1995-digital-linkworks`
31. Tandem's Vision, Architecture, and First Products For 21st Century Electronic Business (1996). `study-aberdeen-1996-tandem-vision-21st-century-electronic-business`
32. Digital Debunks the NT/SMP Scalability Myth (1996). `study-aberdeen-1996-digital-debunks-ntsmp-scalability-myth`
33. Informix and Silicon Graphics Reach New TPC-C SMP High-Water Mark (1997). `study-1997-informix-and-silicon-graphics-reach-98e6ea`
34. Distributed Object Technology: Dead Skunk Or Live Wire (1997). `study-1997-distributed-object-technology--dead-3cf2d1`
35. Crossroads Software launch event (June 1997): Industry of Collaborations for Plug-and-Play Integration (1997). `study-crossroads-launch-front-back-office-integration-508c58`
36. Crossroads Ad 1 (1997): Buy vs Make EAI Integration (1997). `study-crossroads-ad-buy-vs-make-integration-fc4acd`
37. Crossroads Ad 2 (1997): Process Wear for Enterprise Applications (1997). `study-crossroads-ad-process-wear-enterprise-apps-9c8527`
38. CrossWorlds Software, Inc. (formerly Crossroads Software, Inc.), Form S-1/A (filed March 17, 2000) — https://www.sec.gov/Archives/edgar/data/1037834/0001012870-00-001410.txt
39. CrossWorlds Software, Inc., Form 8-K, merger agreement with IBM (filed November 7, 2001) — https://www.sec.gov/Archives/edgar/data/1037834/000089161801501977/f76850e8-k.htm
40. InternetNews, "IBM (Finally) Buys CrossWorlds For US$129m" — https://www.internetnews.com/archive/ibm-finally-buys-crossworlds-for-us129m/
41. Enterprise Resource Planning: 1998 Practice Summary (1998). `study-erpv2p~1-b15573`
42. Internet Infrastructures: 1998 Practice Summary (1998). `study-intern~1-45df51`
43. Middleware Technology: 1998 Practice Summary (1998). `study-middle~1-a64fa0`
44. Enterprise Application Integration: Advanced Technologies and a Sense of Process (1998). `study-1998-enterprise-application-integration-advanced-techno-71496c`
45. CA to Define Middleware Architecture (1999). `study-ca-to-define-middleware-architecture-c747bd`
46. What's So Important About Infrastructure? (Session UIT15P, CA Unicenter Conference 1999) (1999). `study-1999-uit15p-ca-unicenter-infrastructure-psk-d88ad8`
47. Computer Associates International, Form 8-K, Exhibit 99.1, "Computer Associates Appoints Sanjay Kumar CEO" (August 7, 2000) — https://www.sec.gov/Archives/edgar/data/356028/000035602800000024/0000356028-00-000024-0002.txt
48. Enterprise Application Integration: Evolving to Meet e-Business Demands (2000). `study-2000-enterprise-application-integration1-9e1eca`
49. Leaving Well Enough Alone: Enterprise Application Integration's Impact on ROI (2001). `study-oracle-wp-prod-6-a42b4b`
50. Middleware/EAI Alternatives and Portera Pre-Integration (Draft Fragment) (2001). `study-oracle-middleware-fragment-5-d3d774`
51. Enterprise Information Integration: The New Way to Leverage E-information (Second Edition) (2003). `study-aberdeen-eii-2003-ea3f1a`
52. IT Technology Themes and Trends (2003). `study-technology-themes-2003-04`
53. Enterprise Integration Technology: Aberdeen Group's Market Trends & Research for 2006 (2006). `study-soa-aon-webinar-022206a-125e6b`
54. Q&A: Achieving More Value from Enterprise Applications (2006). `study-q-a-achieving-more-value-from-enterprise-d1d7dd`
55. IBM + Webify = Industry SOA Application Jumpstart (2006). `study-ma-ibm-webify-5e0d4b`
56. HP Can Boost SOA Offerings with Acquisition of Mercury (2006). `study-hp-can-boost-soa-offerings-with-acquisit-48e07e`
57. Enterprise Service Bus: an SOA Middleware Foundation (2006). `study-esb-0617-5cc5fa`
58. The Composite Applications Benchmark Report: How SOA Standards Are Accelerating Business Change (2006). `study-ra-composite-apps-289c2f`
59. Application Lifecycle Management: Used by the Best of the Best in Class (2007). `study-soa-lifecycle-perspective-1ff953`
60. SOA Adoption at 90 Percent?! (2006). `study-soa-adoption-at-90-percent-c9c4ec`
61. SOA adoption eats up 40 per cent of IT resources (2006). `study-soa-adoption-eats-up-40-per-cent-of-it-r-d0cf12`
62. The Business Process Management Benchmark Report: Achieving Real Results through Monitoring and Performance Measurement (2006). `study-ra-bpm-2006-f5a558`
63. Nobody Owned the Decisions: ERP Beyond SAP, 1994-2006 (2026). `study-2026-kastner-erp-beyond-sap`
64. Anthropic, "Introducing the Model Context Protocol" (November 25, 2024) — https://www.anthropic.com/news/model-context-protocol
65. MuleSoft, "Introducing MuleSoft MCP Support" (July 10, 2025) — https://www.mulesoft.com/platform/ai/model-context-protocol/announcement
66. The Linux Foundation, "Linux Foundation Announces the Formation of the Agentic AI Foundation (AAIF)" (December 9, 2025) — https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation
67. MuleSoft Blog, "Announcing the Availability of Public MCP Servers in Agent Registry" (January 27, 2026) — https://blogs.mulesoft.com/news/public-mcp-servers-in-agent-registry/

---

**About the citations.** Superscript numbers point to the list above: 54 studies in the Aberdeen Group archive, shown by title, year and `study-` ID, and 13 outside sources, shown with their URLs. Facts about my roles with Crossroads Software and Computer Associates, and my recollection of the phrase "integration tax", are my own testimony and carry no citation. Two cited records are 2026 synthetic studies, my memoir chapter and my ERP study, and are used only as cross-references, not as period evidence. Prescience scores are the archive's automated long-horizon scores, not my own verdicts.
