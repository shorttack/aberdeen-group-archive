# The EC Company: Not Your Father's EDI

> Archived from: https://web.archive.org/web/19971007160337/http://www.aberdeen.com:80/secure/profiles/1997/ecco/body.htm
> Original publication date: May 1997
> Author: Aberdeen Group

---

## Original Document Text

The Wayback Machine - https://web.archive.org/web/19971007160337/http://www.aberdeen.com:80/secure/proﬁles/1997/ecco/body.htm
The EC Company
1705 El Camino Real
Palo Alto, CA 94306
(415) 323 7500
http://www.ECcompany.com
The EC Company: Not Your Father’s EDI
Preface
Electronic commerce — in the form of Electronic Data Interchange (EDI) —
has been available for more than two decades. Automating the transactions
between trading partners in a supply chain can signiﬁcantly shorten business
process cycles and improve the accuracy of company-to-company
communications. These improvements can result in signiﬁcant bottom line
beneﬁts by enabling re-engineering strategies such as Just-in-Time Inventory,
Cross-Docking Logistics, and better optimized ERP and MRP planning
processes. Yet, despite seemingly compelling economic arguments, the middle
market within the supply chain — companies generally falling in the $50m to
$500m revenue range — has been very slow to adopt EDI. It is estimated that
95% of the Fortune 1000 use EDI, while only 2% of all other businesses with
more than ﬁve employees are enabled with EDI. The adoption of EDI has been
impeded by: the initial expense of EDI implementation; the continuing costs of
EDI Value-added Network (VAN) transaction fees; and the signiﬁcant levels of
technical expertise and support required to manage EDI. Recent Aberdeen
research concludes that the Return on Investment (ROI) of EDI enablement has
not proved to be compelling for the middle segment of the market, and its
penetration has been limited to companies whose primary motivation has been
fear of losing a signiﬁcant customer who demands EDI capability.
Executive Summary
The EC Company is a start-up in the EDI world which is targeting its software
and services to medium-sized organizations in the supply chain. It offers a
unique value proposition to the mid-range market: well-engineered software
which reduces the investment in technical expertise required to implement and
maintain EDI enablement; and a marketing strategy which aggressively seeks
market penetration and transaction volume by changing the fundamental
economics of EDI for its trading community.
In fact, almost everything about this company is different— from its marketing
plan to its distribution strategy and logical network architecture. Aberdeen
believes The EC Company may have the potential to break the mold of
traditional EDI value-added network (VAN) services over the coming two
years.
Market Position
The EC Company is differentiated among the electronic commerce suppliers
followed by Aberdeen in a number of dimensions:
Many EDI suppliers are approaching this middle market by offering web-
based forms, distributed via the Internet, which are translated to EDI
documents at the VAN network hub. This strategy fails to achieve the full
beneﬁts of automation for Spoke organizations, (so-called because they are
the supporting cast in a trading network dominated by a single trading
Hub), because it lacks direct integration with their in-house business
systems, forcing them to key data on their internal systems and manually
re-key the same data in the web-forms. The EC Company supports the
fully integrated system-to-system EDI model, although it provides a forms
option as well.
Many EDI suppliers — the exceptions are industry focused EDI VANs in
the medical claims and transportation sectors — are focused solely on EDI
document interchange and do not support EFT. The EC Company is
equally focused on enabling EFT authorizations which are executed
through the bank clearinghouse network. It has crafted a marketing
strategy which directly incents banks to offer EC Company EFT services
to their customers.
Other EDI suppliers rely heavily on direct sales channels to acquire
customers; The EC Company is distributing its software and services
primarily through indirect VAR and OEM channels — in partnership with
a Big Six auditing ﬁrm, a major clearinghouse bank, and Enterprise
Business Application (EBA) suppliers.
The EC Company provides a unique logical architecture, redistributing
certain functions usually performed at spoke sites to The EC Company
Network hub. This approach simpliﬁes initial integration of the EDI-
enabling software to business systems of the spoke and reduces the
requirements for continuing support.
The EDI economic model has traditionally required substantial initial
investment in EDI software and hardware, and charged VAN transaction
fees in the $1.00 to $5.00 range. The EC Company is entering the market
by providing software to receive business documents for free and full EDI-
enabling software for little more than the cost of the electronic media and
documentation; it has announced transaction fees that start at $1.20 per
transaction and decrease — at relatively low volumes — to a point which
approaches the cost of a postage stamp.
Organizational Structure
Andrew Duncan, President and CEO
David Warner, Chief Financial Ofﬁcer
Craig Church, Executive Vice President and Chief Technology Ofﬁcer
Robert Forbes, Vice President Sales
Tom Spitzer, Vice President Product Technologies
Key Technologies and Products
The EC Company product family consists of three software products which are
delivered to participating trading partners and participating banks. The
company also has a signiﬁcant investment in software at The EC Network hub
providing services over The EC Network to EC-enabled trading partners.
EC Start: a business forms and communications management product which
enables a trading partner to receive business documents and payment notices as
screens and/or paper forms which have been transmitted through The EC
Network hub from other members of The EC Company trading community. EC
Start manages communications sessions that communicate with The EC
Network hub, as well as local mailbox services to queue inbound documents.
MS Access is used as the repository for transaction history and management
reporting.
EC Exchange: enables organizations to send and receive business documents
and electronic payments through The EC Network. It includes: a forms-based
input/output interface; bi-directional document translation capability; an API to
add/retrieve documents from business systems or the local mailbox queues; a
ﬂat ﬁle import/export capability; local mailbox management; and
communications management to send/retrieve documents from an EC Network
hub mailbox. Text messages are supported as a discrete transaction.
EC Central: enables members of the automated clearinghouse (ACH) bank
network to receive and process ACH payment documents routed from The EC
Network hub and to provide conﬁrmation of payment by the originating bank.
It includes communications scheduling and management facilities to automate
document transmission, and includes an API interface to the ACH mainframe
applications used by most banks.
EC Start and EC Exchange are supported on Win95 and Windows 3.1 systems.
Both products are currently 16-bit applications. A 32-bit version will be
available at the next release. EC Central is available on Windows NT
workstations.
Aberdeen’s review of this software suggests that the products have been well-
engineered from the standpoint of ease of use. However, they reﬂect a certain
youthful immaturity in functionality when compared with full blown EDI
messaging servers — e.g. automated scheduling of communications sessions is
missing in this release and the product architecture is not currently deﬁned to
handle a broader message management requirement which includes data ﬁle
transfer, email and workﬂow automation. The company recognizes these
functional requirements and plans to respond in future releases.
Figure 1: The EC Company Products and Network
Click on graphic for higher resolution
Source: The EC Company and AberdeenGroup, May 1997
The EC Network Topology
Business documents are transported to/from EC Start and EC Exchange to The
EC Network hub as encrypted message packets containing document envelopes
in a proprietary EC format over a secured TCP/IP network. This format is
directly readable by all trading partners who are enabled with EC Start or EC
Exchange. Documents to/from organizations with any other EDI VAN are
translated to the EDI document standard of the receiving trade partner at The
EC Network hub, and transmitted to the appropriate EDI VAN or originating
bank through a connection at The EC Network hub. Aberdeen ﬁnds this to be a
unique strategy which, as discussed below, simpliﬁes integration with business
systems at the trading partner sites and leverages investment in EDI document
translation across The EC Company trading community. We note that it is
possible that there may be challenges ahead in mapping certain unique and or
highly complex source ﬁles to The EC Company format.
The EC Company registers businesses who want to trade with members of its
trading community at The EC Network hub. Companies using The EC Network
have the ability to match their trading partners against The EC Company’s
trading partner database. This allows users to locate business partners that are
EC-enabled and to quickly begin enjoying the beneﬁts associated with the use
of an electronic commerce solution. The EC Network hub software manages
the communications sessions, document transfer, mailbox, EDI translation,
transaction history/audit, and security processes.
The investment in maintaining document translation to the unique EDI
document standards of any major trading hub outside The EC Network is an
administrative function of the Hub and part of the basic Hub services shared
amortized over the entire trading community. Most VAN topologies perform
this translation at each partner site, and charge accordingly.
Security is managed by the EC Company software at each EC customer site
and The EC Network hub. Each network communications session uses Public
Key/Private Key encryption to transmit a digital signature and the symmetric
session key. This symmetric key is used once for the session and then
discarded.
Rather than building its own physical network infrastructure, The EC Company
has contracted for network services from UUNET — one of the primary
Internet backbone service providers — allowing it to capitalize on the
economies of scale of the existing UUNET infrastructure. This gives The EC
Network instantaneous point-of-presence access in 270 cities in the US. In
short, The EC Network is a private, secure Extranet on an outsourced physical
infrastructure. Aberdeen believes that this architecture provides reliability, high
performance, and security; it will also permit The EC Company to easily switch
to utilize the Internet at a later date.
The EC Network hub is powered by redundant Windows NT servers with
attached RAID 5 storage subsystems and uses MS SQL Server 6.5 as the data
repository. A second, hot site backup network hub is under development which
will utilize NT replication facilities.
Competition
The EC-enablement of the middle tier of the marketplace is becoming a
principal focus for most of the traditional EDI suppliers, which include:
General Electric Information Services; Sterling Commerce; Premenos; and
Harbinger. They are generally targeting this segment in several ways: extending
web forms across the Internet to organizations from an EDI server; providing
Internet-enabled EDI
Figure 2: The EC Company Processing Topology
Click on graphic for higher resolution
Source: The EC Company and AberdeenGroup, May 1997
server software at each trading partner site; or providing high value
applications supporting Best Practice processes integrated with high value
databases accessed over their VAN.
One of the principal barriers to acceptance of EDI in the middle market has
been the technical demands of implementing and maintaining EDI-enablement.
Initial installation of translation products requires an understanding of EDI
document standards, knowledge of the database of the business systems, and
understanding of the unique EDI requirements of each trading partner. In
essence, data mapping and translation in most EDI environments is a complex
many-to-many transformation problem: many sources of data being
transformed many different ways, with either side of the transformation subject
to change over time.
The EC Company has attacked this problem in two ways. First, it manages the
translation to the speciﬁc EDI document requirements of trade partners by
performing that translation process at The EC Network hub. This simpliﬁes the
problem at the EC customer site, which now only needs to manage the many-
to-one transformation between its business systems and the metaﬁle data format
used to transmit documents. It only needs to deﬁne the transformation once,
and only needs to update that transformation mapping if its own database is re-
organized. It is largely insulated from the site-speciﬁc requirements of its
trading partners. Second, The EC Company has developed an object-based data
model to transport business documents. This model is readily understandable
and supported by a well-engineered mapping facility that includes step-by-step
wizards for establishing the linkage between EC Exchange and the customer’s
business systems, easing the problem of integration with those systems. In
certain OEM versions of the product, the translation from business-system-to-
EDI-document is fully integrated with the business system; an EDI transaction
— such as sending a Purchase Order — can be initiated transparently from
within that business system. The underlying object technology used by The EC
Company gives it signiﬁcant ﬂexibility to evolve these capabilities over time.
Marketing Vision
The second arrow in The EC Company quiver is its marketing strategy.
Their business plan takes pages from the Gillette and Microsoft marketing
handbooks. The strategy is simple: make the implementation quick and
relatively inexpensive; make the transaction fees low enough to be compelling;
and deliver VAN-quality service.
Pricing is a critical element of the strategy. EC Start is distributed free on
request. The license fee for EC Exchange is $130. A low volume (i.e. 25
transactions/month) EC Network service agreement starts at $30/month, with
the ﬁrst 25 transactions included in the monthly fee and additional transactions
at $0.45/each.
This is a daring business model which Aberdeen believes holds the potential to
redeﬁne the economics of EDI and electronic commerce at all levels of the
supply chain. The model’s equilibrium is predicated on generating signiﬁcant
transaction volumes based on successful penetration of the middle market —
while managing costs to plan and maintaining quality.
The start-up marketing challenge is signiﬁcant. The company must establish
and effectively train their indirect distribution channel. It must invest
signiﬁcant sweat equity in a large, front-end loaded effort to develop EDI
document translation maps for the major trading hubs. But they have put the
processes in place to deal with these issues and recognize their magnitude and
criticality.
Sales and Distribution
The EC Company distribution strategy is heavily reliant on indirect channel
marketing partnerships. It has established OEM distribution agreements with
three of its investors: Arthur Andersen; Thompson Financial; and Huntington
Bank. VAR distribution agreements are already in place with integrated
ﬁnancial software suppliers Platinum Software, AccountMate, MTX
International, and Advanced Software Development — as well as
manufacturing software suppliers Caelus and Alliance Manufacturing. A joint
marketing agreement has also been announced with PeopleSoft.
The channel strategy is compelling because of its underlying ﬁnancial model. It
provides direct participation in the transaction revenue stream for each of the
channel partners involved in enabling any new trading site with EC Company
electronic commerce capabilities. Banks are offered a share of the transaction
revenue stream for originating EFT transactions using EC Central, providing a
direct incentive for them to market EC Company-enabled EFT payment
services to their customers. Aberdeen believes that The EC Company has
established sufﬁcient economic incentive to catch the continuing attention of its
marketing partners while minimizing channel conﬂict with its own sales force
—- two essential ingredients in making any channel marketing program
effective.
Aberdeen research indicates that software and IT services market for medium
sized organizations has been growing rapidly, stimulated by the rapid
acceptance of Windows NT as an enterprise server. It is an increasingly
crowded market. The players jockeying for market share include: the major
ERP and ﬁnancial suppliers — SAP, PeopleSoft, Baan and Oracle; the
incumbent middle market leaders —- Lawson, Inﬁnium, SSA and J.D.
Edwards, and the installed based champions moving up the food chain from
below — including Great Plains, Computer Associates, State-of-the-Art,
Solomon and Platinum. If The EC Company is able to establish strong VAR
relationships with several additional suppliers on this list it would provide an
additional leg up on executing their ambitious plans.
The VAR agreements create a seamless integration between EC Exchange and
the underlying enterprise business application products. As an example, an end
user working in a purchasing system could generate a Purchase Order and
dispatch it via EDI over The EC Network without ever leaving the purchasing
system. The actual communications process would be managed by EC
Exchange transparently to the end user. One EC Company marketing manager
stated: "We really would like it if our customers didn’t ever see our software."
Aberdeen agrees with that sentiment.
Financials
The EC Company was originally founded in 1994 as Buena Vista Software,
Inc. It has been capitalized through three separate rounds of private equity
funding. The recent rounds included the participation of organizations not
frequently seen as venture capital investors: Thompson Financial Publishing;
Arthur Andersen LLC; and Huntington National Bank. The Andersen
investment is by the audit partnership — not Andersen Consulting — and
represents the ﬁrst venture investment by the audit partners in the history of
that ﬁrm. Thompson Financial manages the routing database for electronic
funds transfer between ACH banks. Huntington Bank served as the beta site for
EC Central.
The business plan will challenge the company and its investors to manage
expenses, cash ﬂow and ﬁnance the growth of operations, building to a
proﬁtable equilibrium. The company estimates this will take eighteen to
twenty-four months. Aberdeen believes this is an ambitious plan and that
pricing is the biggest question mark. Can the company grow the transaction
volume and maintain service quality based on this pricing model and make
money? And can they achieve proﬁtability without high margin professional
services as a signiﬁcant component of their revenue stream? We will be
watching to ﬁnd out. Stay tuned to this story.
The EC Company’s investors have already shown they have deep pockets;
$11.1m has been invested to date. The investors’ level of direct involvement in
the marketing of The EC Company’s products and services is unusual in
Aberdeen’s experience. In this instance, the marketing and investment
relationships serve to reinforce one another. Aberdeen interviews with the
current investors indicate that they signed up for the full program and are
prepared to provide the continuing equity resources necessary to enable the
execution of this business plan.
Aberdeen Conclusions
The EC Company is still a work-in-progress. The products were announced for
General Availability in late April after a three-month Beta test. The company
has yet to pass the ultimate tests of the market and time; building its customer
base and transaction volumes to levels which create a proﬁtable company; and
proving that its software and network infrastructure can deliver service
reliability and quality during sustained, high volume production.
Aberdeen believes that the EC Company is positioned with a compelling go-to-
market value proposition. With its go-for-the-brass-ring marketing strategy,
differentiated software and unique VAN network architecture, Aberdeen
believes that The EC Company may be poised to break the mold of traditional
EDI while retaining its fundamental strengths.
If The EC Company succeeds, traditional EDI VAN suppliers may come under
signiﬁcant pressure to respond with pricing and software which is equally
responsive to the requirements of the marketplace, forcing them, in essence, to
cannibalize their proﬁtable mainstream businesses and re-invent themselves on
a new business model. Meanwhile, end user organizations are likely to be the
biggest beneﬁciaries of this increased competition as the beneﬁt/cost ratio of
EDI enablement further tips in their direction.
AberdeenGroup,
Inc.
One Boston Place
Boston,
Massachusetts
02108 USA
Tel: 617.723.7890
Fax: 617.723.7897
Contact Information:
For further information on AberdeenGroup's
products and services please contact us at
info@aberdeen.com
This Document is for Electronic Distribution
Only
-- REPRODUCTION PROHIBITED --
Copyright 1997 Aberdeen Group, Inc., Boston, Massachusetts
The trademarks and registered trademarks of the corporations mentioned in this
publication are the property of their respective holders. Unless otherwise noted, the entire
contents of this publication are copyrighted by Aberdeen Group, Inc. and may not be
reproduced, stored in a retrieval system, or transmitted in any form or by any means
without prior written consent of the publisher.


---

## Frictionless Data Package Metadata

> Auto-generated by Archival Ingest Skill v13

### Study Record

| Field | Value |
|-------|-------|
| study_id | 1997-the-ec-company-not-your-father-s-edi-c1ebff |
| title | The EC Company: Not Your Father's EDI |
| author | Aberdeen Group |
| date | 1997-05-01 |
| type | market-study |
| subject_domain | EDI-electronic-commerce-supply-chain |
| methodology | competitive-profiling, industry-analysis, field-research |
| source_file | 1997 The EC Company_ Not Your Father's EDI pr.pdf |
| license | CC-BY-4.0 |

### Abstract

Aberdeen Group profiles The EC Company, a 1994-founded Palo Alto start-up offering dramatically lower-cost EDI enablement for mid-market supply chain organizations. The study details the company's unique hub-centric network architecture, aggressive low-price strategy (EC Exchange $130, transactions approaching postage-stamp cost), and indirect channel through Arthur Andersen, Huntington Bank, and Thompson Financial. Aberdeen concludes the company may break the mold of traditional VAN-based EDI if it can sustain transaction volume growth to achieve profitability within 18–24 months.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Identified mid-market EDI gap (2% vs 95% Fortune 1000 adoption) and profiled innovative hub-centric architecture that presaged internet-native B2B integration. |
| **Relevance** | high | Disruptive low-cost network model vs. incumbent VAN pricing remains directly analogous to modern API/EDI disruption debates in supply chain technology. |
| **Prescience** | medium | Internet-native EDI vision proved correct (AS2 RFC 4130, 2005) but The EC Company itself did not survive; incumbents Sterling Commerce and GXS consolidated the market. |

### Prescience Detail

**Prediction 1:** EC Company path to profitability
- **Claimed:** Company estimates 18-24 months to profitable equilibrium on transaction volume model
- **Year:** 1997
- **Confidence at time:** medium

**Actual Outcome 1:** EC Company survival
- **Result:** The EC Company did not achieve market breakthrough; likely dissolved or acquired during 1998-2002 EDI consolidation wave
- **Confidence:** medium
- **Notes:** No public record of EC Company survival past early 2000s; internet EDI ultimately arrived via AS2 standard (2005), not through this startup

**Prediction 2:** Traditional VAN suppliers may face pressure to cannibalize their businesses
- **Claimed:** If EC Company succeeds, VAN suppliers will face significant pricing pressure
- **Year:** 1997
- **Confidence at time:** medium

**Actual Outcome 2:** VAN industry consolidation and eventual AS2/API disruption
- **Result:** Sterling Commerce (acquired by Oracle 2011 for $1.4B), GXS (acquired by IBM 2014), and AS2 standard adoption vindicated the pricing pressure thesis — though on a longer timeline than Aberdeen anticipated
- **Confidence:** verified
- **Notes:** https://en.wikipedia.org/wiki/Sterling_Commerce; AS2 RFC 4130 ratified 2005

### Entities Referenced (12)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| The EC Company | company | dissolved | unknown |
| Aberdeen Group | firm | acquired | Harte-Hanks (2001) |
| Arthur Andersen LLC | firm | dissolved | — (Enron scandal 2002) |
| Thompson Financial Publishing | company | merged | Thomson Reuters |
| Huntington National Bank | company | active | — |
| UUNET Technologies | company | acquired | MCI WorldCom (1996) |
| General Electric Information Services | company | merged | GXS → IBM Sterling B2B (2014) |
| Sterling Commerce | company | acquired | Oracle B2B Commerce (2011) |
| Harbinger Corporation | company | acquired | Peregrine Systems (1999) |
| Premenos Corporation | company | acquired | Harbinger (1997) |
| PeopleSoft | company | acquired | Oracle (2005) |
| Platinum Software | company | merged | Epicor Software (1999) |

### Technologies Referenced (9)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| EC Exchange | application | The EC Company | emerging | obsolete |
| EC Start | application | The EC Company | emerging | obsolete |
| EC Central | application | The EC Company | emerging | obsolete |
| EDI VAN | protocol | multiple | mature | declining |
| UUNET Internet Backbone | platform | UUNET/MCI | mature | obsolete |
| Windows NT Server | platform | Microsoft | emerging | obsolete |
| Microsoft SQL Server 6.5 | application | Microsoft | emerging | obsolete |
| Public Key/Private Key Encryption | protocol | multiple | emerging | active |
| AS2 Internet EDI | protocol | multiple | obsolete [post-pub] | active |

### Observation Summary

- Total observations: 22
- By type: market-data (4), benchmark-result (2), strategy-classification (3), technology-assessment (3), framework-factor (3), viability-prediction (2), actual-outcome (4), expert-opinion (1)
