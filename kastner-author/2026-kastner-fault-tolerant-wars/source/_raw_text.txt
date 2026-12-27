# The Fault-Tolerant Wars

## From Public-Safety Fail-Over to NonStop, Stratus, System/88, DECtp, and the Last FT Startup Wars

## 1970s: Roll Your Own

Before fault-tolerant computing was a product category, it was a requirement. In the mid-1970s, at Arthur D. Little Systems, I worked on public-safety dispatch systems where a computer failure was not an inconvenience, a missed batch window, or an embarrassing operator call. It was a public-safety problem. The Boston 911 CAD system used paired Data General Eclipse minicomputers in a hot-standby architecture, and the pattern was later carried into other city deployments. That experience gave me a practical education in fail-over before I ever had to market it. The machine could fail; the service could not.<sup>1</sup>

That distinction mattered. Most computer industry arguments are phrased as architecture, but the customer hears risk. In public safety, the risk was visible. A dispatcher could not tell an anxious caller that the system was rebooting. Later, in banking and transaction processing, the same premise reappeared in different clothes: a transaction system was not valuable because it ran; it was valuable because it kept running when ordinary systems stopped. The ADL years taught me that the real problem was not simply whether the hardware could detect a fault, but whether the organization had designed the work so that failure did not become paralysis.<sup>2</sup>

The bridge from public safety to financial transaction processing came through banking work. The archive supports the Citibank/SWIFT funds-transfer engagement, and my recollection is that in 1977 I first saw an early Tandem NonStop system at Citibank while working on that SWIFT design.<sup>3</sup><sup>4</sup><sup>5</sup><sup>33</sup> It is important not to overstate what I saw. This was not yet a mature database machine. It was bare-bones software: operating system, checkpointing, and file system. No database. That is the point. Tandem's early genius was not that it had solved OLTP as a packaged market. It had built a fault-tolerance substrate at the level where failure first had to be controlled.<sup>33</sup>

## 1980s: The Pitched Battles

By the time I joined Stratus in 1981, that substrate had become a market. The vocabulary changed from fail-over to fault tolerance, from public-sector dispatch to commercial OLTP, from life-safety uptime to dollars-per-minute downtime. But the buyer's fear was the same. If the computer went down, work stopped. The problem for Stratus was that nobody bought “availability” in the abstract. We had to make uptime visible enough for a buying committee to assign a price to it.<sup>6</sup><sup>9</sup>

### Tandem vs Stratus

The Stratus-Tandem fight was usually described as a hardware-versus-software argument, and that description was basically right. Stratus built a pair-and-spare architecture: duplicate CPUs, memory, disks, and self-checking hardware that hid component failures from the application. Tandem's NonStop approach relied more heavily on programmed software process-pairs, checkpointing, and recovery logic. Tandem made failure survivable through software discipline. Stratus tried to make failure invisible to software.<sup>7</sup><sup>8</sup>

That architectural difference became our marketing difference. Tandem could point to market leadership, installed accounts, and a serious transaction-processing pedigree. Stratus had to argue that the cheapest fault tolerance was not the cheapest hardware configuration, but the system that did not force programmers to think about failure at every step in every application. In my terms, the real cost of Tandem's architecture was often hidden in design, coding, testing, and operational complexity. Stratus was not selling redundant boards. We were selling the right not to require rewriting the customer's applications around failure.<sup>7</sup><sup>8</sup><sup>9</sup>

The 1983 IEEE article on the Stratus/32 captured the technical core of that argument. A fault-tolerant transaction-processing environment had to combine continuous processing, distributed operation, and an application model that did not collapse under recovery complexity. That was the Stratus proposition in its cleanest form: make the machine do the hard work so the application did not have to.<sup>10</sup>

Of course, the market did not decide these things by reading architecture diagrams. It decided them through benchmarks, price lists, field anecdotes, and competitive fear. By the mid-1980s, ET-1, TP-1, Debit-Credit, and later TopGun OLTP benchmarks had become weapons. Tandem circulated numbers that made Stratus look expensive or underpowered. Stratus answered by attacking configuration assumptions, response-time definitions, mirrored-disk overhead, and apples-to-oranges comparisons. The benchmark war was not a sideshow. It was the place where architecture, price, and credibility were forced into the same table. It was very time consuming and expensive.<sup>11</sup><sup>12</sup><sup>13</sup><sup>14</sup>

This is one of the reasons I think of the period as the fault-tolerant wars rather than the fault-tolerant market. The vendors were not merely comparing systems. We were defining the rules under which the systems could be compared. If one vendor relaxed the response-time rule, another vendor called foul. If one benchmark counted a transaction differently, the whole price-performance story changed. Every number carried a theory of the market inside it.<sup>11</sup><sup>12</sup><sup>13</sup>

### IBM System/88 Joins The Fight

IBM's System/88 changed the psychology and momentum of the Stratus story. IBM private-labeled the Stratus XA2000 as the System/88, and that gave Stratus a form of validation that no amount of startup marketing could have purchased. “The Technology IBM Chose” was a powerful line because it answered the buyer's hidden question: will this small company be here when I need it? If IBM put its name on the machine, the startup-risk objection became harder to sustain.<sup>15</sup><sup>16</sup>

But the IBM relationship also exposed the ambiguity of the whole category. IBM was a validator, a channel, and a competitor. The IBM sales force needed battlecards to know when System/88 belonged in the conversation and when a mainframe did. From Stratus's side, IBM's endorsement helped us compete with Tandem. From IBM's side, System/88 helped keep a fault-tolerant sale inside the IBM family rather than letting Tandem take it. That made the System/88 relationship a wonderfully useful contradiction: IBM was borrowing Stratus technology to defend accounts that IBM also wanted to own with its own systems.<sup>15</sup><sup>16</sup><sup>17</sup><sup>18</sup>

### Digital Equipment Assaults The Middle With DECtp

By 1988, the argument had moved to DEC. DECtp was Digital's attempt to take the availability-and-transaction-processing problem out of the special-purpose fault-tolerant niche and make it an open, distributed platform sale. DEC did not want to be Tandem, and it did not want to be IBM. Its pitch was that a new fault-tolerant VAXft 3000, VAXclusters, ACMS, Rdb/VMS, DECdtm, and VMS could deliver transaction processing with enough availability, scalability, better openness, and a much more attractive cost-per-transaction story than IBM or Tandem.<sup>19</sup><sup>20</sup><sup>24</sup>

The DECtp marketing strategy I led was easy to describe but costly and tedious to execute. We spent months and hundreds of thousands of dollars to prove the inferiority of IBM's mainframes in OLTP with IBM's own systems engineers. The DECtp takeaway was proof of superior DEC price-performance in transaction processing against IBM mainframes, AS/400 and Tandem.<sup>21</sup><sup>25</sup>

The Plaza Hotel launch in July 1988 was designed to make that argument public and measurable. DEC put Debit-Credit benchmark evidence at the center of the launch because benchmark discipline was the only way to escape vendor specmanship. The message was that DEC could deliver serious transaction throughput, compare credibly with Tandem, and attack IBM economics at the same time. A clustered pair of VAX 8810s at 53 TPS against a 16-processor Tandem system at 52 TPS was not just a performance claim. It was DEC saying: we belong in this market.<sup>21</sup><sup>25</sup>

The Blue Monday sales training made the positioning even clearer. The buyer's axes were throughput, availability, and cost-per-transaction. IBM owned scale and account control. Tandem owned the high-availability niche. Stratus was the hardware fault-tolerant challenger. DEC wanted the middle ground: enough availability, standards momentum, distributed architecture, and price-performance that made IBM look expensive and Tandem look too specialized.<sup>20</sup><sup>22</sup><sup>23</sup>

The VAXft 3000 added an important missing piece to the DEC story. It was the fault-tolerant VAX: duplicate hardware zones, FTSS recovery, and transparent continuity for VMS applications. That mattered because DECtp otherwise risked sounding like a cluster-and-software story next to Tandem and Stratus. VAXft let DEC say it had an actual fault-tolerant system as well as a transaction-processing platform.<sup>19</sup><sup>26</sup>

Still, DECtp was not merely about a box. It was about whether the minicomputer/open-systems world could take OLTP away from proprietary mainframe and fault-tolerant incumbents. ACMS answered CICS. Rdb/VMS answered the database requirement. DECdtm answered distributed commit. VAXclusters answered availability and scale. The argument was compelling because it translated the old fault-tolerant war into a platform war.<sup>19</sup><sup>20</sup><sup>22</sup><sup>24</sup>

In retrospect, that was both the strength and the weakness of DECtp. It was right that transaction processing would not remain confined to special-purpose machines. It was right that benchmarks would matter. It was right that distributed systems, databases, and transaction monitors would have to be discussed together. But DEC was trying to win a platform war at the moment the economics of platforms were shifting underneath it. The long-term beneficiaries were not necessarily the vendors that first understood the architecture.<sup>27</sup>

### 1990s: The Fault Tolerant Market Fades and Morphs

Tandem survived by becoming NonStop inside larger companies. Stratus survived as a specialized continuous-availability vendor after passing through two communications companies. DEC did not survive as an independent platform company, absorbed like Tandem into Hewlett-Packard. IBM endured by being IBM. 

The FT technology ideas lived on in places that no 1980s battlecard would have fully predicted: database recovery, clustering, failover software, storage redundancy, distributed commit, cloud availability zones, and the ordinary expectation that critical systems should keep serving users through component failure.<sup>31</sup><sup>32</sup>

### The Casualties

Sequoia is the short cautionary coda. My Stratus boss Nicholas Bologna's Sequoia Systems shows how unforgiving the market was for smaller fault-tolerant startups. In 1987, Sequoia was trying to recover from near-collapse, raising new financing and positioning an updated OLTP system in a market dominated by IBM, Tandem, and Stratus. My quoted reaction from Stratus was sympathetic but blunt: the market was easy to run out of money in, and we would still compete vigorously. Sequoia should stand here as an exemplar, not an exception. There were other fault-tolerant aspirants and failures not mentioned in the archive. The FT need was real; the sales cycles, credibility burden, engineering cost, and channel economics were brutal.<sup>28</sup><sup>29</sup><sup>30</sup>

### The Lessons Learned

That is the lesson I would carry forward from the fault-tolerant wars. The winners were not simply the companies with the best recovery mechanism. They were the companies that could turn recovery into a market: a buyer vocabulary, a benchmark, a price-performance claim, a channel story, a risk argument, and a credible promise that when something failed, the business would not. Fault tolerance began for me as a pair of minicomputers keeping police dispatch alive. It became a war among Tandem, Stratus, IBM, and DEC over who could make the same promise to the transaction-processing world. The category narrowed, but the promise became universal, open, and table-stakes.

## Source ledger

1. `study-adl-public-safety-911-cad-systems-1973-1979-b8a001`
2. `volume-1-ch03-physics-of-consulting-1972-1979`
3. `study-adl-commercial-engagements-kastner-1972-1979-b8b001`
4. `swift-network`
5. `citibank`
6. `fault-tolerant-computing`
7. `stratus-continuous-processing`
8. `nonstop-architecture`
9. `stratus-computer`
10. `study-ieee-db-stratus-32-psk-1d4564`
11. `study-stratus-et1-tp1-tandem-dossier-1986-26871a`
12. `study-stratus-sales-support-competitive-news-1-2aac8d`
13. `tandem-topgun-benchmark`
14. `tandem-nonstop-txp`
15. `ibm-system-88`
16. `ibm-stratus-oem`
17. `volume-1-ch05-stratus-fault-tolerant-wars-1981-1987`
18. `study-cbn-bochner-stratus-oem-strategy-1982-06-245fd5`
19. `dectp`
20. `oltp-systems`
21. `study-dectp-press-conference-transcript-and-benchmark-charts-plaza-5e5836`
22. `study-dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc`
23. `study-dec-primer-comparing-debit-credit-tests--c30cfa`
24. `decdtm`
25. `debit-credit-benchmark`
26. `vaxft-3000`
27. `dtj-v03-01-tp-and-fault-tolerant-1991-cf078c`
28. `study-stratus-sequoia-comeback-marlboro-1987-e725fa`
29. `nicholas-bologna`
30. `sequoia-systems`
31. `aberdeen-1996-tandem-vision-21st-century-electronic-business`
32. `1997-tandem-s-nonstop-software-enterprise-clustering-fo-815776`
33. Author recollection from Pete Kastner, July 8, 2026: 1977 Citibank/SWIFT Tandem sighting; early Tandem characterized as operating system, checkpointing, and file system, with no database.

# The Last Call

### *A Study in Institutional Decline, Founder's Grief, and the Art of the Engineered Exit*

**by Peter Kastner**

---

There is a particular kind of corporate death that Silicon Valley has always tried to dress up as a transformation. The target company is never *absorbed*; it is *enhanced*. The founder is never *pushed out*; he *transitions to a strategic advisory role*. The technology is never *commoditized*; it is *extended to a broader platform*. Tandem Computers, Inc., the Cupertino fault-tolerant computing pioneer that ran the world's ATM networks and stock exchanges and credit-card backbones for two decades, got all of this language lavished upon it during its final five years — from 1992 to 1997. What it actually got was a slow, graceful, and somewhat tragic dismantling. I was close enough to watch, and I took notes.

---

## The Peak and the Pivot

To understand Tandem's demise, you must understand its summit. In fiscal 1990, Tandem Computers recorded revenue of approximately $1.9 billion [1]. It was, by any measure of the era, a genuine American technology success story: a company founded in 1974 by a Texas boy named James "Jimmy" Treybig on the principle that some computer applications simply could not afford to fail [2]. Banks. Stock exchanges. Telephone switching centers. 911 systems. The customers were institutions for whom downtime was not an inconvenience — it was a catastrophe. Tandem's NonStop architecture, built on redundant modular processors sharing no common memory, was the engineering answer to that existential threat [3]. For a long time, it worked magnificently — technologically and financially.

But 1990 was the inflection. The market, never sentimental, had begun its long migration away from bespoke fault-tolerance hardware toward a different proposition: faster and cheaper, with "good enough" reliability baked in by clustering commodity systems. Sun Microsystems, Digital Equipment Corporation, and Hewlett-Packard were all crowding Tandem's turf [4]. The UNIX workstation revolution had shifted the entire computing conversation. By the time corporate IT departments started asking whether they really needed NonStop, or whether a pair of SPARC boxes with decent failover software might do the job, the answer often came back: probably the latter.

This was not a technology failure. Tandem's engineering remained legitimately world-class throughout its independent life. It was a market perception failure, and it proved nearly impossible to correct. When the brand narrative shifts from "indispensable" to "expensive," a company of Tandem's size has very few good moves left.

---

## The Long Unraveling: 1991–1995

The numbers tell a merciless story, but not on the top line. Revenue crept from $1.9 billion in 1990 to $2.3 billion in 1995. Profit is where it hurt: Tandem lost $41 million in 1992 and $518 million in 1993, as the company struggled to defend both its price points and its positioning against the open-systems juggernaut [17]. The decline was not a cliff — it was an erosion of margins, which in some ways was worse. Cliffs produce urgency. Erosions produce committees.

In 1991, Tandem executed the first round of significant layoffs and plant closures, a psychic blow to a company culture built explicitly on employee loyalty, profit-sharing, beer-bust Fridays, and a founder's promise that people here were valued [2]. Stock options that had once made Tandem employees feel like co-owners of something ascendant now sat underwater. The sabbatical culture, the "First Friday" satellite broadcasts, Jimmy in shirttail and bolo tie walking the campus with a beer in each hand — all of it began to feel like dispatches from a better decade.

In July 1993, the other boot dropped. Tandem announced layoffs of 1,600 to 1,800 employees — approximately 15 percent of its global workforce — citing brutal industry price wars and the need to restructure its cost base [5]. The cuts hit Tandem Telecom, its European subsidiaries, and its Ungermann-Bass networking unit. Treybig publicly acknowledged that the competitive environment had fundamentally shifted. For a man who had built his identity around a no-layoff philosophy rooted in the HP Way, this was not merely a business decision. It was a confession.

Treybig simultaneously explored a more dramatic exit: in 1994, he approached Compaq Computer about a management-led buyout of Tandem. Compaq, then consumed with its own explosive growth in PCs and entry-level servers, declined [6]. History would find that ironic. The company that said no in 1994 would pay $3 billion for the same asset in 1997.

By 1995, Tandem's revenue was still hovering near $2.3 billion in nominal terms — the company remained a substantial enterprise — but the trajectory was wrong, the margins were under pressure, and the board had reached its conclusions [3]. Jimmy Treybig was moved sideways. Officially, he became Chairman. In practice, he was handed the emeritus gold watch and asked to stop driving.

---

## The Treybig Departure: Silicon Valley's Saddest Ritual

Every founder exit has its own flavor of sadness. Some are dramatic — coups executed over weekend board calls with security escorts. Others are slow metabolic processes, the founder gradually starved of oxygen until he stops breathing in the building. Jimmy Treybig got the latter variety.

By January 1996, the board had named Roel Pieper as president and chief executive officer, making official what had been functionally true for some months [4][7]. Treybig, who had run Tandem for 22 years — who had *invented* Tandem, had written the culture onto the backs of employee badges, had run the Los Angeles Marathon in one hour and 190 minutes by his own accounting [1] — retained a seat on the board [4]. He used it briefly, then returned to Texas to join a venture firm [1]. The man who had once told anyone who would listen that people and company were the same thing, that workers must share in the success — that man left the company he founded the year before it was sold, and did not participate in the transaction.

There is something worth pausing on here, for those of us who covered the technology industry in that period. Treybig was not a failed CEO in the conventional sense. He had built a billion-dollar-plus company from a $1.05 million seed round [1]. His technology had processed the majority of the world's stock transactions and credit-card authorizations [3]. His management philosophy — people-centric, communication-dense, deeply anti-hierarchical — would later be codified in every management consulting playbook Silicon Valley has ever produced. He was simply the wrong instrument for the next chapter that the board had decided was necessary. Founders rarely are.

---

## The Pieper Interregnum: Repositioning as Survival Mechanism

Roel Pieper was a different management animal. Thirty-nine years old, Dutch-born, a computer scientist who had run AT&T's UNIX Systems division before restructuring Tandem's subsidiary UB Networks [4][7]. He came in with a mandate — unrecorded, as these mandates always are — to reshape the company for acquisition. The subsequent 18 months read, in retrospect, as a textbook pre-sale optimization.

Pieper's strategic thrust had three planks. First, reposition Tandem's NonStop software as platform-agnostic — a capability that could run on competing hardware, not just Tandem iron [7][12]. This was intellectually coherent and commercially urgent: if the proprietary box was the problem, decouple the software from the box. In March 1996, Tandem announced it would license its technologies to competitors, a move Pieper framed as market expansion but which analysts correctly read as an admission that the hardware business alone could not sustain the franchise [12].

Second — and this proved prescient — Pieper engineered a high-profile alliance with Microsoft in May 1996, agreeing to cross-license technology and develop NonStop business-critical capabilities for the Windows NT platform [8]. This was the "Wolfpack" project, a partnership that gave Tandem's fault-tolerance intellectual property a route into the commodity x86 world that was eating the rest of enterprise computing alive. Microsoft benefited enormously from this collaboration; Tandem's material gain was more limited, but the optics were invaluable: a moribund proprietary hardware company was suddenly being taken seriously by the dominant platform player in the industry.

Third, Pieper hired Enrico Pesatori — former general manager of Digital Equipment's PC business — as president and COO in October 1996 [9]. Pesatori was a known quantity: a restructuring specialist with hardware acquisition experience. The writing, as the alumni later recalled, was plainly on the wall [1]. You do not bring in a COO of that profile to run a company for the long term.

In October 1996, Pieper also oversaw Tandem's internal rebranding, aggressively promoting the company as a genuine Wintel platform player [3]. The campaign worked. By mid-1997, Tandem looked like a software-and-services company with a hardware legacy rather than a hardware company with a software problem. That is a very different acquisition target.

---

## The Compaq Transaction: $3 Billion and a Subsidiary

On June 23, 1997, Compaq Computer Corporation announced it would acquire Tandem Computers for approximately $3 billion in stock — 0.21 shares of Compaq common stock for each Tandem share, totaling some 29 million Compaq shares [10][11]. Compaq, the world's leading PC maker under CEO Eckhard Pfeiffer, was executing an explicit expansion strategy into higher-margin enterprise computing. Tandem — with its $1.9 billion in annual revenues at the time of deal announcement, its blue-chip customer base in banking and telecommunications, and its newly burnished software credentials — was the logical first step [10][13].

Roel Pieper, always quotably optimistic, told Forbes at the time of the announcement that Tandem's operations would "grow 20% to 30% as part of the Compaq operation" [14]. This was the kind of forecast that acquisition CEOs make and that nobody quite believes and nobody quite challenges. Compaq's almost immediate decimation of the Tandem direct sales force — a Tandem DNA institution — suggested a rather different operating philosophy was incoming [1].

The integration was awkward in the way that all such integrations are when a precision instrument is purchased by a volume manufacturer. Tandem became a wholly owned Compaq subsidiary. Its engineers largely remained; its culture largely did not. When Compaq itself was acquired by Hewlett-Packard in May 2002 for $19 billion in a contentious deal that nearly destroyed both companies, Tandem's NonStop technology arrived back at its spiritual origins — Treybig's team had originally come out of HP in 1974 — now rebranded as the HP NonStop Enterprise Division [3][15]. The staff had fallen from a peak of 12,000 to perhaps 1,500 [1][3].

By 2002, NonStop systems still processed 95 percent of worldwide stock transactions and two-thirds of credit card transactions [3]. The technology had outlasted the company. It may yet outlast several of its acquirers.

---

## Reading the Ledger

What does one make of Tandem's final chapter? The technology analysts of the era, myself included, spent considerable energy debating whether the Compaq acquisition was a rescue or a consumption. It was, of course, both — which is the honest answer that analysts rarely give because clients prefer a clean verdict.

Tandem's decline was structural, not managerial. The market for proprietary fault-tolerant hardware was always going to be absorbed, eventually, by commodity clustering and software-defined reliability. Treybig understood this — his 1994 Compaq overture shows he saw the horizon clearly enough. His tragedy was that he saw it from inside a culture he had built for permanence, and permanence had become a liability.

Pieper's contribution was real: he made the company a credible acquisition target rather than a distressed one. The Microsoft alliance, the software-licensing pivot, the Windows NT repositioning — these were not illusions. They were genuine strategic moves that preserved value and likely added several hundred million dollars to the transaction price. The question of whether Pieper was building a company or dressing a bride depends rather heavily on when you entered the room.

And Compaq? Compaq bought Tandem for the enterprise credibility, the customer relationships, and the NonStop customer lock-in. It got all three. It also got a sales culture, an engineering culture, and a management philosophy entirely unlike its own, and it resolved that dissonance in the way large acquirers typically do: by replacing the acquired culture with its own. Within five years, Compaq itself would be gone, absorbed by the company that Treybig's people had left in 1974 to build something better.

There is a board meeting I should tell you about.

---

## The Last Call

Jimmy Treybig's office called around Labor Day of 1994, and asked if I could talk to the Tandem Board on September 27, 1994. I could and did. The topic I prepared for, titled Surfing the Parallel Architectures [16], had 28 slides and 13 backup slides. I honestly did not know what to expect, and I was right to expect an unrehearsed grilling by an NYSE Board of Directors.

Sure enough, parallel architectures were the Board minutes topic for discussion. We played at that for twenty minutes. Jimmy Treybig was gracious -- for an arch enemy of Stratus Computer -- but the conversation was quickly taken over by Tom Perkins, founder and partner at Kleiner Perkins, the historic Silicon Valley venture capital firm. Perkins was like a cross-examining lawyer, slowly establishing the base of information he didn't already have, testing my knowledge and ability, and leading inexorably to the conclusion that Tandem was (1) on a high-cost R&D and manufacturing hardware platform as the industry had moved to microprocessors (2) with a tuned operating system that did transaction processing exceedingly well but poor to mediocre at general computing and decision support (3) with a cost structure that was rapidly being assaulted head-on by other minicomputer companies and especially by x86 servers that had become "good enough" for a large portion of enterprise workloads. I wish I had the transcript from that cross-examination.

Calmly, rationally, (largely) Perkins and I went through the morphing opportunities Tandem had. The crown jewels were the NonStop message-passing operating system. I recall specifically discussing how Tandem's software would be ideal as object-oriented database, transaction, office and distributed message-passing became dominant in the late 1990s. There weren't many other high-growth/high-margin market opportunities. My presentation slides touched on those technologies and markets. Nothing was said, of course, but to me the reading of the room was the Board was praying for an overlooked solution out of a big, shrinking box. I didn't have one. There wasn't one.

As I drove from Cupertino back to San Francisco Airport to catch the redeye back to Boston, I knew I'd heard the last call. Tandem was not going to be the same again, and I better make plans to drum up some new clients. I only sorta realized the Internet dot.com boom was about to take off in 1995 with a blast-off in e-commerce.

Roel Pieper did indeed strip the software from Tandem's proprietary boxes, enabling Compaq then HP to keep Tandem's intellectual property running critical workloads to this day.

---

### Citations

1. Clemson, Gaye I. *Tandem Computers Unplugged: A People's History*. Reviewed in Availability Digest, July 2012. Available at: https://www.availabilitydigest.com/public_articles/0707/tandem_computers_unplugged.pdf

2. "Jimmy Treybig." Wikipedia. https://en.wikipedia.org/wiki/Jimmy_Treybig

3. "Tandem Computers." Wikipedia. https://en.wikipedia.org/wiki/Tandem_Computers

4. "Tandem Computers Names Chief Executive." *The New York Times*, January 9, 1996. https://www.nytimes.com/1996/01/09/business/tandem-computers-names-chief-executive.html

5. "Tandem Computers to Lay Off 1,600 to 1,800." UPI Archives, July 28, 1993. https://www.upi.com/Archives/1993/07/28/Tandem-Computers-to-lay-off-1600-to-1800/3963743832000/

6. "Tandem Computers: A Culture That Continues to Thrive." Herriford Consulting, October 3, 2017. https://herrifordconsulting.com/2017/10/03/tandem-computers-a-culture-that-continues-to-thrive/

7. "Pieper Is New Face for Tandem." *South China Morning Post*, January 16, 1996. https://www.scmp.com/article/146250/pieper-new-face-tandem

8. "Microsoft, Tandem Form Alliance to Develop 'Nonstop' Business-Critical Capabilities on Windows NT." Microsoft News, May 7, 1996. https://news.microsoft.com/source/1996/05/07/microsoft-tandem-form-alliance-to-develop-nonstop-business-critical-capabilities-on-windows-nt/

9. "Short Take: Tandem Announces President, COO." CNET, October 27, 1996. https://www.cnet.com/tech/tech-industry/short-take-tandem-announces-president-coo/

10. "Compaq Buys Tandem." CNET, June 23, 1997. https://www.cnet.com/tech/tech-industry/compaq-buys-tandem/

11. "Compaq Aims for Corporate Market With Tandem Bid." *Los Angeles Times*, June 24, 1997. https://www.latimes.com/archives/la-xpm-1997-06-24-fi-6491-story.html

12. "Tandem to License Its Technologies to Its Rivals." *Tech Monitor*, March 13, 1996. https://www.techmonitor.ai/technology/tandem_to_license_its_technologies_to_its_rivals

13. "Compaq Goes After New Market With Purchase of Tandem." *The Journal Record*, June 24, 1997. https://journalrecord.com/1997/06/24/compaq-goes-after-new-market-with-purchase-of-tandem/

14. "Compaq Weds Tandem: A Marriage Made in Hell?" *Forbes*, June 24, 1997. https://www.forbes.com/1997/06/24/tandem.html

15. "Tandem NonStop Computer Evolution." Partners Remarketing. http://www.partnersremarketing.com/tandemhistory.htm

16. Kastner, Peter S. *Surfing the Parallel Architectures*. Presentation to the Tandem board, September 27, 1994. `study-1994-surfing-the-parallel-architectures--c52d66`

17. Tandem Computers Incorporated. Form 10-K for the fiscal year ended September 30, 1995. Filed December 8, 1995. https://www.sec.gov/Archives/edgar/data/315180/0000950149-95-000859.txt
