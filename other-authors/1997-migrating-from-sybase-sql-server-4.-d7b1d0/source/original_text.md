# Migrating From Sybase SQL Server 4.9 To Informix: An Attractive Alternative

**Source:** The Wayback Machine — https://web.archive.org/web/19971007155938/http://www.aberdeen.com:80/secure/profiles/1997/informix/body.htm

---

Informix Software, Inc.
4100 Bohannon Drive
Menlo Park, CA 94025
(415) 926-6300

## Migrating From Sybase SQL Server 4.9 To Informix: An Attractive Alternative

### Executive Summary

Now that Sybase is shifting its focus to System 11, Sybase SQL Server 4.9 users should anticipate moving away from it in the next 18 months. The obvious choice – to move directly to Sybase System 11 – in some cases turns out to require significant revisions to the typical installation's environment (including stored procedures and the underlying hardware), careful planning, a complicated upgrade process, and time offline – in other words, costs, effort, and time.

Aberdeen suggests that these users carefully consider the alternative of upgrading to the Informix RDBMS. Informix-OnLine is an attractive, cost effective, feature-rich alternative to System 11. The Informix upgrade alternative in most, if not all, cases requires few changes to present systems, offers an easy upgrade, and entails competitive upgrade costs. The Informix RDBMS can provide significant added value over SQL Server 4.9 and over System 11, as well: for example, long-proven, cost-effective SMP scalability, Universal Server support for complex data and objects, and row-level locking that allows support for major applications such as SAP.

Informix offers extensive service and support, both for the upgrade and for ongoing evolution of Informix-OnLine and Informix Universal Server systems. ISVs provide a wide array of DataBlades for users of Informix Universal Server, and related Informix products such as Informix NewEra provide rapid-development support for complex applications. Informix upgrade can be especially attractive:

- Where low-risk, low-cost VAR relationships are important;
- Where Informix Data-Blades particularly appropriate for users' business needs are available;
- Where the user needs to scale rapidly and cost-effectively, typically by adding CPUs to SMP hardware; and
- Where IS wants to support applications such as SAP.

### The Need To Upgrade To One Of Two Alternatives

Aberdeen believes that it is highly likely that over the next 18 months, Sybase will actively encourage its users to move away from version 4.9, and will cut back on or cease support for 4.9 users. Sybase is anticipating that more than 85% of its users will be on System 11 within the next year, and, with its recent financial belt-tightening, has a strong incentive to reduce costly 4.9 support.

Moreover, 4.9 does not provide functionality increasingly demanded by the market – e.g., SMP-based scalability beyond four processors and row-level locking. Thus, Aberdeen urges Sybase SQL Server 4.9 users to begin to plan for the move right away.

What should an IS buyer consider when undertaking such a migration? IS buyers should go beyond a simple move/no-move analysis and look carefully at the following additional factors:

- the changes, costs, and time required in upgrading – in this case, the change, costs, and time spent upgrading to System 11, vs. the changes, costs, and time required in upgrading to Informix-OnLine or Informix Universal Server; and
- The value added – the new functionality that can enable more scalability for longer system life, new competitive-advantage applications, and support for other new enterprise technologies such as the Internet.

If 4.9 users migrate to another Sybase version, System 11 is the target that makes the most sense in the great majority of cases. Aberdeen research indicates that IS buyers view System 11 as more stable, scalable, and functional than System 10 – the only Sybase alternative.

On the other hand, the process of migrating to System 11 can involve significant costs, time, and effort. Moreover, it is not clear when Sybase will add such features as row-level locking to System 11, or incorporate mature implementations of new technology such as object-relational complex-data support. Recent losses have some users concerned about Sybase's long-term viability. Financial stringency may make it difficult for Sybase to provide full service and support for all products and will constrain development of new technology.

There is another alternative: Informix is now offering a specific package for upgrading Sybase SQL Server 4.9 customers to the Informix-OnLine or Informix Universal Server versions of Informix's RDBMS. This package aims to make Informix upgrade easier, more cost-effective, and with more added value than upgrade to Sybase System 11. Informix's long experience in SMP scalability, support for application servers such as SAP, and Universal-Server implementation make its value-added functionality attractive to a broad range of users.

### The Challenges Of Upgrading To Sybase System 11

The upgrade procedure from Sybase SQL Server 4.9 to Sybase System 11, as described by Sybase (the Sybase SQL Server Migration Guide on the www.sybooks.com Web site), can involve significant time and effort that in turn, can lead to significant IS costs. The migration procedure typically involves the following steps:

**Preparation For Migration**, including planning, creating an installation environment, backup, checking version/compatibility issues, hardware verification/upgrade, kernel patches, network-software configuration upgrade, new-system tuning (e.g., setting shared memory parameters), recording install plans, testing/changing applications/stored procedures, and checking database integrity;

**Upgrade**, including bringing down the present system, creating System11 objects/stored procedures/triggers/views/users/permissions, copying over the data, and installing new System 11 products such as Backup Server; and

**Followup**, including verifying the new version, resetting configuration and database options, updating scripts, increasing cache sizes, and recreating procedures with subqueries.

Users should also note that the Sybase upgrade procedure only applies to migrating from SQL Server versions 4.9.2 (or Microsoft SQL Server 4.2) and above. Apparently, users of previous SQL Server 4.9 versions must first upgrade to 4.9.2.

The following parts of the procedure have special potential to require added effort, time, and cost:

**Hardware expansion/software upgrade/network-software upgrade.** Under some circumstances, the 4.9 user may need more disk space, a new operating system configuration or version, or a new network-software configuration or version. These not only add costs but also upgrade time, as a third-party supplier is called in to upgrade the hardware or software.

**Testing/changing applications and stored procedures.** The need to change code can have a major impact on both the installation process and the usefulness of the resulting system. Legacy code that requires changing can be hard to find, as IS buyers facing Year 2000 rewrites are finding out. Development costs and the time to scan, test, and debug all of an enterprise's applications and stored procedures can be substantial. It is possible that testing does not detect all of the code needing to be changed, so that some key applications and stored procedures may be unusable for some time after the upgrade.

**Retraining administrators for System 11 expertise.** System 11 has a large amount of new tools, such as Backup Server and Replication Server, that require new administration tasks and knowledge of new database features such as data copies. To upgrade effectively, the administrator should understand these features before the upgrade.

The upgrade procedure also carries risks – for example, if the check for database integrity is not carried out properly, the database may be corrupted. To avoid those risks, the 4.9 user may need to contract with Sybase or a third party as "upgrade insurance", at significant added cost. Also, the upgrade involves database retuning after installation. For some time after the upgrade, a poorly-tuned database might run less than optimally, with significant impact on end users' perceptions of the system and its performance.

### The Alternative: Upgrading To Informix

The Informix upgrade solution directly targets cost/time/effort concerns:

**Hardware expansion/software upgrade/network-software upgrade.** Because the Informix RDBMS has a relatively small footprint, many of these upgrades should not be necessary.

**Testing and changing applications and stored procedures.** The Informix solution provides products that mimic Sybase SQL Server 4.9 function calls, translate 4.9 stored procedures to Informix ones, and allow 4.9 client applications to run transparently as Informix clients. Thus, most if not all application and stored procedure changes should not be necessary.

**Retraining administrators for System 11 expertise.** Informix has long experience supporting -- and is highly popular with -- VAR-supported medium-scale businesses. These users typically regard its administrative tools as relatively straightforward to learn and well suited to the requirements of these environments. Informix's consulting services offer Informix-administration training, and general consulting services provide assistance in tuning Informix-OnLine.

**Risk.** Informix aims to ensure the full success of any upgrade through its 4.9-user-upgrade service, including Informix support personnel and consulting, that aims to be attractively priced relative to Sybase services.

**Sub-optimal performance.** Migration tools help users to avoid performance tuning after installation.

To reduce costs, time, and effort, the Informix upgrade solution includes:

- A stored procedure parser that converts Sybase Transact-SQL stored-procedure code to Informix's ESQL-C or Informix SPL;
- A DataBlade that mimics Sybase SQL Server 4.9 function calls, so that 4.9-user applications invoking these function calls can invoke Informix's RDBMS instead via the DataBlade API, transparently, without rewriting code. The DataBlade runs inside the Informix-RDBMS engine for higher performance;
- A DB-Lib converter (available in 2Q97), so that Sybase 4.9-user client applications can run transparently as Informix-OnLine clients;
- Informix-RDBMS tools useful for the upgrade (e.g., data-import tools);
- A full Consulting Services offering that aids in the upgrade. This offering includes Informix expertise and use of the migration tools and methodologies. The consultants can assist in migration or provide the entire migration service.
- The Transporter program that allows customers to define a segment of the migration project for prototyping. This allows a low-cost trial. Customers can also use Transporter to anticipate performance problems, leading to closer-to-optimal database performance right after upgrade.

Informix aims to provide this upgrade solution at an attractive cost relative to Sybase upgrade.

### Strengths Of Informix-OnLine

Informix's Informix-OnLine is a distributed, open RDBMS that is leading-edge in SMP-based parallel-scalable technology. Its 8.0 XPS version extends Informix's parallel-scalable technology into clustered/MPP hardware, enhancing Informix's reputation as the data-warehouse speedster. The advent of DataBlades give Informix-OnLine Universal Server new complex-data capabilities. Informix-OnLine has particular strengths in SMP scalability for both OLTP and data-mart decision-support applications, complex-data and complex-function support via Universal Server, application-server support, Internet support, and development-toolset scalability.

Informix has a strong position in the Unix DBMS market on workstation and midrange platforms, a market which now comprises most of the overall distributed, open RDBMS (DORS) market. Informix is also well positioned for the Windows NT market, and has long had a desktop/workgroup "standard engine" server at the low end. Informix has a strong VAR presence, while much of its recent revenue success can be attributed to a greatly expanded direct-sales force.

Notable features of Informix-OnLine include:

**Internet Support.** Informix is attractive to Internet providers as a Web database server and has established partnerships to provide a broad array of Internet services, including toolkits for its highly-scalable INFORMIX-NewEra development toolset and related applications on Web servers.

**Object-Relational Technology.** Object-relational technology allows IS to deliver much greater RDBMS extensibility through user-defined data types plus better support for Internet-popular multimedia data types and more rapid new application programming by incorporating complex functions in the core RDBMS engine. Informix-OnLine Universal Server combines Informix-OnLine with Illustra's complex-data-type-supporting DataBlade modules. Informix has released a large number of 25 DataBlade modules -- add-ons for each major complex data type covering major data types such as text (with Verity), video, ROLAP, spatial (via MapInfo) and specific functions such as time series that are important to the financial sector.

**Relational OLAP.** Informix's acquisition of Stanford Technology Group allows INFORMIX-OnLine to support multidimensional data representation.

**Workgroup Server.** Informix-OnLine Workgroup Server is a "lite" version of INFORMIX-OnLine at an attractive price point for workgroup and desktop databases (recently extended to Windows NT), and Informix has combined with MobileWare to deliver Informix-Mobile -- message-based middleware supporting laptop-to-RDBMS communications.

**Scalability.** Informix-OnLine DS 6.0 and 7.0 provide SMP scalability at the kernel level, including parallelized disk scanning, joins, sorts, data partitioning, backup, recovery, batch processing, reporting, loads, index builds, and reorganization.

Informix-OnLine XPS extends Informix-OnLine's parallel scalability to clustered and MPP environments by architecting the core engine to run in parallel on separate nodes of a shared-nothing system. Informix-OnLine XPS also adds a parallel load/unload utility, parallel inserts/updates/deletes, and thread prioritization to previous parallel capabilities (scans, sorts, aggregates, joins, index builds, and backup/restore).

Informix-OnLine supports row-level locking, increasing performance for application servers and allowing highly-popular SAP applications to run on the product. Informix-OnLine XPS increases robustness by offering a wide variety of high-availability options, including disk mirroring, backup/restore, dynamic tuning and reconfiguration, high-availability data replication, and clustered failover.

**Distributed-database Support.** Informix-OnLine gives users a choice of three asynchronous replication types: "high availability" and "discrete" for environments in which the flow of data is always in one direction from one database to another, and "continuous" where data may flow in both directions. Informix's Informix Enterprise Replication technology allows a mass copy of data to another database. This is particularly useful in data-mart applications, where replication of a subset of OLTP data to an enterprise-scale decision-support database allows "data miners" to use timely data without impacting OLTP performance via massive queries.

**Distributed Administrative Tools.** Informix-OnLine 8.0 includes a distributed database management set of utilities that merges its administrative tools with Tivoli's network-management tools, using the industry-standard SNMP network management protocol for communication.

**Gateways.** Informix's ODBC implementation allows SQL access from a desktop client to other RDBMS suppliers' DBMS servers. Informix-DataExtract allows Informix-OnLine users to extract data from a wide range of IBM and non-IBM mainframe databases. Informix-Gateway with DRDA allows DRDA access to IBM's DB2 and OS/400 databases via IBM's network computing architecture.

**Open TP Monitors.** Informix-Online supports the X/Open XA TP-monitor standard. Thus, Informix-Online works with all major TP monitors, including IBM's CICS and Encina, BEA Systems' Tuxedo, NCR's Top End, and Unisys' Open/OLTP.

**Development Tools.** Informix's development toolset, Informix-NewEra, is particularly useful for upgrading to, or creating, new high-performance client-server transaction processing and decision-support applications, especially those involving the new parallel-scalable technologies, and where IS-operations support during the later stages of the software lifecycle is a major concern.

### Where The Upgrade To Informix Should Be Most Effective

Aberdeen finds that upgrade to Informix's RDBMS is especially useful:

- Where low-risk, low-cost VAR relationships are important.
- Where Informix Data-Blades particularly appropriate for users' business needs are available.
- Where the user needs to scale rapidly and cost-effectively, typically by adding CPUs to SMP hardware.
- Where IS wants to support applications such as SAP. At present, Sybase System 11's lack of full row-level locking prevents it from supporting SAP.
- Where 4.9 users are concerned about Sybase's long-term future.

### Aberdeen Conclusions

For Sybase SQL Server 4.9 users, upgrading to Informix should be considered a strong alternative to a Sybase System 11 upgrade. Sybase's upgrade process may entail significant added time and cost for hardware/software/network-software upgrades, testing and changing applications and stored procedures, and retraining, as well as possible upgrade risks or less-than-optimal performance for some time after upgrade. Informix's upgrade solution targets these areas with a comprehensive upgrade solution.

Informix's RDBMS can also provide value added to its upgraders in many cases. Informix-OnLine has particular strengths in SMP scalability, complex-data and complex-function support, application-server support, Internet support, and development-toolset scalability.

Aberdeen recommends that Sybase SQL Server 4.9 users carefully weigh the attractions of Informix-OnLine upgrade as they contemplate the move.

---

AberdeenGroup, Inc.
One Boston Place
Boston, Massachusetts 02108 USA
Tel: 617.723.7890
Fax: 617.723.7897

Contact Information: For further information on AberdeenGroup's products and services please contact us at info@aberdeen.com

Copyright 1997 Aberdeen Group, Inc., Boston, Massachusetts

---

## Frictionless Data Package Metadata

**study_id:** 1997-migrating-from-sybase-sql-server-4.-d7b1d0  
**datapackage:** https://github.com/bluebridgegrp/archive16/tree/main/1997-migrating-from-sybase-sql-server-4.-d7b1d0  
**license:** CC-BY-4.0  
**archived_by:** BlueBridge Group archival pipeline v13  
**archive_date:** 2026-03-15  

### Prescience Analysis

**Score: 6/10**

This Aberdeen Group vendor profile, commissioned by Informix Software, demonstrated moderate predictive accuracy:

**Accurate predictions:**
- Sybase 4.9 end-of-support timeline (✓): Sybase did indeed end 4.9 support and push users to System 11 within the predicted timeframe.
- RDBMS market consolidation to 2-3 major players (✓): The market did consolidate to Oracle, Microsoft SQL Server, and IBM DB2 as the dominant vendors.
- Sybase's financial difficulties (✓): Sybase continued to struggle with market share losses through 2002, eventually declining from its dominant 1990s position.
- SMP scalability as a critical differentiator (✓): This proved accurate; parallel processing capabilities became essential for data warehousing and OLTP at scale.

**Inaccurate or partially wrong predictions:**
- Informix as a "strong long-term player" (✗): The 1997 accounting fraud under CEO Phillip White, which was apparently already developing when the study was published, led to Informix's collapse as an independent entity. The database unit was sold to IBM in 2001 for $1 billion — a fraction of Informix's peak valuation.
- Sybase's long-term viability as the key risk for 4.9 users (partially wrong): While Sybase did decline, it survived as an independent company far longer than Informix, ultimately being acquired (not liquidated) by SAP for $5.8 billion in 2010. Ironically, Informix — the recommended alternative — failed as an independent vendor first.
- The context of sponsor bias: The study was sponsored by Informix, making it advocacy as much as analysis. Aberdeen's framing consistently favored Informix while downplaying Informix's own risks (the fraud was already in progress in 1997).

**Sources:**
- Informix accounting fraud: https://www.sfgate.com/business/article/Ex-CEO-pleads-guilty-Informix-chief-charged-2508810.php
- IBM acquires Informix: https://www.washingtontechnology.com/2001/04/ibm-buys-informix-software-for-1-billion/350528/
- SAP acquires Sybase: https://www.sap.com/investors/en/financial-news/ad-hoc-news/2010/05/934992.html
- Sybase market share decline: https://www.informationweek.com/software-services/sybase-strives-for-relevance
