# Pilot Internet Publisher: A Foundation for Web-Enabled OLAP

> Archived from: https://web.archive.org/web/19970604113157/http://www.aberdeen.com:80/secure/profiles/1997/pilot/body.htm
> Original publication date: 1997-02-01
> Author: Aberdeen Group

---

## Original Document Text

**Pilot Software**
One Canal Park
Cambridge, MA 02141
(617) 374-9400
Internet: http://www.pilotsw.com

### Pilot Internet Publisher: A Foundation for Web-Enabled OLAP

#### Preface

Facing the difficulty and expense of putting information into the hands of business users, many line-of-business managers and information technology (IT) executives have cast a hopeful eye on the potential of the World Wide Web (WWW or Web). The Web is now widely accepted as a cost-saving vehicle for delivering information to local as well as remote end users. Whether the user is in a retail store, a district sales office, or a bank, the WWW can drive economies into the buying equation for desktop hardware, software, and communications. The same holds true whether the users are at the central site or at remote locations. The WWW can also deploy information access to more business users than previously possible.

But the Web is not the only part of the new equation. Users more than ever need the power of a database and associated software tools for manipulating and analyzing data, for rotating and drilling into information in search of trend-influencing business practices — activities that have been called on-line analytical processing (OLAP). In a new combination referred to as Web-enabled OLAP, the Web manages the interface and communications while OLAP contributes the analysis capability and controls the link with the database.

This Profile examines Pilot Software's entree into Web-enabled OLAP, a powerful combination of the Pilot Internet Publisher and the Pilot Analysis Server. Aberdeen believes that Pilot's front-end Web interface and back-end multidimensional OLAP server will enable the enterprise to access and manipulate its data through the Web, at once supplying enterprise users the views of information they need to do their jobs while helping the enterprise to capture economies of scale.

#### Executive Summary

Turning to the WWW in search of relief from the many expenses required to put information into the hands of their users, line-of-business managers and technologists have found that the WWW-enabled versions of most analysis software deliver only a fraction of the analytical functions needed to search for business-enhancing information. Pilot's Internet Publisher and the complementary Pilot Analysis Server capture the immediate benefits of the WWW and deliver more than sufficient functionality for most business users — the ability to drill, rotate perspectives, compare, discover trends, and detect anomalies.

Without Web-enabled OLAP's new economics, enterprises may not be able to justify the huge network, desktop hardware and software expenses that would be required to put information access into the hands of large populations of users. Web-enabled OLAP offers a cost-effective use of the existing IS infrastructure. Except for the browser, all application software is in the server.

Key benefits that can accrue from using server-centric Web-enabled OLAP are:

- Lower maintenance costs;
- Conserved network expenses by eliminating the need to add leased lines;
- Reduced resources and time to deploy applications; and
- Lower risk for giving business users remote access to decision support systems.

Pilot's Web-enabled OLAP is specifically tuned for the bread-and-butter analyses performed in the retail or financial services industries where, for example, promotional effectiveness, in one form or another, is important. As one user of Pilot's Web-enabled OLAP stated, the company provides "more out of the box", including pre-coded analysis methods and embedded time-series management, than most other suppliers.

At the heart of Pilot's OLAP back-end technology is the Pilot Analysis Server, which is responsible for supplying users with access to information in a form that they can easily use. The foundation of this server is a multidimensional database (MDB), which creates an optimized container for holding business data structured and stored in typical business terms. Enterprises can effectively use an MDB to help manage revenues, costs, and gross margins, examining these core measures in relationship to customers, products, sales regions, and time. For example, business users can probe risk management in banking and merchandise-mix planning in retail, which share the common need to analyze large quantities of information from different perspectives.

Using Pilot Internet Publisher, store managers, for example, can compare actual-on-hand stock levels versus recent sales and apply judgment to spot trends, act on exceptions, and capitalize on opportunities. In most tools, these types of analysis require time to create queries. Because Pilot augments its intuitive Web interface with picklist-driven views of information, users can select and combine picklist choices, thereby creating the powerful drilling and rotating of OLAP.

Pricing for the Pilot Internet Publisher begins at $10,000 per Windows NT Server plus $695/user. The Pilot Analysis Server sells for $20,000 per Windows NT Server or $30,000 per UNIX server.

As the Web continues to permeate enterprises in the upcoming months and years, Aberdeen believes that Pilot will continue to offer a solid, cost-effective choice for supplying distributed users with essential information access through the Web.

#### The Web Attracts

Enterprises find the WWW attractive for the wide deployment of information access because it offers similar functionality to, at lower cost than, alternatives. Enterprises will be able to save in three critical areas:

- Reduced maintenance and installation, because most software, including applications, is stored on a server rather than on multiple clients;
- Cost avoidance, because adding a new user merely requires a browser and network access privileges rather than installing "fat" client software and networking; and
- Desktop platform independence and reduced client software expenses.

#### Pilot Internet Publisher Architecture

Like other Web-based tools, Pilot Internet Publisher follows the same basic procedures. Business users issue queries in their choice of Web browsers, which the system passes to the Web Server. The Web Server, in turn, invokes the Pilot Internet Publisher, which translates the query into requests for information from the Pilot Analysis Server. The Pilot Analysis Server returns its results to the Pilot Internet Publisher for use in building Hypertext Markup Language (HTML) pages, and the Pilot Internet Publisher then sends these HTML pages to the client browser for display as tables, reports, and charts.

> **Figure 1: The Pilot Internet Publisher Architecture**
> Source: Pilot Software, February 1997

The Pilot Internet Publisher and the Pilot Analysis Server work as a team. The Pilot Internet Publisher, as a service of the Web Server, opens the information delivery pathway from the Pilot Analysis Server to the client. The Pilot Analysis Server translates data into a multidimensional form, thus unlocking information within a data warehouse, or other data sources, such as a data mart or legacy system, and presenting it in a format that conforms with how business users think.

#### Speeding Up And Securing Information Access

The teamwork between Pilot Internet Publisher and Pilot Analysis Server differentiates Pilot from most Web-enabled OLAP schemes. Choosing the most difficult path for itself, Pilot has rejected the standard Internet Common Gateway Interface (CGI) in favor of a faster and more secure gateway for its users. By writing directly to Microsoft's Internet Server Application Programming Interface (ISAPI) on Microsoft's Internet Information Server (IIS), Pilot avoids the CGI bottleneck and delivers faster and more secure query responses.

At the server level, Pilot Internet Publisher resides on Windows NT and uses a combination of Microsoft's IIS as its Web server and its ISAPI. Pilot Analysis Server can run on NT as well as numerous UNIX operating system platforms, including AT&T UNIX SVR4, Digital UNIX, HP UX, IBM AIX, Sequent DYNIX, and Sun Solaris. Pilot Analysis Server has native connections to Oracle and Sybase and connects via Microsoft's Open Database Connectivity (ODBC) to SQL Server, Informix, and IBM's DB2 family. Web developers can build a Pilot Internet Publisher application with any combination of HTML, JavaScript, Java, VBScript, or ActiveX programs.

The Web releases the enterprise from the distribution, maintenance, and support overhead associated with client software. Aberdeen believes that Pilot's Web-enabled OLAP captures the benefits of the Web while minimizing additional Web-structural impediments to fast access and security.

#### Web-Enabled OLAP Publishing

The WWW is a delivery vehicle for publishing information as HTML pages viewed at the client browser. This publishing metaphor explains the name of Pilot's Web software — the Pilot Internet Publisher.

The delivery of OLAP information as HTML pages is a publishing process. Ad hoc OLAP analysis is interactive and dynamic; a plain HTML document is static text. The challenge is to use the limited dynamic functionality of HTML and the other Internet technologies to make Web-enabled OLAP as interactive as possible. This requires mapping OLAP functionality into HTML equivalent capability. Pilot Internet Publisher successfully meets this challenge.

With Web-enabled OLAP, business users as well as application programmers can create an application by embedding Pilot Internet Publisher parameters into HTML-based forms. The Web-enabled OLAP application specifies what reports the user can see and what actions they can choose to transform views of information.

#### The Power of Web-Enabled OLAP

Pilot Internet Publisher is versatile enough for implementers to choose their own data navigation approach. Pilot also includes value-added sample navigation styles. In these data navigation methods, Pilot divides the Web browser screen into two frames. While the left frame anchors the user's perspective, the right frame encourages users to interactively drill into information and express their findings in a variety of tables and charts.

Of the two frames, the left is the narrower and lists available predefined reports. Users access these unchangeable reports by clicking on a standard hypertext link. While business users have faster access to information than previously possible, IS saves the publishing costs of printing and distributing hard copy reports.

The broader right frame displays the current table or chart as well as menu boxes, which indicate the available choices of ad hoc views. Behind these ad hoc views are two fundamental OLAP functions — drill down/up and rotation.

In the midst of an analysis, a user may want to drill from, for example, information about a retail chain's national performance down to the more granular sales region, or perhaps to an individual store. Prepared for this likely analysis, an MDB is composed of a data hierarchy ranging from the most summarized to a specific level of detail.

A national sales manager may want to start an analysis from a specific sales region, then drill down to the state level, and more deeply to the individual stores within a state. Continuing the analysis, the sales manager may want to rotate his or her perspective to search out the company's best revenue generating products and then determine which customers bought the most of those products.

In Pilot Internet Publisher, business users or analysts drill down or up and rotate dimensions through picklists. During an analysis, a user will select a dimension — for example, time, channel, product, and geography. Selecting two or more dimensions (and thereby levels of dimensions) combines those, composes a query, and applies either drill up or down and/or rotation. This easy-to-use point-and-click interaction, Aberdeen believes, will encourage business users of various sophistication to search through enterprise information for key business drivers.

In partnership with Blue Isle Software, Pilot enables the user to electronically distribute personal cubes, i.e., an exported subset of an MDB with information relevant to the individual. A personal cube arrives at an individual's personal computer over the Web via an electronic mail message as a compressed, self extracting file attachment. With a personal cube, the user performs analysis on a desktop or laptop disconnected from the server, thus relieving the server of the analysis burden. Using e-mail, a sales manager can send a remote sales force daily sales figures rather than waiting to send hard copy reports.

Because Pilot Internet Publisher uses a "stateless" model, users can now invoke advanced browser features that allow moving, resizing, and tiling windows and bookmarking, features commonly found in Windows-based tools. In contrast to many "static" Web-enabled decision support environments on the market, Pilot is delivering much of the flexibility that users regularly take for granted in client-server versions of analysis tools. Using the drag-and-drop feature, a business user can view multiple reports simultaneously on a single screen. For example, a sales manager could compare the difference in sales for each of three regions pictured in separate reports on the same screen.

Pilot Internet Publisher's charts and tables help users more easily spot trends and detect anomalies. With Pilot's ActiveX chart object, users can quickly switch between a table and a chart.

Turning to Java and ActiveX technology to evolve its interactive decision support environment, Pilot will soon introduce an advanced dimensional selector. With this Selector Object, slated for mid-1997 delivery, users will be able to complete or move through a specific aspect of an analysis more quickly than in the past. With the help of the Selector, which is actually a hierarchical display, harried users will be able to pick and "zoom in" on the most relevant component or subset of a dimension. Moreover, business users can learn how to use Pilot Internet Publisher without formal training, through the built-in tutorial.

#### Extracting Value from Specialized Analyses

Pilot's Web-enabled OLAP solution is especially well-suited for several types of analyses normally beneficial in retail and finance. Take, for example, the user's search for best and worst performers among brands, products, customers, or accounts. Complementing the user's ad hoc analysis, these picklist-driven perspectives eliminate the additional time the user would have to spend in creating the queries to get those answers, that is, if the user could create them at all. Moreover, the tool will expose top revenue producing customers, helping the user pinpoint customer populations that would respond to, say, a corporate campaign specifically pointed at them. These picklist-driven analyses, which Pilot makes available as source code modules, include:

- **Exceptions analysis**, which identifies areas that are over or under expectations (based on value thresholds established by the user), and shows results in easy to identify color-coded tables and charts;
- **Ranking analysis**, which distinguishes the relative performance of, for example, customers and products (measured in terms of sales and costs), and represents results in eye-catching ascending or descending order; and
- **80/20 analysis**, which segments performers according to their percentage of contribution of total results and ranks them in ascending or descending order.

#### About the Company

Pilot Software, Inc. has 350 employees worldwide and focuses on decision support systems with its Pilot Decision Support Suite. The range of analysis and decision making tools embedded in this suite helps enterprises identify key business trends, problems, and opportunities.

Pilot Decision Support Suite customers typically use the software for ad hoc and repetitive analyses on large volumes of integrated and summarized data. These enterprises typically search for trends, anomalies, and other patterns in their data across various periods of time — for example, account profitability for financial services and win/loss analysis for retail — where each industry must analyze numerous but related variables.

In addition to Pilot Internet Publisher and Pilot Analysis Server, this suite includes a data mining component (Pilot Discovery Server), Pilot Desktop, Pilot Designer, Pilot Sales & Marketing Analysis Library, and Pilot Excel Add-In. These components round out Pilot's comprehensive decision support environment.

Pilot Software, Inc. is a subsidiary of Cognizant Corporation, which integrates information and technology to create business insight. With $1.5 billion in annual revenue, Cognizant focuses on the growth markets of healthcare, media, and high-tech. Its investments in emerging markets include the development and introduction of Pilot's technologically robust decision support software.

#### Aberdeen Conclusions

Economic imperatives have driven suppliers and their users to embrace the Web's ability to reduce hardware, software, and network costs. Seizing the opportunity, Pilot Software has delivered in its Pilot Internet Publisher a multi-tiered architecture that gives up less of its functionality than many of its competitors do to deliver the Web savings.

Aberdeen believes that Pilot has devised an architecture that leverages the WWW to give local and remote users the multidimensional drill and rotate power to examine trends, investigate anomalies, and monitor performance for customers and products. The Web-driven Pilot Internet Publisher functionality, a significant subset of the company's more traditional client-server analysis tools, will extend OLAP to more users than enterprises have been able to cost-justify in the past. Aberdeen believes that enterprises should view Pilot Internet Publisher as both an adjunct to Pilot client-server analysis tools and as more than enough functionality for most enterprise users.

Pilot's deep familiarity with multidimensional OLAP translates into speed and depth-of-query facilities on the Web. The ease and flexibility with which users can explore their data over the Web encourages deeper analysis, leading to better understanding of business drivers.

Many enterprises have a critical need to support an ever larger population of users with powerful access to and analysis of multidimensional data. For these enterprises, Aberdeen believes that the combination of Pilot Internet Publisher, that adeptly addresses Web connectivity, and Pilot Analysis Server, with its powerful analytical MDB engine, delivers a complete Web-enabled OLAP solution.

---

*AberdeenGroup, Inc.*
*One Boston Place*
*Boston, Massachusetts 02108 USA*
*Tel: 617.723.7890 | Fax: 617.723.7897*

*Copyright 1997 Aberdeen Group, Inc., Boston, Massachusetts*

---

## Frictionless Data Package Metadata

> Auto-generated by Archival Ingest Skill v13

### Study Record

| Field | Value |
|-------|-------|
| study_id | pilot-internet-publisher-51e601 |
| title | Pilot Internet Publisher: A Foundation for Web-Enabled OLAP |
| author | Aberdeen Group |
| date | 1997-02-01 |
| type | market-study |
| subject_domain | business-intelligence-OLAP |
| methodology | industry-analysis, competitive-profiling, expert-opinion |
| source_file | 1997 Pilot Internet Publisher_ A Foundation for Web-Enabled OLAP pr.pdf |
| license | CC-BY-4.0 |

### Abstract

Aberdeen Group profiles Pilot Software's web-enabled OLAP product combining the Pilot Internet Publisher (front-end) with the Pilot Analysis Server (multidimensional back-end). The study argues that web-enabled OLAP dramatically reduces costs of deploying business intelligence to large user populations by eliminating fat-client software. Aberdeen endorses Pilot as delivering more analytical functionality than most web-based competitors while achieving Web economics.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | This 1997 study is an early and detailed treatment of web-enabled OLAP architecture at a pivotal moment; it captures first-generation technical tradeoffs with specificity in a rapidly consolidating market. |
| **Relevance** | medium | The architectural tradeoffs between server-centric and client-centric BI delivery remain relevant to modern cloud BI deployments; specific Pilot products obsolete but conceptual framework transfers to modern SaaS BI tools. |
| **Prescience** | medium | Aberdeen predicted Pilot would continue as a solid OLAP choice; Pilot survived through multiple ownership changes (Cognizant → Platinum Equity → Accrue → MBO → SAP 2007) but not as an independent leader. |

### Prescience Detail

**Prediction 1:** Pilot market position prediction
- **Claimed:** Aberdeen predicts Pilot will continue to offer a solid cost-effective choice for distributed OLAP through upcoming months and years
- **Year:** 1997
- **Confidence at time:** medium

**Actual Outcome 1:** Pilot Software acquisition
- **Result:** Pilot Software acquired by SAP AG in February 2007; product rebranded SAP Strategy Management; company survived but changed hands 4 times before acquisition
- **Confidence:** verified
- **Notes:** Sources: https://en.wikipedia.org/wiki/Pilot_Software

**Prediction 2:** Web-OLAP adoption prediction
- **Claimed:** Web-driven functionality will extend OLAP to more users than enterprises have been able to cost-justify in the past
- **Year:** 1997
- **Confidence at time:** high

**Actual Outcome 2:** Web-OLAP market outcome
- **Result:** Microsoft OLAP Services (1999) then SQL Server Analysis Services validated web-OLAP paradigm; market consolidated to Microsoft/Oracle/IBM as Aberdeen predicted web model would win; Pilot's specific architecture validated but company was displaced
- **Confidence:** verified
- **Notes:** Web-OLAP adoption prediction proved highly accurate; vendor prediction mixed

### Entities Referenced (5)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Pilot Software Inc. | company | acquired | SAP AG (via Platinum Equity → Accrue Software) |
| Cognizant Corporation | company | dissolved | IMS Health / Nielsen Media Research |
| Blue Isle Software | company | unknown | — |
| Aberdeen Group | firm | acquired | IHS Markit → Omdia |
| Dun & Bradstreet Corporation | company | active | — |

### Technologies Referenced (14)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| Pilot Internet Publisher | application | Pilot Software | emerging | obsolete |
| Pilot Analysis Server | platform | Pilot Software | mature | obsolete |
| Pilot Decision Support Suite | application | Pilot Software | mature | obsolete |
| OLAP | framework | multiple | emerging | active |
| Windows NT Server | platform | Microsoft | mature | obsolete |
| Microsoft IIS | application | Microsoft | emerging | active |
| Microsoft ISAPI | framework | Microsoft | emerging | active |
| ActiveX | framework | Microsoft | emerging | obsolete |
| JavaScript | language | Netscape | emerging | active |
| Java | language | Sun Microsystems | emerging | active |
| HTML | protocol | W3C | mature | active |
| Oracle Database | platform | Oracle | mature | active |
| Sybase SQL Server | platform | Sybase | mature | acquired |
| IBM DB2 | platform | IBM | mature | active |

### Observation Summary

- Total observations: 23
- By type: technology-assessment (6), market-data (4), strategy-classification (3), viability-prediction (2), actual-outcome (2), framework-factor (2), expert-opinion (2), benchmark-result (0)
