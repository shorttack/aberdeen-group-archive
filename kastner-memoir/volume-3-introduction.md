# Introduction: Right Pattern, Wrong Vendor

On August 1, 1988, I went on a Digital Equipment training broadcast and told the sales force that everyone expected our transaction processing business to more than triple in the next several years. It was a $21 billion market, growing more than twice as fast as the computer business, and Digital had less than 5% of it.¹² I believed it. I was a Digital marketing executive, and a month later I left to help build Aberdeen Group. I also quoted Aberdeen's John Logan, soon to be my partner, who said Digital "may well become the vendor of choice for TP in the 1990s."¹²

It didn't. Ten years later Compaq bought the company.

Other speakers that day made a different point: distributed systems were challenging the mainframe.¹ They were right. The right direction and the wrong winner, on one program, on one day.

These eleven studies check what Aberdeen and I said against what happened. That day in 1988 turns out to be the whole volume in miniature. **We read the technology well and picked the winners badly.** In integration software, the study where I could count it most carefully, we called the pattern in every generation and bet on the wrong vendor in almost every one.¹

If you buy technology, sell it, or pay people like me for advice about it, that split should bother you. It bothers me.

## The ledger

Each study follows one market from its opening argument to its outcome. Here is one call we got right and one we got wrong from each. Some were mine and some were my colleagues'. I was chief research officer, so I own them all.

| Study | We were right that | We were wrong that |
|---|---|---|
| **The machines** | | |
| The Fault-Tolerant Wars² | Tandem's special-purpose hardware was running out of road | Tandem's ServerWare would become an industry standard¹ |
| The PC Clones Split³ | Compaq would be squeezed from below by Dell and from above by IBM and HP | HP would lead in Windows NT servers |
| The Long Fall⁴ | A merger that turned HP and Compaq inward would help their rivals | Compaq's Unix partnership with Oracle would be a lasting advantage |
| Server Survival⁵ | HP had good products and could not explain them | The chip HP designed with Intel would dominate |
| **The foundations** | | |
| The Database Decade⁶ | The relational database would become the foundation of enterprise computing | Digital would be a power in transaction processing |
| The Integration Wars¹ | Each new integration layer would become a maintenance problem of its own | DCE, a 1990s distributed computing standard, would replace TCP/IP, the protocol the Internet runs on |
| There Are No Categories of One⁷ | Cheap, high-capacity disk would become its own tier | Corporate data centers would be the main buyers |
| **The applications** | | |
| Client GUI Development Tools⁸ | Client/server would give way to the Internet | Gupta's Centura belonged on the short list |
| SAP R/3 to S/4HANA⁹ | R/3 would dominate its market | SAP should embrace Oracle's database |
| Nobody Owned the Decisions¹⁰ | Integrated suites would beat best-of-breed | Baan's technology would carry it |
| **Across all of it** | | |
| The Accidental Empire¹¹ | Microsoft's 1997 claims to enterprise scale were hype | We never saw that rented public cloud would become the way enterprises buy computing |

Read down the middle column and you would hire us. Read down the right-hand column and you would want your money back. Both columns came from the same people, and at least once from the same report.³

## Why we missed

I found three reasons, and I like them less as I go.

**We measured the product, and the market bought the business.** I often rated Compaq's machine the better value. Dell won because it built to order and sold direct.³ Oracle won the database market with the best sales force and a database that was good enough.⁶ I spent years helping to make vendors publish honest numbers on speed and cost, and I am prouder of that than of any forecast. But a benchmark cannot tell you who has the better sales force.

**We watched the big customers and the big dollars.** By 1995 Microsoft was already the largest database supplier by units. Sybase was second by revenue, and in trouble.¹¹ In 1997 we named Dell as a threat to Compaq, then spent most of our pages on the fight at the high end.³ The next leader was in plain sight, in the column nobody was reading.

**We were too close to some of the people we wrote about.** This is the one that stings. In the integration study, the misses cluster where an employer, a sponsor or a client was in the room: Digital in 1988, when I was on its payroll, Crossroads in 1997, Computer Associates in 1999. The calls on architecture held up. The calls on the sponsor's own prospects did not.¹

I don't want to overstate that. Money did not explain every miss, and it did not spoil every call: Oracle paid for our 2001 papers on software suites, and their conclusion held up.¹⁰ We told Maxtor its market might be smaller than it hoped, and Maxtor was paying the bill.⁷ But over the life of that project the caveats got shorter and the round numbers got rounder. Nobody had to lie. Everybody in the room just had to want the same thing.⁷

## What lasted

If the companies were hard to call, what held still long enough to be worth knowing? Three things, and they turn up in nearly every study.

**The idea outlives the company that had it.** Tandem is gone, and so is the company that bought it, but NonStop systems still run work that cannot stop.⁴ Maxtor is gone, and the kind of drive it wanted to sell made up 69% of the disk capacity shipped worldwide in 2021.⁷ Crossroads helped launch a category that thrived, and ended up inside IBM.¹ Buy the idea when it pays. Have a plan for the day the name on the box changes.

**The fix becomes the next problem.** Integration software went through transaction monitors, object brokers, integration brokers and service buses. Each repaired the plumbing before it, and each became plumbing somebody had to maintain.¹ Programming tools did the same.⁸ I call the permanent bill for this the integration tax. It is not on any vendor's price list.

**The hard part is deciding.** A company that bought ERP software was really buying a list of decisions, down to the layout of an invoice. The projects that failed did so because nobody owned them.¹⁰ I have watched the software change many times. I have not seen that change once.

## How this came about

I saved about one-third of my research on paper or on disk. The Internet Archive coughed up Aberdeen, competitor, and industry snapshots from about 1996 onward. I had one thousand copied pages of trade press articles with my quotations. It all sat in boxes until 2024 when the ever-growing artificial intelligence capability roused my curiosity. An architect at heart, I dreamed big. In the beginning, "big" was a ChatBot on an LLM over my research (retrieval-augmented generation, or RAG). But it required digital data, and that required a database and query tools. A few queries later and I was settled on a Karpathy Wiki served by an open-source DuckDB database and Obsidian for networked queries.

The 750 megabytes of original research and press documents were stripped to Markdown language (pretty text and the internal source of AI models). What wasn't digital was scanned and proofed into Markdown. Then, as this ex-programmer vibe coded his way to success with a smile on his face, the original texts were culled for their essence in spreadsheet files containing master observations, technologies, entities, and others. The master spreadsheet files are run through a Python program to populate the Karpathy Wiki. Voila!

On a roll, I added the concept of prescience: a digital scorer that picks out the forecasts, judgments and advice in the database and has scored more than 4,000 of them on how well they held up over the long run. A separate pass looks at 3 and 5 years.

This Volume 3 was made by pointing AI at a topic and pulling out relevant research studies and observations, weaving them into the narratives you see in these chapters. Then I make it all my own, editing the way I was taught long ago by real professionals. My sidekick is Perplexity.AI. The company's giveaway of 180,000 credits worth tens of millions of tokens that expire come new year was an incentive I could not ignore. Moreover, since September, my desktop Mac Mini has a local model that follows my voice in writing. With enough data and time at the end of 2026, a person with AI can be enormously productive.

There is no other comparable open archive of historical computer industry research, and it comes with research tools. The Kastner IT Research Archive is at https://github.com/shorttack.

## How to read this book

The studies stand alone, and you can start with the market you know. Read in order, they climb from the machines, through the software underneath, to the applications, and finish with Microsoft, which touched all of it.

The evidence is my own archive: more than 1,500 studies and 25,000 findings, most of them from Aberdeen between 1988 and 2006. What we said then is quoted as we said it. What I remember is marked as memory. Where I know who paid, I tell you. The archive grades old forecasts from 1 to 5, and when I disagree with a grade I argue in the open. I never alter a grade by hand. Maybe argue it.

Software helped search the files and score the forecasts. The judgments are mine.

Know the limits, too. This is one firm's view, from the incomplete set of files that survived. I was often a participant: I worked at Stratus and Digital, and I advised many of the companies in these pages. Weigh what I say about them accordingly.

## Why now

Because the next round is under way. The companies selling artificial intelligence have the same confidence and the same slides. By December 2025 there were more than 10,000 published servers for connecting AI agents to business systems, using a protocol barely a year old.¹ I have seen that picture before. I believe the protocol will win, and that the catalog, the policies and the governance will be the hard and expensive part.

You will notice that I have just called the pattern. I am not going to name the winning vendor. That is what I learned.

So before you sign on the dotted line, ask five questions. They would have saved me most of the right-hand column:

1. Is this a bet on a direction or on a company? Commit early to the first and late to the second.
2. Who is winning on units while everyone watches revenue?
3. If this supplier is gone in five years, what do I still have?
4. What will this fix leave me to maintain, and who here owns the decisions?
5. Who paid for the advice I am relying on?

Ask the last one about this book, too. The book is free, my paying forward to an industry I love.

—Peter S. Kastner, December 2026

***

## References

The studies are in the Kastner IT Research Archive under these IDs. Each carries its own sources.

1. `2026-kastner-integration-wars`
2. `2026-kastner-fault-tolerant-wars`
3. `2026-kastner-compaq-dell-pc-clones-split`
4. `2026-kastner-compaq-long-fall-demise`
5. `2026-kastner-hp-after-minicomputer`
6. `2026-kastner-database-decade-rdbms`
7. `2026-kastner-maxtor-midline-storage`
8. `2026-kastner-appdev-tools-gui-cade`
9. `2026-kastner-sap-r3-hana-longitudinal`
10. `2026-kastner-erp-beyond-sap`
11. `2026-kastner-microsoft-accidental-empire`
12. `dec-blue-monday-internal-sales-training-dectp-vs-ibm-0021cc`: transcript of the August 1, 1988 broadcast
