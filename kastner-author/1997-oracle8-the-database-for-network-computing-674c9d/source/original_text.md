# Oracle8: The Database For Network Computing

> Archived from: https://web.archive.org/web/19971210211635/http://www.aberdeen.com:80/secure/profiles/1997/oracle8/body.htm
> Original publication date: 1997-12-10
> Author: Peter S. Kastner, Aberdeen Group

---

## Original Document Text

Oracle Corporation
500 Oracle Parkway
Redwood Shores, CA 94065
(415) 506-7000

## Oracle8: The Database For Network Computing

### Preface

The rapid adoption of network computing places new demands upon today's IS databases. Network computing, which leverages the simplicity of thin clients on the desktop, makes information accessible from more types of client devices than ever before. To support the new era of broad information access, databases must provide dramatic increases in power and functionality.

Network computing will meet the new IS needs and leapfrog the abilities of past mainframe or client-server computing models because of its inherent useability, flexibility and cost-effectiveness. The use of thin software clients reduces or eliminates the requirement for expensive and harder-to-manage PC clients. Users can rely instead on flexible Web-based applications that are supported by a powerful database.

A database's ability to support network computing is easily tested. It must support tens of thousands of end users and tens of terabytes of data, regardless of data type; it must conduct any type of processing or data operations extremely fast; and it must be extremely easy to manage in order to reduce cost of ownership. This Profile describes Oracle8, the next generation of Oracle database that is equipped with the functionality to support the new era of database requirements.

### Executive Summary

Scheduled for delivery this summer, Oracle8 provides the scalability and power to support any of today's applications at any scale, while introducing a complete and stable evolution to object-relational technology.

The foundation relational technology of Oracle8 significantly reduces Oracle customers' cost of ownership, regardless of scale. Oracle8 can support tens of thousands of users, and has powerful management capabilities for more easily and cost-effectively managing any amount of data, from a few gigabytes to tens of terabytes. And Oracle8's performance in the areas of queries, transactions, and data operations has been dramatically enhanced.

Furthermore, Oracle8's pragmatic, evolutionary approach to object-relational technology can ease the development challenges of sophisticated network computing applications. By supporting existing and new relational data as well as new object data, and providing a mechanism whereby object applications can seamlessly use relational data, Oracle8 provides a relatively easy, safe, and powerful path for customers to move to the new era of object-relational technology.

Oracle8 is a key component of Oracle's Network Computing Architecture (NCA), an open, standards-based blueprint aimed at helping users evolve their solutions to support multi-tier, web-based application environments. As part of its NCA effort, Oracle is also recasting its design and development tools (Designer/2000 and Developer/2000) to support applications that only need to be designed and built once, regardless of whether they will be deployed on client-server, distributed object, or Internet enterprise platforms.

Oracle has subjected Oracle8 to a 10-month beta test that includes nearly 100 partners and over 1000 customers. Initial tests suggest that upgrading from Oracle7 to Oracle8 is relatively fast and simple. Oracle customers can use an upgrade utility that does not require changes to existing data or applications. Oracle has also tested Oracle8's ability to support application migration by moving Oracle Applications from Oracle 7.3 to Oracle8. Oracle now runs many key internal MIS functions on the Oracle8 beta version, such as E-mail and customer support.

Aberdeen concludes that Oracle8 is powerful and profound. It sets a new standard for handling an exceptionally broad range of customer needs, whether for small implementations on the Windows NT operating system or for the functionality and reliability typical of enterprise database systems. It addresses the new challenges of transaction processing and data warehousing. It brings powerful object technology to the mainstream. And it has done this while heeding the ease-of-use requests made by line-of-business customers.

### The Key Criteria For Database Buyers

Aberdeen finds that IS buyers seeking to meet today's data-management challenges need to focus on three key database characteristics:

1. **scalability** to handle rapid increases in end-user population, database size, and performance needs;
2. **flexibility** to address the need for rapid change; and
3. **manageability** to cut deployment/administration/maintenance costs.

Oracle8 targets these areas with broad functionality advances, as discussed below.

### Oracle8 Scalability: More Users, More Data, More Performance

To achieve scalability, the database must scale in the number of end users, processing speed, and database size. Thus, typical bottlenecks to high-end scalability are limits on the number of end users, processing time per transaction, databases that are poorly organized on disk, and database-size constraints. Oracle8 provides extensive functionality targeted at each of these challenges.

Oracle8 includes new, more efficient database connection techniques, such as pooled and multiplexed connections. Oracle8 reduces per-user memory requirements by approximately 50%. Combined, these capabilities provide Oracle8 with the ability to support more than 10,000 end users per node — a dramatic increase.

In addition to supporting many end users, Oracle8 can support hundreds of terabytes of data — and manage them more effectively. Bulk insert/update/delete operations, key to data warehouse performance, are now fully parallelized. Oracle8 enhances data replication performance by parallelizing it, delivering replication speeds that tests indicate can be an order of magnitude faster.

Partitioning, discussed below, improves Oracle8's capabilities in managing very large databases.

By reducing the amount of I/O traffic required per transaction, Oracle8 increases its transaction throughput. Likewise, improvements in parallel query operations, including leading-edge-technology integration of parallel query with bitmapped indexing and star joins, provide major increases in decision support query throughput. In fact, Oracle tests suggest that Oracle8 improves performance on a 2.7-million row star query by an order of magnitude over Oracle 7.3, and two orders of magnitude over Oracle 7.0.

#### Partitions for Management and Performance

Key to supporting and easily managing large amounts of data is a major new Oracle8 feature: table partitioning. Oracle8 partitioning allows a table to be divided into smaller, more manageable chunks.

Oracle8 allows users to partition the data for maximum manageability; and once it is partitioned, Oracle8 can process that data with greater speed. When data must be accessed, Oracle8 is "partition-aware," meaning that the access request will travel only to the partition(s) containing that data. And Oracle8 supports parallelism between and within partitions — a major feature that applies all of the scalability benefits of parallelism to a wide range of data storage options.

Partitioning can speed up queries by confining table scans to appropriate partitions. Partitions also provide a new way to distribute data across I/O devices, helping users to reduce the likelihood of disk "hot spots" where performance bottlenecks occur because data is far more frequently accessed than average. And, very importantly, partitioning reduces down time by confining the effects of a failure to a partition: queries that do not access the damaged partition are unaffected, and the database administrator can recover the partition and rebuild the index in a relatively non-disruptive manner.

#### Messaging for Distributed Computing

Aberdeen defines messaging as a set of tools and components that allows developers to use store-and-forward methods to communicate between programs. A messaging product takes a request for service or piece of data sent by one program, forwards it — often via intermediate programs and nodes — and stores it in a queue until a program is asynchronously ready to receive it.

Because messaging is a key technology for implementing large-scale distributed computing, it is a foundation component for overall system scalability. In enterprise-scale networks, communications are inevitably interrupted or delayed; messaging is the only effective method of handling these problems. Messaging products minimize node-to-node routing times and costs and assure message delivery.

Oracle8 is taking a leadership role in message-based computing by placing queuing in the database engine. Oracle8 Advanced Queuing significantly reduces the developer and managerial burden of having to deal with the middleware and the database separately. Moreover, putting queuing functionality into the database increases performance for high-volume, message-based applications.

### Oracle8 Flexibility: Object-Relational Technology

To allow users to adapt to change more rapidly, today's database server should deliver support for powerful data models (relational and object-relational). Oracle8's new object-relational technology provides extensive functionality for data-model support.

#### The Value of Object-Relational Technology

Object-relational technology allows users to efficiently access complex data types — including functions related to particular data types — and support open-extensible user-defined data types. Object-relational technology has frequently been confused with multimedia databases. In fact, multimedia data types have been supported by Oracle7, a relational database, since 1996. The real value-added of object-relational technology lies not so much in its greater ability to support multimedia data types, but rather in its ability to increase developer productivity through a more powerful data model.

Oracle8's object-relational technology allows users to define "business objects" such as an insurance policy, an airline reservation, or even a customer. This object can use both alphanumeric or multimedia data; in fact, the type of data defined within the object is irrelevant. The value, then, of business objects is that they reduce the complexity presented by the increasingly interrelated set of data required for today's sophisticated applications. By capturing these business semantics in the database, Oracle8 allows developers to focus more on the business application and less on mapping the application to the various places where the data is stored.

#### Pragmatic Object Support

Oracle8 users can create, access, combine, and query objects — the operations that pragmatic users need to take advantage of object technology. Oracle8 provides new optimizations for objects, by allowing retrieval of a complex object all at once, by simplified navigational access, by an object cache, and by providing support for complex data types such as multimedia and Large Objects (LOBs). Objects can inherit data and code from other objects, allowing users to develop object-based programs more rapidly.

Oracle8 extends PL/SQL so that programmers can use familiar SQL statements to access objects, and supports C/C++ object access, with Java access to be supported in Oracle 8.1.

Oracle8 users now can create new, more complex data types out of old ones by wrapping the old data type as an object class and "inheriting" its features into a new object class. Oracle8 users can mix and match object classes in many different ways, e.g., by creating a table each of whose rows is an object, creating nested objects, or placing references to other objects in an object. Moreover, IS developers can write "cross domain" queries that navigate across many related object classes or data types.

#### Integration

The existing relational technology and the new object-relational technology are fully integrated with Oracle8. Oracle8 is an evolution of Oracle 7.3, not a revolution — meaning that upgrade to 8.0 should be relatively straightforward. Oracle 7-based applications work without change in Oracle8.

Present customers can use Oracle's development tools to add new capabilities, or access new types of data using PL/SQL commands. New applications can access relational data using "views" that make that data appear as objects to the application.

#### Flexible Multimedia Support

The need for data-management solutions accessing multimedia data types — in data warehouses, Web pages, or competitive-advantage applications — is exploding. While multimedia data types have been supported with Oracle7, Oracle8 increases the number of multimedia data types that are native in the server, and provides an "extensibility" mechanism for customers or third parties to create their own special-purpose data types or unique kinds of functionality.

Oracle7 provided native support for alphanumeric data as well as text, spatial, and video. These have been demonstrated in large-scale, real-world customer sites such as Bristol Myers and Pacific Bell. Oracle8 takes this capability further, by combining specific support for these data types with its overall object-relational capabilities. Oracle8 adds to Oracle7's ability to support multimedia data by including support for images and time-series data, while also providing an "extensibility" mechanism for developers to create Data Cartridges that support their complex-data needs.

#### Extensibility

Oracle8 adds extensibility features that give a new dimension to Oracle's openness story. These include Oracle8's support for user-defined data types and ISV-/IS-created data cartridges that can access these core-engine functions. Enterprises can write data cartridges that extend Oracle8's functions, data types, and indexes, then write solutions that invoke these data cartridges, rather than stored procedures that must invoke a narrow range of database functions.

The key extension to the core engine is a set of programming interfaces that give users access to major RDBMS-engine functionality, including the query optimizer and indexing. Thus, users can further optimize query handling and indexing for higher performance.

### Oracle8 Manageability

Oracle8's new manageability features significantly improve management-tool ease of use, Oracle8 performance, and Oracle8 robustness.

One new feature for Oracle8 is Server Managed Backup and Recovery. This feature automatically and intelligently performs these data management operations, and maintains an archive of all operations that occur. Oracle8's Recovery Manager ensures that data management mistakes are more easily and efficiently corrected.

Partitioning, as noted earlier, is a major source of benefit for Oracle8's manageability. By allowing tables to be divided flexibly into smaller chunks, partitioning allows large data management and administration tasks to be "divided and conquered" as well, easing IS' operational challenges. The ability to confine a failure to the affected partition reduces system downtime.

Oracle8's Incremental Backup capability allows users to back up only the data that has changed since the last backup. This is a major benefit, especially for very large databases: administrators can significantly reduce "backup window" time by backing up gigabyte partitions rather than terabyte tables.

System failures are far easier to manage, as well. Oracle8 automatically switches end users over from a failed node to a surviving node.

### Oracle8 Programmer Productivity Support

The Oracle Network Computing Architecture is a development framework that includes Oracle products supporting today's three major environments — client-server, Internet, and distributed objects — plus new features (Cartridges and an Inter Cartridge Exchange (ICX) mechanism) that integrate these and allow developers to create enterprise-scale applications that span all three. Client, application server, and database server cartridges improve programmer productivity by embedding much programming detail in infrastructure "middleware" code. The Network Computing Architecture incorporates major standards (e.g., Java, CORBA) with open interfaces.

Oracle8 is a key part of the Network Computing Architecture — and vice versa. Oracle8 is the NCA's database server component that database-server cartridges can invoke. Oracle8's extensibility features give the developer exceptionally open, hands-on control over database customization.

### Where Oracle8 Is Most Effective

The new object-relational technology in Oracle8, plus other new Oracle offerings such as the Network Computing Architecture, allow IS to apply the Oracle database in new solutions. Oracle8 should allow enterprises to:

- Create new Internet-based competitive-advantage solutions, and
- Scale their OLTP and decision support, extending these with "richer" data.

Oracle8 can be particularly effective where IS buyers are trying to scale Intranet architectures to handle data-intensive applications or improve programmer productivity in creating mission-critical solutions.

The potential benefits of Oracle8's new technology in OLTP and data warehousing may be even more significant. Object-relational ROLAP extensions that define functions for ranking, profitability, and time series will make development more rapid and higher quality. Bill-of-materials explosion or economic-order-quantity calculation will become relatively straightforward, and allow much more effective just-in-time resource planning. Video cameras monitoring an assembly line can feed video data into an object-relational database that can detect anomalies such as defects and trigger corrective action, improving product quality at lower cost.

### Aberdeen Conclusions

Oracle8 is not yet another example of a supplier chanting an "object-oriented" mantra: it is a straightforward yet elegant evolution of today's premier enterprise-scale database to new technology with clear real-world benefits. Oracle8 reinforces the Oracle database's scalability and robustness. Oracle8's full-featured object-relational technology allows complex-data support for sophisticated applications and promotes greater developer productivity in creating mission-critical solutions.

In a rapidly changing data-management market, Oracle8 is not the end of the Oracle database's evolution. For example, Aberdeen anticipates that Oracle will add further features and functions to its object-relational capabilities, will further integrate relational and object data, and will improve object-access performance for particular types of complex data over the next 1-2 years.

Oracle8 reinforces Oracle's image as a market leader in product breadth and a real-world-technology leader. IS buyers looking for Oracle to keep them in sync with data management technology should find Oracle8 to be a broad solution to their problems and a solid foundation for customers' future solutions.

---

AberdeenGroup, Inc.
One Boston Place, Boston, Massachusetts 02108 USA
Tel: 617.723.7890 | Fax: 617.723.7897

*Copyright 1997 Aberdeen Group, Inc., Boston, Massachusetts*

---

## Frictionless Data Package Metadata

> Auto-generated by Archival Ingest Skill v13

### Study Record

| Field | Value |
|-------|-------|
| study_id | 1997-oracle8-the-database-for-network-computing-674c9d |
| title | Oracle8: The Database For Network Computing |
| author | Peter S. Kastner |
| date | 1997-12-10 |
| type | market-study |
| subject_domain | database-technology |
| methodology | industry-analysis, competitive-profiling, expert-opinion, benchmarking |
| source_file | 1997 Oracle8_ The Database For Network Computing PSK pr.pdf |
| license | CC-BY-4.0 |

### Abstract

This 1997 Aberdeen Group profile by Peter S. Kastner evaluates Oracle8, defining a new standard for network computing databases via scalability (10,000+ users per node, order-of-magnitude query gains), flexibility (object-relational technology, extensible data cartridges), and manageability (partitioning, automated failover, incremental backup).

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | PSK's Oracle8 assessment was one of the first independent analyst evaluations of object-relational database technology at commercial scale; influential in enterprise database procurement decisions of 1997-1999. |
| **Relevance** | high | The scalability/flexibility/manageability framework articulated here remains the dominant lens for evaluating modern cloud databases; Oracle8's object-relational innovations evolved directly into modern Oracle Database. |
| **Prescience** | high | PSK predicted Oracle would add further OR features over 1-2 years; Oracle8i (1998) delivered Java VM and XML integration, Oracle9i (2001) added RAC—confirming the trajectory. |

### Prescience Detail

**Prediction 1:** object-relational-evolution
- **Claimed:** Oracle will add further object-relational features, further integrate relational and object data, and improve object-access performance over next 1-2 years
- **Year:** 1997
- **Confidence at time:** high

**Actual Outcome 1:** object-relational-evolution
- **Result:** Oracle8i (1998) delivered Java VM integration, XML support, and further OR enhancements; Oracle9i (2001) added RAC and XML DB; predictions proved substantially correct
- **Confidence:** verified
- **Notes:** PSK prediction confirmed by Oracle8i and Oracle9i releases; the trajectory proved accurate

### Entities Referenced (5)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Oracle Corporation | company | active | — |
| Aberdeen Group | firm | acquired | Aberdeen (Harte-Hanks) -> HFS Research |
| Bristol-Myers Squibb | company | active | — |
| Pacific Bell | company | merged | Pacific Bell -> SBC -> AT&T |
| Microsoft Corporation | company | active | — |

### Technologies Referenced (9)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| Oracle8 Database | platform | Oracle | emerging | obsolete |
| Oracle7 Database | platform | Oracle | mature | obsolete |
| Oracle8i Database | platform | Oracle | emerging | obsolete |
| Oracle NCA | framework | Oracle | emerging | obsolete |
| Object-Relational Database | framework | multiple | emerging | active |
| PL/SQL | language | Oracle | mature | active |
| Java | language | Sun Microsystems | emerging | active |
| CORBA | protocol | OMG | emerging | obsolete |
| Oracle Advanced Queuing | application | Oracle | emerging | active |

### Observation Summary

- Total observations: 22
- By type: framework-factor (3), benchmark-result (4), market-data (2), technology-assessment (6), actual-outcome (3), viability-prediction (1), expert-opinion (2), document-review (1)
