# Server Survival: HP After the Minicomputer, 1989–2006

A longitudinal study from the Aberdeen Group archive, with a 2027 coda

Peter S. Kastner

## Prologue: Dinosaurs

In August 1994 I went on CNBC to talk about IBM, Digital Equipment and Hewlett-Packard, and I called all three of them dinosaurs. They would metamorphose, or they would face extinction. I gave HP the highest score of the three for its move to open systems, because it had started about ten years before the others¹.

Four years later Digital was gone, sold to Compaq for $9.6 billion². IBM was a mainframe company at heart. Of the two real minicomputer companies on that list, HP was the one that got out alive.

This study is about how it got out, and what it did next. My thesis comes in two halves:
- **The escape.** HP got out of the minicomputer business by winning Unix. Fast processors opened the door. Breadth, stable software and customer trust kept it open.
- **The gamble.** Then HP bought Compaq, just as corporate PC buying stalled in the recession and Dell was taking everybody's lunch.

One thread ties the halves together. For seven years we kept writing the same note about HP in different words: good product, no message.

I had two kinds of access to this company. One was public: published research, press quotations, a letter that offered to sell HP's new partner some work. The other was private. One example: Lew Platt, HP's chairman and chief executive, had the Aberdeen partners to private dinners in Palo Alto. HP's marketing people asked us what we really thought, and we told them. A trusted advisor who only repeats what he says in public is not much of an advisor.

Where I had a role in what follows, I say so. Much of the 1995–1997 research on HP was Aberdeen house work led by John Logan or the work of colleagues, not mine.

## Chapter 1: The Inheritance, 1989–1996

HP's minicomputer was the HP 3000, and its customers loved it. I knew something about it before I was an analyst. Arthur D. Little Systems, where I worked in the 1970s, did at least one HP 3000 job, and at Stratus I worked for Bill Foster, who had been the HP 3000's vice president of software engineering.

In 1989 Stanley-Vidmar, a manufacturer, asked Aberdeen Group to compare its aging HP 3000 with IBM's new AS/400. We recommended upgrading to HP's new Precision Architecture machines rather than converting to the AS/400. The HP 3000 could run the existing software much faster, and the in-house HP skills were "a valuable intangible asset"³. It was right for that customer in that year. As a forecast of which machine would last, it was backwards.

Remember where HP started. When the Transaction Processing Performance Council (TPC) was founded in 1988, I wrote, "transaction processing to Hewlett-Packard meant timesharing with data integrity"⁴. HP did not think of itself as a commercial performance leader. Then it took to the benchmarks "with fervor." By March 1992 the midrange HP 3000 had improved 171 percent in performance and 61 percent in price/performance since January 1990⁵.

The reason matters to everything that follows. The HP 3000 with its proprietary MPE/iX operating system and the HP 9000 with Unix ran on the same Precision Architecture processors⁵. HP made one fast processor and put two businesses on top of it. A customer could stay put or move to Unix, and HP got paid either way. That was the escape hatch.

By the end of 1992 HP was selling it hard. That December I was on a South American speaking tour hosted by HP, Oracle and American Software. HP's own deck for Brazil that month was titled "HP: The Best Alternative to Mainframe Computing"⁶. The dinosaur was hunting bigger dinosaurs.

### The promise

And the HP 3000 itself? In 1996 Aberdeen published a profile that sized it as a $1.2 billion annual business with $500 million to $600 million in gross margin. We were emphatic about its future: "Industry wags and competitors who suggest that HP will kill the HP 3000 obviously do not understand the corporate advantages of positive cash flow and profits"⁷.

On November 14, 2001, HP announced it would kill the HP 3000⁸. Support ended on December 31, 2010⁹.

The wags were right. The evidence was sitting in our own paper, which said capturing new customers was "not a high priority" and that only a few a year would buy⁷. A business that has stopped looking for new customers has a date with the actuary, whatever its margins. We read the cash flow and missed the obituary. The AS/400, the machine I advised Stanley-Vidmar against, is still sold today as IBM i³.

## Chapter 2: Winning Unix, 1993–1996

### Hercules

The cleanest statement of why HP won is a consulting report we wrote in June 1993. Hercules, the chemical company, was leaving its mainframe for SAP's new R/3 software and had to choose among Digital, HP and IBM. John Logan signed the report, and I worked on it with him. We did not hedge. Hercules should "designate Hewlett-Packard as its sole supplier for the SAP R3 program"¹⁰.

We told Hercules the decision was winner-take-all for three to five years. Then we walked through the finalists¹⁰:
- **Digital:** its Unix on the new Alpha chip was barely shipping, with no multiprocessor systems. We recommended against it in writing.
- **IBM:** viable, but short of high-end multiprocessors, on an operating system users told us was not very stable.
- **HP:** the highest TPC-A results in the industry, the broadest product line, stable Unix, and more than 45% of the commercial RISC/Unix market in 1992.

Performance was on that list. It was one item among five. HP was also the reference port for both SAP and Oracle, which meant most software arrived on HP first¹⁰. If you were a chief information officer (CIO) betting your general ledger on Unix, that mattered more than any benchmark. Hercules bought the HP 9000.

I'll add a caution I carry from another study. Running R/3 on HP did not make R/3 easy, not even for HP. Denis George, an HP executive, told me that HP "totally misunderstood the magnitude and sequence of events needed for our own R3 install." HP had laid off the COBOL programmers who knew how the company worked before it configured the software that had to run the company. I tell that story in my SAP study.

### The numbers

The market agreed with us. In 1995 HP sold $7.0 billion of commercial Unix systems, 49% of a $14.3 billion market, and was number one for the sixth straight year. Its sales that year were slightly larger than the entire market had been in 1993¹¹. In 1996 its share reached 52% of $18.2 billion¹². By my arithmetic that is about $9.5 billion.

The 1995 study found something harder to measure. Enterprise executives told us that "they simply trust HP to do the right thing by them"¹¹. Hold that word, trust. It is what HP spent in the next decade.

### The dissent

I was not always a cheerleader. In September 1994, in a talk on parallel computing, I gave HP one slide¹³:
- "Mediocre in SMP due to focus on ultra-fast RISC microprocessors. 'Fewer is better' approach." SMP is symmetric multiprocessing, many processors sharing one memory.
- "Surprisingly weak in clusters, even for high availability."
- "Ignore Convex."

The first two were fair in 1994. The third is a good joke on me. HP's big V-Class server of 1997 was built on Convex technology¹⁴.

The most useful dissent came from colleagues. A 1995 Aberdeen overview by Wayne Kernochan and Robert Sakakeeney said customers should not treat HP as invincible. It listed lean execution, a box-selling habit, no very high-end Unix system, and pressure from Windows NT below¹⁵. If HP had pinned that page to the wall, the next ten years would have gone better.

## Chapter 3: Fewer and Faster, 1996–1998

### HP against Sun

"Fewer is better" was a philosophy, and Sun Microsystems had the opposite one. HP built the fastest processor it could and used a few of them. Sun built a slower processor and used a lot of them.

In September 1996 we put the difference in a table¹⁶:

| Processor | Speed | Transactions per minute, each |
|---|---|---|
| HP PA-8000 | 180 MHz | 3,200–3,300 |
| Sun UltraSPARC | 200 MHz | 1,600–1,700 |
| Digital Alpha | 400 MHz | 1,600–1,700 |
| IBM PowerPC 604 | 112 MHz | 800–900 |

Now turn that into systems. HP's K460 with four processors ran 12,321 transactions per minute (tpmC, the TPC-C measure). Sun's Enterprise 5000 with twelve ran 11,466¹⁶. That is about 3,080 per HP processor and 955 per Sun processor, better than three to one.

Decision support told the same story in 1997. Forty-eight HP processors posted a power rating of 3,416. Sixty-four of Sun's posted 2,009¹⁴.

Make no mistake about what that bought HP, and what it did not. Price/performance on the K460 and the Sun was within 3%¹⁶. The customer got similar value per dollar either way, and Sun could keep adding processors. Our own 1996 market study called Sun "a master at SMP" and the fastest-growing supplier in the business, up 73%¹². The processor comparison also comes four years after HP already led the market. Speed did not win Unix by itself.

### Why fewer mattered

But sometimes fewer and faster was exactly the point, and I have a story that proves it.

In the late 1990s a CIO called me from an e-commerce company growing like crazy and stuck. He was running Sybase on a 12-processor Sun server, and Sybase could use only four of the twelve effectively. Eight processors were along for the ride. If your software can use only four processors, you want the four fastest you can buy. We put him on an HP 9000 running Oracle.

John Logan and I negotiated both deals. To HP we said: here's a Sun conquest on a platter. We want a good deal and no-nonsense service. I knew the federal price list from my government marketing days, and we closed at ten basis points over it. The system went in smoothly. The dot-com went bust the next year. I tell the longer version in my database study.

The technology point was all about symmetric multiprocessor scaling. In that decade, one operating system managing more than four processors led to a sharply reduced per-additional-processor scaling—less bang for the buck. HP was in the sweet spot; Sun was not. Then there's database licensing: Oracle and the others copying Oracle settled on a per-processor database license fee of $25,000. So with HP you got about three times as many transactions for every database license you bought. This was all easy to explain to buyers.

### The best server nobody knew about

HP's answer to the high end was the Enterprise Parallel Server (EPS), introduced in May 1996. It linked HP's multiprocessor servers through a fibre channel switch, and it posted 17,826 tpmC, the second-highest result published at the time. We said it had "the potential to be the datacenter systems-of-choice for very large application requirements"¹⁷, which meant the Tier 3 database backend machines Sequent was increasingly winning.

Then we wrote the sentence that starts the second thread of this study: "Most IS decision makers Aberdeen has interviewed in recent months simply do not know that EPS exists — much less its architecture and benefits"¹⁷.

Read that again. HP had one of the fastest commercial computers in the world, and the people who bought such computers had not heard of it. EPS never became the datacenter standard.

### Ho-hum

Two years later HP asked us directly. On October 28, 1998, partners Tom Willmott, John Logan and I met with a group from HP about its high-availability marketing, and we wrote up what we thought. It reads as advice to HP, not as research for publication, and it was blunt¹⁸:
- "High availability, per se, is a ho-hum message."
- HP's single-system availability story "is average today."
- Drop "the techie-term 'five nines.'" Chief executives did not know what it meant. Say "end-to-end high availability" instead.
- Buy Marathon Technologies, and own fault tolerance on Windows NT.

We also gave them good news. Sun was "poor-to-fair in a cluster" and had no end-to-end story, so HP had an opening of 12 to 18 months¹⁸.

HP did not buy Marathon. Stratus did, in September 2012¹⁹. That is fourteen years for somebody to take the advice, and it wasn't the client. HP got its fault tolerance another way, when Tandem came along with Compaq in 2002. That was all.

## Chapter 4: The NT Hedge and the Software Drift, 1995–1998

I have no byline in this chapter. It is Aberdeen house work, and I report it as such.

### NT-denial

HP was the king of Unix, which made Windows NT an awkward subject. A 1997 Aberdeen white paper said HP "overcame its internal 'NT-denial' problem" in March 1996, when it announced it would lead the market in NT desktops, workstations and servers. A year later HP shared a stage with Bill Gates to launch a joint program called Simplified Enterprise Computing²⁰.

We gave HP "a legitimate shot at becoming the NT market leader," potentially by late 1998, provided it could execute²⁰. It never happened. HP did reach the top of the PC business eventually. It bought the company we said it would beat.

The same paper saw where the real trouble was coming from. Direct sellers such as Dell and Gateway, along with the big system makers, had "leap-frogged" Compaq's manufacturing and distribution models²⁰. By May 1998 our NT summary was calling Dell "the company to watch"²¹. That was the warning that mattered, and it applied to HP as much as to Compaq.

### Lost momentum

HP also had software, more of it than most people remember. Here is how the bets came out:

| HP bet | What we said | What happened |
|---|---|---|
| Smart ContAct, call-center software | "Supplier-of-choice in 1996"²² | Discontinued; Siebel took the market |
| 100VG networking | Would stay relevant for small workgroups²³ | Lost to standard fast Ethernet |
| SoftBench developer tools | Deserved serious attention²⁴ | Faded as Java took over |
| OpenView network management | "Lost its momentum"²⁵ | Lasted the longest |

We were kindest to the products that died and hardest on the one that lived. There is a lesson in that for analysts.

The OpenView paper, from October 1997, deserves a longer look because it was published criticism of a market leader. HP had "reached a certain degree of success in the marketplace, and lost its momentum. In the vacuum created by their complacency, Tivoli made significant, recent gains." HP had "lost sight of the enterprise," and it had underinvested in both sales and development²⁵.

Bottom line for the 1990s: HP won the computer room on engineering and trust. It lost ground everywhere the customer had to be told a story.

## Chapter 5: The Gorilla in the Garage, 2001–2003

### The timing

On September 4, 2001, HP and Compaq announced they would merge. It is hard to imagine a worse quarter for it.

World PC shipments fell 4% in 2001, the first annual decline since 1985. In the United States they fell 11.1%. Dell passed Compaq that year to become number one²⁶. A Dataquest analyst put his finger on the cause: PCs had become good enough that users could postpone the next one²⁶.

I was tracking the same thing from the corporate side. Companies had bought PCs around 1998 to get past the year 2000 problem, and then stopped²⁷. As late as April 2003 I wrote that "the economic recession has stalled PC replacements at many penny-pinching enterprises because the old machines are still operating." More than 50 million business desktops still ran Windows NT 4 or Windows 98. IT managers knew it, and they were getting "stiff resistance from CFOs and CEOs who would rather hoard the cash saved by endlessly postponing capital asset replacement"²⁸.

So HP paid billions for a larger share of a market that had stopped buying.

### What I said in public

My first InSight is dated September 6, two days after the announcement. It said customers were worried the new HP would look inward at integration, when it had to look outward at them. HP needed a "better not more" promise, and quickly. "Otherwise, the winners will surely be Dell, IBM, and Sun." It also said clear messages and marketing execution had been "largely absent for the past two years"²⁹. There is the thread again.

On September 17 I took on the PC question directly³⁰:
- **The size of it:** "The PC business is going to be one big gorilla in the new HP's garage." (HP was famously founded in a garage.) PCs and other access devices were $29 billion of $87 billion in combined revenue.
- **The losses:** we estimated HP and Compaq had lost more than $300 million on PCs in a single quarter while losing share.
- **The argument for keeping it:** PC volume lowered the cost of the more profitable servers. I saw no long-term future for the company without a healthy PC business.
- **The forecast:** about 19% of the world market, five to six points ahead of Dell.
- **The conclusion:** with ruthless cost cutting and a consumer business, "the deal could come up roses."

### What I was selling

In the same weeks I wrote to Peter Blackmore, the Compaq executive slated to run infrastructure at the combined company. I enclosed seven Aberdeen position papers on the merger, due on our web site the following week. The letter said they were the foundation for the sales-force training we had discussed, and that Aberdeen "still hopes to support you" with project work³¹.

Yes, that is a sales letter. Everybody has to sell work, and ours was targeted, as most of what we did was. We had told HP and Compaq that their sales force would need a great deal of retraining, and we offered to help do it. The reader should know the offer existed. The reader should also notice that the papers in the envelope said their marketing had been missing for two years. That is an unusual way to butter up a prospect. No work came of it.

### The camera

At HP's annual analyst conference in the spring of 2001, HP gave each of us a C315 digital camera, a 2.1-megapixel model, as an evaluation unit it did not want back. I enjoyed mine until October, when I upgraded my PC to Windows XP and the photographs would not transfer.

HP's web site said the camera worked with XP. HP's own software, the software in the box, broke it. A patient HP technician spent about 45 minutes with me. By Aberdeen's help-desk research, that one call cost HP more than the retail price of the camera³². I published the story in December under the title "Caveat Emptor"³³.

The law of consumer electronics is simple: you can't take many support calls and still make money on mass-market products. "HP broke the law"³². This was the company planning to be number one in consumer technology. It had good engineering, high-quality photographs, and nobody responsible for telling the customer what to do. So much for the free camera.

The camera was not the only HP hardware in my house. I advised HP's printer division at the executive level, and its printers arrived at my door by drop shipment. Like Japan's Canon, HP had a strong printer business and considerable optics and consumer electronics engineering expertise. But not the "designed in California, built in China" mentality of emerging Apple.

### Changing my mind

On March 29, 2002, before the merger closed, I published an InSight with a title nobody could misread: "HP's Consumer PC Business Will Shrink." HP was arguing that greater PC volume would lower its costs. "Contrary to many assumptions," I wrote, "unit volumes of the merged company will actually be less than the sum of the current Compaq and HP levels"³⁴.

Notice what that did to my own forecast. The 19% I had published six months earlier was simply the two companies added together.

The archive's scorer gives the March call a poor score of 1 for its headline. I dispute that, and here is the evidence:
- In 2002 the PC market grew 2.7%. HP and Compaq together fell 9.3%, and their share dropped from 18.4% to 16.2%³⁵.
- Dell finished 2002 at 15.2%, one point behind the two of them combined³⁵.
- In the first quarter of 2003 Dell was ahead, 17.3% to 15.8%. Dell's units were up 20%. HP's were down 6%³⁶.

So the doldrums are only half the explanation. In 2001 everybody was becalmed. In 2002 the wind came back, and it filled Dell's sails. HP was busy tacking and merging.

I'll own the limits of the call. Those figures cover all PCs, and my headline said consumer. My own 2003 worksheet shows HP still ahead of Dell in the consumer column, 34% to 29%³⁶. HP also climbed back to first place later in 2003³⁰. I was right about the merger year and wrong about the long run.

### Who got hurt

In the spring of 2002 Securities Industry News asked what the merger meant for Wall Street, which ran on Compaq's Himalaya fault-tolerant systems, the old Tandem line. I said the top 500 customers would be looked after. "But those below the 500 who may have been higher up in the pecking order of the smaller company may see less support"³⁷. Himalaya survived as NonStop. Digital's Unix did not³⁸.

That November, two months after we had lunch, Michael Capellas, Compaq's last chief executive, quit as HP's president, and the stock fell 11% in a day. I wrote that "his departure is not worth an 11% hit on HP's long-term prospects," and that we were more bullish on HP than when the deal was announced³⁹.

### What I said in private

Now the other room. In September 2003 HP was two weeks from its worldwide analyst summit. It wanted feedback from its core analysts so it could tune the presentations, and an interviewer called me on its behalf. This is what a client gets that the public does not⁴⁰:
- **Is HP believable as the low-cost-of-ownership provider? Have you even heard that message?** "No and no."
- **Adaptive Enterprise, HP's big corporate theme?** It "essentially says 'Rip and Replace.'" Analysts were "at the point where they want some beef."
- **Has HP shown you that its customers get business value?** "No. It's not a subject in the briefings that I've had."
- **One company or several?** "It's still 4 different stovepipes at the divisional level."
- **PC service and support?** "Only mediocre … Basically HP's PCs break too often."

I gave high grades where they were earned: digital imaging, printing, the digital home⁴⁰. This was not a man with a grudge. It was a nuanced analyst being asked.

Three months later a trade magazine called about the merger. I said HP had carried out its goals "faster than I expected," and that the companies were "now better than what the independent companies were before"⁴¹.

### Two postures, one opinion

Put those side by side and a skeptic will say I told HP one thing and the public another. I'd put it differently.

The two answers are to two questions. The magazine asked whether the merger had been executed, and it had: HP cut $3 billion in costs⁴¹. HP asked whether its story was believable, and it was not. Both statements were true in the same autumn.

Nor did we save criticism for the client. The camera, the two missing years of marketing, and OpenView's complacency were all in print. What the private room bought was bluntness and detail. In public I would say a message was missing. In private I would say which one, why nobody believed it, and what to say instead.

That was the trusted-advisor job. The public posture kept the market informed, and it kept us in business. The harsh truth, delivered quietly to people who could act on it, was the part worth paying for.

## Chapter 6: Betting the Company, 2002–2004

HP's escape from the minicomputer began with a processor of its own. Its next processor was a partnership with Intel, and it was called Itanium.

In 1994 I thought that alliance would set the dominant chip architecture after 2000¹. In 1996 we expected the chip in servers by mid-1998¹⁶. It shipped in 2001.

By March 2002 I had stopped believing the schedule and started counting the guests. "Intel and H-P are holding a party, and nobody's coming," I told USA Today⁴². A year later I told CNET that HP was "betting the company on Itanium"⁴³.

In that same CNET article I said there was "no doubt that Itanium machines will begin to take material market share." That was wrong. I also said systems on Intel's ordinary Xeon chips would bring in more revenue for at least five years⁴³. That was right, and it was the half that mattered.

Then AMD did what Intel and HP had not. Its Opteron chip ran existing software and went to 64 bits without asking anyone to start over. In April 2004 I passed along what customers were telling us: "Opteron is a damn good chip at a great price, which has allowed HP and IBM to deliver value servers"⁴⁴. Notice who was selling them. HP was making money on the chip that was killing its own bet.

Aberdeen was not of one mind. A month earlier we had published a white paper concluding that Itanium systems were "ready to handle mainframe-class workloads" and in many cases were the desirable platform⁴⁵. I did not write it. It may even have been true about the workloads. The market did not care.

HP took its last orders for the PA-RISC HP 9000 at the end of 2008⁴⁶. Intel ended Itanium in 2021³⁸.

"Fewer and faster" had won Unix because the software was already there. Itanium asked the software to come later. Moreover, its native instruction set was not the ubiquitous x86. Existing applications ran slowly in emulation until somebody recompiled, integrated and tested them. It was the same philosophy with the order reversed, and the order was everything.

## Chapter 7: The Software Turn, 2005–2006

HP fired Carly Fiorina in February 2005 and hired Mark Hurd from NCR³⁹. I knew Hurd. In the early 1990s, when he was a younger executive at NCR, he championed the open transaction processing speaking tour that I took across Asia and Europe.

Knowing him did us no good. Under Fiorina, HP had surrounded itself with Big Consulting, and the trusted-advisor chair had new occupants. In 2005 Hurd and Ann Livermore, who ran HP's enterprise business, declined to work with Aberdeen. Hurd cut the big firms too: HP's spending on the likes of McKinsey and Bain went from about $100 million a year to almost nothing⁵⁴.

That July Hurd hired Randy Mott away from Dell as chief information officer. I wrote on my blog that HP "certainly has many efficiency improvements to be made," and predicted it would "(quietly) become a major Teradata customer," since both men came out of that world⁴⁷. The scorer gives that a 1. I reasoned from the résumés, which is not the same as reasoning from the evidence.

The next year HP bought Mercury Interactive. I wrote the Aberdeen alert. Mercury's testing and governance tools fit OpenView with little overlap, and the deal took HP "a giant step closer to competing on a level playing field with IBM." I expected HP to stay "on the acquisitive path"⁴⁸.

It did, to its sorrow. But look at where the story had arrived. OpenView, the product we had scolded for complacency in 1997, was the foundation HP chose to build on nine years later. The software business HP had neglected was now the strategy.

The archive's HP coverage ends about there.

## What I Got Right, What I Got Wrong

### Right
1. **Hercules and the Unix call (1993).** HP dominated commercial Unix through the late 1990s¹⁰.
2. **The missing message (1996–2003).** Five separate documents over seven years say it, two of them by colleagues. I would not change a word.
3. **Volumes less than the sum (2002).** Right for the merger year, whatever the scorer says.
4. **Dell (2001).** I named Dell, IBM and Sun as the winners if HP looked inward. Dell won, and the numbers prove it. I won't claim the other two without numbers.
5. **Nobody's coming to the party (2002).** Itanium never found its market.

### Wrong, or only half right
1. **The HP 3000.** The house profile mocked the people who turned out to be right⁷. My 1989 advice was sound for the customer and wrong about the longer race.
2. **HP and Intel after 2000.** I expected their chip to dominate¹. An Intel architecture did dominate. It was the other one.
3. **HP over Compaq in NT by late 1998.** A house miss²⁰.
4. **"Ignore Convex."** HP built its next flagship on it.
5. **Come up roses.** The merger met its cost targets. In 2012 HP wrote off $1.2 billion tied to Compaq⁴⁹.
6. **Teradata.** One point for imagination.

## Coda: 2027

HP kept buying. EDS cost $13.9 billion in 2008, and $8 billion of it was written off in 2012. Palm cost $1.2 billion in 2010. Autonomy brought an $8.8 billion write-down in November 2012⁴⁹.

In November 2015 the stovepipes got their own companies. HP Inc. took the PCs and printers. Hewlett Packard Enterprise (HPE) took the servers, software and services⁴¹.

Look at them now:
- **HP Inc.** had $60.5 billion in revenue in fiscal 2026. PCs and related products were $43.98 billion of it, up 14%⁵⁰. The gorilla outgrew the garage.
- **HPE** had $14.5 billion in revenue in its latest quarter, up 50%. Servers nearly doubled, to $8.8 billion⁵¹. In July 2025 it bought Juniper Networks⁵².
- **HP-UX**, the operating system that got HP out of the minicomputer business, went off standard support on December 31, 2025. Limited support ends on December 31, 2028⁵³.

So the business I said would shrink is now most of HP Inc., and the Unix that saved the company is a maintenance contract with an end date.

What should a buyer take from all this? Three things:
1. **Ask what the supplier stopped selling to new customers.** The HP 3000's fate was printed in its own strategy six years or so before the announcement. "Customer First" can mean the last customers.
2. **Ask how much of the hardware your software can use.** Eight idle processors taught that lesson better than any benchmark.
3. **Ask your analyst for the private version.** The published report will tell you what is true. Then ask what he told the vendor.

Bottom line: HP got out of the minicomputer age because it had the fastest processor, the broadest line and customers who trusted it. It spent the next decade proving that a great box does not explain itself. Of the three dinosaurs I named on television, HP was the one that changed most. It is still changing, now as two animals.

—Peter S. Kastner

## Citations

1. CNBC Technology Edge: IBM, DEC, and HP Transitions to Open Systems (1994). `study-cnbc-technology-edge-ibm-dec-hp-transitions-d4f84c`
2. Digital Ramps Up For The Leadership Role in High Performance Technical Computing (1997). `study-1997-digital-ramps-up-for-the-leadership-fb5854`
3. IBM AS/400 vs. HP 3000 Marketplace Analysis for Stanley-Vidmar (1989). `study-1989-vidmar-as400-hp3000-and-metadata-a32d04`
4. HP Section: TPC Benchmark Viewpoint (Aberdeen Group, 1992) (1992). `study-hptpc92-2fd423`
5. Better Performance and Lower Prices Through TPC Benchmarks (1992). `study-1992-tpc-benchmarks-vp-745fa1`
6. HP: The Best Alternative to Mainframe Computing — How to Get There From Here (1992). `study-hp-mainframe-alternative-fernandez-mfasc-a2179f`
7. HP 3000: Continuously Increasing Customers' Successes (1996). `study-aberdeen-1996-hp-3000-increasing-customers-successes`
8. The Register, "HP puts 3000 MPE warhorse out to grass" (2001) — https://www.theregister.com/on-prem/2001/11/14/hp-puts-3000-mpe-warhorse-out-to-grass/394685
9. Wikipedia, "HP 3000" — https://en.wikipedia.org/wiki/HP_3000
10. Aberdeen Group Recommendation: HP 9000 Series 800 for SAP R3 Implementation at Hercules, Inc. (1993). `study-1993-hercules-sap-28344a`
11. Commercial, Multiuser Risc/Unix 1995: High Growth and HP Dominate (1996). `study-aberdeen-1996-risc-unix-market`
12. Commercial RISC/Unix 1996: HP Achieves Over 50% Share In 28% Growth Market (1997). `study-1997-commercial-risc-unix-1996-mvp-711569`
13. Surfing the Parallel Architectures (1994). `study-1994-surfing-the-parallel-architectures--c52d66`
14. Hewlett-Packard V-Class: Providing Enterprise Customers With the Power Path They Need (1997). `study-1997-hewlett-packard-v-class--providing--897f7a`
15. PyramidOLTP Overview (1995). `study-1995-midrange-oltp-platform-overview-pyr-44c8e4`
16. HP 9000 Enterprise Server Performance Leadership Again: The 64-bit PA-8000 Has Arrived (1996). `study-aberdeen-1996-hp-9000-enterprise-server-64bit-pa8000`
17. Hewlett-Packard's Enterprise Parallel Servers: A Graceful Transition to Scalable, High-End Performance (1996). `study-aberdeen-1996-hp-enterprise-parallel-server-scalable-performance`
18. Aberdeen Group Flash Report: High Availability Marketing Messages (1998). `study-1998-hp-high-availability-and-metadata-7d1276`
19. GlobeNewswire, "Stratus Technologies Acquires Marathon Technologies" (2012) — https://www.globenewswire.com/news-release/2012/09/24/1059115/0/en/stratus-technologies-acquires-marathon-technologies.html
20. Hewlett-Packard's Strategy to Surpass Compaq in the Enterprise-NT Marketplace (1997). `study-1997-hewlett-packard’s-strategy-to-surpa-905013`
21. Windows NT Server: 1998 Practice Summary (1998). `study-ntserv~1-56bd94`
22. HP Smart ContAct/CIS: Customer Interaction Software - The New Market Weapon (1995). `study-aberdeen-1995-hp-customer-interaction-software`
23. HP's Networking Vision: Designed with Workgroups in Mind (1996). `study-aberdeen-1996-hp-networking-vision-workgroups`
24. Hewlett-Packard's C++ SoftBench 5.0 -- A Powerful Platform for Professional Developers (1995). `study-aberdeen-1995-hp-softbench`
25. Powerful Network Management Made Easy (1997). `study-powerful-network-management-4cb125`
26. EDN, "PC Market Shrank 4% in 2001, Analyst Says," citing Gartner Dataquest (2002) — https://www.edn.com/pc-market-shrank-4-in-2001-analyst-says/
27. PC replacements: Lawyers, auditors and common sense (2003). `study-pc-replacements-lawyers-auditors-and-com-ce8ebb`
28. PC Replacements: Lawyers, Auditors, and Common Sense Rules (2003). `study-dct-pc-replacement-insight1-2003-04`
29. The HP-Compaq Merger: If There's the Will, There's a Way (2001). `study-hp-compaq-kastner-insight1-a5a4e0`
30. Integrating HP and Compaq: Success Must Stem from the PC Business (2001). `study-dct-hp-compaq-pcs-insight-2001-09`
31. Letter to Peter Blackmore (Compaq EVP Sales & Services) — Post-9/11 HP-Compaq Merger Follow-up (2001). `study-hp-compaq-blackmore-7-7f30a3`
32. HP's Consumer IT Leadership Needs More Focus On Consumers (Sep 5 2001 draft) (2001). `study-dct-hp-camera-lab-report-2001-09`
33. Caveat Emptor: HP's Consumer IT Leadership Needs New Focus on Consumers (2001). `study-2001-hp-camera-lab-journal-prod-d90f3f`
34. HP's Consumer PC Business Will Shrink (2002). `study-2002-hp-s-consumer-pc-business-will-shrink-psk-ef3cd5`
35. Computerworld, "Dataquest: Consumer shipments boosted 2002 PC sales" (2003) — https://www.computerworld.com/article/1573804/dataquest-consumer-shipments-boosted-2002-pc-sales.html
36. Q1 2003 Worldwide and U.S. PC Shipments — IDC and Gartner Data (2003). `study-dct-q1-2003-pc-shipments`
37. Compaq Vows Support for Himalaya Post-HP (Securities Industry News) (2002). `study-sia-compaq-vows-support-himalaya-post-hp-21421a`
38. HP's Acquisition of Compaq: Beyond the Naysayers, the Promise and the Opportunity (2001). `study-2001-hp-cpq-merger-collection-edbca1`
39. The New HP Stands Up to be Counted (2002). `study-2002-the-new-hp-stands-up-to-be-counted-psk-35453a`
40. HP Pre-Summit Analyst Phone Call — Kastner Feedback (2003). `study-hp-analyst-phone-call-6-204870`
41. One Powerhouse Marriage: HP/Compaq Merger Carried Out With Near-Textbook Precision (2003). `study-processor-editorial-article-one-powerhou-aa3f6c`
42. Intel Antes Up $1B on Success of Itanium Line (USA Today) (2002). `study-usatoday-kessler-itanium-mckinley-kastne-77362b`
43. IBM's Itanium server goes on sale (2003). `study-cnet-shankland-ibm-itanium-x450-2003-c91608`
44. AMD's Opteron at the One-Year Mark (2004). `study-technology-news-hardware-amd-s-opteron-a-ecf5a9`
45. Intel's Itanium: Ready and Desirable for Mainframe-Class Workloads (2004). `study-intelitaniummfewp1[1]-773ea2`
46. OpenPA, "PA-RISC and Itanium" — https://www.openpa.net/pa-risc_itanium.html
47. Good News for NCR: Dell Loses CIO to HP (2005). `study-on-computers-tips-good-news-for-ncr-dell-1943c5`
48. HP Can Boost SOA Offerings with Acquisition of Mercury (2006). `study-hp-can-boost-soa-offerings-with-acquisit-48e07e`
49. East Bay Times, "HP's acquisition misstep far from the first" (2012) — https://www.eastbaytimes.com/2012/11/20/hps-acquisition-misstep-far-from-the-first/
50. HP Inc., fiscal 2026 full-year results — https://www.hp.com/us-en/newsroom/press-releases/2026/hp-inc-reports-fiscal-2026-full-year-and-fourth-quarter-results.html
51. HPE, fiscal 2026 fourth-quarter results — https://www.hpe.com/us/en/newsroom/press-release/2026/11/hpe-reports-fiscal-2026-fourth-quarter-results.html
52. HPE, "Hewlett Packard Enterprise closes acquisition of Juniper Networks" (2025) — https://www.hpe.com/us/en/newsroom/press-release/2025/07/hewlett-packard-enterprise-closes-acquisition-of-juniper-networks-to-offer-industry-leading-comprehensive-cloud-native-ai-driven-portfolio.html
53. The Register, "The last supported version of HP-UX is no more" (2026) — https://www.theregister.com/software/2026/01/05/the-last-supported-version-of-hp-ux-is-no-more/2347266
54. Bloomberg Businessweek, "Can Meg Whitman Reverse Hewlett-Packard's Free Fall?" (January 10, 2013), reprinted at https://billgeorge.org/blog/can-meg-whitman-reverse-hewlett-packards-free-fall/
