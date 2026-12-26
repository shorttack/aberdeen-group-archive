#  Nobody Owned the Decisions: ERP Beyond SAP, 1994–2006

A longitudinal study from the Aberdeen Group archive, with a 2027 coda

Peter S. Kastner

## Prologue: The Decisions Were the Product

The vendors sold enterprise resource planning (ERP) as software you installed. The record says something different. ERP was a long list of decisions the customer had to make — how an order is entered, how inventory is costed, how an invoice is laid out, which discount applies to which customer under which promotion — and the software only recorded the answers. In my experience, the projects that failed did not fail on code. They failed on decisions nobody owned.

That is the thesis of this study, and I'll state it plainly: ERP applications, SAP's above all, were hard to implement because they demanded so many user decisions, down to the last detail of an invoice. The vendors competed on features. The customers paid for the decisions.

Make no mistake, the stakes were large. By 1998 Aberdeen sized ERP as a $17.7 billion market: SAP held 33%, Oracle 10%, J.D. Edwards 7%, PeopleSoft 6% and Baan 5%¹. Behind the software sat an implementation industry, and it existed for one reason: somebody had to help the customer make those decisions.

### I learned it before anyone called it ERP

My first project from the beginning was at Ocean Spray Cranberries in the early 1970s, when I worked for Arthur D. Little Systems (ADLS). The functional specification covered order entry, inventory control, shipping, invoicing and sales analysis — complicated by government contract accounting and several kinds of promotional discounting. The machine was a Burroughs B1700 with TC500 terminals at four locations across the country². I was 25, the implementation project manager and lead programmer, on a budget I knew was unreasonable going in. At the first compile I could see the machine was short of memory. I reported it. A month later I was reassigned to Chase Manhattan, and ADLS later settled with Ocean Spray.

Then came United Shoe Machinery (USM). The court record tells it better than I can:
- **The contract:** a fixed-price "turnkey" material-control system, signed in March 1977 for $333,913.20.
- **The promise:** two seconds per field.
- **The test:** in September 1978, thirty seconds at four terminals, against a design for fourteen.
- **The judgment:** $4.2 million with interest, more than twelve times the contract price.

My part at USM was small, and I won't inflate it: I ordered the hardware, accepted it at the factory and staged it. What I can testify to is what did not happen. Nobody owned the test.

Hold those two projects in mind. A specification full of customer-specific choices, priced as if it were a package. A performance promise nobody measured. Twenty years later the industry had a new name for the product, and the same two problems.

### Aberdeen wrote it down in ERP vocabulary

By the mid-1990s Aberdeen was describing the same failure modes in the language of packaged applications. Our 1996 study of Baan listed three ways "static" ERP failed customers: elongated configuration and implementation times, rigidly imposed predefined practices, and a plethora of configuration parameters³. That same year, *Taming SAP R/3* reported that the vast majority of senior executives evaluating or implementing R/3 considered outside professional services mandatory. It also said a company's ability to adopt the best-practice processes embedded in R/3 had to be assessed before implementation started⁴.

Turn that into arithmetic. If the decisions had been easy, nobody would have hired an army of consultants to make them. By 1998 SAP, Oracle, Baan, J.D. Edwards and PeopleSoft all required professional services to get their software into production⁵.

### The case that put it on the record

In 1999 I wrote the expert report for the defense in *Intelligent Electronics v. Andersen Consulting*⁶. IE was a PC distributor. In 1994 it looked at SAP R/3 as one option for replacing its systems, and the record shows the option was judged too risky and too expensive: the implementation would have run past IE's survival window⁶. I commissioned Katherine Jones, Aberdeen's ERP analyst, to check the state of the packaged market. She found that no commercially available client/server warehouse management system existed in the United States in mid-1994; the first shipped in 1995⁷.

The software was immature, and the customer could not hold still. IE repeatedly changed the project's scope and requirements while its management turned over⁶. The failed implementation was one cause among several of IE's exit from PC distribution in 1997⁵⁰; the PC distribution business was consolidating to two or three players regardless⁶. Bottom line on IE: you cannot install a decision you have not made.

### The customers said it themselves

Twelve years after IE considered R/3, the surveys caught up with the thesis. In 2006 more than half the enterprises we surveyed were unhappy with the return on their enterprise applications, which we described as connected with "duct tape, chewing gum, and string"⁸. In December 2006 only 19% of companies said their applications gave them the flexibility they needed⁹. By May 2007 that figure was 15%. More than two-thirds of supply-chain-intensive companies said their ERP systems impeded visibility because of customized workarounds¹⁰.

Customized workarounds. More than thirty years after Ocean Spray, the decisions nobody owned had come back as code nobody wanted.

### What this study covers, and what it owns

The chapters that follow track SAP's challengers — Baan, PeopleSoft, J.D. Edwards, Lawson, Dun & Bradstreet Software and Oracle Applications — from 1994 to 2006. They cover:
- the implementation industry that grew up around them;
- the argument over integrated suites versus best-of-breed point products;
- the consolidation that left Oracle and SAP standing;
- the 2005–06 promise that service-oriented architecture (SOA) would make ERP flexible at last.

The SAP story itself is told in a companion study and appears here only where it carries the argument.

I'll be clear about where I stood. Most of the vendor research in these pages was Aberdeen house work or the work of colleagues, not mine. Where I had a role, I say so:
- On camera at the 1997 Crossroads Software launch.
- Co-author of the 1998 enterprise application integration report.
- Co-author, with Katherine Jones and Tom Dwyer, of two 2001 white papers on suites versus point products — research that Oracle sponsored, which I disclose where I use it.
- Expert witness in the IE case.
- Lead on the 2006 SOA research.

I'll also own the misses. In 1997 Aberdeen said that if Baan stayed with its technology-led strategy, it would remain among the ERP leaders a decade later¹¹. By 1998 Baan's lead had evaporated in a revenue scandal, and its share price fell 95% from the peak³.

Mark down December 31, 2027 on your calendar. That is when mainstream maintenance ends for SAP's ECC 6.0 enhancement packages 6 through 8¹². Every ECC customer that has not yet moved is about to make the ERP decisions again. The question this study asks of 1994–2006 is the one every chief information officer should ask now: who owns the decisions?

## Chapter 1: The Challengers' Moment, 1994–1998

In the mid-1990s SAP was not the only answer, and for a few years it did not look like the inevitable one. Mark down 1994 on your computer-history calendar: that year Boeing chose Baan over SAP and Oracle, a landmark competitive win for the Dutch company³. The challengers had a real argument. SAP's R/3 was powerful and rigid, and every challenger set out to sell flexibility against it.

Read the challengers' pitches with the thesis in mind, because every one of them was a pitch about decisions.

- **Baan** sold "Dynamic Enterprise Modeling." Our 1996 study set out three tests for an ERP product: process-oriented, built on best practices, and supportive of continuous business improvement³. Baan's answer to the configuration burden was the BAAN IV Configurator, part of what it called Orgware³. In other words, a tool to help the customer make the decisions faster.
- **PeopleSoft** sold people-centric, roles-based Internet access, which we contrasted with the technology-driven, network-centric approaches of its competitors¹³.
- **Lawson** sold process orientation and the Internet. In 1997 we wrote that the Internet would provide the first business context for widespread adoption of object-oriented line-of-business solutions¹⁴.
- **Dun & Bradstreet Software** sold SmartStream, a distributed client/server architecture, while its parent was already preparing a spin-off¹⁵.
- **Industri-Matematik** sold demand-chain order fulfillment to fast-moving consumer-goods companies, with feature-rich promotions management¹⁶. Promotions again. Ocean Spray's discounting rules had found a product category.

Aberdeen's own big idea in these years was Infinite Resource Planning. The 1997 manifesto argued that business process reengineering had proved operations were cross-functional, so applications had to match¹⁷. That same year we put full object-oriented, Internet-enabled ERP 2.5 to 5 years away¹¹.

Now the market. The 1998 practice summary sized ERP at $17.7 billion and gave SAP a third of it. Oracle, J.D. Edwards, PeopleSoft and Baan together held 28%¹. The same summary offered the innovators a strategy: build point products that address the customers' pain points and integrate with the major platforms¹. Hold that sentence for Chapter 4.

I'll be candid about authorship here. These were Aberdeen house studies, and I did not write them. What I can judge from 2026 is how they scored. Our near-term product calls held up well: ten of the eleven studies in this chapter score high at the three-year horizon. Our long-term calls on vendors did not. In 1997 we said Baan would remain among the ERP leaders a decade later if it kept its technology-led strategy¹¹. Instead Baan posted seven consecutive quarterly losses from 1998 to 2000. Invensys bought it in June 2000 for $700 million and sold it to SSA Global for $135 million in June 2003¹¹. Peak market capitalization had been about $7 billion³.

Bottom line: we judged the challengers' products well and their survival badly. Products did not decide this market. Implementation capacity did, and that is the next two chapters.

## Chapter 2: The Platform Beneath, 1997–1998

This chapter is short by design, because the platform story belongs to the companion SAP study. But the platform changed the economics of the decisions, so it earns a few paragraphs.

In 1997 Aberdeen confirmed Wintel — Windows NT on Intel servers — as a viable platform for mid-range SAP. We told organizations to evaluate it for R/3 deployments under 500 users¹⁸. By 1998 we expected NT to scale to many enterprise production applications within two to three years¹⁹, and the ERP summary said the mid-range market was attracted to the Windows NT on Intel price point¹.

The link that mattered most ran the other way. By 1998 packaged applications from SAP, Baan, PeopleSoft and Oracle were increasingly driving database purchasing¹⁹. The application decision had become the platform decision. Make no mistake: that meant the customer's ERP choices now reached all the way down to the database and the server.

A cheaper platform lowered the price of entry for the mid-market. It did nothing to reduce the number of decisions. A mid-sized company running R/3 on NT faced the same configuration burden as a Fortune 500 company on Unix, with a fraction of the staff.

## Chapter 3: The Implementation Industry and Its Failures, 1996–1999

If Chapter 1 was about the products, this chapter is about the people the customers hired to make the decisions. By the late 1990s that army was an industry of its own.

### The services mandate

Our 1996 *Taming SAP R/3* study was blunt. It said prolonged blue-sky reengineering planning projects had proved wasteful: customers were frustrated, and multi-million-dollar technology investments sat underemployed⁴. Strategic R/3 change required four things:
1. explicit consensus on business objectives;
2. evaluation of every critical process;
3. reengineering coordinated with R/3 functionality;
4. aggressive change management⁴.

Every item on that list is a decision.

SAP answered with its own programs. TeamSAP, in 1997, recognized that the old model of re-engineer-then-implement was giving way to smaller, continuous, technology-enabled changes²⁰. AcceleratedSAP (ASAP) compressed the work into a standard roadmap, from project preparation and organizational readiness through testing and end-user acceptance²¹. We were clear about its limit: ASAP was not suitable for large-scale reengineering and was best for adopting standard processes²¹. Read that again. The fast path worked if the customer agreed in advance to SAP's answers. R/3 4.0 promised further configuration capabilities in its Business Engineer tool²¹ — more tooling for the decisions, not fewer decisions.

### The people dimension

The study I would hand any chief information officer today is not about software at all. In 1997, in research Susan Irving wrote for Hewlett-Packard, most executives found people and process issues far more challenging than technology issues during major transitions²². Education — communication, change management, process training and skills training — was consistently named as the critical enabler. Yet education budgets were cut first, because it was hard to show what a smaller education budget would do to the project outcome²². That is the decision problem in budget form: the cost of training the people who make the decisions was easy to cut and hard to defend.

### Y2K and the middle market

Then the calendar intervened. Our 1996 Year 2000 study framed the deadline as "an opportunity for the creative destruction of today's information systems." It warned that most legacy mainframe applications used two-digit dates and were not Y2K safe²³. By 1998 Y2K was accelerating migration to client/server ERP, the middle market was adopting ERP, and we expected services growth to remain strong despite the Arthur Andersen separation²⁴. We told buyers that industry-specific expertise was what separated one services firm from another⁵.

Notice what Y2K did to the thesis. It compressed the time available for the decisions while it expanded the number of companies that had to make them. By 1999 we were reporting that ERP technology was being introduced so fast that few corporations could stay current²⁵. In my expert-witness practice I saw ERP projects that began in 1999 collide with Y2K remediation priorities, in a business environment that changed faster than the contracts could accommodate²⁶.

### On the record: Intelligent Electronics

The prologue gave the headline of *Intelligent Electronics v. Andersen Consulting*. Here is the detail, because it is the most complete record of an implementation decision in the archive.

I wrote the report for the defense in June 1999⁶. The record shows that IE owned its IE/2000 project: IE management made the key decisions, including scope, timing and technology⁶. In 1994 the AS/400 was a viable platform for distribution, with a strong RPG developer base and proven reliability⁶. SAP R/3 was evaluated as one option that same year and judged too risky and too expensive for IE's survival window⁶.

Two other parts of the case are worth recording:
- **Katherine Jones's memo**, which I commissioned, established that no commercial client/server warehouse management system existed in the United States in mid-1994. Manhattan Associates' PkMS shipped first, in 1995⁷. The ecosystem IE would have needed did not exist when it had to decide.
- **Stephen Lane's appendix** surveyed the quality-assurance practices of eight services suppliers. None of the eight shared pre-engagement risk assessments with prospective clients. Only three shared complete QA reports with clients as a general practice²⁷. The customer was asked to make the decisions without seeing the supplier's own view of the risk.

My judgment, then and now, is that IE's failure had many causes:
- IE repeatedly changed scope and requirements;
- its management turned over;
- its IT spending ran below industry averages for a company its size;
- the PC distribution business was consolidating to two or three major players regardless⁶.

IE sold its distribution businesses in July 1997⁵⁰, and Xerox bought what was left in May 1998⁵¹. MicroAge filed for bankruptcy in April 2000⁵² and Inacom in June 2000⁵³. The software was one cause among several. The decisions were the constant.

### Services automate themselves

One footnote from 1999 says a lot. David Hofferberth's report on professional services automation described software for the consulting firms themselves: project management from proposal to delivery, and financial integration from delivery to billing and revenue recognition²⁸. By the end of the decade the implementation industry was big enough to need its own enterprise applications.

Bottom line: the customers bought software and hired an industry to make the decisions the software demanded. When the decisions went unmade, the contracts went to court.

## Chapter 4: Suites vs. Best-of-Breed: The Integration Argument, 1997–2001

By 1997 the decision problem had a second dimension. Customers were no longer choosing one ERP package. They were choosing an ERP package plus customer relationship management (CRM), supply-chain planning and e-commerce software — and then deciding how to make them talk to each other.

### Crossroads and the price of a pair

In June 1997 I stood on camera at the launch of Crossroads Software. I'll describe my role exactly: I was the spokesperson in a promotional launch and its commercials, not the author of a research study. The numbers at that launch were the integration industry's opening bid:
- $1 million to $5 million per integration pair between front-office and back-office applications²⁹;
- $50 billion to $100 billion a year spent by US companies on in-house programmers doing integration²⁹.

The tagline was "processware for enterprise applications." My own framing at the launch was more careful than the advertising: a great idea, after market validation²⁹.

In December 1998 I co-wrote, with Ed Black and Jeanine Fournier, Aberdeen's report on enterprise application integration (EAI). We called EAI a new and distinct market in its early stages of formation. We said it went beyond traditional middleware by providing a flexible, reusable architecture instead of a one-time, per-application fix³⁰. I still believe that was right as architecture. What we underestimated was what it would cost to run.

### The 2001 white papers

In mid-2001 Katherine Jones, Tom Dwyer and I co-wrote two papers on suites versus point solutions. I disclose this squarely: Oracle sponsored the research. The June paper concluded with an Oracle-branded recommendation³¹. The July paper was a vendor-neutral version of the same research³². Read the numbers with the sponsorship in mind, then ask whether the later record contradicts them. In my judgment it does not.

The numbers made the thesis concrete:
- **Integration cost multiples:** a point solution required three to four times its license fee in initial integration investment, and an ERP total could reach ten times the license fee³¹. Turn that into arithmetic: on a $1 million license, the decisions and the glue could cost $10 million.
- **Budget share:** on average, 40% of the enterprise IT budget was committed to application integration, rising to 70% in some situations³¹. One Oracle Applications customer, Beneficial Life, reported more than half its IT staff working on customization and integration³¹.
- **A failure that made the earnings report:** Nike's four-year, $400 million SAP, Siebel and i2 effort caused missed quarterly earnings because of integration failures, not application failures³¹.
- **Durable advantage:** Michael Porter's observation that companies would very rarely gain durable advantage from best-of-breed applications³¹. The vendor-neutral paper added that point-solution advantage dissipates as competitors adopt the same application³².
- **The suite's weakness:** integrated suites lagged stand-alone point vendors by two to three years in delivering new functionality, but arrived with better business-process integration³².

We also named the root problem in plain terms. A customer ID might read "3M" in order entry and "Minnesota Mining and Manufacturing" in the call center³². That is not a software bug. It is a decision about master data that nobody had made. And enterprises avoided "big bang" implementations in favor of phased rollouts, application by application and site by site³², which multiplied the number of integration points to decide.

Katherine Jones's draft for these papers carried the warning I would underline today. EAI platforms took on a life of their own in the infrastructure, added a layer of complexity to software selection, and created maintenance problems in the very areas they were supposed to improve³³. One senior vice president of infrastructure evaluated middleware and decided against it, because every bug had to be taken back to the underlying application vendors³³.

Our conclusion was that the ERP vendors of the 1990s were likely the long-run winners, with packaged, integrated cross-enterprise solutions³¹. The consolidation of the next five years bore that out³¹.

Bottom line: best-of-breed did not remove the decisions. It moved them into the integration layer, at three to ten times the license fee.

## Chapter 5: Consolidation, 2002–2005

The dot-com bust turned the argument into a market verdict. BusinessWeek quoted me as Aberdeen's chief research officer alongside our 2002 forecast: software would be the fastest-growing major tech segment, up 6.7% to $100 billion, while hardware grew only 1.7%³⁴. I also observed that big systems integrators such as IBM and EDS were enjoying growing backlogs of ERP and CRM installation work³⁴. The decision work had not gone away in the recession. It had a backlog.

### The installed base becomes the strategy

Katherine Jones covered Oracle's April 2002 Apps World. The message had shifted from new products to "let's get you guys to use what we already have": upgrading the installed base to Oracle 11i³⁵. About half of Oracle's applications customers, roughly 1,500 companies, were still on a 10.x release³⁵. They were held back by their prior integration and customization investments, by re-implementation requirements and by change management³⁵. Quality problems in the early 11i releases dampened enthusiasm further³⁵. Every customization a customer had made in the 1990s was now a decision it had to make again.

### Microsoft heads upstream

Microsoft bought its way into business applications: Great Plains for $1.1 billion in December 2000 and Navision for $1.3 billion in cash and stock³⁶. Jones judged Microsoft Business Solutions positioned to become the dominant ERP platform for small and midsize enterprises³⁷. When the Puget Sound Business Journal asked me in 2002 whether Microsoft might buy a consulting firm, I said investors would run for the exits³⁶.

### Oracle bids for PeopleSoft

In June 2003 Oracle announced a $5.1 billion hostile bid for PeopleSoft³⁸. The New York Times asked me what was going on. I said the enterprise software market was "way too complex, with way too many suppliers in the corporate kitchen, so to speak." I added that Microsoft was heading inexorably upstream, and that keeping Microsoft from a greater share of the data center was a crucial strategic objective for Oracle³⁸.

PeopleSoft had just closed its $1.75 billion acquisition of J.D. Edwards, which made it the second-largest enterprise software company, with $2.9 billion in annual revenue and 11,900 customers across 25 industries³⁹. My colleagues David Alschuler and Tim Minahan gave customers a short instruction: do not wait — act on ERP decisions now⁴⁰. Christa Degnan and Minahan found real cross-industry value in the combined PeopleSoft and J.D. Edwards suites⁴¹.

The outcome is on the record. Oracle agreed to buy PeopleSoft in December 2004 and closed on January 7, 2005, at $26.50 a share, for $10.3 billion⁴⁰. It bought Siebel Systems for $5.85 billion in January 2006³⁸. Baan, meanwhile, had gone from Invensys to SSA Global in 2003⁴².

### Where Aberdeen missed

We missed some calls in this chapter too:
- We called PeopleSoft's CRM ambitions a carefully orchestrated drive for leadership among global enterprise software vendors³⁹. Oracle ended that strategy within eighteen months.
- We wrote in 2001 that Baan appeared to be on sound financial footing after its turnaround under Invensys⁴². Invensys sold it two years later.

Bottom line: consolidation did not reduce the decisions customers faced. It reduced the number of vendors they could make them with.

## Chapter 6: SOA-Enabled ERP and Application Fatigue, 2005–2006

By 2005 the industry had a new answer: service-oriented architecture. I led Aberdeen's enterprise applications and SOA research in 2005 and 2006, so this chapter is mine to own.

Our research showed SOA projects under way at more than 60% of all companies and 80% of companies with more than $1 billion in revenue, as of September 2005⁴³. That was the promise. The customers' own words told us what they were living with.

### The 2006 survey

The May 2006 benchmark, *Achieving More Value from Enterprise Applications*, put numbers on the fatigue⁸:
- **The money:** if the average company ran its applications at Best-in-Class cost-efficiency, the savings would have been $143 billion in 2006, with $20 billion readily achievable.
- **The returns:** more than half the enterprises surveyed were unhappy with the return on their enterprise applications. Silos were connected by inadequate integration software — "duct tape, chewing gum, and string."
- **The stumbling blocks:** 51% cited no flexibility in business process integration, and 42% said high integration costs prevented new investment.
- **What integration did to them:** 49% were delayed in taking advantage of system enhancements, and 40% needed custom extensions or code with outside help.
- **What they wanted:** at least two-thirds saw SOA technologies — web services, XML and open middleware — as the way to improve application integration.

Look at the 40%: custom extensions with outside help. Ten years after *Taming SAP R/3*, customers were still hiring outsiders to make decisions the package left to them.

### The warning

In a Q&A that year I put the risk directly. IT was not as agile as it should be because siloed applications were connected with the software equivalent of chewing gum and baling wire. SOA took planning, lest IT fall into what we called an "accidental architecture"⁴⁴. And I warned against a shortcut some buyers wanted: "Some SOA buyers believe they can upgrade to the SOA versions of their ERP applications and then use the result as their SOA toolset. We warn against that approach in our report — it is dangerous"⁴⁴.

I stand by that warning. An SOA-enabled ERP release did not decide your architecture for you. It handed you a new set of decisions in the vendor's vocabulary.

### The flexibility gap

The rest of the 2006 record says the same thing in different ways:
- Our composite applications benchmark found integration consuming about 40% of the typical IT budget⁴⁵ — the same share the 2001 white paper had reported five years earlier³¹.
- In December 2006 only 19% of companies said their applications gave them the flexibility they needed, 49% fell back on manual processes, and 44% said their ERP or supply-chain software lacked adequate functionality⁹.
- By May 2007, 15% reported that flexibility, more than 51% used manual processes, and 63% used spreadsheets for critical business process functions¹⁰.
- Even on the bright side, the e-procurement benchmark credited Oracle and SAP with broad integration across an entire suite of applications⁴⁶. The suite argument of 2001 had won, and the flexibility problem remained.

Bottom line: SOA was the right architecture and the wrong cure for the ERP disease. The disease was never the plumbing. It was the decisions.

## What I Got Right, What I Got Wrong

A reckoning, because this voice owes one. I separate what the archive's scorer says from what I would argue in my own defense.

### Right
1. **The services mandate (1996–98).** Our calls that outside services were mandatory and that industry expertise would differentiate the firms score high at study level⁴ ⁵. The implementation industry became exactly that.
2. **Suites over best-of-breed (2001).** The Oracle-sponsored conclusion — that the 1990s ERP vendors would win with integrated suites — was borne out by the consolidation that followed³¹. I note the sponsorship again here because a reader should weigh it.
3. **Microsoft upstream (2003).** My New York Times line on Microsoft heading upstream into the data center held up³⁸.
4. **The accidental architecture (2006).** The warning against using SOA-enabled ERP as an SOA toolset scores high⁴⁴. I believe it applies word for word to the microservices sprawl that followed.

### Wrong, or only half right
1. **Baan.** Aberdeen backed Baan's technology-led strategy in 1997¹¹. Baan's lead had evaporated by 1998³. This was house research, not mine, but I was chief research officer, and the miss belongs to the firm.
2. **EAI as an architecture.** The 1998 EAI report I co-wrote scores low at study level and high at three and five years³⁰. I read that as right about the direction and too optimistic about the cost. Jones's 2001 draft found the maintenance problem we had not priced³³.
3. **Object-oriented ERP within five years.** In 1997 we put Internet-enabled object-oriented ERP 2.5 to 5 years out¹¹. The architecture arrived on roughly that schedule. The decision burden did not shrink with it.
4. **The 2006 savings.** I wrote that $20 billion of the $143 billion was readily achievable⁸. The 2007 flexibility figures suggest it was not achieved quickly¹⁰.

## Coda: 2027

SAP's mainstream maintenance for ECC 6.0 enhancement packages 6 through 8 ends on December 31, 2027. Extended maintenance runs to the end of 2030 at a two-point premium¹². In October 2026 SAP extended a narrower transition option for qualifying RISE customers to the end of 2035⁴⁷. Oracle, which absorbed PeopleSoft, J.D. Edwards and Siebel, commits Premier Support for PeopleSoft, JD Edwards EnterpriseOne, E-Business Suite, Siebel and Hyperion through at least 2037⁴⁸.

So the companies in this study are being asked to decide again. Migration advisers warn that few consultants will be available during the 2027 crunch⁴⁹. That is 1998 again: a hard deadline, a services shortage and a mountain of decisions.

What should a buyer do? Three things, drawn straight from the record:
1. **Inventory the decisions before you pick the software.** Every customization, every pricing rule, every invoice format your company made in the last twenty-five years is a decision you will either carry forward or retire. Know which, before the integrator arrives.
2. **Own the test.** Ocean Spray and USM failed on numbers nobody measured. Write the performance and data-quality gates into the contract, and let the gates set the date.
3. **Budget for the people.** The 1997 research said education was the critical enabler and the first thing cut²². Do not cut it.

Bottom line: the software has changed many times since I sat at the Ocean Spray compile. The hard part has not changed once. Somebody has to own the decisions.

—Peter S. Kastner

## Citations

1. Enterprise Resource Planning: 1998 Practice Summary (1998). `study-erpv2p~1-b15573`
2. Kastner's ADL Commercial Engagements: Chase Manhattan TOOS, UFRJ Brazil Hospital, Houghton Mifflin, Ocean Spray, and Other Industry Studies (1972-1979) (2025). `study-adl-commercial-engagements-kastner-1972-1979-b8b001`
3. BAAN Changes the Rules of the ERP Game with Dynamic Enterprise Modeling (1996). `study-aberdeen-1996-baan-changes-rules-erp-game`
4. Taming SAP R/3 With Consultant-Led Enterprise Introspection (1996). `study-aberdeen-1996-taming-sap-r3-consultant-led-introspection`
5. The Decision-Maker's Guide to Professional Services Support for ERP Implementations (1998). `study-decision-maker-erp-services-805ce8`
6. Report of Peter S. Kastner: Intelligent Electronics Inc. v. Andersen Consulting LLP (1999). `study-kastner-ie-v-andersen-expert-report-3de98a`
7. Availability of Client/Server WMS in 1994 (1999). `study-ie-appendix-jones-wms-memo-2e5d6c`
8. Achieving More Value from Enterprise Applications (2006). `study-ra-enterprise-apps-312ba4`
9. Matching IT to Business Processes: How BPM is Complementing ERP and Custom Applications (Abridged) (2006). `study-ra-bpm-2007-890201`
10. Aligning IT to Business Processes: How BPM is Complementing ERP and Custom Applications (2007). `study-bpm-align-business-f76616`
11. Vertical Industry Solutions: Baan Leads In Innovation (1997). `study-1997-vertical-industry-solutions-baan-leads-in-innovati-f12724`
12. Clarity, "SAP ECC End of Life" — https://www.clarity.cx/blog/sap-ecc-end-of-life/
13. PeopleSoft Works The Internet: Information Access By Anybody, Anytime, Any Place (1997). `study-1997-peoplesoft-works-the-internet-452445`
14. Lawson Insight: Where Process-Orientation Makes A Difference For Business Management (1997). `study-aberdeen-1997-lawson-insight-process-orientation-business-management`
15. Dun & Bradstreet Software SmartStream Distributed Enterprise: Putting It All Together To Better Spread It All Apart (1996). `study-aberdeen-1996-app-dun-bradstreet-software-smartstrtogether-better`
16. Industri-Matematik International Corp.: Strategic Solution for Fast-Moving, High-Volume Goods Industries (1997). `study-1997-industry-matematik-international-co-c398bc`
17. Infinite Resource Planning: A Manifesto For 21st Century Enterprise Applications (1997). `study-1997-infinite-resource-planning-wp-893815`
18. SAP R/3 on Wintel Servers: To NT or Not to NT...That is the Question (1997). `study-sap-r-3-on-wintel-servers-712986`
19. Data Management: 1998 Practice Summary (1998). `study-dbmspr~1-7c854e`
20. TeamSAP: SAP's Mantra For Assuring Customer Success (1997). `study-1997-teamsap-a3591b`
21. AcceleratedSAP: Fast Implementation, Rapid Realization of SAP Benefits (1997). `study-aberdeen-1997-acceleratedsap-strategy`
22. Managing the People Dimension of Major Technology Transitions (1997). `study-1997-managing-the-people-dimension-of-ma-1d6b17`
23. Year 2000 Transition: An Opportunity for the Creative Destruction of Today's Information Systems (1996). `study-aberdeen-1996-year-2000-transition-opportunity-reconstruction`
24. ERP Professional Services: 1998 Practice Summary (1998). `study-erppsp~1-31f088`
25. Aberdeen's IT Professional Services Practice — Coverage Areas (1999). `study-1999pr~1-c5516b`
26. Chapter 9: Expert Witness — Technology on Trial (1988–2015) (2026). `study-volume-1-ch09-expert-witness-technology-on-trial-1992-2015`
27. Research Findings: The Role of Professional Services Suppliers' Internal Quality Assurance Organizations in Large-scale Systems Integration Engagements (1999). `study-ie-appendix-lane-qa-research-e594cb`
28. Professional Services Automation: Increasing Efficiencies and Profitability in Professional Services Organizations (1999). `study-1999-professional-services-automation-rpt-10e22b`
29. Crossroads Software launch event (June 1997): Industry of Collaborations for Plug-and-Play Integration (1997). `study-crossroads-launch-front-back-office-integration-508c58`
30. Enterprise Application Integration: Advanced Technologies and a Sense of Process (1998). `study-1998-enterprise-application-integration-advanced-techno-71496c`
31. Point Solutions Versus Integrated Oracle Applications: The Road to IT Investment ROI (2001). `study-oracleroiwhitepaperprod-7-bcf73f`
32. Leaving Well Enough Alone: Enterprise Application Integration's Impact on ROI (2001). `study-oracle-wp-prod-6-a42b4b`
33. Middleware/EAI Alternatives and Portera Pre-Integration (Draft Fragment) (2001). `study-oracle-middleware-fragment-5-d3d774`
34. Tech's Best Hope: Pockets of Prosperity (2002). `study-tech-s-best-hope-pockets-of-prosperity-2-17d6cf`
35. A Kinder, Gentler Larry Ellison? Oracle Turns New Face to Its User Community (2002). `study-2002-04-oracle-appsworld-insight-jones-fb0f43`
36. Bacon's Shopping List: Is Buying a Consulting Firm the Next Step for Microsoft? (2002). `study-psbj-meisner-microsoft-consulting-acquis-7b85c8`
37. Microsoft Business Solutions - The New Wave at Stampede (2002). `study-2002-microsoft-business-solutions-the-new-wave-at-stamp-532ae4`
38. PeopleSoft Bid Mirrors Lofty Goals of Oracle Chief (2003). `study-peoplesoft-bid-mirrors-lofty-goals-of-or-6be2ec`
39. PeopleSoft Gains CRM Market Momentum (2003). `study-2003-peoplesoft-gains-crm-market-momentum-b4b610`
40. Oracle v. PeopleSoft: Don't Wait Until the Bout is Over (2003). `study-2003-oracle-v-peoplesoft-don-t-wait-until-the-bout-is-o-4da869`
41. The New PeopleSoft: Long-Term Strategy, Near-Term Benefits (2003). `study-2003-the-new-peoplesoft-long-term-strategy-near-term-be-5cb14f`
42. Aberdeen Group Free Research: Aberdeen InSights Catalog (2001-2003) (2003). `study-2003-aberdeen-group-free-research-aberdeen-insights-1-968e18`
43. Enterprise Service Bus: The Foundation of Successful Service-Oriented Architecture (2006). `study-q206-esb-psk-a58802`
44. Q&A: Achieving More Value from Enterprise Applications (2006). `study-q-a-achieving-more-value-from-enterprise-d1d7dd`
45. The Composite Applications Benchmark Report: How SOA Standards Are Accelerating Business Change (2006). `study-ra-composite-apps-289c2f`
46. E-Procurement Head-to-Head: Oracle & SAP vs. Ariba vs. BIC (2006). `study-e-proc-tech-rb-vc-ab-3778-7525d9`
47. The Sign-Off Table, "ECC End of Maintenance: 2027, 2030, 2033" — https://www.thesignofftable.com/blog/ecc-end-of-maintenance-2027-2030-2033
48. Oracle, "Lifetime Support Policy" — https://www.oracle.com/support/lifetime-support/
49. Torck, "SAP ECC Replacement Options" — https://www.torck.io/en/sap-ecc-replacement-options/
50. Intelligent Electronics, Form 10-Q for the quarter ended November 1, 1997 — https://www.sec.gov/Archives/edgar/data/814430/000081443097000031/0000814430-97-000031.txt
51. Xerox, Form 8-K, May 20, 1998 — https://www.sec.gov/Archives/edgar/data/108772/0000108772-98-000013.txt
52. MicroAge, Form 8-K, April 13, 2000 — https://www.sec.gov/Archives/edgar/data/814249/0001104659-00-000165.txt
53. InaCom, Form 8-K, June 16, 2000 — https://www.sec.gov/Archives/edgar/data/818815/000089914000000278/0000899140-00-000278-0001.txt
