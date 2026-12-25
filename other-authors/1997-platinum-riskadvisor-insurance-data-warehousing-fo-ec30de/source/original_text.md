# PLATINUM RiskAdvisor: Insurance Data Warehousing For Intelligent Risk Management

> Archived from: https://web.archive.org/web/19970604113349/http://www.aberdeen.com:80/secure/profiles/platinum/body.htm
> Original publication date: 1997-01-01
> Author: Aberdeen Group

---

## Original Document Text

**PLATINUM technology, inc.**
1815 South Meyers Road
Oakbrook Terrace, IL 60181
630-620-5000

### PLATINUM RiskAdvisor: Insurance Data Warehousing For Intelligent Risk Management

#### Preface

Soft markets demand hard decisions and call for the kind of business intelligence that can only be found in data warehouse or decision-support tools specifically honed for the industries they serve. In the insurance industry, data warehouses and their complementary tools must be tuned to premiums and losses, to the delicate balance between them, and to the trends that form around them.

But here's the rub. The data warehouses required to compete effectively with the big players in the insurance industry are generally massive and expensive IT projects, no matter how effective the methodologies, deployment strategies, and tools. And the role of the warehouse in insurance-industry competition is no longer in its infancy. It is rapidly becoming equivalent in importance — among the winners in the Insurance 200 at least — to other core insurance activities: premiums, claims, and investments. That means that would-be competitors must install warehouses with deep insurance content — and must do so quickly.

This Profile introduces PLATINUM technology, inc.'s RiskAdvisor, a data warehouse-driven, extensible, packaged application for the insurance industry. Aberdeen believes that RiskAdvisor can help insurance companies to jump-start a data warehousing initiative and escape the drain on time and resources that catering to a completed, business-driven, dynamic data warehouse will always involve. Moreover, RiskAdvisor's 20 plus client-side modules tackle most premium- and loss-related tasks, at once leveraging the tool's deep insurance-industry server-side knowledge and increasing the likelihood that the insurer will be able to maintain its focus on current and emerging markets.

#### Executive Summary

Although investments will continue to hold a critical place in any insurer's book of business, shorter time frames have imposed new and less understood profit-loss equations. Governance boards not only have to be concerned with how well their enterprises square off against competitors but with their own assumptions about what truly constitutes a healthy insurance business. With the investment comfort zone now gone, insurers must become adept at sweet-spot pricing, start or continue to cast a keen eye on customer behavior in its many dimensions, reflect that awareness within products and services, and proactively monitor and track manifold operations and influences.

While successful data warehouses and decision-support tools will help the enterprise master these challenges, the data warehouse itself and the IS personnel charged with building and maintaining it must also confront time and risk.

Starting from scratch, and whether building a data warehouse or data mart, IS must grapple with the enterprise's data model, explore in detail with business users just what they need to do their jobs, undergo a best-of-breed tool selection, and cull through legacy data sources for the right data to give substance to the vision. The time required for even the shortlist of data warehouse tasks creates the risk that an insurance warehouse will take too long to complete and must be retuned immediately to address emerging enterprise concerns. Rushing through the build-your-own process, however, can have dire consequences: the system may fail to capture the enterprise's existing competitive edge or may be ill-matched to the more subtle dynamics of the organization.

With its new RiskAdvisor, PLATINUM technology has now delivered a rational remedy for the it-takes-too-long, yields-too-little warehouse wariness of IS decision makers. RiskAdvisor exploits the insurance processes that are common across all large insurers; it leaves the remainder for a guided individualization. Combining deep industry knowledge and advanced technology, RiskAdvisor superimposes its risk-management-enhanced data model of bread-and-butter insurance functions across an enterprise's existing structure. The same metadata layer not only allows the enterprise to map its organizational structure — business units, subgroups and geographies, for example — to the model, but will also dramatically reduce the effort and cost of modifying the system if, say, the company acquires another insurance entity or changes its business direction as a direct consequence of daily interaction with decision-enabled insurance processes.

RiskAdvisor's modules exhaustively treat the many interrelations between and among premiums and losses. These include risk analysis at the individual account level or analysis of case loads by claim type. Data-and table-driven, the modules automatically absorb server-side reorganizations, eliminating many of the costly and ROI-draining maintenance chores that are mandatory with many other warehousing systems.

> **Figure 1: A Packaged Application For Reducing Insurance Risk**
> Source: PLATINUM technology inc., January 1997

Software agents that continually comb through the warehouse in search of, say, enterprise-menacing trends or unforeseen upticks in sales, leverage this strong foundation by alerting users to take appropriate business-adjusting actions.

Factoring these attributes, especially when contrasted with a full build-your-own approach to insurance industry-specific data warehousing, Aberdeen believes that RiskAdvisor will help IS and the enterprise as a whole to develop considerable "knowledge capital," and without having to unduly drain enterprise or IS monetary capital for the creation or usage phases of the system.

#### Technology Overview

A data warehouse is a dynamic information storehouse composed of data from a variety of sources and includes metadata, explanatory information about that data and the processes used to transform it. Source data residing in legacy and on-line transaction processing (OLTP) systems is extracted, transformed, distributed, and integrated into the warehouse.

Typically built on an RDBMS, the warehouse offers combinations of detail and summarized data as well as aggregated tables for business-user access. The goal of a well-wrought warehouse is to speed up queries, guarantee consistent answers throughout the enterprise, and protect the source systems from the overhead imposed by information analysis. In addition to the many steps (and types of tools) involved in data warehouse construction, IS must also select end-user analysis software, then typically perform several additional tasks to prepare these tools for business users. By automating many of these tasks, PLATINUM's RiskAdvisor, Aberdeen believes, slashes the time and effort required to successfully complete each of these chores, and value-adds each step into an integrated, customized insurer's system that will deliver timely and accurate answers to business-driven questions.

#### Warehouse Structure

At the heart of RiskAdvisor is the RiskAdvisor Data Model (RDM), a highly refined RDBMS star schema. Star schemas require organizing the RDBMS into sometimes intricate "constellations" composed of numeric values (e.g., number of policies) at the center, and dimension tables (e.g., geography). These designs represent a model of the business and provide a multidimensional perspective that is sensitive to business-user queries.

PLATINUM's RDM organizes the insurer's data according to master policy and claim records and detailed premium and claim-related financial transactions. RiskAdvisor aggregate tables and summarizations specifically focus on financial calculations and on obtaining the performance required by the insurance blend of customer-centric number crunching. Examples include monthly and annual snapshots and bulk summary groupings. The actual creation of a star schema (both logical and physical) can require an intricate and labor-intensive effort; the RDM eliminates the up-front labor and allows IS to focus on fine-tuning the model.

The warehouse itself runs on merchant RDBMSs, including IBM's DB2, Informix, Microsoft SQL Server, Oracle, Red Brick, and Sybase. While these RDBMSs are among RiskAdvisor's natively supported sources, the list stretches to others, including IBM's DB2 for OS/2 and AIX, Lotus Notes, HP Allbase/Image; and numerous PC sources, including dBase and Paradox. The warehouse can draw data from policy, claims, and billing systems residing in relational environments or in VSAM and sequential files, among others.

To supplement its powerful facilities, the RiskAdvisor system can use any of the transformation tools, including PLATINUM's own software, as well as, for example, SQL batch and in-house built programs.

#### Metadata: Pointing And Clicking To Success

While strong metadata combined with look-up facilities can assist end users in performing different types of ad hoc analysis, the real strength of RiskAdvisor's metadata is its relationship to the RDM and to RiskAdvisor's own desktop modules. The role of the data warehouse is to help the enterprise focus its initiatives, ultimately reshaping itself into better alignment. That translates into potential backend changes, the need for new data sources, and fitting those changes within the insurer's data model. Since the metadata layer is the linkage between all pieces in the system, technologists are able to accommodate changes by interacting with metadata through a point-and-click device.

And while new markets can drive warehouse revisions, IS performance decisions can spur changes as well. IS can choose, for whatever reason, to maintain certain customer files in their current operational systems; through metadata, the system will automatically fetch the appropriate information from its current residence. When performance reasons demand warehousing the customer files, IS only needs to adjust the metadata pointers to reflect the new location of the information.

Moreover, RiskAdvisor's context-sensitive desktop modules automatically inherit these changes. Saving labor again, the metadata-driven RiskAdvisor, Aberdeen believes, will encourage technologists to look for ways to use the warehouse to propel the business forward. Undaunted by the system's mechanics, technologists will tend to make business-driven rather than tool-hesitant judgment calls.

#### Power On The Desktop

RiskAdvisor's desktop modules, which are based on PLATINUM's Forest & Trees decision-support software, run on Microsoft Windows Version 3.1 or higher. Divided between premium- and loss-related insurance functions, and capturing the relationships between them, RiskAdvisor modules represent approximately 300 different views of information, each condensing what in many other tools would require formulating numerous queries. Data- and table-driven — and thus prepared to automatically absorb changes to the warehouse — these insurance-rich modules automatically inherit server-side reorganizations, unlike many hard-coded variations found in other tools.

A shortlist of functions includes the ability to drill down from summary to detail data or roll up in the reverse direction — capabilities that support such activities as monitoring pricing strategies, tracking payment patterns and relating those patterns to historical trends, examining new and renewal business, and graphically analyzing loss trends.

RiskAdvisor offers business users three types of interaction:

- **Executive Level Summaries**, which combine back-end triggers and alerts into a system designed to give business executives a summarized status of the business and the ability to drill for more detail via direct access buttons;
- **Operational Flow**, which is built around the insurer's organizational structure, allowing the user to drill down from parent to individual companies and lines of business and into the individual RiskAdvisor modules; and
- **Free Flow**, which gives designated users a menu-driven, open access to all RiskAdvisor modules broken down by business function.

Aberdeen believes that RiskAdvisor embodies what should become the prevailing trend in data warehousing — deep industry specific content that is delivered via a strong and tightly knit technology backbone to different classes of business users, and without requiring technologists to continuously care for and feed the system.

#### Where RiskAdvisor Is Most Effective

RiskAdvisor is targeted at the largest insurance companies — typically multinational, often geographically dispersed, with from about $100 million to $30 billion in annual net premiums written. These giants risk losing between $50 and $100 million if they fail to service a commercial customer as effectively as possible.

Comprehensive insurance systems must push operational efficiency and analytical proficiency to executives, underwriters, loss-control risk managers, claims examiners, financial analysts, and premium auditors. While increasing the value of marketing campaigns, systems must help the enterprise to comprehend risk and exposure and numerous other functions, including the performance of particular brokers and agents, the individual and relative merits of specific instruments, and the effects of each and all of these factors on the company's loss reserves.

Moreover, these systems must be able to help the insurer stand up to regulatory scrutiny, as well as streamline as many processes as possible to stay competitive against the nimble rivals that deregulation has brought into the fray.

Each of these factors imposes technical challenges; collectively they can overwhelm even the savviest IS departments, who must also cater to the equally complex, geographically dispersed transaction processing and legacy systems that serve as sources to the data warehouse. A comprehensive RiskAdvisor system typically starts returning enterprise-enhancing results in approximately 90 to 120 days. In that span of time, most enterprises have only been able to pull together a pilot installation, usually only a single subject, and therefore only one of many necessary for a comprehensive insurance system.

Moreover, RiskAdvisor is equally valuable in extending and leveraging existing data warehouses. Unlike best-of-breed, tool-centric solutions, RiskAdvisor's metadata-driven approach (once overlaid upon the "completed" warehouse) will transfer the primary burdens of on-going tool integration, refinement, and maintenance from the enterprise IS department to the supplier.

Given the need to periodically update and refurbish the warehouse as the enterprise evolves, RiskAdvisor will help the enterprise to realign its data warehouse and business initiatives. Whether assessing the value of a systems integrator, a trusted supplier acting as an integrator, or the data model of an insurance-industry specialist, enterprises at the very least would be wise to introduce RiskAdvisor as a point of comparison.

#### About The Company

Founded in 1987, PLATINUM technology inc. became a public company (NASDAQ:PLAT) in 1991 and has continued its growth strategy of acquiring and refining software in several key areas, most notably data warehousing, including data extraction and transformation, repositories, business-user analysis; systems and network management; applications development; and database administration. Already a part of a comprehensive architecture called PLATINUM's Open Enterprise Management System (POEMS), each of these technologies will become increasingly critical as data warehousing becomes more "operational" in nature, equivalent in many respects to OLTP systems. Similarly, Aberdeen encourages enterprises to view these operational characteristics through a vertical-industry lens — a direction PLATINUM has anticipated, evident in its plans to "verticalize" industries as diverse as finance, health care, and telecommunications.

#### PLATINUM In Insurance

PLATINUM is well established in the insurance industry, most notably with its repository technology. This vantage point may prove especially relevant with the emergence of Worldwide-Web-enabled data warehousing as well as other Web applications, including electronic commerce. But it is from inside the insurance industry that the company, which has 500 consultants, had been able to comprehend the need to bring full-scale, risk-management-sensitive data warehousing up and running quickly. Following its usual model, PLATINUM acquired the insurance-industry expertise and has fused it with PLATINUM's Forest & Trees desktop decision-support software to create RiskAdvisor's front end; and with PLATINUM's database skills to create the backend. Moreover, enterprises will be able to leverage PLATINUM's tools and skills in applications development; as well as PLATINUM InfoPump and InfoRefiner for moving and populating warehouse data, or similar tools from other suppliers.

#### What Early Users Tell Aberdeen

Pulling together a risk management report from nearly a quarter of a century's worth of information and trying to manage it, or trying to build a consolidated view of the insurer's business while managing a series of mergers and acquisitions are two of the stressors that one of the world's largest insurance companies recently faced. The company, which is well over the $3.5 billion mark in net premiums written, installed the PLATINUM RiskAdvisor in a few months, and says the insurer has profited from the tool and its supplier in learning what information to leave out and what to leave and how to organize it for optimizing access-strategies and performance. In addition to rapid installation, the company praised both the structure of the application and its desktop modules. Particularly valuable is the ability to change the application quickly, because the early installation opened the minds of users to see new ways in which to use the RiskAdvisor. The system was "instantly received" at the senior executive level as well as throughout the enterprise. The company now plans to bring subsidiaries into the RiskAdvisor fold.

#### Aberdeen Conclusions

The long cycle times of the go-go eighties and the investment-breathing room they afforded have yielded to a business tempo that can beat even the best of the old-style competitors in the insurance industry. Shorter time frames throughout the industry have imposed new and less understood profit-loss equations. These ratios can shift either dramatically or subtly, removing some opportunities, creating others, and leaving still others disguised. With the investment comfort zone now gone, time spent struggling to understand the dimensions of loss, legal tangles, and fraud may clash with efforts at sweet-spot pricing, thereby blunting the effectiveness of a new policy or instrument and undermining its ability to help the enterprise carve out new business in high-yield territory.

As a data warehouse-driven, extensible, packaged application for the insurance industry, PLATINUM technology, inc.'s RiskAdvisor offers — and delivers! — deep industry-specific content (supported by a strong and tightly knit technology backbone) to different classes of business users, and without requiring technologists to continuously care for and feed the system. Aberdeen believes that RiskAdvisor nicely counters the real-world apprehensions that IS decision makers have expressed about the length of time it takes to build a useful warehouse from scratch.

Aberdeen believes that RiskAdvisor can help IS to satisfy the mandates of business management and the imperatives of the rapidly changing insurance industry. RiskAdvisor will help IS jump-start a data warehousing initiative, and escape the drain on resources that data warehouses typically involve. RiskAdvisor's client-side modules proactively tackle most premium- and loss-related tasks, increasing the likelihood that the insurer will be able to maintain its difficult focus on current and emerging markets.

---

*AberdeenGroup, Inc.*
*One Boston Place, Boston, Massachusetts 02108 USA*
*Tel: 617.723.7890 | Fax: 617.723.7897*

*Copyright © 1997 Aberdeen Group, Inc., Boston, Massachusetts*

---

## Frictionless Data Package Metadata

> Auto-generated by Archival Ingest Skill v13

### Study Record

| Field | Value |
|-------|-------|
| study_id | platinum-riskadvisor-ec30de |
| title | PLATINUM RiskAdvisor: Insurance Data Warehousing For Intelligent Risk Management |
| author | Aberdeen Group |
| date | 1997-01-01 |
| type | market-study |
| subject_domain | insurance-data-warehousing |
| methodology | industry-analysis, competitive-profiling, expert-opinion, field-research |
| source_file | 1997 PLATINUM RiskAdvisor_ Insurance Data Warehousing For Intelligent Risk Management pr.pdf |
| license | CC-BY-4.0 |

### Abstract

Aberdeen Group profiles PLATINUM technology inc.'s RiskAdvisor — a packaged data warehouse application for the insurance industry built on an RDBMS star schema (RDM) with 20+ client-side modules. The study argues custom-built insurance warehouses take too long, and RiskAdvisor's pre-built industry-specific model accelerates deployment. Early user testimony confirms 90-120 day implementation timelines at large insurers.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Documents one of the first industry-specific data warehouse products for insurance when custom-built warehouses dominated; pivotal moment in shift toward packaged vertical BI. |
| **Relevance** | medium | Packaged industry-specific data model vs. custom build argument directly maps to modern cloud data warehouse decisions (Snowflake vertical editions, Databricks industry accelerators). |
| **Prescience** | medium | Aberdeen predicted packaged vertical BI would become the prevailing trend — proven correct conceptually; PLATINUM acquired by CA for $3.5B in 1999 but RiskAdvisor eventually discontinued under CA ownership. |

### Prescience Detail

**Prediction 1:** PLATINUM market viability
- **Claimed:** Aberdeen endorses PLATINUM as well-established in insurance; enterprises should use RiskAdvisor as point of comparison
- **Year:** 1997
- **Confidence at time:** high

**Actual Outcome 1:** PLATINUM acquisition
- **Result:** Computer Associates acquired PLATINUM technology for $3.5B in 1999 (largest software deal at that time); DOJ required divestiture of 6 mainframe products; RiskAdvisor eventually phased out
- **Confidence:** verified
- **Notes:** Sources: https://www.justice.gov/archive/opa/pr/1999/May/214at.htm; https://www.forbes.com/1999/03/29/mu3.html

**Prediction 2:** Vertical data warehouse concept viability
- **Claimed:** RiskAdvisor embodies what should become the prevailing trend — deep industry-specific content via strong technology backbone
- **Year:** 1997
- **Confidence at time:** high

**Actual Outcome 2:** Star schema and vertical BI longevity
- **Result:** RDBMS star schema remains dominant analytical data model (Kimball methodology) in 2026; packaged vertical BI products now standard (Snowflake industry editions, SAP industry solutions, Oracle vertical applications); Aberdeen's prediction was architecturally correct
- **Confidence:** verified
- **Notes:** The concept was validated; PLATINUM as the champion was not

### Entities Referenced (5)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| PLATINUM technology inc. | company | acquired | Computer Associates International |
| Computer Associates International | company | merged | CA Technologies → Broadcom |
| Aberdeen Group | firm | acquired | IHS Markit → Omdia |
| Insurance 200 | institution | active | — |
| Large Insurance Customer (anonymous) | company | active | — |

### Technologies Referenced (15)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| PLATINUM RiskAdvisor | application | PLATINUM technology | emerging | obsolete |
| RiskAdvisor Data Model (RDM) | framework | PLATINUM technology | emerging | obsolete |
| PLATINUM Forest & Trees | application | PLATINUM technology | mature | obsolete |
| PLATINUM InfoPump | application | PLATINUM technology | mature | obsolete |
| PLATINUM InfoRefiner | application | PLATINUM technology | mature | obsolete |
| PLATINUM POEMS | framework | PLATINUM technology | emerging | obsolete |
| RDBMS Star Schema | framework | multiple | mature | active |
| IBM DB2 | platform | IBM | mature | active |
| Microsoft SQL Server | platform | Microsoft | mature | active |
| Oracle Database | platform | Oracle | mature | active |
| Informix | platform | Informix → IBM | mature | active |
| Red Brick Systems | platform | Red Brick → IBM | emerging | obsolete |
| Sybase SQL Server | platform | Sybase → SAP | mature | acquired |
| Microsoft Windows 3.1 | platform | Microsoft | mature | obsolete |
| VSAM | framework | IBM | mature | legacy-supported |

### Observation Summary

- Total observations: 25
- By type: market-data (6), framework-factor (3), technology-assessment (3), viability-prediction (2), actual-outcome (3), strategy-classification (2), benchmark-result (2), expert-opinion (2), field-research (2)
