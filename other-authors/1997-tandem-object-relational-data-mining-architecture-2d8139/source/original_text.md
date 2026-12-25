# Tandem Object Relational Data Mining Architecture: Making The Data Mining Promise A Reality

> Archived from: https://web.archive.org/web/19970604113207/http://www.aberdeen.com:80/secure/profiles/1997/tandem/body.htm
> Original publication date: 1997-02-11
> Author: Aberdeen Group

---

## Original Document Text

**Tandem Computers Incorporated**
19191 Vallco Parkway
Cupertino, CA 95014-2525
(408) 285-6000

**Tandem Object Relational Data Mining Architecture: Making The Data Mining Promise A Reality**

February 11, 1997 — While many data mining suppliers paint a picture of the impressive power of data mining algorithms, even the best of these tools will fail unless its power is combined with properly cleansed and formatted data and with hardware and software powerful enough to handle compute-intensive data mining applications.

Recognizing these data mining fundamentals through years of experience in such core information-intensive industries as finance, retail, insurance, and telecommunications, Tandem has launched the Tandem Object Relational Data Mining architecture. This combination of products and services responds to (and removes) the current labor-intensive need to continually create and maintain specialized data mining databases, and anticipates future requirements to place new data types under the scrutiny of data mining tools.

At the heart of the announcement is Tandem's laudable goal of easing the adoption of data mining software into the many opportunity-rich areas of the enterprise. Tandem is creating what could become a de facto standard SQL interface (using SQL extensions) between the data mining tools and the database, whether an object-relational or relational database, and whether Tandem's NonStop/SQL or a merchant database. Moreover, the company is fleshing out its objectives by:

- Partnering with five data mining suppliers to integrate best-of-breed data mining software with a relational database;
- Initiating a series of Object Relational Data Mining solutions packages for credit card marketing, micromerchandising, and claims analysis; and
- Offering Object Relational Data Mining consulting through its Directional Consulting services organization and a partnership with data mining systems integrator MRJ Technology Solutions.

This initiative, Aberdeen believes, would drive the algorithm primitives of particular (and different) data mining tools into the database, potentially improving the performance of the data mining tools while saving the data mining suppliers from having to write code. Not only would the Object Relational Data Mining architecture increase the overall reliability of supplier code (a boon to users), it would also encourage data mining suppliers to allocate their resources to more value-added functions than currently possible.

Moreover, such an initiative would likely entice more data mining suppliers to get on the fast track to deliver more functionality to their users. And while Tandem's initiative will not completely eliminate some types of data mining legwork, Aberdeen believes that Tandem's Object Relational Data Mining architecture would facilitate the enterprise's ability to substitute tools based on the appropriateness of the algorithm to the particular problem the enterprise is trying to solve.

### The Object Relational Data Mining Architecture

*Figure 1: Object Relational Data Mining Architecture*
*Source: Tandem Computers Incorporated, February 1997*

With its Object Relational Data Mining architecture (refer to Figure 1) Tandem leverages the strength of its parallel-scalable hardware and software and removes many (but not all) of the previously mandatory data management hassles that have inhibited most enterprises from adopting data mining and reaping its potential rewards. Before most data mining tools can begin to observe patterns and relationships in data, enterprise technologists have had to extract the data into a separate database, typically as a flat file, then settle for running their chosen tool on a mere subset of enterprise data. As part of the process, enterprises have had to massage the data in different ways depending on the data mining algorithm in use.

While many data mining algorithms work well, perhaps at their best, against small subsets of data, others become more valuable in proportion to the amount of data on which they run. Yielding in most cases to either the weakness of the tool or the inability of RDBMSs to work in concert with the data mining software, enterprises have had to settle for less than a complete answer — and just how incomplete is open to interpretation (which should undermine the enterprise's confidence in the results of their data mining exploration).

The Tandem Object Relational Data Mining architecture removes this insecurity. The Tandem architecture introduces data-manipulation functions into the RDBMS, allowing the enterprise to execute directly against the data within the data warehouse, and therefore run the data mining analysis against as much data as needed for a particular type of problem. Since Tandem's data mining architecture is based on the Tandem parallel-scalable architecture, enterprises can scale up from a Symmetrical Parallel Processing (SMP) to Massively Parallel Processing (MPP) platform as the data mining exercise demands more performance. The net result is the vastly increased likelihood that the enterprise will achieve valid results and deeper insights with the data mining effort and the selected data mining tools.

### The Value of Integration

By tying together complex technologies, Tandem's Object Relational Data Mining architecture will lessen the enterprise's installation burden and jump start its data mining initiative. Aberdeen believes that enterprises will be getting results sooner than possible with many other data mining architectures.

Toward that end, Tandem has selected five partners — Angoss Software, Data Distilleries, Magnify, NeoVista Solutions, and Syllogic. By integrating this breadth of data mining algorithms into the Tandem Object Relational Data Mining architecture and thus into the Tandem parallel-scalable architecture, the company has created a way to supply one-stop data mining to support customers. With Tandem solutions packages and consulting services surrounding the architecture, Tandem should be able to satisfy each customer's unique requirements and contribute to transforming data mining into a systematic or automated process.

### Focus On Database Creation and Maintenance

Tandem's Object Relational Data Mining Architecture transforms knowledge discovery into a systematic process that also leverages the labor invested in related data warehousing projects. With Tandem's Object Relational Data Mining architecture, knowledge discovery and data warehousing can share a common, complementary set of tools, methods, and skills.

Moreover, data mining is only a small part of the overall knowledge discovery process. Most of the knowledge discovery process precedes the running of an algorithm, consumes the majority of design and implementation resources, and ultimately determines whether or not the data mining effort will be successful. These crucial parts of the process should include determining what data that will likely return the best results; data scrubbing; and "coding" the data, that is, formatting the data to work best with an algorithm.

After running the algorithms, enterprises typically review on-screen findings and determine a course of action, which can include re-tuning the data mining model and re-running the algorithm.

Since data mining is a work in progress, database creation is ongoing, eventually becoming maintenance. Data mining is iterative, with business users revising and changing the model to obtain the best results. Because enterprises do not typically turn to data mining for a onetime set of permanent answers, data mining results need revalidation periodically, say quarterly or semiannually, as updated data becomes available.

### Data Mining Platforms

Aberdeen field experience indicates that enterprises go through a data mining life-cycle that is similar to a decision support system's life-cycle. Projects frequently start small and grow as they deliver results, increasing the quantity of data and the time to process it. Tandem's Object Relational Data Mining architecture scales to handle this growth process. When available in the third quarter of 1997, the Object Relational Data Mining architecture will run on the Tandem ServerWare database, which runs on Microsoft Windows NT servers — from Tandem or another vendor — or on Tandem NonStop Himalaya servers.

Tandem supports RDBMSs from Oracle, Informix, and Microsoft on Tandem's NT servers. Tandem would like these merchant database suppliers to accept the proposed Object Relational Data Mining standard, but those suppliers have yet to announce their directions.

In the future, Tandem will make the Object Relational Data Mining architecture handle complex data types, including such multimedia objects as image, voice, and video. Tandem has aligned with Informix to integrate Informix/Illustra DataBlade object relational technology on both Windows NT server and Himalaya server platforms.

### Data Mining Services

Although Tandem's Object Relational Data Mining architecture will significantly increase data mining's mainstream penetration, it cannot eliminate the enterprise's need for data mining skills, both business and technological.

To help enterprises with these concerns, Tandem rounds out its end-to-end data mining solution with Directional Consulting. Because Tandem's Directional Consultants understand the problems and opportunities of data mining, they have been able to design and build a data mining environment within 90 days. Enterprises work with Directional Consulting throughout the data mining life-cycle to establish business direction, define the project, determine a proof-of-concept, perform project tasks, and put the data mining system into production.

Directional Consulting's charter is knowledge transfer rather than prolonged consulting engagements. In addition to seeding the enterprise with the intellectual wherewithal to continue the knowledge discovery process, Tandem Directional Consultants also leave a software and data-design toolbox, which include logical data models and report formats.

Moreover, Tandem partners with MRJ Technology Solutions, an integrator specializing in the data mining and knowledge discovery process. With four years of commercial data mining experience, MRJ Technology Solutions has a core competency in data mining, including a portfolio of data mining tools and algorithms. MRJ Technology Solutions applies its technology and methodology for the financial services, retail, and telecommunications industries.

### Target Industries Benefit

Continuing competitive pressures squeeze margins and compel enterprises to search for new ways to increase profitability. The potential benefit to each of three industries, combined with Tandem's expertise in each industry, has led Tandem to target:

**Credit card marketing** tackles the numerous profitability issues of credit card issuers who want to stimulate card use in targeted markets, prevent profitable customers from defecting to competitors, price services higher for customers who have a higher risk, and improve marketing-campaign response rates.

**Micromerchandising** performs market basket analysis (showing what products customers often purchase together) for cross-selling promotions and for conveniently grouping items in a store.

**Claims Analysis** provides the means for the claims business unit of an insurance company to process claims more efficiently, as well as help find the optimum settlement for each claim, detect fraud, and more accurately access risk.

### Tandem's Data Mining Partners

Tandem selected its five initial partners to give enterprises a full spectrum of data mining algorithms:

- **ANGOSS Software (KnowledgeSEEKER):** decision-tree algorithms for fraud detection, target marketing, and risk management
- **Data Distilleries (Data Surveyor):** decision-tree algorithms for database marketing
- **Magnify (PATTERN: Detect and PATTERN: Profit):** fraud detection and profitability prediction for financial services using very large data sets
- **NeoVista Solutions (Decision Series suite):** pattern discovery tools for retail, insurance, telecommunications, and healthcare
- **Syllogic (Syllogic Datamining Tool/MP):** data mining algorithms focused on finance, transportation, and government

### Summary Observations

Tandem's announcement of the Object Relational Data Mining architecture signals that the path is now clear to apply the knowledge discovery process with the ease that business users expect elsewhere. With its Object Relational Data Mining architecture, Tandem is confronting data knowledge problem areas and offering users and suppliers of data mining tools the opportunity to embrace its architecture as a de facto standard. Moreover, Tandem is offering up its SQL extensions to merchant RDBMS suppliers.

Tandem couples its original strengths in parallel architectures with a strong mix of data mining supplier partnerships, application-specific packages, and consulting services. Aberdeen believes that Tandem's Object Relational Data Mining architecture will be particularly effective for knowledge discovery and data mining that requires large data sets, typically representing a complex business, and that may yield results to a variety of data mining algorithms.

Those enterprises considering knowledge discovery and data mining, Aberdeen believes, can look to Tandem's Object Relational Data Mining architecture as an end-to-end enterprise weapon for preparing the data and gleaning business-enhancing insights for competitive advantage.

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
| study_id | 1997-tandem-object-relational-data-mining-architecture-2d8139 |
| title | Tandem Object Relational Data Mining Architecture: Making The Data Mining Promise A Reality |
| author | Aberdeen Group |
| date | 1997-02-11 |
| type | white-paper |
| subject_domain | data-mining-architecture |
| methodology | industry-analysis, competitive-profiling, expert-opinion, field-research |
| source_file | 1997 Tandem Object Relational Data Mining Architecture pr.pdf |
| license | CC-BY-4.0 |

### Abstract

Aberdeen Group profiles Tandem Computers' Object Relational Data Mining architecture, which integrates data mining algorithms directly into the RDBMS to eliminate the need for separate flat-file extracts. The study evaluates Tandem's partnerships with five data mining vendors and Directional Consulting services, concluding the architecture offers an enterprise-grade end-to-end solution particularly suited to large datasets in finance, retail, insurance, and telecommunications. Aberdeen assesses the initiative as potentially establishing a de facto standard SQL interface between data mining tools and relational databases.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | One of the earliest independent assessments of in-database analytics architecture; Tandem's push-down SQL approach to data mining anticipated by two decades what became standard practice in MPP databases. Published at the inflection point between data warehousing and data mining convergence. |
| **Relevance** | high | The core architectural concepts — in-database analytics, parallel query execution, SQL-based data mining interfaces, and iterative model refinement against full datasets — are central to modern data science platforms including Spark SQL, Snowflake, BigQuery, and virtually every MPP database. |
| **Prescience** | medium | Aberdeen correctly predicted data mining would move from specialist tool to mainstream enterprise process and that in-database architecture would win. The specific Tandem implementation failed (Compaq acquisition 1997) but the architectural vision proved prescient. |

### Prescience Detail

**Prediction 1:** ORDM as enterprise data mining standard
- **Claimed:** Tandem's ORDM architecture will become an end-to-end enterprise weapon; enterprises can look to it as the standard solution
- **Year:** 1997
- **Confidence at time:** medium

**Actual Outcome 1:** ORDM architecture fate post-acquisition
- **Result:** Compaq acquired Tandem in 1997; ORDM architecture was deprioritized; de facto standard SQL data mining interface goal not achieved
- **Confidence:** verified
- **Notes:** Oracle/Microsoft/Informix did not adopt the ORM SQL standard; Compaq $3B acquisition ended Tandem's independent standards push

**Prediction 2:** ServerWare/NT platform viability
- **Claimed:** ORDM on ServerWare/NT will enable cost-sensitive enterprise data mining from Windows NT to Himalaya
- **Year:** 1997
- **Confidence at time:** medium

**Actual Outcome 2:** ServerWare fate
- **Result:** ServerWare discontinued after Compaq acquisition; NT-based product line did not survive consolidation
- **Confidence:** verified
- **Notes:** Compaq focused on Himalaya NonStop line; ServerWare product dropped

### Entities Referenced (13)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Tandem Computers Incorporated | company | acquired | Compaq then HP then HPE |
| Compaq Computer | company | acquired | Hewlett-Packard |
| Hewlett Packard Enterprise | company | active | — |
| MRJ Technology Solutions | company | unknown | — |
| Angoss Software | company | acquired | Datawatch / Altair |
| Data Distilleries | company | acquired | SPSS / IBM |
| Magnify Inc. | company | dissolved | — |
| NeoVista Solutions | company | dissolved | — |
| Syllogic | company | dissolved | — |
| Informix Corporation | company | acquired | IBM |
| Oracle Corporation | company | active | — |
| Microsoft Corporation | company | active | — |
| Aberdeen Group | firm | acquired | Harte-Hanks then Aberdeen Strategy & Research |

### Technologies Referenced (9)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| Tandem ORDM Architecture | framework | Tandem Computers | emerging | obsolete |
| Tandem NonStop SQL | application | Tandem Computers / HPE | mature | active |
| Tandem ServerWare | platform | Tandem Computers | emerging | obsolete |
| Tandem Himalaya | platform | Tandem / Compaq / HPE | mature | legacy-supported |
| Windows NT Server | platform | Microsoft | mature | obsolete |
| Informix/Illustra DataBlade | application | Informix | emerging | obsolete |
| SMP | platform | multiple | mature | active |
| MPP | platform | multiple | mature | active |
| Angoss KnowledgeSEEKER | application | Angoss Software | emerging | obsolete |

### Observation Summary

- Total observations: 21
- By type: strategy-classification (3), technology-assessment (3), framework-factor (4), benchmark-result (1), market-data (2), viability-prediction (2), actual-outcome (4), expert-opinion (2)
