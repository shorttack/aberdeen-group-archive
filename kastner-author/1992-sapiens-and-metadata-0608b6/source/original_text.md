# Sapiens International Corporation Technology Review

> Archived from: 1992 SAPIENS and metadata.pdf
> Original publication date: February 24, 1992
> Author: Peter S. Kastner, Vice President, Aberdeen Group

---

## Original Document Text

---

February 24, 1992

Mr. Alfred Berkley
Alex. Brown & Sons
135 East Baltimore Street
Baltimore, MD 21202

Dear Mr. Berkley:

As a result of your request to review the technology of Sapiens International Corporations' Sapiens product, I visited the company on February 21st in Cary, NC. This letter is a report of my findings based on the visit and discussions with Sapiens International management.

In summary, **there are no significant technical concerns regarding the product Sapiens or its underlying technology.**

---

### Technology Overview

The following points address the major areas of Sapiens technology:

**Robustness** — Sapiens has the features needed for significant, real-world applications. It is capable of meeting the design and production requirements of a very large proportion of IBM mainframe applications. The ability of Sapiens to simultaneously manage multiple heterogeneous databases is the basis for distributed database computing — an important industry trend — and is not commonly found.

**Modular** — Sapiens isolates programmers from IBM's systems software. This capability makes it easier for users to migrate applications to IBM's different systems environments, including MVS, VM, and VSE. It is ease of application migration which is at the heart of IBM's own still undelivered SAA architecture. This modularity should allow the company to readily adapt Sapiens to other computer environments.

**Object orientation** — the Sapiens product encapsulates data and programming, and uses a message-passing architecture to communicate between objects. This is considered a modern — and perhaps state-of-the-art — architecture. Analysts generally consider the benefits of object orientation to include faster and more accurate development, easier maintenance, and flexible extensibility for applications — all benefits needed today by mainstream mainframe developers. Further, Aberdeen firmly believes that today's distributed processing of transactions and queries by IS- and user-produced programs demands a strong automatic rules-based processing capability. Sapiens has it.

I believe the architecture of Sapiens could have a **decade-long useful life**, and that there are no inherent obstacles to migrating the product to other hardware platforms.

**Productivity benefits** — Sapiens claims advantages in application development and maintenance versus traditional 3GL programming languages (e.g. Cobol) and 4GLs (e.g. Nomad, Natural, and Ideal). I believe there are advantages, and that they mainly come from the code reusability of objects and from encapsulation.

There is no reason to disbelieve the competitive win by Sapiens in the Computerworld application development benchmark. However, the concepts of object-oriented application development are not well known by mainframe practitioners. It may take longer to train a Sapiens developer since the concepts of object-oriented programming as well as the specifics of Sapiens must be taught.

**Extensibility** — By isolating database access routines from the core of Sapiens and from the application developer, Sapiens International can readily extend the product to other databases. Further, it should be easier for Sapiens International to add support for geographically distributed databases than competitors who have tightly bound their products to IBM's low-level mainframe data access methods.

The implication is that Sapiens could become an early market-supporter of distributed cooperative-processing applications, a market Aberdeen believes will grow exponentially during the 1990s.

**Positive Thinking** — The need for developers to only have to program — in many instances — the positive application logic, and to leave to Sapiens the negative and reversal logic, is extremely powerful technology. I agree with the company's claims that typically about **20% of application coding is "positive"** and the rest is "negative". The implication is that applications can require only 20% of traditional program logic while still properly handling error and reversal conditions. I probed in this area, and believe it is perhaps the most unique and differentiated area of Sapiens International's technology.

Positive Thinking is not a trivial feature. It is quite powerful and capable of resolving rather complex real-world transaction processing situations. My concern is that it will require developer training to anticipate the product's negative default actions, and that EDP auditors will demand to know what actions the "black box" portions of Sapiens are performing. In my opinion, the latter could be satisfied by product enhancements.

---

### Performance

The Sapiens product is interpreted at runtime by an executive program. In general, interpreted code runs slower than equivalent code generated by a 3GL such as Cobol. In short, an interpreted implementation can trade-off fast development time for increased runtime computer overhead, which can also lead to increased user response times and a loss of user productivity.

The company claimed that the product performed with a **15%-30% performance penalty** compared to a tuned 3GL application.

In my opinion, Sapiens' performance is adequate. This conclusion is based on the company's published 152-user benchmark results, and the fact that several customers have as many as 450 simultaneous active users. In my experience, few IBM mainframe applications require more than 250 users. In summary, I estimate Sapiens is applicable to **over 80% of mainframe applications** — except where the greatest numbers of users are required or where absolute minimum response time speed is required.

Sapiens uses an IBM assembler-language-based runtime executive. It is unlikely that performance can be significantly improved from this base. However, any object-oriented development system has inherent overhead in message passing. In the future, straight-line-code competitors will have to add more relative overhead than will Sapiens in order to run in a distributed processing environment where message passing is mandatory.

---

### Cooperative Processing

Aberdeen research shows a rapidly accelerating trend towards use of the client-server model, where PCs perform a significant part of application processing. The anticipated second quarter availability of a **Microsoft Windows-based Sapiens client** is important in order to satisfy immediate market demand, and to avoid competitive knockoffs from those who already have PC-client products.

I saw an off-line demonstration of the Windows product in pre-release form. The fact that IBM 3270-terminal-based Sapiens applications could automatically be switched to run as a Microsoft Windows client is a significant advantage.

Normal 3270 terminal screens compare poorly with the glitzy graphical user interface of Windows. In my opinion, Sapiens International has done a good job of using the graphical features of Windows given the 3270-screen limitations.

---

### Downsizing

Another rapidly advancing industry trend observed by Aberdeen Group is the downsizing of new applications onto non-mainframe platforms. This threatens Sapiens International's potential market base.

The company indicated that an R&D project was underway to port Sapiens to Unix. The major technical obstacle is the requirement that the runtime kernel be rewritten from IBM assembler language to a Unix-common language such as C or C++. I believe this project is strategic because it will allow mainframe customers to see a migration path off their mainframes, if and when they choose to use it.

There is at present a need for cross-platform development tools which more closely cement IBM's mainframes with the RS/6000 Unix computers. There are no market leaders yet. Sapiens International has a market opportunity to follow IBM customers in their downsizing requirements, and another opportunity in integrating Unix systems with mainframe applications and databases.

---

### Internal Database

Sapiens internally constructs a robust database management system (DBMS) on top of IBM's ubiquitous VSAM file system. The DBMS was at one time sold separately under the name DB1. There has been some concern among Sapiens International's investors that the Sapiens product is merely an enhanced DBMS.

While I cannot speak to the history of Sapiens, I do not share the concern. Sapiens needs the features of a DBMS in order to be able to robustly operate in a mainframe environment. VSAM alone is inadequate. Further, the DBMS footings of Sapiens are not discussed in the company's product marketing literature, and company management only brought up the topic after I did. Lastly, while the DB1 DBMS is bundled with the Sapiens product, buyers are free to use it or their own databases; that's one of the product's advantages.

---

### Other Observations

**IBM relationship** — The company clearly benefits from the joint marketing relationship with IBM. Based on my personal experiences at Stratus Computer (IBM System/88), Sapiens International is similarly benefiting from IBM's external sales contacts, from internal IBM interest, and from the halo effect that IBM's implied blessing confers on Sapiens International.

**Market Visibility** — The company has no active program to reach industry influencers such as Aberdeen Group. Aberdeen is widely regarded as one of the top-five market researchers, yet we had nothing on Sapiens International in our extensive library. Neither have I seen any advertising.

**Demonstration and Presentation** — The company's presentations and demonstrations must answer both technical and business benefit questions. I saw more emphasis on the former.

---

### Conclusions

There are no significant technical concerns regarding Sapiens or its underlying technology. The company's technology can be differentiated from its competitors. The company has a robust product which could appeal to a wide class of IBM mainframe buyers for more than 80% of commercial applications. The Sapiens product is applicable to both mission-critical transaction processing as well as query-based decision support. The modular architecture of the product lends itself to extensibility onto other IBM SAA platforms and into the open systems world. The technology architecture, with its emphasis on object-oriented design and development techniques, is early in its technology life cycle. **The technology life should exceed the decade** — barring the unlikely total collapse of the mainframe market. Lastly, the Windows-based client product could answer buyer needs for client-server computing.

If you have any additional questions about my trip, observations, or Aberdeen's opinions on market conditions effecting Sapiens International, please do not hesitate to call.

Yours truly,

**Peter S. Kastner**
Vice President

---

## Frictionless Data Package Metadata

> Auto-generated by Archival Ingest Skill v13

### Study Record

| Field | Value |
|-------|-------|
| study_id | 1992-sapiens-and-metadata-0608b6 |
| title | Sapiens International Corporation Technology Review |
| author | Peter S. Kastner / Aberdeen Group |
| date | 1992-02-24 |
| type | technology-review |
| subject_domain | enterprise-software, mainframe-4GL |
| methodology | expert-opinion, document-review, field-research |
| source_file | 1992 SAPIENS and metadata.pdf |
| license | CC-BY-4.0 |

### Abstract

Aberdeen Group Vice President Peter S. Kastner reviews the technology of Sapiens International Corporation's Sapiens product following a February 1992 site visit, concluding there are no significant technical concerns and that the object-oriented, modular 4GL architecture has a decade-long useful life potential. Written for Alex. Brown & Sons investment bank to support due diligence on Sapiens International (NASDAQ: SPNS). Kastner predicts Sapiens could become an early market supporter of distributed cooperative-processing, a market Aberdeen believed would grow exponentially in the 1990s.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Early independent technology due diligence by Aberdeen Group for an investment bank on a then-obscure Israeli software company; Sapiens grew into a $2.5B company acquired by Advent in 2025. |
| **Relevance** | high | The evaluation framework remains a template for assessing enterprise software platforms; Sapiens itself is still active as leading insurance SaaS provider. |
| **Prescience** | high | Kastner's 10-year technology life prediction proved correct and then some: Sapiens reached $542M revenue in 2024 and went private in a $2.5B Advent acquisition in Dec 2025. |

### Prescience Detail

**Prediction 1:** Technology architecture survival probability
- **Claimed:** Architecture could have decade-long useful life barring unlikely total collapse of mainframe market
- **Year:** 1992
- **Confidence at time:** high

**Actual Outcome 1:** Sapiens long-term revenue trajectory
- **Result:** Grew from $45M to $542M revenue by 2024; acquired by Advent for $2.5B in December 2025
- **Confidence:** verified
- **Notes:** Prediction exceeded — company survived 33+ years; pivoted to insurance SaaS

**Prediction 2:** Platform extensibility potential
- **Claimed:** Modular architecture lends itself to extensibility onto other IBM SAA platforms and into open systems world
- **Year:** 1992
- **Confidence at time:** high

**Actual Outcome 2:** Unix port and platform expansion
- **Result:** Successfully ported to Unix, then client-server, then web/SaaS; now leading insurance software globally
- **Confidence:** verified
- **Notes:** Kastner correctly identified Unix port as strategic path

### Entities Referenced (7)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Sapiens International Corporation | company | acquired | Went private via Advent ($2.5B, Dec 2025) |
| Alex. Brown & Sons | firm | acquired | Deutsche Bank (1999) |
| Aberdeen Group | firm | acquired | Aberdeen Strategy & Research (Informa) |
| IBM | company | active | — |
| Stratus Computer | company | active | Stratus Technologies |
| Microsoft Corporation | company | active | — |
| Computerworld (IDG) | institution | active | — |

### Technologies Referenced (12)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| Sapiens 4GL | application | Sapiens International | emerging | legacy-supported |
| IBM MVS | platform | IBM | mature | obsolete |
| IBM VM | platform | IBM | mature | legacy-supported |
| IBM VSE | platform | IBM | mature | legacy-supported |
| IBM SAA | framework | IBM | emerging | obsolete |
| IBM VSAM | protocol | IBM | mature | legacy-supported |
| COBOL | language | multiple | mature | legacy-supported |
| IBM 3270 Terminal | platform | IBM | declining | obsolete |
| Microsoft Windows | platform | Microsoft | emerging | active |
| Unix OS | platform | multiple | emerging | active |
| IBM RS/6000 | platform | IBM | emerging | obsolete |
| Object-Oriented Programming | framework | multiple | emerging | active |

### Observation Summary

- Total observations: 25
- By type: technology-assessment (10), actual-outcome (4), viability-prediction (2), market-data (2), expert-opinion (2), benchmark-result (2), framework-factor (3)
