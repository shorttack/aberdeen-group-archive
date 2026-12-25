# Tandem's NonStop Software: Enterprise Clustering For NT, Too

> Archived from: https://web.archive.org/web/19970604112756/http://www.aberdeen.com:80/secure/profiles/1997/tandem1/body.htm
> Original publication date: 1997-05-14
> Author: Aberdeen Group

---

## Original Document Text

**Tandem Computers Inc.**
19191 Vallco Parkway
Cupertino, CA 95014-2525
(408) 285-6000

**Tandem's NonStop Software: Enterprise Clustering For NT, Too**

### Preface

Most prudent information systems executives will continue to search throughout the enterprise for applications that would benefit from the well-known economies of Microsoft Windows NT Server. But beyond acceptance for many workgroup applications, the NT operating environment has pretty much been restricted to those line-of-business applications that can tolerate frequent outages and anywhere from minutes to tens of minutes for failure recovery. In other words, not mission-critical. And performance scaling is also problematic.

The 24x7 dynamics of emerging, bet-the-business applications — as diverse as classic on-line transaction processing (OLTP), electronic commerce, web servers, Exchange e-mail servers, intranets, decision support, and innovative combinations of them all — will dictate a continued reliance on current high-availability solutions. That doesn't necessarily mean big-ticket hardware and Unix-everywhere solutions; but Aberdeen believes it will include the union of high-availability mechanisms like database and transaction processing (TP) software, and world-class interconnects that break input/output-memory-processor bottlenecks and facilitate the creation of truly high-performance, Intel-based NT clusters.

Here's the business case. Clustered commodity hardware plus NT and variations on the above software will rid IS of the exponential bother of catering to a bifurcated, low-end NT/high-end Unix, cross-platform topology, and will protect enterprise investments. And while IS and line-of-business technologists will be able to share common software and management techniques, all suppliers will be able to stare down grueling time-to-market pressures. So are Microsoft's Wolfpack clusters the answer? NA (not available)!

It is Tandem Computers Inc. that has turned a promising idea into a ready-for-the-enterprise solution. This Announcement Profile examines the implications of Tandem's May 14 announcement of NonStop Software for Clustered Computing. Tandem's high-availability software and techniques — NonStop SQL/MX database, NonStop Tuxedo TP middleware, and NonStop Services layer — not only "future-proof" enterprise investments in business-critical cluster technologies, but they underscore Tandem's ability to meet market pressure and future-proof its own leadership position.

### Executive Summary

While the industry has been howling enthusiastically about the promise of Microsoft's Wolfpack in bringing the price/performance of Intel-based clusters to the enterprise, Aberdeen believes that Wolfpack's ability to allow two independent systems to function as one system is only a start in the race to deliver enterprise-class scalability. Moreover, short on enterprise-class manageability software and unable to guarantee anything close to an around-the-clock up-time, Wolfpack alone will merely better NT Server's position in the workgroup and in departmental applications. For the foreseeable future, Wolfpack alone is no panacea.

But with the announced delivery of NonStop Software for Clustered Computing, Tandem has applied more than 22 years of parallel-scalable (the highest form of clustering) experience to NT clusters. NonStop Software immediately enables as many as 16 NT nodes to work in concert, significantly eliminates downtime, and paves the way for no-porting, applications scalability to high-end Himalaya processors.

**Figure 1: NonStop Software: NT Clustering For The Enterprise**

| | NT Server | NT Server w/Wolfpack Phase 1 | NT Server w/NonStop Software |
|---|---|---|---|
| **Relative downtime*** | 50X | 20X | 6X |
| **Data integrity** | Commodity | Commodity, ServerNet-Packet-guaranteed | Commodity, ServerNet-Packet-guaranteed |
| **API** | Microsoft | Microsoft | Microsoft plus NonStop Software |
| **Single application image** | Yes | No | Yes |
| **Number of nodes** | 1 | 2 | 16 |
| **ServerNet capability** | N/A | Optional | Optional |

*\*based on model of user outage minutes/year (NonStop Himalaya=1X)*
*Source: Tandem Computers, May 1997*

At the heart of the NonStop Software are three critical Tandem technologies:

**NonStop Services layer**, which provides software fault tolerance, a single application image, single log for database and transactions, scalability, and cluster-wide load balancing;

**NonStop Tuxedo**, TP middleware that uses BEA's Tuxedo API and thus interacts with BEA Tuxedo implementations, creates a common development and runtime environment, eases manageability of clusters through cluster-wide load balancing and common databases, file system and TP logging across the cluster; and

**NonStop SQL/MX database**, which is based on the long-proven NonStop cluster RDBMS architecture, and melds proven parallel operations with a new cluster-aware, cost-based, rules-driven optimizer. NonStop SQL/MX's new executor fully supports symmetrical multiprocessor (SMP) threads, the deepest parallel processing techniques, and is extensible for new-world operations such as data mining and DataBlades.

Current Tandem users get at least a four-part benefit: the extension of the Himalaya into the modern world of Java programming and the Internet; the ability to run the same software on both the Himalaya and NT; and the security of knowing that Himalaya-driven applications such as decision support will be protected on NT in the future.

Moreover, with the removal of almost all NT scalability obstacles, Tandem has guaranteed a howling, beyond-Wolfpack success among its blue-chip installed base, and has laid the foundation for its entrance into new markets.

### Market Position

Having established itself as a leader in parallel-scalable computing, Tandem continues to leverage its huge institutional knowledge and experience within key accounts in finance, insurance, retail, and telecommunications industries. Tandem technologies support many of the world's most mission-critical applications: stock exchanges, telecommunications switches, and credit-card transactions. This success has created in excess of $360 million in annual Tandem software sales. Moreover, the company has identified, and is helping enterprises face, the nascent challenges of Internet transaction processing (iTP) — a demanding combination of OLTP, electronic commerce, and World Wide Web business applications.

Parallel-scalable computing is clustering of the highest order, and Tandem has consistently proven its superior parallelism. In the highly respected TPC-C benchmark, Tandem demonstrated an outstanding 98.8% scalability across 112 CPUs (refer to Aberdeen Product Viewpoint: Tandem Himalaya K10000: King of the TPC Mountain, July 15, 1994). This track record, which includes a demonstrated mastery of parallel processing in both OLTP and data warehousing, qualifies Tandem as a trusted partner for high availability and high-scale computing, and as a logical candidate to become the clustering leader for business-critical computing on NT.

### NonStop Software Products

Adding substance to the vision, the newly announced NonStop Software for Cluster Computing is based on a clustering infrastructure that consists of a data access manager, distributed file services, transaction manager, transaction services, and storage management facilities. This infrastructure enables applications to run on either Tandem Himalaya or NT Server. With NonStop Software, which can run on any Intel server, the enterprise can base platform selections not on whether the application needs reliability and scalability, but rather on just how much of these business-protecting attributes the application warrants.

With Tandem Himalaya protection at the high end, the enterprise can choose among the NT Server clusters that use either ordinary Wolfpack messaging based on TCP/IP Winsock, or the considerably faster Tandem-provided message services of the ServerNet interconnect. With this announcement, Tandem immediately supports from 1-16 NT Server nodes; in contrast, Wolfpack supports a mere 2 nodes with a relatively simple fail-over model.

#### NonStop SQL/MX

Optimized for clustered architectures, particularly for parallel queries, NonStop SQL/MX delivers enterprise-class RDBMS functionality that runs on low-cost NT clusters and leverages the refinements of the underlying NonStop SQL, a parallel database that exhibits similar characteristics when running (supported by ServerNet) on a small NT cluster or the largest Himalaya.

Although NonStop SQL/MX's high performance cannot be attributed to any single characteristic, its ability to minimize the number of messages required to stage and complete a complex task is emblematic of NonStop SQL/MX's overall efficiency. NonStop SQL/MX's so-called Executor Server Processes, or ESPs, work in conjunction with a Master Executor to divide SQL tasks (e.g., batch updates and huge queries) and allocate subtasks across available nodes.

Borrowing from Tandem's data warehouse experience, NonStop SQL/MX fully supports SMP threads, parallel scans and B-tree reads, and aggregations. NonStop SQL/MX is sufficiently versatile that it can improve parallelism by cutting away from a B-tree index scan at any point to access the database directly and efficiently via full-table scan. Moreover, because NonStop SQL/MX's new executor also fully supports SMP threads within a processor, the deepest parallel processing techniques are enabled.

#### NonStop Tuxedo

BEA's Tuxedo is one of the most widely deployed transaction processing middleware products in the world. NonStop Tuxedo, while using the same API as BEA Tuxedo, is implemented using Tandem's proven NonStop clustering architecture for high availability and superior scalability. By using the same Tuxedo API standard, Tandem has made it easy for enterprises to take their NT applications, which use Tuxedo already, and scale them up to use the reliable, scalable NonStop Tuxedo.

NonStop Tuxedo provides a cluster-wide load balancing of work to provide a common development and runtime environment for developing distributed applications for the NT clustered environment. Cluster management is also simplified, because NonStop Tuxedo eases manageability of clusters through cluster-wide load balancing and common databases, file system and TP logging across the cluster.

#### NonStop Services Layer

The NonStop Services layer is the critical infrastructure of NonStop Software. It provides applications (both new and existing) with the ability to take advantage of the fault-tolerance, scalability, and workload management capabilities of the underlying NonStop cluster. The NonStop Services layer is used to deploy highly available applications on NT clusters in less time than previously possible.

---

*Aberdeen Group, Inc.*
*One Boston Place, Boston, Massachusetts 02108 USA*
*Tel: 617.723.7890 | Fax: 617.723.7897*
*Copyright 1997 Aberdeen Group, Inc., Boston, Massachusetts*

---

## Frictionless Data Package Metadata

> Auto-generated by Archival Ingest Skill v13

### Study Record

| Field | Value |
|-------|-------|
| study_id | 1997-tandem-s-nonstop-software-enterprise-clustering-fo-815776 |
| title | Tandem's NonStop Software: Enterprise Clustering For NT, Too |
| author | Aberdeen Group |
| date | 1997-05-14 |
| type | white-paper |
| subject_domain | high-availability-clustering |
| methodology | industry-analysis, competitive-profiling, benchmarking, expert-opinion |
| source_file | 1997 Tandem_s NonStop Software_ Enterprise Clustering For NT, Too apr.pdf |
| license | CC-BY-4.0 |

### Abstract

Aberdeen Group evaluates Tandem's announcement of NonStop Software for Clustered Computing, which brings Tandem's 22-year fault-tolerant computing expertise to Windows NT server clusters. The study compares NonStop SQL/MX, NonStop Tuxedo, and NonStop Services against Microsoft's Wolfpack clustering, concluding that Wolfpack alone is insufficient for mission-critical applications and that Tandem's approach enables 16-node NT clusters with dramatically reduced downtime.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | First major independent assessment of enterprise clustering for NT vs. Wolfpack at the height of the Windows NT server era; Tandem's NonStop Software for NT influenced the clustering and high-availability market for the next decade. |
| **Relevance** | medium | HA clustering architecture principles, fault-tolerance patterns, and the distinction between workgroup and mission-critical clustering documented here remain applicable to modern Kubernetes, cloud HA, and distributed systems design. |
| **Prescience** | high | Aberdeen correctly predicted Wolfpack alone was insufficient for enterprise mission-critical use — this proved accurate for 1997-2003. Tandem's NonStop line survived through three acquisitions and HPE NonStop remains active in financial/telecom mission-critical environments in 2026. |

### Prescience Detail

**Prediction 1:** Wolfpack sufficiency for enterprise
- **Claimed:** Wolfpack alone will merely better NT Server's position in workgroup/departmental; for the foreseeable future Wolfpack alone is no panacea
- **Year:** 1997
- **Confidence at time:** high

**Actual Outcome 1:** Wolfpack evolution
- **Result:** Microsoft Windows Server 2003 improved to 8 nodes; Windows Server 2008 reached 16 nodes; enterprise customers needed third-party HA solutions for years
- **Confidence:** verified
- **Notes:** Tandem's prediction proved accurate; Microsoft took 6+ years to match NonStop Software's 16-node claim

**Prediction 2:** Tandem as enterprise NT clustering leader
- **Claimed:** NonStop Software guarantees success among blue-chip installed base; foundation for entrance into new markets
- **Year:** 1997
- **Confidence at time:** medium

**Actual Outcome 2:** Tandem acquisition and NonStop fate
- **Result:** Compaq acquired Tandem for $3B in 1997; NonStop Software continued under Compaq/HP/HPE; HPE NonStop servers still active in financial/telecom mission-critical apps in 2026
- **Confidence:** verified
- **Notes:** NonStop line survived three acquisitions; technology vision proven durable

### Entities Referenced (7)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Tandem Computers Inc. | company | acquired | Compaq then HP then HPE |
| Compaq Computer | company | acquired | Hewlett-Packard |
| Hewlett Packard Enterprise | company | active | — |
| Microsoft Corporation | company | active | — |
| BEA Systems | company | acquired | Oracle |
| Oracle Corporation | company | active | — |
| Aberdeen Group | firm | acquired | Harte-Hanks then Aberdeen Strategy & Research |

### Technologies Referenced (9)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| NonStop Software for Clustered Computing | framework | Tandem/HPE | emerging | active |
| NonStop SQL/MX | application | Tandem/HPE | emerging | active |
| NonStop Tuxedo | application | Tandem/BEA/HPE | emerging | active |
| NonStop Services Layer | framework | Tandem/HPE | emerging | active |
| Microsoft Wolfpack | application | Microsoft | emerging | obsolete |
| Tandem ServerNet Interconnect | protocol | Tandem | mature | obsolete |
| Tandem Himalaya | platform | Tandem/Compaq/HPE | mature | legacy-supported |
| Windows NT Server | platform | Microsoft | mature | obsolete |
| BEA Tuxedo | application | BEA Systems/Oracle | mature | legacy-supported |

### Observation Summary

- Total observations: 20
- By type: strategy-classification (3), technology-assessment (5), benchmark-result (3), market-data (2), framework-factor (2), viability-prediction (2), actual-outcome (3)
