# There Are No Categories of One: Maxtor, Aberdeen and Midline Storage, 1994–2026

A longitudinal study from the Aberdeen Group archive

Peter S. Kastner

## Prologue: Two Million Dollars a Terabyte

In September 1994 I put a slide in front of an audience to explain why parallel computing had become affordable. One of the reasons was cheap disk: "$2M per terabyte."¹ That was good news at the time.

Ten years later we were quoting about $30 a gigabyte for the fast disks in a corporate data center, or $30,000 a terabyte. The new disks I am going to tell you about cost about $9 a gigabyte.² By my arithmetic, that is a drop of more than 98% for the expensive kind and more than 99% for the cheap kind.

This study is about the cheap kind. In 2003 and 2004 Maxtor, a disk drive maker, paid Aberdeen Group to help create a market for them. We called it midline storage. My thesis has three parts:

- **The idea was right.** High-capacity, lower-cost disk for data that seldom changes became the core of the disk drive business.
- **The evidence was mixed.** Our own surveys showed interest and doubt in equal measure, and our published papers carried more of the interest than the doubt.
- **The client did not collect.** Maxtor was gone before the market it wanted arrived. The brand died, and the category went on without it.

I was not a storage analyst. David Hill and Dan Tanner were Aberdeen's storage analysts, and the framework under this story is Hill's. I led the Maxtor engagement, co-authored some of the research, helped sell the second phase, and signed one article. Maxtor paid for most of the 2003–2004 work described here. Keep that in mind as you read, because I will come back to it.

## Chapter 1: Before the Middle, 1994–2002

For most of the 1990s, storage was something you bought with a server. Aberdeen's work on it argued that this had to change.

In November 1996 we profiled Network Appliance, which sold a box that did nothing but serve files over a network. The old rule said data had to be attached to the machine running the application. We called that rule a "vestige of glass-house design," with some validity left for transaction databases and little for anything else.³

By May 1998 the storage practice had a broader argument. Storage now stood on a par with servers and architecture: "the Big 2 is now the Big 3." Management software would matter more than hardware. And falling prices were a trap. "This cheap-storage myth disguises a harsh reality," we wrote. "Storage that cannot perform a required function (such as backup) quickly enough is expensive."⁴

The same paper was careful about timing. It said 1998 was "not the year" of the storage area network (SAN), a separate network just for disks, and that adoption would start to become common sometime in 1999.⁴ Even that was generous. Five years later our survey for Maxtor still found that "much storage continues" as disks attached directly to servers, and concluded that "IT moves more slowly than storage vendors would like."⁵

Hold on to that sentence. It applies to this whole story, including our part in it.

### The merger that did not happen

In October 2001 four of us signed an InSight with a title that left no doubt: "An IBM/EMC Merger Would Be a Win-Win for IBM Customers." Hill and Tanner were the named analysts; Tom Willmott and I signed with them. We said plainly that we had "no evidence" a deal was about to happen. Our argument was that storage could not be bought in a vacuum, and that a storage-only company lacked the breadth customers needed.⁶

IBM did not buy EMC. Dell did, in September 2016.⁷ We had the logic of a server company owning EMC, and we had the wrong server company. The paper mentioned Dell only to set it aside, "with no disrespect."⁶

### Hill's pyramid

In the fall of 2002 David Hill drew the picture that everything else rests on. It was a pyramid with four levels: memory, high-performance disk, "cost-effective disk," and tape. The third level was new. It used ATA drives, the same technology as the disk in a desktop PC.⁸

Hill's insight was that content ages. It is born, it is busy, and then it freezes: nobody changes it, and few people read it. "Youth wilts quickly," his slide said. "Old age never seems to arrive." Most content sits in a long middle age.⁸ Why keep it on the most expensive disk in the building?

Note the date. Hill had a tier for these drives months before Maxtor signed a contract with us. Maxtor paid to name it, test it and sell it. It did not pay to have it thought up.

## Chapter 2: What the Disks Were For

Before we get to the disks that sat idle, consider a company that kept its disks very busy.

Safeway, the supermarket chain, started a data warehouse in 1996. It held two to three terabytes and could support six users at a time, none of them outside the IT group. By 1999 Safeway had outgrown it and chose Teradata, from NCR. The new system had 28 nodes in January 2000 and 40 by February 2002.⁹

What made it remarkable was the speed. Sales data trickled in all day, so the same question gave a different answer at noon than at nine. Senior executives, including the CEO, wanted that data repeatedly through the business day, and it went to the pagers of key executives.⁹ Safeway's CEO drove the company in near real time through a large sales data warehouse, which was mostly storage. It was an early example of modern data-driven decision-making at the level of a whole company.

I know this because the system was wrecked. On February 6, 2002, the fire suppression system discharged violently in the Salt Lake City data center where it was housed, and Safeway sued. Hugh Bishop was the expert on damages, and I worked second seat to him.¹⁰ For days, business processes that depended on the warehouse simply could not run.⁹

Safeway belongs in this story for two reasons. It shows why companies were piling up disk in the first place: the data had become how you ran the business. And it is a warning about sorting data into "active" and "inactive." To an outsider, last year's grocery sales look like the definition of old data. To Safeway, this year's sales meant little without them. The system existed in part to make year-over-year comparisons.⁹

## Chapter 3: The Commission, 2002–2003

Maxtor announced its MaXLine drives quietly on September 9, 2002.¹¹ They were moderately priced ATA drives built for reliability, with much more capacity than the Fibre Channel (FC) and SCSI drives in corporate disk arrays.

Maxtor's difficulty was its place in the food chain. As our own review later put it, "Maxtor makes disk drives – a commodity." It sold to purchasing agents at computer companies. It wanted to influence the people who bought the finished systems.¹²

The March 2003 statement of work was direct about what Maxtor wanted:¹¹

- Define a new segment between disk and tape, with Maxtor as its leading supplier.
- Avoid cannibalizing its own higher-margin SCSI drives. Maxtor's customers, the system makers, felt the same about their "SCSI profit pools."
- "Blunt the efforts of competitors."

The first phase cost $60,000.¹¹ For that Maxtor got a survey, a workshop, a white paper and a webcast. I was the executive in charge, and Hill ran it day to day.

Stephen DiFranco, Maxtor's head of corporate marketing, explained his reasons to his colleagues in June 2003. He wanted "to create an industry wave and position MaXLine as the principal brand." He had chosen Aberdeen because of our association with Siebel and customer relationship management (CRM), a category he credited with bringing Siebel $2 billion in revenue before anyone else could field a competing product.¹³ That is his account of our part in it.

### Finding the word

The words themselves came out of the collaboration. I recall "midline" and "Pools of Storage" emerging from our work with Maxtor, with DiFranco a major contributor. The files let me date the first one closely.

Our files from March 2003 do not use it. The statement of work said the segment was "typically referred to as 'active archiving' or 'rapid/instant archiving,'" and elsewhere called it "near-line."¹¹ Our draft survey asked buyers what five terms meant to them: active archiving, online archiving, mezzanine storage, nearline storage and low-cost storage.¹⁴ Midline was not on the list. Mezzanine was, and it failed. Four of the companies we interviewed drew a blank on it.¹⁵

By May 20 we had the word. The survey report, which carries that date, says so in its closing points: "'Mid-line' is the term that best fits the technology."⁵ I started the white paper the same day, with "Mid-Line Disk Storage" in the title.¹⁶ Two weeks later DiFranco was telling his colleagues about "the Midline category."¹³ The files do not say who spoke it first.

Did we coin it? I had the record searched before making any claim. The May 2003 report is the earliest use for a storage tier that turned up. People already said "mid-line" for a mid-priced product, and I had used it that way about a Dell PC that January. Books and trade magazines of the period are only partly searchable. So I will claim the earliest known use, and stop there.

## Chapter 4: What the Buyers Said

In the spring of 2003 we surveyed 70 companies by telephone and interviewed five more face to face. Hill and I presented the results that May. We told the client the good news and the bad news.⁵

The good news:

- 60% had already discussed low-cost disk with their suppliers.
- 58% of those had already bought some.
- About 75% were moderately or highly likely to buy in the next 12 months.

The bad news:

- Half of those who could answer said less than 20% of their storage was read-only or seldom written. That was "less than we estimated, and may indicate market size is less than anticipated."
- Storage growth was "a lot less than predictions." Only about half planned to add any.
- "This is not a new market." We said it twice on one slide.

We also added a caution. Respondents "may not have a clear understanding of what low-cost disk storage really is."⁵ The interviews bear that out. Asked what "low-cost storage" meant, one manager said Dell. Another said a CD or a floppy disk.¹⁵

### The best argument against us

The interview I would hand to any marketing department was with the IT operations manager at a consumer products manufacturer. He told us that 80% of his data was inactive. He was the ideal prospect.

He rated his willingness to use bigger, cheaper disks at 2 on a scale of 7. He had been cutting staff. Another level of disks meant another thing to manage, and disk cost little compared with people. "Transparency and significant cost savings," our notes say, would be needed to sell him.¹⁵

Others split along the same line:¹⁵

| Company interviewed | Willing to use larger, cheaper disk (1–7) | Likely to buy in 12 months |
|---|---|---|
| Large bank | 6 | 7 |
| Semiconductor equipment maker | 6 | Unlikely at scale |
| Payment processor | 2 | 3 |
| Consumer products manufacturer | 2 | 2 |

The fifth interview, at a health care system, produced no ratings and the best line. Applications, we concluded, were "going to be the tail that wags the storage dog."¹⁵ People do not buy a storage strategy. They buy a system for something, and disks come with it.

## Chapter 5: From the Survey to the White Paper

Here is the part of the story I would do differently.

DiFranco read our survey the way a marketing executive would. He told his colleagues that most storage systems were "50% to 60% filled," so there was a runway before the next purchase.¹³ Our report said 65% of companies were using 60% or more of their disk, and that this "refutes" the claim that most disk sits empty.⁵ He came away with a different number from the same research.

That was his right. He was the client. But our own published papers drifted too, and they had our name on them:

| What our research found | What our papers said |
|---|---|
| Half of the 70 surveyed companies had revenue over $1 billion⁵ | The interviews were at "companies with $1 billion or larger in revenue"¹⁷ |
| Half said 20% or more of their storage was seldom written; half said less⁵ | "At least 20% of enterprise data fits," and "we believe more than half will eventually"¹⁷ |
| Storage growth was "a lot less than predictions"⁵ | Growth would compound at 45% a year² |

Follow the second row to the end. In October 2003, "more than half" was something we believed would eventually be true. By May 2004 it was a statement of fact about the present: "More than half of enterprise data is semistructured or unstructured and seldom changing."² No survey in the record supports that step.

To be fair to the October paper, it kept the warning that buyers might not understand the term. It gave a full section to the need for "no overall increased workload," which was the manufacturer's objection. And it told readers that Maxtor had underwritten the research.¹⁷ The doubts were not hidden. They were softened, one draft at a time, in the direction of the client.

### "MaXLine wins"

The clearest example is reliability. Buyers worried that a cheap drive would fail more often. On paper they had a point: MaXLine was rated at one million hours between failures, and Fibre Channel drives at 1.2 million.¹⁸

Our survey deck told Maxtor to model the failure rate of one mirrored terabyte, and it gave the answer in advance: "MaXLine wins."⁵ The model did what it was told. A terabyte needed 17 small Fibre Channel drives or five large MaXLine drives. Fewer drives means fewer failures, so MaXLine came out at 22.8 years between failures against 8.0.¹⁸

The arithmetic is correct. It is also only half the question. When a big drive fails, it takes more data with it. Run the same figures by data instead of by drive, and in a given year about 20% more data sits on failed MaXLine drives than on failed Fibre Channel drives. You can win that argument either way, depending on what you choose to count.

## Chapter 6: There Are No Categories of One, 2003–2004

The second phase was the ambitious one. It cost $128,000, was scheduled for 60 days and took 150. Sandra Tubbs and I made the sale, and a team of about 15 did the work.¹²

The product was a vocabulary. Data would live in four "Pools of Storage":²

- **Online:** busy data on fast, expensive disk.
- **Midline:** fixed content on large, cheaper disk.
- **Nearline:** backup, on disk and tape libraries.
- **Offline:** tape in a vault.

The plan called for everyone in the industry to adopt "Maxtor's 'Pools' lexicon." It also called for endorsements from industry publications in the United States and Europe, and from at least four Fortune 500 chief information officers.¹⁹

### The workshop

On February 13, 2004, we held a workshop with Maxtor called "Creating the Midline Market Category." The section on strategy has my name on it. It is the most candid document in the archive on how a technology market gets made, so I will quote it.²⁰

Some of it is sound advice that I would give today:

- "If it's measured and reported as a separate category, it will likely become a separate category."
- "We cannot control a category. We will fail if we try to 'own' the IP, as no one else will want to play."
- "There are No Categories of One." MaXLine needed a competitor.

Some of it I would not give today:

- "Minimize Maxtor and Aberdeen visibility."
- "Avoid any opportunities for critics to say this is all a MaXLine product play."
- For other analysts: "disguise the source and let them buy in."
- Western Digital should be the needed competitor, although its drive lacked the capacity. "The press does not need to understand the subtleties, so WD can be positioned as a competitor by us."

Those lines describe a plan, and I have found no record of how much of it was carried out. The white papers did name Maxtor as the underwriter, which is the opposite of disguise. But an analyst firm's one real asset is that readers know where its opinions come from. A plan to blur that should not have made it onto a slide.

The deck also set targets for 2004: 200 press mentions, a midline storage conference, and IDC or Gartner reporting midline numbers by the third quarter.²⁰ I have found nothing that shows the first two were met. The third has a better ending, and I will get to it.

### What the competition thought

IDC looked at the same drives in November 2003 and reached a conclusion Maxtor would not have liked. There was "not currently enough space for multiple classes/tiers" of these products, so it would treat them all as one. It also said the lack of good management software would be the major brake on adoption.²¹

IDC was right on the first point. We had drawn a line between midline and nearline because our client needed one. The market never saw it.

## Chapter 7: Three Audiences, 2004

In February 2004 we surveyed 140 storage managers over the web. In the next six months the results went to three audiences.

**To the client,** we reported that 74% were moderately to very familiar with Pools of Storage, and that 60% had "no or moderate plans" to buy them that year. "We are still in mode of setting planning agendas."²²

**To EMC,** in a private deck dated April 9 with my name on it, we ranked what was driving storage decisions. Lower cost came first. Moving data by its life cycle came sixth of nine. The slide drew the conclusion in plain words: "ILM is not a Top Priority."²³ ILM is information lifecycle management, software that would move data from pool to pool on its own. It was the industry's big idea that year.

**To the public,** in a white paper that May, we said more than three-fifths were "somewhat or very likely" to implement pools.² That is the same survey. The people in the middle were counted as "moderate plans" when we were being careful and as "somewhat likely" when we were being encouraging. Neither statement is false. A reader of only one of them would come away with the wrong idea.

### The Computerworld piece

In August 2004 Computerworld published "A six-step recipe for adopting ILM over time" under my name.²⁴ My file copy is headed "Waiting for ILM?" and dated July 29.²⁵ Apart from the title and some light editing, the text is the same. It said the software was "four or five years away," that waiting was "a poor approach," and that companies could start sorting data into pools now.

I remember it as an advertorial, and I recall that Computerworld knew of the sponsorship. The published page does not read that way. A copy I saved in 2009 and the page online today both class it as opinion, carry my byline and Aberdeen's name, and say nothing about Maxtor.²⁴ That October the editors listed it among their picks on storage.²⁶

Yet more than half the words in my file copy came straight from the May white paper that Maxtor had underwritten. The article also leaves out the finding we had given EMC, that buyers ranked life-cycle staging sixth.

The advice was good. A reader deserved to know who had paid for the work behind it.

### The word travels

The vocabulary did get around. Aberdeen's May 2004 profile of Dell's storage business, underwritten by Dell, had a section headed "Adding Midline Storage to the Storage Mix."²⁷ The trade press had used the word the previous November, in a story about Maxtor's drives.²⁸

Maxtor's annual reports show the change best. The one filed in March 2003, as our project was getting started, speaks only of "near-line" storage.²⁹ The one filed in March 2004 says "mid-line and near-line."³⁰ The report for 2005 told investors that "a new enterprise market has emerged for mid-line and near-line storage," and that "we were a pioneer in this market."³¹ A marketing word had made it into federal filings.

Then it reached a company that was not our client. In August 2004 a Hewlett-Packard white paper on disk arrays described "a new category" of high-capacity, lower-cost drives, "known as Near-Online, Nearline, or Midline."³² That was 15 months after our survey report.

## Chapter 8: Why It Ended

Our internal review of the project is a good read for anyone who sells advice. "Schedules are advisory, not deadlines." A hard push to close a sale by the end of the quarter was "a client turn-off." One of the software tools "failed to impress" and had to be redone. And this, which every consultant learns the expensive way: "Getting decision maker buy-in and sales close does not mean that the organization has bought in."¹²

DiFranco had bought in. His colleagues were another matter. The review lists skeptical senior executives, a sales force that was not "solutions-oriented," and an enterprise marketing group that was not our friend.¹²

There was to have been more. As I recall it, a follow-on project died after an Aberdeen vice president turned argumentative with the client. By then Aberdeen, under Jamie Bedard, had stopped doing consulting work in any case. I have found no document that covers this, so take it as memory.

DiFranco did well. He joined Hewlett-Packard from Lenovo in 2010 to run its sales channel in the Americas,³³ was promoted in 2011 to run its PC business there,³⁴ and left for Broadcom in 2015.³⁵

## Chapter 9: The Brand Dies

In January 2006 Maxtor told investors that MaXLine shipments were "unchanged from the third quarter." It expected its new 500 GB model to "grow substantially" that spring.³⁶

It did not get the chance. Seagate completed its purchase of Maxtor that May and said it would cut about half of Maxtor's 12,000 jobs.³⁷ It then set about "winding down the manufacture and sale of Maxtor-designed disc drive products."³⁸ By the middle of 2007 it had replaced them with its own designs. The Maxtor name survived on external drives for consumers.³⁹ I have not found a filing that mentions MaXLine by name at the end. It seems to have gone with the rest.

Now go back to our workshop deck. In February 2004 it had predicted that Seagate "will deny the existence of midline, because midline would threaten its hegemony in FC disk."²⁰

In June 2006, weeks after it closed on Maxtor, Seagate announced a drive called the Barracuda ES. It was meant for "the emerging market in enterprise storage" of "capacity-intensive enterprise applications."³⁸ Seagate was not denying the market. It was moving in.

## Chapter 10: The Category Lives

Did any of this work? For MaXLine, I can't show that it did. I have found no unit sales for the brand and nothing that ties a sale to our program. For the category, the numbers are clear.

| Year | Capacity drives shipped, worldwide | Capacity shipped |
|---|---|---|
| 2008 | – | About 9 exabytes (estimate)⁴⁰ |
| 2010 | About 20 million (estimate)⁴¹ | – |
| 2016 | 41.0 million⁴² | – |
| 2021 | Almost 70 million⁴³ | 928 exabytes⁴⁴ |
| 2026 | 77.0 million, including a fourth-quarter forecast⁴⁵ | About 1,865 exabytes (estimate)⁴⁶ |

An exabyte is a million terabytes. The figures come from different firms that count differently, so read them for direction. Even so, capacity shipped grew about 200 times in 18 years. Most of that came from bigger drives. The largest MaXLine held 500 gigabytes, and the average drive shipped in 2026 holds about 24 terabytes.

In 2021 these drives were 69% of all the disk capacity shipped in the world.⁴⁴ The expensive disks we had been so careful not to offend fell behind. In one quarter of 2018 the industry shipped 14.15 million capacity drives and 5.41 million performance drives.⁴⁷

I call that a success. The success belongs to the idea, though, and not to the client who paid for it.

### What they call it now

The category won, but it goes by another name. The industry says "nearline," which in our scheme was the backup pool. Remember the rule from the workshop: if it is measured and reported separately, it becomes a category. Statista's chart of disk drive shipments has a separate series labeled "Near Line," going back to 2003.⁴⁸ We passed our own test under somebody else's word.

With one exception. Hewlett Packard Enterprise sorts its server disks into three classes. The one in the middle is for "backup, archive, reference," in sizes up to 32 terabytes, and the name of the class is Midline. The catalog was last updated in December 2026.⁴⁹ HP was using the word for this kind of drive in August 2004, a little over a year after we settled on it.³² That makes a connection plausible. It does not prove one. But there it is, 22 years on, meaning what we said it meant. One of those drives would hold Safeway's original data warehouse ten times over.

## What We Got Right, What We Got Wrong

### Right

1. **The tier.** Hill drew it in 2002, and it became most of the disk business.
2. **Software before hardware.** The 1998 practice said management software would be the key. Six years later, missing software was the reason we gave for not waiting on ILM.
3. **Don't wait for ILM.** We told people to sort their data and skip the wait. In early 2006 Aberdeen was still planning a "reality check" on the subject and finding "not one singular approach."⁵⁰
4. **Let go of the idea.** "We cannot control a category." The industry took the concept, renamed it and ran.

### Wrong, or only half right

1. **Who would buy.** We wrote for corporate data centers. Much of the growth came from the giant cloud companies.⁴⁷ I'd say our reluctant manufacturer explains why. He did not want another tier to manage. The cloud offered to manage it for him.
2. **Two tiers where the market saw one.** IDC had that right.
3. **More than half of enterprise data.** We went from believing it to asserting it, without new evidence. The shipment figures point the same way, but they do not measure what we claimed.
4. **An 80% cut in storage labor by 2008–2010.** We printed it in two places.² ²⁴ I have found nothing that shows it happened, and nothing in our own work that supported the number.
5. **IBM and EMC.** Right idea, wrong buyer, 15 years early.

## Coda: Reading the Fine Print

Can a paid analyst tell the truth? I think this record says yes, mostly, and shows exactly where it gets hard.

We told Maxtor its market might be smaller than it hoped. We told EMC that its big idea was not a priority. We disclosed who paid for the white papers, though neither my copies of the Computerworld piece nor the page now online says so. Then, draft by draft, the caveats got shorter and the round numbers got rounder. Nobody had to lie for that to happen. Everybody in the room just had to want the same thing.

So here is my advice to anyone reading sponsored research, which is most research:

1. **Find the underwriter first.** It is usually on the last page, in the smallest type.
2. **Ask for the survey, not the summary.** The distance between them is where the money shows.
3. **Look for the customer who said no.** Ours had 80% inactive data and turned us down for a good reason. He was worth more than the 75% who said they would probably buy.
4. **Separate the idea from the brand.** Buy the first when it saves you money. The second may not be around.

Bottom line: we helped name a market that turned out to be real. The client that paid for the name was gone before it paid off. There are no categories of one, and in the end Maxtor was the one.

—Peter S. Kastner

## Citations

1. Surfing the Parallel Architectures (1994). `study-1994-surfing-the-parallel-architectures--c52d66`
2. The Best Path to ILM Is Through Pools of Storage (2004). `study-poolsofstoragewp-3a0151`
3. Network Appliance: Data Appliances for Commercial Network Computing (1996). `study-aberdeen-1996-network-appliance-data-appliances`
4. Storage & Storage Management: 1998 Practice Summary (1998). `study-storag~1-262bc7`
5. Maxtor Survey Report (RAMP Results Presentation) (2003). `study-maxtor-survey-report-5-20c-0f458e`
6. An IBM/EMC Merger Would Be a Win-Win for IBM Customers (2001). `study-ibm-emcinsight-b4bde1`
7. Dell Technologies, "Historic Dell and EMC Merger Complete" (September 7, 2016) — https://investors.delltechnologies.com/news-events/press-releases/detail/1644/historic-dell-and-emc-merger-complete-forms-worlds-largest-privately-controlled-tech-company
8. How Aberdeen Sees the Storage Pyramid Evolving (2002). `study-11-storage-hierarchy-presentation-e84d53`
9. Safeway Damages Report: Expert Opinion on Consonus Data Center Incident (2003). `study-safeway-damages-report-draft-b502f4`
10. Chapter 9: Expert Witness — Technology on Trial (1988–2015) (2026). `study-volume-1-ch09-expert-witness-technology-on-trial-1992-2015`
11. Statement of Work: Aberdeen-Maxtor MaXLine Marketing Program (2003). `study-02-sow-final-62f56d`
12. Maxtor Pools of Storage — After-Action Review (Show and Tell) (2004). `study-06-aberdeen-after-action-showandtell-95c6d9`
13. Report on Aberdeen Group Research into New Category for MaXLine (2003). `study-01-difranco-report-on-aberdeen-group-res-444a19`
14. Maxtor RAMP Disk Storage Usage Questionnaire v2 (2003). `study-maxtor-survey.v.2-d5b538`
15. Aberdeen Group, interview notes for the Maxtor project (April 2003; private, not in the public archive)
16. Aberdeen Group, "Mid-Line Disk Storage: A Necessary Tier in the Enterprise Storage Hierarchy," white paper draft (file created May 20, 2003; private, not in the public archive)
17. Aberdeen Group, "Midline Disk Storage Emerging As Significant Cost-Saving Opportunity" (October 2003, underwritten by Maxtor). Published version; an August 2003 draft is in the archive as `study-04-mid-line-storage-v2-whitepaper-7db9bc`
18. MaXLine vs. Fibre Channel Drive System-Level MTBF Analysis (2003). `study-20-maxline-mtbf-analysis-4d9111`
19. Aberdeen-Maxtor Phase 2: Pools of Storage Market Development (2003). `study-08-phase2-project-kickoff-2ea711`
20. Maxtor Messaging Workshop: Creating the Midline Market Category (2004). `study-10-maxtor-workshop-02-09-eod-53f22b`
21. Tired Storage and Capacity-Oriented Disk Drives (SATA) — Another Small Step Toward Data and Information Consolidation (2003). `study-05-idc-sata-report-0872b8`
22. Aberdeen Group, Pools of Storage Survey Snapshot (February 2004; private, not in the public archive)
23. Peter Kastner, "Aberdeen's Storage POV," presentation to EMC (April 9, 2004; private, not in the public archive)
24. Peter S. Kastner, "A six-step recipe for adopting ILM over time," Computerworld (August 18, 2004) — https://www.computerworld.com/article/1714076/a-six-step-recipe-for-adopting-ilm-over-time.html. In the archive as `study-a-six-step-recipe-for-adopting-ilm-over-8cb71a`
25. Waiting for ILM? (2004). `study-computerworld-ilm-waiting-2004`
26. Computerworld, "Editor's Picks: Storage" (October 18, 2004) — https://www.computerworld.com/article/1706584/editor-s-picks-storage.html
27. Dell: Applying Its Business Value Model to Storage (2004). `study-dell-storage-profile-2004`
28. Enterprise Storage Forum, "Serial ATA Chipping with Agere, Maxtor" (November 2003) — https://www.enterprisestorageforum.com/hardware/serial-ata-chipping-with-agere-maxtor/
29. Maxtor Corporation, Form 10-K for 2002 (filed March 28, 2003) — https://www.sec.gov/Archives/edgar/data/711039/000089161803001523/0000891618-03-001523.txt
30. Maxtor Corporation, Form 10-K for 2003 (filed March 11, 2004) — https://www.sec.gov/Archives/edgar/data/0000711039/000089161804000694/f96951e10vk.htm
31. Maxtor Corporation, Form 10-K for 2005 — https://www.sec.gov/Archives/edgar/data/711039/000095013406003566/f17527e10vk.htm
32. Hewlett-Packard, "HP StorageWorks Enterprise Virtual Array (EVA) Storage Solutions: High-Performance and Low-Cost Disk Drives" (August 2004) — https://community.hpe.com/hpeb/attachments/hpeb/itrc-194/5785/1/266540.pdf
33. CRN, "HP's New Channel Chief Stephen DiFranco Outlines His Vision" (2010) — https://www.crn.com/news/channel-programs/223200157/exclusive-hps-new-channel-chief-stephen-difranco-outlines-his-vision
34. ChannelBuzz, "HP promotes Americas channel chief DiFranco" (2011) — https://channelbuzz.ca/2011/07/hp-promotes-americas-channel-chief-difranco-2144/
35. CRN, "Stephen DiFranco Leaves HP For Broadcom" (2015) — https://www.crn.com/news/channel-programs/300077008/stephen-difranco-leaves-hp-for-broadcom
36. Maxtor Corporation, fourth-quarter 2005 earnings call (January 31, 2006) — https://www.sec.gov/Archives/edgar/data/711039/000095013406001634/f16839e425.htm
37. InformationWeek, "Seagate Lays Off 6,000 As It Closes Maxtor Deal" (2006) — https://www.informationweek.com/it-leadership/seagate-lays-off-6-000-as-it-closes-maxtor-deal
38. Seagate Technology, Form 10-K for fiscal 2006 — https://www.sec.gov/Archives/edgar/data/1137789/000119312506188012/d10k.htm
39. Seagate Technology, Form 10-K for fiscal 2007 — https://www.sec.gov/Archives/edgar/data/1137789/000095013407018993/f32884e10vk.htm
40. Author's estimate from StorageNewsletter (February 22, 2021) — https://www.storagenewsletter.com/2021/02/22/no-nand-will-not-displace-nearline-hdds-in-2026/
41. Author's estimate from Seagate Technology, supplemental commentary (July 2010) — https://www.sec.gov/Archives/edgar/data/1137789/000110465910038670/a10-14306_1ex99d2.htm
42. Trendfocus, via StorageNewsletter (February 22, 2017) — https://www.storagenewsletter.com/2017/02/22/469-million-hdds-shipped-in-2016-trendfocus/
43. Furthur Data, "Untenable Storage Costs" (2026) — http://furthurdata.com/wp-content/uploads/2026/10/Untenable-Storage-Costs_VIII_fnl.pdf
44. StorageNewsletter, "2021 HDD Capacity Leap 31% Y/Y to 1.34ZB" (March 10, 2022) — https://www.storagenewsletter.com/2022/03/10/2021-hdd-capacity-leap-31-y-y-to-1-34zb/
45. Techno Systems Research, via Univers Simu (2026) — https://en.univers-simu.com/geekzone/ventes-disques-durs-hdd-2026-236278/
46. Author's estimate from trade data reported by Futu News (2026) — https://news.futunn.com/en/post/1000510032/august-hdd-ssd-data-data-center-demand-remains-strong
47. Trendfocus, via StorageNewsletter (August 30, 2018) — https://www.storagenewsletter.com/2018/08/30/final-figure-96-million-hdds-shipped-in-2q18-up-3-from-1q18-same-number-in-2q17-trendfocus/
48. Statista, "HDD shipments worldwide by market 2003–2025" — https://www.statista.com/statistics/1008013/global-shipment-hard-disk-drives-by-market/
49. HPE Hard Disk Drives QuickSpecs, version 41 (December 7, 2026) — https://www.hpe.com/psnow/doc/a00001287enw.html
50. ILM Valuation & Reality Check: Validating the Alignment Between IT and Business (2006). `study-q106-ilmvaluation-ittobusiness-ff17e7`
