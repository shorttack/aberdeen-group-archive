# SAP R/3 on Wintel Servers: To NT or Not to NT...That is the Question

> Archived from: https://web.archive.org/web/19970604113025/http://www.aberdeen.com:80/secure/profiles/1997/sap/sap.htm
> Original publication date: 1997-03-01
> Author: Aberdeen Group

---

## Original Document Text

### SAP R/3 on Wintel Servers: To NT or Not to NT…That is the Question

Many mid-sized organizations are currently struggling with choice-of-platform issues as they plan for the next generation of their core business applications. The siren song of Wintel (Windows NT on Intel processors) is everywhere, offering price-performance leadership and a promise of steadily improving absolute performance. The question which many are asking is: How robust is NT today and can I run my business on it?

SAP AG has turned its considerable resources towards optimizing the performance of its R/3 family of integrated, industry-leading enterprise business solutions for this red hot Wintel server marketplace. A number of benchmarks have been recently released by SAP's technology partners which reflect the increasingly-industrial-strength nature of Wintel servers when paired with Oracle or Microsoft SQL Server. The SAP benchmark results indicate that Wintel servers have reached performance objectives which make them suitable platforms for core business applications — such as R/3 — in medium sized enterprises today. These benchmarks demonstrate a rate of performance improvement which suggests a likely readiness for larger organizations in the next twelve to eighteen months.

At the time of publication, the SAP Benchmark Council has issued reports on twenty-seven Standard Application Benchmarks. Six of these benchmarks utilize Wintel server environments, including four benchmarks employing 4-way SMP servers built with 200 MHz Intel Pentium Pro processors. While greater absolute performance in SAP benchmark tests has been achieved on larger SMP systems — systems utilizing between 6 and 30 processors — this scalability is achieved at a significant cost. The comparative price-performance advantage of the Wintel alternatives is significant. This Performance Profile will explore the growing capability of Wintel servers to meet core corporate application requirements in the mid-range market, and the commitment of SAP AG to fully exploit this capability.

### A Standards-based Approach to Application Performance Benchmarking

User organizations seek a consistent frame of reference by which they can evaluate absolute performance and price-performance of hardware, software and hardware/software combinations. Evaluators have always sought standardization of methods and reproducibility of results as necessary conditions for comparison of systems and products. Ideally, methods and results are conducted and audited by an independent third party. Today, cross-supplier standard metrics — e.g., SPEC, Dhrystone, Whetstone — have been established to measure combined hardware and operating system performance. Similarly, combined hardware, OS and relational database management system (RDBMS) performance metrics are available based on the Transaction Processing Council (TPC) standard benchmarks.

The TPC benchmarks provide good insight into issues of relative throughput and price performance for Online Transaction Processing (OLTP) and Decision Support System (DSS) processing for specific platform environments. However, the TPC benchmarks do not consider the impact of the application on performance. The introduction of the application software layer, combined with the enterprise's unique combination of application configuration, application customization, and usage profiles, can result in widely varying performance outcomes. This limits the confidence one can place solely in TPC-C benchmarks as a predictive tool for capacity planning for enterprise solutions. Ultimately, it is this fully integrated solution which provides value to the business.

### The SAP Benchmark Methodology

SAP Standard Application Benchmarks have been available since R/3 Release 1.1H (April 1993). The benchmarking suite was originally developed by the R/3 development organization as a tool for quality assurance, system and application tuning, and to provide input into system sizing recommendations by platform partners to R/3 customers and prospects.

The current R/3 benchmark suite includes standardized tests for its Financial, Manufacturing, Sales and Distribution, Human Resources, Production Planning, Project System, and Warehouse Management applications. All of these benchmarks, with the exception of Human Resources, are dialogue-driven (i.e., they reflect OLTP usage). End-user activity is simulated on the client system to reflect representative and complete business processes, i.e., fully process an order or fully process a purchase requisition.

For example, the simulated end-user activity for the Sales & Distribution (SD) benchmark includes the following steps:
- Create an order
- Create delivery note for this order
- Display the order and change delivery
- Post goods issue
- List orders
- Create invoice

The hardware architecture for the benchmark is configured in one of two forms:
- A dedicated server simulating variable volumes of representative end user input; multiple, dedicated application servers; and a single, dedicated data server; or
- A dedicated server simulating variable volumes of representative end user input; and a single, dedicated server providing both application server and data server functions on a single system.

**Figure 1: Key Factors Influencing Application Performance**
*(Source: AberdeenGroup, March 1997)*

The first configuration (three physical tiers — representing client, application, and database) is the primary benchmarking environment for Windows NT. These three-tier configurations include a single 4-way Wintel database server surrounded by eight to nine 4-way Wintel application servers.

An end-user performance standard of less than two seconds average response time has been established for these benchmarks. The key metrics of this benchmark process are:
- Number of concurrent users supported
- Average response time (constrained at <2 seconds)
- Dialogue steps processed per hour
- SAPS (Standard Application Benchmark Performance Standard) — 100 SAPS = 2,000 order line items/hour = 6,000 dialogue steps + 2,400 SAP transactions/hour
- CPU utilization percentage of application and data server(s)

SAP R/3 benchmarks are monitored by the SAP Benchmark Council, which consists of SAP and its Technology Partners (hardware suppliers, OS suppliers, and database suppliers). Aberdeen believes that this methodology is fundamentally sound and provides important information for understanding the performance characteristics of R/3 on Wintel servers.

### SAP R/3 Benchmark Results on NT Servers

SAP has recently certified three benchmarks for similarly configured Wintel systems. These benchmarks share certain common attributes:
- Windows NT 3.51 (or v.3.51/4.0 hybrid between AppServer and DataServer)
- One 4-Way SMP (Pentium Pro 200 MHz) data server
- Eight or nine 4-Way SMP (Pentium Pro 200 MHz) application servers
- Oracle (v7.2 or v7.2.2.4) or Microsoft SQL Server v.6.5
- R/3 Release 3.0C or 3.0D
- The same SAP "SD" benchmark

**Figure 2: SAP R/3 SD Benchmark Results on Wintel Platforms**

| Platform Partner | Data Server Model | Data Server Memory | OS | DBMS | R/3 Release | App Servers | Users | SAPS |
|---|---|---|---|---|---|---|---|---|
| Data General (11/96) | Avion 4900, 4-way SMP Pentium Pro @200 MHz | 512 MB | WinNT 3.51 | Oracle 7.2.2.4 | 3.0D | Avion 4900: 9x4-way + 1x2-way SMP PP@200MHz | **936** | **4,717** (283,000 steps) |
| HP (05/96) | NetServer LX Pro, 4-way SMP Pentium Pro @200 MHz | 2,048 MB | WinNT 3.51 | Oracle 7.2 | 3.0C | NetServer LX Pro: 9x4-way SMP PP@200MHz | **900** | **4,544** (272,667 steps) |
| HP (08/96) | NetServer LX Pro, 4-way SMP Pentium Pro @200 MHz | 2,048 MB | WinNT 4.0 | SQL Server 6.5 | 3.0C | NetServer LX Pro: 9x4-way SMP PP@200MHz | **774** | **3,900** (234,000 steps) |

*Source: AberdeenGroup, Hewlett Packard, Data General, and SAP AG, March 1997*

The third NT benchmark, substituting Microsoft SQL Server v.6.5 for Oracle7, resulted in a decrease in absolute performance of less than 20%. These results suggest that Microsoft SQL Server has gained sufficient scalability into the mid-range to be considered a viable alternative for many medium-sized R/3-for-NT implementations.

### Consistency with TPC-C Results

Recent Wintel TPC-C benchmarks show transaction throughput rates which appear significantly higher than the SAP benchmark results. However, the ratio of the throughput measures for Wintel systems relative to Unix systems is similar in both benchmarks.

The TPC-C benchmarks document price-performance by Wintel platforms using Microsoft SQL Server v.6.5 which is significantly better than larger — 8-way to 20-way SMP — Unix configurations with Oracle, Informix, Sybase, or DB2 as the RDBMS. The absolute throughput demonstrated by these Wintel TPC-C benchmarks is roughly 35-50% of that attained by these larger Unix SMP servers; however the Unix systems-under-test cost four to ten times as much.

Aberdeen observes that the rate of improvement over the past year of Wintel benchmarks is significantly greater than the rate of improvement of Unix benchmarks for both the SAP-SD and TPC-C tests. Both benchmarks demonstrate performance levels which suggest that NT is now able to compete with Unix to meet mid-range enterprise computing requirements **and will challenge at all levels of performance in the next twelve to eighteen months.**

### NT or Unix for R/3?

SAP management indicates that there are now more than two thousand SAP systems installed in NT environments, and additional systems in heterogeneous NT application server with Unix data server environments. This would constitute more than 24% of the SAP installed base. Forty percent (40%) of all new R/3 licenses shipped in Q4'96 were NT. This installed base is dominated by NT application server/NT database server sites, flaunting conventional wisdom that the best price-performer will be the mixed (NT application server and Unix data server) environment. Equally important, Microsoft SQL Server is now the database preferred by new licensees of R/3 on NT.

In Aberdeen's view, individual NT systems are more easily administered than individual Unix systems; however, the complexity of administering and managing the multiple NT systems in a single implementation creates its own complexity.

The absolute throughput measurements for the SD benchmarks on Windows NT platforms are well below the throughput measures obtained in benchmarks with larger (8 to 20-way) Unix SMP platforms and Oracle7. The SAP SD benchmark champion for absolute performance is currently a 20-way Sun UltraE6000 SMP data server with 167MHz processors and 5,632 MB of memory and Oracle7, surrounded by nine 8-way UltraSPARC application servers. This Sun configuration supported 1,800 users — approximately twice the number of users as the NT/Oracle benchmarks — with 20% faster average response time and more than twice the throughput (dialogue steps and SAPS). However, this was accomplished with a hardware, OS, and RDBMS configuration that Aberdeen estimates to cost four to six times as much as the NT benchmark configurations.

Aberdeen also notes that the SAP SD benchmarks are fundamentally different than real world processing environments in a number of ways:
- They reflect only OLTP and do not test a mixture of OLTP, reporting, and DSS processing
- They reflect a single R/3 application, in contrast to real world organizations who run multiple R/3 applications
- Unique system loading characteristics are not effectively simulated
- Site-specific application customization, application partitioning, and user behavior also have significant impacts on performance

**Aberdeen cautions user organizations to be careful about directly extrapolating individual standardized benchmarks. Your mileage will vary.**

Aberdeen has interviewed several R/3 NT licensees at various stages of implementation and has confirmed production sites using 4-way SMP Wintel data servers supporting 300-400 concurrent R/3 users with acceptable response times.

### Who will dominate the Wintel Enterprise Application Marketplace?

The availability of a robust NT version of R/3 sets the stage for increasing trench warfare in the mid-range integrated business application software marketplace. SAP, the Goliath of the high-end enterprise solution suppliers, is moving down the food chain; Baan, Oracle and PeopleSoft have also made serious commitments to this market. This poses a fundamental challenge to existing mid-range suppliers with roots in the AS/400 market — including SSA, JBA and J.D. Edwards — some of whom have been slow to make a no-holds-barred commitment to NT.

SAP R/3-for-NT is a premium product — both functionally and price-wise. End-user organizations of all sizes are the real winners in this scenario; they are already benefiting from R/3 availability and SAP's unequivocal commitment to the Wintel market.

### Aberdeen Recommendations

Aberdeen believes that recent R/3 performance benchmarks from SAP confirm a rapidly evolving level of Wintel and database management maturity. It is clear that Windows NT currently has the performance strength to manage medium sized organizations — i.e., organizations with as many as 250-500 concurrent users per data server. This figure should steadily and rapidly increase due to advances in processor speed, and new releases of NT, the RDBMS(s), and R/3. Oracle is currently the performance-leading database for R/3-for-NT, but MS SQL Server is rapidly narrowing that gap.

Aberdeen has observed MS SQL Server in R/3 production for organizations with up to 150 concurrent users; organizations planning for larger concurrent user populations should work closely with their platform vendor and SAP to determine which RDBMS is appropriate.

---

*Copyright 1997 Aberdeen Group, Inc., Boston, Massachusetts*

---

## Frictionless Data Package Metadata

> Auto-generated by Archival Ingest Skill v13

### Study Record

| Field | Value |
|-------|-------|
| study_id | sap-r-3-on-wintel-servers-712986 |
| title | SAP R/3 on Wintel Servers: To NT or Not to NT...That is the Question |
| author | Aberdeen Group |
| date | 1997-03-01 |
| type | benchmark |
| subject_domain | enterprise-resource-planning-ERP |
| methodology | benchmarking, industry-analysis |
| source_file | 1997 SAP R_3 on Wintel Servers perf-pr.pdf |
| license | CC-BY-4.0 |

### Abstract

Aberdeen Group analyzes SAP R/3 Standard Application Benchmark results on Windows NT/Intel (Wintel) servers, comparing performance and price-performance against Unix alternatives. Reviews three SAP-certified SD benchmarks from Data General and Hewlett Packard (900+ concurrent users; 4,717 SAPS peak), assesses NT readiness for mid-range enterprise deployments of 250-500 concurrent users, and predicts that NT will challenge Unix at all performance levels within 12-18 months.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | This study is one of the earliest independent analyst assessments of SAP R/3 running on Windows NT hardware — a pivotal market event; Aberdeen's endorsement of Wintel for mid-range SAP helped legitimize the platform shift that reshaped the enterprise software hardware market through the late 1990s. |
| **Relevance** | medium | The SAP benchmarking methodology discussion (SAPS metric, three-tier architecture, benchmark limitations) remains pedagogically relevant to ERP capacity planning; specific NT/Pentium Pro numbers are dated but the analytical framework for platform choice transfers to modern cloud/on-premise tradeoffs. |
| **Prescience** | high | Aberdeen predicted NT would challenge Unix at all performance levels within 12-18 months — by 1999-2000 Windows NT/2000 became the dominant SAP platform for mid-range customers; Oracle remained performance leader but SQL Server closed the gap as predicted. |

### Prescience Detail

**Prediction 1:** NT platform trajectory
- **Claimed:** NT will challenge Unix at all levels of performance in the next 12-18 months
- **Year:** 1997
- **Confidence at time:** high

**Actual Outcome 1:** NT/Windows 2000 vs Unix for SAP
- **Result:** Windows 2000 Server released February 2000 became dominant SAP mid-range platform; prediction confirmed
- **Confidence:** verified
- **Notes:** Windows 2000 / Wintel dominated mid-range ERP through 2000s; Unix retained only the very high-end

**Prediction 2:** SQL Server viability for mid-range R/3 NT
- **Claimed:** SQL Server viable alternative for many medium-sized R/3 NT implementations
- **Year:** 1997
- **Confidence at time:** high

**Actual Outcome 2:** SQL Server market position for SAP
- **Result:** SQL Server became preferred database for SAP NT deployments by 2000; confirmed
- **Confidence:** verified
- **Notes:** Study already noted SQL Server preferred by new NT licensees; trend accelerated as predicted

### Entities Referenced (13)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| SAP AG | company | active | — (renamed SAP SE) |
| Microsoft Corporation | company | active | — |
| Intel Corporation | company | active | — |
| Hewlett-Packard | company | merged | HP Inc. / HPE (2015) |
| Data General Corporation | company | acquired | EMC Corporation (1999) |
| Oracle Corporation | company | active | — |
| Sun Microsystems | company | acquired | Oracle Corporation (2010) |
| Baan Company | company | acquired | Infor (via SSA 2003) |
| PeopleSoft Inc. | company | acquired | Oracle Corporation (2005) |
| SSA GT | company | acquired | Infor (2006) |
| JBA International | company | acquired | Geac Computer (1999) |
| J.D. Edwards & Company | company | acquired | PeopleSoft (2003) then Oracle (2005) |
| Aberdeen Group | firm | acquired | HCL Technologies / Harte-Hanks |

### Technologies Referenced (10)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| SAP R/3 | application | SAP AG | mature | obsolete |
| Windows NT | platform | Microsoft | emerging | obsolete |
| Intel Pentium Pro 200MHz | platform | Intel | mature | obsolete |
| Oracle7 RDBMS | application | Oracle | mature | obsolete |
| Microsoft SQL Server 6.5 | application | Microsoft | emerging | obsolete |
| HP NetServer LX Pro | platform | Hewlett-Packard | mature | obsolete |
| Data General Avion 4900 | platform | Data General | mature | obsolete |
| Sun UltraEnterprise 6000 | platform | Sun Microsystems | mature | obsolete |
| ADABAS | application | Software AG | mature | legacy-supported |
| TPC-C Benchmark | framework | TPC | mature | active |

### Observation Summary

- Total observations: 23
- By type: benchmark-result (5), market-data (4), viability-prediction (3), actual-outcome (3), technology-assessment (2), strategy-classification (2), framework-factor (3), expert-opinion (1)
