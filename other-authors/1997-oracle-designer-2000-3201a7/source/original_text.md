# Oracle Designer/2000

> Archived from: https://web.archive.org/web/19970604113039/http://www.aberdeen.com:80/secure/profiles/1997/oracle2/body.htm
> Original publication date: 1997-06-04
> Author: Aberdeen Group

---

## Original Document Text

Oracle Corporation
500 Oracle Parkway
Redwood Shores, Calif. 94065
(415) 506-7000

## Oracle Designer/2000

### Executive Summary

Aberdeen finds that during the last two years Client-server Application Development Environments (CADEs) have replaced the strict methodology-heavy upper-CASE design tool as the primary focus of efforts to scale and manage application development at many IS shops. However, these shops are not willing to discard their CASE tools — instead, they seek to leverage past CASE efforts using the rapidly advancing technology of the CADE. Thus they seek highly-scalable "second generation" CADEs plus well-integrated design tools focused on large-scale-database applications. This has now been extended to the Internet as IS also seeks to deliver data-intensive applications over the Web.

Oracle's Designer/2000 application modeling and code generation tool is today's premier example of a data-focused design toolset with long experience in large-scale application-design efforts and close integration with Oracle's second-generation Developer/2000 CADE. Designer/2000 itself includes such CADE-technology features as a GUI-based Visual Programming Environment (VPE), application-partitioning support, business-modeling tools, and support for generating Internet applications.

Designer/2000 is especially effective for modeling complex application processes, for creating reliable data-intensive solutions from these models, and for assembling applications from reusable components. Users can invoke Designer/2000 either standalone or together with Developer/2000 — an identical look-and-feel, a common repository, and the ability to pass models forward and applications backward give the Designer/2000-Developer/2000 combination the appearance of a completely unified development and design environment. Designer/2000 can generate modular code for deployment on both client and server and create templates used to enforce enterprise user-interface standards for consistent and reliable development. Other notable features include full internationalization support, and Microsoft Visual Basic extensions and OCX support.

IS buyers should consider Designer/2000 particularly for design and development of readily maintainable departmental and enterprise client-server applications. Designer/2000 can also be effectively deployed at the workgroup level for building scalable applications and promoting team development, especially when used with Oracle Power Objects or Visual Basic. Aberdeen recommends that IS not only place Designer/2000 on their short lists for traditional CASE situations, but also consider it for scaling present and oncoming client-server and Internet applications.

### Market Position

Designer/2000 brings the tried-and-true Oracle CASE product into the client-server technology area by adding CADE features such as a VPE. Designer/2000 is positioned as Oracle's key product for the design and modeling of complex, open, enterprise-scale distributed production systems, enabling Oracle users to implement quality solutions more rapidly and cost-effectively.

Designer/2000 generates code for the Developer/2000, Oracle Power Objects, and Microsoft Visual Basic development toolsets, plus C++ and Web applications. The Designer/2000 front-end runs on Windows 95, Windows 3.x, Windows NT, and OS/2. The Designer/2000 server runs on Unix and all other major server platforms.

Designer/2000 has a strong presence in Oracle's extensive RDBMS installed base. Oracle estimates that Designer/2000 is bundled up with 60% of all of today's fast-growing sales of Oracle's Developer/2000 CADE.

### Network Computing Architecture

Designer/2000 and Developer/2000 are a strategic partnership in Oracle's Network Computing Architecture (NCA). In order to implement NCA, IS requires a scalable and flexible client-server application design and development environment (CADE) for building data-intensive, mission-critical applications and for re-designing existing applications to fit the NCA mold.

Oracle's NCA takes a component approach to merging existing Oracle products that support client-server, the Internet, and distributed objects with new features through the use of "cartridges". Client, application server, and database server cartridges, along with services, increase programmer productivity by embedding much of the specific low-level details of programming for multitier client-server, Internet, and distributed object environments in infrastructure code.

NCA lets developers partition their application between these cartridges for highly scalable performance, rapid and low-cost software installation, and flexibility including new application components and new software technology. Application design increases in importance as NCA-based applications are distributed (e.g., over the Internet) since components and dependencies on other software modules become more complex. The close integration and reverse engineering capabilities of Designer/2000 with Developer/2000, offers IS a chance to both leverage existing technology and combine it with new design/development for additional capabilities that otherwise would have been written from scratch.

### Technology Overview

Designer/2000 allows developers to create business models, often by icon drag-and-drop, using metadata either derived from the Oracle7 RDBMS data dictionary or created within Designer/2000. Developers can then use these models to generate application components and applications.

The foundation of the Designer/2000 environment is a repository that stores database schemas, interface templates, and application components. The repository allows Designer/2000-generated models and code to be shared with the Oracle Developer/2000, Oracle Power Objects, and Visual Basic toolsets. Repository tools add team-programming capabilities such as version control.

Several features of Designer/2000 particularly stand out from the normal run of CASE tools. These include not only close integration with Developer/2000 and extensive second-generation CADE technology features such as application partitioning but also internationalization support and the ability to extend Microsoft's Visual Basic development toolset. Designer/2000 offers robust international languages support, where one code base can be used to generate an application in any of the supported languages, including Chinese, Korean, Thai, and Japanese. Designer/2000's design prowess also gives Visual Basic developers the team-development, high-level design, and application-modeling features that Visual Basic currently lacks.

For Internet development, Designer/2000 includes the WebServer generator that enables rapid development and deployment of transactional Intranet and Internet applications and allows users to migrate present Oracle application to the 'net with no additional programming. Developers can now migrate existing Developer/2000 applications to the Web and create new data-intensive Web application designs that are built and deployed by Developer/2000 and the Developer/2000 Web Cartridge.

Designer/2000 Release 1.3, released in July 1996, includes a Visual Basic 4.0 Generator for creating Visual Basic programs accessing Oracle's RDBMS, a C++ Object Layer Generator for Oracle-RDBMS object storage and retrieval, a Developer/2000 Graphics Generator, and a MS-Help generator for attaching sophisticated help systems to applications.

Designer/2000 is comprised of five major components:

- **Process Modeller**: provides a high level graphical view of an organization's business practices with support for business process reengineering and integration with systems modeling tools;
- **Systems Modeller**: delivers diagramming and modeling tools for creating entity-relationship models, function hierarchies, and dataflow diagrams that can act as blueprints for development teams;
- **Systems Designer**: tools that take the output from Systems Modeller, generate a database schema, and create model definitions for application-interface elements;
- **Systems Generators**: produce code for both client and server based on repository definitions and GUI styleguide preferences; and
- **Model Management**: stores models in the repository for reuse.

Aberdeen research shows that to choose an effective modeling and design tool, IS management often will assess three main areas:

**1. Design Functionality**, including design-tool scalability, flexibility, support for methodologies, data-driven/code-driven/GUI-driven design support, waterfall/whirlpool and other process support;

**2. CADE Technology**, including VPE/GUI support, business modeling and application partitioning tools, integrated repository, business-process reengineering capabilities; and

**3. CADE and RDBMS Integration**, including integration with data dictionaries, forward application generation and reverse engineering capabilities, and application-management information flow from design through implementation.

#### Design Functionality

**Design-tool Scalability.** Designer/2000 provides application scalability by allowing developers to generate SQL code for the highly-scalable Oracle7 RDBMS. The repository supports scaling the number of developers for complex applications by serving as a storage mechanism for code reuse, GUI templates, database schemas, application models, and various other application components that can be shared.

**Flexibility.** Designer/2000 allows the developer to incorporate multimedia, such as sound, video, and animation, into process flow models. Developers can import and export entity, attribute, domain, relationship and process model information via Oracle Exchange to other popular repository frameworks to protect IS investment in existing tools or to effect further changes. Support for Microsoft's OLE 2.0 also provides a link between Designer/2000 and OLE-compliant applications, allowing third-party products to be integrated with Designer/2000 applications.

**Methodology Support.** Designer/2000 supports model-driven development based on a wide variety of supported models and diagrams.

**Design Support.** Designer/2000 supports the creation of logical and physical database structures though modeling diagrams. Additional diagrammers support the definition of data access requirements, creation of data flow models, and the construction of functional hierarchies.

**Business-process support.** Designer/2000's process and data modeling allows users to create models of business processes. These combined with Designer/2000's application-partitioning capabilities can enable developers to map parts of a model to locations in a distributed network to improve performance or automate — and hence cut the costs of — software deployment.

#### CADE-technology support

**VPE/GUI Support.** A rich array of graphical tools and support for multimedia extensions within Designer/2000 offers developers a far richer modeling environment than traditional CASE tools. Cue Cards, which walk developers through the process of creating an application model from repository information, significantly reduce training efforts and lower the learning curve associated with robust design efforts.

**Business Modeling.** Designer/2000's business modeling tools and repository allow developers to encapsulate business processes as objects and then bundle and deploy them as distributed applications. The repository also encourages reuse of objects that represent common business functions.

**Application Partitioning.** Designer/2000 automatically puts created forms, reports, database-access information, server logic and applications logic into modules that developers can then drag-and-drop to nodes on the user's network. This automation of the software deployment process results in greater flexibility of deployment and higher performance by giving the developer increased control over load balancing between client and servers as well as between application servers.

**Integrated Repository and Business-Process Reengineering.** The Designer/2000 repository supports storage of reports, database elements, forms, business rules, and application logic that can be easily passed into Developer/2000 for execution. Likewise, Developer/2000 processes can be reverse-engineered, i.e., converted or reconverted into models for storage in the repository.

**Internet/Intranet application support.** Designer/2000 allows developers to generate Developer/2000 applications that can then be deployed across the Internet or Intranet, providing users with access through a Java client. Designer/2000 and Developer/2000 offers developers drag-and-drop Web development and deployment without requiring the need for laborious coding, learning Java, or rewriting applications in an entirely new environment.

As an Oracle NCA application server cartridge, the Developer/2000 Web Cartridge is the mechanism that enables generic Java clients to connect and communicate with the database. The cartridge approach to Web deployment of applications reduces network bandwidth strain, enhances performance, lessens maintenance, administration costs, and provides the benefits of a thin Java-based client without developers having to learn Java.

#### CADE and DBMS Integration

**Integration.** Designer/2000 can generate basic Oracle7 data-dictionary database schemas for further development by Oracle7 database administrators. Likewise, the Oracle Data Dictionary can enforce data integrity for Designer/2000-generated applications. Oracle provides an open API that can be used to integrate third-party and custom application development tools with Designer/2000.

**Forward Application Generation.** Designer/2000 can generate application code for use by Developer/2000 as well as server-side data for the application. Designer/2000 also allows developers to create a physical data model from the logical data model, and create and modify table information within the logical model.

**Reverse Engineering.** Programmers can take code developed using Developer/2000 and reverse-engineer it into Designer/2000 models. By iteratively combining this with forward application generation, developers can generate key parts of applications within Designer/2000 at a higher level, and therefore more rapidly.

### Competition

Oracle competes primarily with the client-server development products of other RDBMS suppliers, especially Informix and Sybase as well as Microsoft at the low end. None of these offers its own design tool, and therefore Oracle can differentiate itself by close integration with Developer/2000, ability to generate Visual Basic code, and its flexible methodology. Moreover, Designer/2000 has the largest RDBMS and design-toolset installed base of any of these.

Combined with Developer/2000, Designer/2000 also competes with high-end development tools with added support for application partitioning such as Seer/HPS, Forte, and PowerBuilder with S-Designor. Versus these, Designer/2000 differentiates itself through its ability to combine business-process modeling with application partitioning for more flexible deployment, and generation of complete application without writing code ("codeless programming").

Oracle offers a unique proposition against newly emerging Internet tools competitors by the combination of a design and application development environment. Designer/2000 and Developer/2000 have a strong track record in building applications and the scalability, open flexibility, programmer-productivity features, software-lifecycle support, and second-generation technology, such as application partitioning and business modeling, that most if not all new suppliers cannot yet match.

Object-oriented toolset vendors are rapidly entering the Internet arena due to a synergy between distributed objects and the stateless thin-client configuration of the Web. However, these toolsets tend to lack the design, database schema generation, application partitioning and data-intensive application support that the Designer/2000 and Developer/2000 combo can offer.

### Conclusions

Aberdeen believes that Oracle's Designer/2000 will greatly benefit users looking to transition from traditional CASE to new second-generation CADE technology, such as business modeling and application partitioning, yet still leverage work from legacy CASE environments. Likewise, departmental Visual Basic users can extend and scale their toolsets through Designer/2000's team development, code generation, and client-server scalability features.

IS should also note Designer/2000's effectiveness when combined with Developer/2000. Together, the two aid developers especially in creating enterprise transaction-processing applications, applications where portability and interoperability is a primary concern, and applications bridging multiple client platforms.

The two tools offer a design-to-implementation environment for application creation from one vendor, including a deployment-ready RDBMS and production-level connectivity technology.

Designer/2000's well known strengths as an enterprise application design and generation environment along with its tight integration with Developer/2000 will make the combined package very attractive to IS buyers who are looking now to deploy Intranet applications, Internet-based electronic supply chains, and data-intensive Internet applications and so must choose an across-all-Internet-development-tasks toolset.

Aberdeen suggests that the winners in the Internet-development race will choose long-term toolsets, such as the Designer/2000, Developer/2000, and the Developer/2000 Web Cartridge trio, that can meet current Internet challenges as well as overall development requirements.

Oracle has established itself as a major force in the database market and has, with the release of Designer/2000, used its strength to deliver a superior quality design tool. Designer/2000's powerful and intuitive GUI business modeling capabilities combined with its modular application design and code generation facilities and business reengineering features are a major differentiator that Aberdeen predicts will boost an organization's bottom line.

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
| study_id | 1997-oracle-designer-2000-3201a7 |
| title | Oracle Designer/2000 |
| author | Aberdeen Group |
| date | 1997-06-04 |
| type | market-study |
| subject_domain | application-development |
| methodology | industry-analysis, competitive-profiling, expert-opinion |
| source_file | 1997 Oracle Designer_2000 pr.pdf |
| license | CC-BY-4.0 |

### Abstract

This 1997 Aberdeen Group profile evaluates Oracle Designer/2000, Oracle's flagship CASE and application modeling tool. Aberdeen finds that the market has shifted from upper-CASE methodology tools toward second-generation CADEs, and positions Designer/2000 as the leading data-focused design toolset due to its deep integration with Developer/2000, Internet generation capabilities, and multi-target code generation.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Aberdeen's assessment of the CASE-to-CADE transition was a pivotal market signal in 1997; this study defined the evaluation framework that IS shops used to select design toolsets during the client-server and early web era. |
| **Relevance** | low | Oracle Designer/2000 reached end of life in April 2018; the client-server application development paradigm it represented has been entirely superseded by web frameworks, cloud-native development, and low-code platforms. |
| **Prescience** | medium | Aberdeen predicted Designer/2000 would help Oracle dominate Internet development tooling—this proved incorrect as Java/J2EE, open source frameworks, and later web frameworks displaced Oracle's proprietary toolchain by the mid-2000s. |

### Prescience Detail

**Prediction 1:** internet-development-dominance
- **Claimed:** Designer/2000 + Developer/2000 + Web Cartridge will be the winning long-term Internet development toolset
- **Year:** 1997
- **Confidence at time:** medium

**Actual Outcome 1:** internet-development-dominance
- **Result:** Oracle Designer/2000 and Developer/2000 failed to become dominant Internet development tools; Java/J2EE, open source frameworks (Struts, Spring), and later .NET and JavaScript frameworks displaced Oracle's proprietary toolchain; Oracle Designer reached end of life 2018
- **Confidence:** verified
- **Notes:** Prediction proved incorrect; Oracle never achieved significant web development market share outside its Oracle Forms installed base

### Entities Referenced (7)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Oracle Corporation | company | active | — |
| Aberdeen Group | firm | acquired | Aberdeen (Harte-Hanks) -> HFS Research |
| Microsoft Corporation | company | active | — |
| Informix Corporation | company | acquired | Informix -> IBM |
| Sybase Inc. | company | acquired | Sybase -> SAP |
| Powersoft Corporation | company | acquired | Powersoft -> Sybase |
| Forte Software | company | acquired | Forte -> Sun Microsystems |

### Technologies Referenced (8)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| Oracle Designer/2000 | application | Oracle | mature | obsolete |
| Oracle Developer/2000 | application | Oracle | mature | obsolete |
| Oracle7 Database | platform | Oracle | mature | obsolete |
| Oracle NCA | framework | Oracle | emerging | obsolete |
| Visual Basic | language | Microsoft | mature | legacy-supported |
| PowerBuilder | application | Powersoft/Sybase | mature | legacy-supported |
| Java | language | Sun Microsystems | emerging | active |
| Windows NT | platform | Microsoft | mature | obsolete |

### Observation Summary

- Total observations: 18
- By type: market-data (1), technology-assessment (4), strategy-classification (1), framework-factor (3), competitive-profiling (3), viability-prediction (1), actual-outcome (1), expert-opinion (1), document-review (1), industry-analysis (2)
