# Original Document Text

**Study ID:** 1992-tpc-benchmarks-vp-745fa1
**Title:** Better Performance and Lower Prices Through TPC Benchmarks
**Author:** Aberdeen Group
**Date:** 1992-03-15 (March 15, 1992)
**Type:** ViewPoint
**Source File:** 1992 TPC Benchmarks VP.txt
**License:** CC-BY-4.0

---

## Archival Notes

The source file contains the original document text (reproduced below in its entirety) followed by a "Metadata 2024" section beginning at approximately line 106 of the source file. The "Metadata 2024" section is a post-hoc analysis appended by a later processing pipeline and is NOT part of the original Aberdeen Group document. It has been excluded from this "Original Document Text" section and is summarized separately at the end of this file.

The original document comprises three distinct sections published together as a ViewPoint package:
1. "Better Performance and Lower Prices Through TPC Benchmarks" (main ViewPoint)
2. "Digital's VAX: Alive and Kicking With TPC Benchmarks" (companion ViewPoint)
3. "Hewlett-Packard: Gaining Respect" (short companion section)

The document references a "March 15, 1992" Digital announcement, establishing the publication date of this ViewPoint package.

---

## Original Document Text

---

### TPC Benchmarks Page

**BETTER PERFORMANCE AND LOWER PRICES THROUGH TPC BENCHMARKS**

After three tumultuous years of supplier wrangling, bombast, progress, and refinement, users can now evaluate suppliers' performance claims using a standard set of definitive benchmarks. Having been badly burnt by lies, more lies, and "benchmarks" in the late 1980s ("benchmarketing"), buyers had little chance of fairly measuring or comparing online transactional database processing among competing suppliers.

In 1988, even suppliers realized that performance and price-performance claims were so outrageous that they banded together to form the Transaction Processing Council (TPC). Slow to start, the TPC benchmarks are now the de facto industry standard for measuring commercial performance and price-performance across suppliers. More importantly, TPC benchmark-driven competition between suppliers has resulted in startling improvements in price-performance that buyers can literally take to the bank.

In this technology Viewpoint, Aberdeen first clarifies what the various TPC benchmarks are, and then illustrates how they should be used.

---

**Executive Summary**

Performance benchmarks have shifted from being imprecise and highly suspect supplier sales tools to a robust and respected method for users to fairly and accurately compare competing computer systems. This positive trend now permits IS executives to make apples-to-apples comparisons, something previously impossible. While performance itself is not the most important acquisition criteria, the direct and indirect costs of undersizing or oversizing a computer can be material.

Three Transaction Processing Council benchmarks, particularly TPC-A, are now widely accepted metrics of performance and price-performance. Unlike past metrics, those of the TPC are unequivocally and comprehensively defined: Performance is a measure of system capacity expressed in transactions per second (TPS) where transactions are explicitly defined. Price is the sum of all the specified system and support components to achieve that capacity for a five-year period. Price-performance is the price divided by performance, and is typically expressed in K$/TPS, meaning thousands of dollars (price) per transaction-per-second (performance).

Buyers are getting two direct benefits from TPC-centered competition.

First, apart from competitive forces, the availability of comparison data is pressuring individual suppliers to deliver better performance more frequently, particularly through more efficient software. Faster software is effectively a free hardware upgrade. Second, competition among suppliers is improving price-performance at a startling rate, improving fivefold over the past two years and 35 percent so far this year alone. While some of these increases have been accomplished through price reductions, most have been the result of performance improvements. We expect buyers will see rapidly improving TPC-A price-performance at least through 1993.

There are three additional consequences of TPC-based competition. First, the traditional observation that small companies consistently offer the best price-performance is no longer the rule. Over the past 20 months, Digital Equipment, Hewlett-Packard, and IBM each has led with best price-performance, and have overtaken such suppliers as Sequent. In the first quarter of 1992 alone, price-performance leadership has changed six times, and has included new leaders Bull, Data General, and Sun Microsystems. Second, competition is squeezing price-performance into narrower ranges where large discrepancies between suppliers formerly existed. Finally, for at least the next 18 months, it will remain a buyer's market for TPC-A results.

---

**How It All Started**

A 1985 Datamation article anonymously written by twenty-odd academics and industry developers loosely defined a banking-oriented benchmark. Variously called ET1, Debit/Credit, and TP1, this benchmark updates a teller, branch, and account record and inserts a history-file record. The result of the benchmark was two metrics: throughput performance as measured in transactions per second (TPS), and price-performance calculated as the five-year life-cycle costs of ownership divided by the throughput.

By 1988, the imprecise Debit/Credit specification resulted in numerous publicly fought battles over interpretations of the benchmarks while press releases flooded the market with ever increasing, and farfetched, improvements in throughput and price-performance. Then, the emerging relational database suppliers crafted a database-only benchmark version called TP1. Within months, TP1 had so many variations and inconsistencies that the original 1985 intent was lost: the ability to evenly compare competing systems. Buyers and many industry analysts threw up their hands in disgust, effectively discounting all commercial performance claims as mere Benchmarketing.

---

**Introducing the TPC**

The Transaction Processing Council was formed in late 1988 by concerned suppliers as an independent, standards-setting body for commercial benchmarks. Today, the council has over forty members including all of the world's major commercial computer-system suppliers.

The product of the TPC is a series of trademarked benchmark specifications. Benchmark sponsors can use the TPC trademark in their marketing only if they have run their tests according to the detailed benchmark standards and submitted a detailed, full-disclosure report to reviewers -- industry competitors who are council members. The council has rejected several benchmark submittals as noncompliant.

As a final measure of compliance, the TPC strongly urges sponsors to use an outside benchmark auditor to ensure the tests were run as stated in the sponsor's full disclosure report. Aberdeen Group has audited several TPC benchmarks.

Although it is not required, virtually all TPC results reported to date use a relational database for storage. This is of obvious interest to the many IS developers who are specifying new applications built around an RDBMS.

---

**The ABC's of the TPC**

The TPC has defined three benchmarks and variations within individual benchmarks. The intent of the TPC is to define a suite of benchmarks that cover a broad range of computing activities including transaction processing, database processing, and decision support. The benchmarks are lettered starting with 'A'. TPC-A covers transaction processing, TPC-B covers database, and TPC-C covers a mixed transactional workload built around an order entry application.

---

**TPC-A**

TPC-A is a transaction-processing successor to the ill-fated 1985 Debit/Credit benchmark. Aberdeen Group views TPC-A as the most relevant of today's TPC benchmarks to commercial system buyers because it measures the performance and price-performance of an active network of online users. Many of our end-user clients are mandating TPC-A results in their new system requests for proposals.

TPC-A measures performance as the number of completed transactions per second where 90 percent or more of the transactions are finished in less than two seconds. Since 'users' submit transactions at an average rate of every ten seconds, there are at least ten active, connected TPC-A terminal users for every TPC-A transaction per second (TPS-A).

The TPC-A price is the sum of hardware, software, and maintenance costs for the server, the communications network, and terminals for a five-year period. Price-performance is calculated as the price divided by TPC-A, and is expressed as thousands of dollars per TPS-A (K$/TPS-A).

There are two variants of TPC-A: one for terminals connected via LAN and the other for terminals connected via WANs. The two should not be compared, since the WAN version is more difficult because of communications-bandwidth restrictions. Reflecting the market, most TPC-A sponsors have submitted results for the LAN variation, TPC-A local.

---

**TPC-B**

TPC-B is the database successor to TP1. It measures how many banking-type transactions can be completed per second. Performance is expressed as TPS-B, and price-performance is calculated like TPC-A and reported as K$/TPS-B. Not surprisingly, TPC-B results are most often touted by database and database hot-box suppliers.

The distinction between TPC-A and TPC-B is that in TPC-B there is no user-terminal network. This substantially reduces the processing overhead on the measured system as well as reducing the costs (there are no terminals to buy).

Aberdeen is frequently asked about the number of active, connected database users. TPC-B does not answer this question while TPC-A does.

---

**TPC-C**

The third TPS benchmark simulates an order-entry workload in an OLTP environment. Unlike the simpler A and B, the TPC-C benchmark includes a mixture of read-only and update-intensive database activities that simulate real-world applications.

The TPC-C benchmark specification is presently under public review, and Aberdeen expects approval this summer. Over time, we believe that TPC-C will become a very important and closely watched benchmark. But there can be no TPC-C results until the standard is approved and sponsors run their tests.

---

**For More Information...**

Aberdeen recommends that buyers examine their top-tier potential suppliers' full-disclosure reports to better understand the configurations and topologies used. Obviously, there should be a similarity between the tested configuration/topology and the buyer's planned application.

Interested readers can contact the TPC directly in San Jose by calling 408/295-8894 or by FAX at 408/295-2613. The TPC can supply copies of the benchmark specifications and the results of specific sponsor benchmarks for a small fee.

---

**TPC Benchmarks Benefit Buyers**

Aberdeen's conclusion about TPC benchmarks is that the Transaction Processing Council is providing a valuable service to commercial computer-system buyers. For the first time, a single suite of standardized benchmarks allows computer buyers and sellers to communicate meaningful performance and price-performance information -- and compare competing suppliers' offerings.

TPC benchmark comparisons are as close to apples-to-apples as we are likely to get anytime soon. With dozens of TPC-A results to choose from, buyers can optimize their application requirements on performance or price-performance, knowing that different supplier's results can be compared with some certainty.

---

**Competition Is Intensifying**

Now that TPC-A is the primary de facto standard for comparing the online performance of commercial systems, suppliers are scrambling to optimize their product's TPC-A performance and price-performance. The results have been dramatic.

Figure 1 highlights life-cycle costs per TPC-A since HP announced the first TPC-A result in January 1990. Price-performance has plummeted from $36.5 K$/TPS-A for the HP 960 in early 1990 to $7.7 K$/TPS-A for today's market leader (who is unnamed because the leadership has changed so often this year).

In the first 2-1/2 months of 1992, there have been six changes in best TPC-A price-performance involving six different suppliers. That's competition at work. And the best K$/TPS-A has dropped almost 35 percent in Q1-1992 alone.

Price-performance has fallen through the $10 K$/TPS-A level and is fast approaching $7.5. Each TPC-A includes the costs of at least 10 terminals, megabytes of disk storage, the server hardware, communications hardware, operating system, database, and development software, and five years of maintenance or warranty.

TPC-bred competition has created one of the true computing bargains of modern times. Today's price-performance leader boasts 28 TPS-A for $214K, resulting in a 79 percent industry drop in K$/TPS-A since early 1990. Aberdeen expects even more improvements as suppliers deliver better performance and pricing.

Ultimately, the scaling rules of TPC-A will slow the rate of price-performance improvement. Even with give-away terminal pricing at $250 a piece, each K$/TPS-A has at least $2.5K worth of terminals. We would expect the rate of price-performance improvement to slow in 1994 as price-performance approaches 6.5 K$/TPS-A.

---

**Conclusions**

The TPC benchmarks have established industry-wide standards for measuring and reporting commercial performance and price-performance. Aberdeen believes the TPC benchmarks provide valid measures of price and price-performance for online applications. And there are now enough results from a wide variety of competing suppliers for buyers to use TPC benchmark results in their acquisition planning process.

We recommend that new computer Requests for Proposals require bidders to supply TPC-A benchmark results to allow apples-to-apples comparisons of configurations. In large or important acquisitions, buyers may wish to use an independent TPC-A auditor to verify supplier performance claims for the specific configuration ordered.

Because the TPC-A price-performance leadership has changed biweekly in 1992, we recommend that the latest results be obtained directly from the TPC before any comparisons are made. Naturally, it is also important to understand how the TPC benchmark results relate to the specific new application at hand.

Lastly, we conclude that a critical mass of competition now surrounds the TPC benchmarks. Millions of supplier engineering dollars are being spent, yes, to obtain better results. But in the process will come a better understanding and improvements to complex products. As a result, we expect a continuing buyer benefit from better performance at lower prices at least through 1993.

---

**Here Come the Hot Boxes**

One of the oft touted virtues of the Unix server running an independent RDBMS server is excellent price-performance. But the Unix/RDBMS hot boxes were surprisingly missing from 1991's TPC-A price-performance leadership list. That changed in 1992.

The Unix/RDBMS contenders are no longer content to compete on the basis of fastest database using TPC-B. Both Bull's DPX/2 and Sun's Sparcserver now lead in TPC-A price-performance, and they helped push the best TPC-A price-performance to well under $10K/TPS-A. Data General also led briefly with its AviiOn 5225, but has so far failed to crack the $10K price-performance barrier.

Aberdeen believes we will now see the Unix/RDBMS competition more often running TPC-A for three reasons:

- TPC-B lacks the terminal connectivity to applications that users want to see measured. TPC-A does that;
- Many market leading computers are missing from the TPC-B list of results. The list is incomplete;
- The Unix/RDBMS contenders have sufficiently improved their software efficiencies to support the terminal user counts demanded by the high-end TPC-A throughput.

---

### DIGITAL'S VAX: ALIVE AND KICKING WITH TPC BENCHMARKS

While the press focuses on the still-to-be-announced Alpha Risc successor to Digital's bread-and-butter VAX product line, Digital Equipment has quietly and convincingly realigned and dramatically improved its price-performance. Digital, at least for now, offers the best commercial price-performance in the industry. In this companion to the technology Viewpoint, Better Performance and Lower Prices Through TPC Benchmarks, Aberdeen examines what Digital has done and how it benefits today's VAX buyers.

---

**Executive Summary**

Digital on March 15, 1992 quietly made a significant across-the-board price-performance realignment. As a result of this action:

- The VAX product line has been rationalized and squeezed into a narrow price-performance. As a result, buyers pay within 20% from the entry-level MicroVAX 3100 through the mainframe-class VAX 6000 model 640;
- The MicroVAX 3100 model 80 today has the industry's best price-performance as measured by the industry-standard TPC-A benchmarks;
- Since August of 1990, Digital has improved TPC-A throughput (performance) by about 50% while costs-per-transaction (price-performance) improved three-fold;
- The MicroVAX and VAX 6000 product lines are highly competitive with not only traditional rivals Hewlett-Packard and IBM, but also with hot-box suppliers such as Sequent.

Aberdeen's conclusion is that Digital has deliberately moved to make the VAX a commercial computing price-performance leader across the board. In the process, Digital is challenging all comers. And buyers can expect the best price-performance they have ever seen from Digital.

---

**One Price Fits All**

Digital's new price-performance message is, essentially, "one price-performance fits all." Figure 1 shows Digital's price-performance and performance using the Transaction Processing Council's TPC-A (local) benchmark.

Price-performance ranges from a low of $7.69 K$/TPS-A on the MicroVAX 3100 to a high of $10.71 for the MicroVAX 4000 model 300. Importantly, both the uniprocessor VAX 6000 model 610 and the four-way symmetric multiprocessor VAX 6000 model 640 are in between.

As a result, buyers can focus on the performance level they require, now and in the future, and not have to pay a significant price-performance penalty no matter where they start in the VAX product line.

A flat price-performance curve is not true with all of Digital's competitors, and should not be taken for granted as an industry norm. IBM's AS/400 price-performance, for example, is 77% more expensive with the high-end model E70 than at the entry-level E10 (Figure 2).

---

**Rationalizing Price-Performance**

Digital's actions rationalize VAX pricing across three areas:

- MicroVAX price-performance is within 20 percent of the mainframe-class VAX 6000-640;
- VAXcluster capability has no significant price-performance cost, yet provides higher availability and investment protection;
- Symmetric multiprocessor price-performance actually improves between the uniprocessor VAX 6000-610 and the four-way 640.

---

**Performance Improvements**

As to performance, the VAX 6000-640 shows more than seven times the throughput (over 200 TPS-A) of 1988's top-of-the-line VAX 8830 (at 27 TPS running Debit/Credit, not TPC-A). Digital has done an excellent job in improving its VAX hardware as well as the efficiency of Rdb/VMS software in handling large transaction and large user volumes.

Figure 3 depicts the improvements in price-performance and performance of Digital's VAX 4000-300. In this example, there are five data points over 20 months for the same base processor, operating system, and database. Over that relatively short period, Digital reduced prices on three occasions and increased performance once (by 50 percent). The result is a threefold improvement in price-performance from K$31.90/TPS-A to K$10.71/TPS-A.

---

**How Digital Did It**

Digital indicates that the MicroVAX 4000-300's 20-month-long improvement process in performance and price-performance involved:

- reduced disk prices (24%);
- reduced memory prices (25%);
- 32MB less memory required;
- 25% service prepayment discount;
- lower terminal and terminal server prices.

The VAX performance improvement came from new efficiencies in VMS and Rdb, Digital's relational database. Software performance improvements essentially add capacity to existing sunk-cost hardware. They are the equivalent of a free midlife hardware kicker.

In achieving the performance gains, Digital fine tuned the configuration to meet (but not vastly exceed) the TPC-A configuration requirements. We believe the above-mentioned improvements in the MicroVAX 4000-300 extend to other VAX models as well.

---

**Digital Wants You to Buy Now**

While at least part of the market is fixated on next year's Alpha Risc products, Digital has to sell the VAX systems available today. In addition, Digital is not immune to worldwide macroeconomic and competitive pressures.

Aberdeen believes Digital is not just holding a VAX fire sale. The company is offering VAX buyers the best price-performance and the best performance ever available from Digital. But Digital has been a frequent industry leader in TPC benchmark competition, providing constantly improving products for its customers, and not allowing the competition to get ahead for long. Price-performance leadership with TPC-A is not a one-shot occasion for Digital. Lastly, the rationalization of price-performance across the MicroVAX and VAX 6000 product lines gives customers an option to choose what's best for their application, not their pocketbooks.

---

**Conclusions**

Digital is not (yet) prepared to concede that the Cisc (Complex Instruction Set)-based VAX with a proprietary operating system (VAX VMS) is ready for the Computer Museum. Rather than letting the VAX fade away, the company is aggressively reducing costs while improving performance. As a result, the old grey mare is better than she used to be.

Price-performance is seldom at the top of buyer's acquisition priorities. Aberdeen's conclusion on Digital's TPC-A benchmark message is that the company believes in all the virtues that VAX has always had, but with the icing on the cake of industry-leading price-performance.

In short, Digital is serious about keeping the VAX product line both a leader and a winner.

---

### HEWLETT-PACKARD: GAINING RESPECT

When the TPC was founded in 1988, transaction processing to Hewlett-Packard meant timesharing with data integrity. HP did not consider itself among the industry's commercial performance or price-performance leaders. Recently, HP has taken to TPC benchmarks with fervor. The company is now a frequent leader in delivering the best TPC price-performance.

HP's enduring experiences with TPC benchmarks have paid off handsomely. By focusing its engineering efforts on the needs of online commercial users, HP has been able to:

- simultaneously improve performance on both its proprietary MPE/iX and open HP-UX Unix operating systems that share common Precision Architecture Risc processors;
- bring its ALLBASE RDBMS from also-ran performance to serious-contender status;
- equalize price-performance between MPE/iX and HP-UX so there is no significant penalty for choosing whichever operating system is "right" for the customer.

Figure 5 shows the 61 percent price-performance and 171 percent performance improvements of the HP 3000 midrange since January 1990.

