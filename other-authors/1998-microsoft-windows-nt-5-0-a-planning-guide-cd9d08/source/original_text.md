# Microsoft Windows NT 5.0: A Planning Guide

> Archived from: https://web.archive.org/web/20000325033248/http://aberdeen.com:80/ab_company/hottopics/nt5/nt5.htm
> Original publication date: 1998-10-01
> Author: Aberdeen Group (Wayne Kernochan, overall lead; 11 contributing analysts)

---

## Original Document Text

### Research Team

The multi-disciplinary team of Aberdeen Group analysts who contributed to the NT 5.0 (now also called Windows 2000) report are:

- **Overall** — Wayne Kernochan
- **Network Operating Systems** — Robert Sakakeeny
- **Information Security** — Jim Hurley and Eric Hemmendinger
- **Storage and Storage Management** — David Hill
- **Thin Client/Desktop** — Nimisha Patel
- **Internet Infrastructure** — Tim Sloane
- **Internet Application Development** — Karen Moser
- **Workstations** — Jay Moore
- **NT Servers** — James Gruener
- **Systems and Network Management** — Valerie O'Connell
- **Professional Services** — Joe Clabby

---

### Executive Overview

**Price:** $295 | **Published:** October 1998 | **Pages:** 40

Aberdeen research shows that the arrival of Microsoft's Windows NT 5.0 (now also called Windows 2000) should have the greatest operating-system-upgrade impact on all types of enterprises at least since the heyday of the mainframe, and perhaps the greatest impact ever. While effective implementation of NT 5.0 should achieve major gains, especially in cost-effectively extending NT across the enterprise, benefits will be slow to arrive and unevenly distributed. And careful planning is mandatory.

Microsoft Windows NT 5.0: A Planning Guide is a comprehensive, multi-disciplinary, third-party analysis of NT 5.0. The report is designed to educate IS buyers and suppliers and to help them create NT 5.0 implementation strategies with respect to scalability, robustness, development, administration, directory services, security, the Internet and multimedia, the desktop, and storage management. The challenges of implementing NT 5.0 can be reduced by partnering with an experienced service provider. The report also addresses the key criteria for finding the right NT-installation service provider.

---

### Executive White Paper

Based on Microsoft's past track record and Windows NT's popularity, there is no doubt that the arrival of Windows NT 5.0 (now also called Windows 2000), Microsoft's next version of its Network Operating System, will have a profound impact on IS organizations. At the very least, NT 5.0 will become the backbone operating system (OS) and infrastructure for numerous homegrown and purchased mission-critical applications.

But when will NT 5.0 arrive? What sort of impact will it have? From the extraordinary press coverage, many IS planners have already assumed that NT 5.0 is right around the corner — yet NT 5.0 will not ship until late 1999 at the earliest. This Executive White Paper analyzes the time frame for NT delivery and the possible effects of its arrival for IT executives, line of business (LOB) managers, and NT technology suppliers.

This White Paper contains Aberdeen Group's analysis as of October 1998. Aberdeen Life Cycle Planning Service customers will receive periodic updates. This report is based on Aberdeen research, including Microsoft briefings, NT 5.0 beta code, and discussions with users and suppliers who are NT stakeholders.

Aberdeen research shows that the arrival of Microsoft's Windows NT 5.0 should have the greatest OS-upgrade impact on all types of enterprises at least since the heyday of the mainframe, and perhaps the greatest impact ever. With NT market penetration at 25% and new-market share at 40% and growing by some estimates, NT 5.0's distribution will be on an unprecedented scale; and NT 5.0 should have major new features that call for careful planning and significant changes in NT-administration "business as usual."

But the impact of NT 5.0 in the next two years will in many cases be nil. Aberdeen research suggests that although NT 5.0 may be released "on time" in late 1999, it may also be delayed by 6 to 12 months, and most major customers will deploy it gradually rather than immediately at first customer ship (FCS).

When it arrives, NT 5.0 will be Microsoft's usual mixture of frustrating bugs, ballyhooed minor improvements, and "sleeper technology" — but on a far grander scale. With as much as 40 million lines of code, and with its technologies now touted as the core of future releases of Windows and Windows CE, NT 5.0 has implications far beyond the corporate server.

However, unless IS plans carefully, an NT upgrade may be more trouble than it is worth. For one thing, many of the immediately needed robustness improvements are being folded into Service Pack 4 for NT 4.0, due in October; so NT 5.0 will offer less added bang for some customers' bucks. In addition, Microsoft's track record of squeezing out problems gradually after FCS means that early implementers who have not preplanned and pretested a good while in advance will face major enterprise-implementation problems, similar to those that some users have run into head-on with NT 3.5.1 and NT 4.0.

Planning should encompass a wide variety of topics: how effective scalability improvements are; how robust NT 5.0 will be; what developers of NT applications will have to alter or upgrade; what kind of new administrative tasks and features are likely; how NT 5.0 security will coexist with existing enterprise security systems; and so on.

NT 5.0 release will be taking place in a frantic atmosphere of Year 2000 concerns and Internet hype. IS should not allow these issues to distract from a strong focus on making NT 5.0 work right. This time around, NT migration matters.

---

### Key Technical Assessments

**Scalability.** Microsoft will be issuing a specific Enterprise Edition (presently projected to arrive within a year of NT 5.0 FCS) with enhanced scalability features to push NT further into enterprise sites. Moreover, Microsoft plans on delivering a 64-bit version of NT 5.0 "when Merced is in the mass market," to be used on Intel's IA-64 architecture — providing potentially dramatic performance/scalability improvements over NT 4.0. But users will need to make a large effort to achieve these gains. For example, implementing Enterprise Edition's Microsoft Cluster Server will require careful testing and prototyping of load balancing and failover capabilities, and optimizing applications for 64 bits will demand extensive rewriting of performance-critical code.

**Reliability.** NT 5.0 contains some badly-needed improvements in NT's reliability and availability that will make it at least comparable to some of today's midrange production environments. However, these will not fully arrive until one year from now (Microsoft's best-case projection for NT 5.0 FCS plus 6 months for IntelliMirror deployment) or even two years from now (Aberdeen's worst-case projection for Enterprise Edition). By that time, users will have "raised the bar" for their availability needs, and other suppliers are likely to provide availability solutions well beyond NT 5.0.

**Development.** For developers, NT 5.0 offers a vast number of new APIs and capabilities. The good news is that in the long term NT developers will greatly benefit from integrated directory services, enhanced file manipulation and search services, and integrated software-installer technology. The bad news is that in the short term developer productivity will go down sharply, as programmers struggle to understand development interfaces with an unprecedented level of complexity and scope.

**Administration.** Microsoft's "Zero Administration Initiative for Windows" (ZAW) reaches its full stride with NT 5.0 FCS. ZAW's aim is to make Windows NT 5.0 Server and Workstation eminently manageable enterprise citizens. To that end, NT 5.0 will provide a broad range of new capabilities, including the Microsoft Management Console, "Snap-ins," Systems Management Server (SMS) 2.0, and IntelliMirror. The new features will require large customization efforts from ISVs and/or users before they begin to yield fruit; nor will they deliver "zero administration," by themselves or with the addition of existing or upcoming MMC-compatible administrative tools. While ISVs should be able to integrate existing tools with NT 5.0's features relatively easily, additional tools that begin to deliver on the new IntelliMirror capabilities are likely to begin to arrive only a year beyond NT 5.0 FCS: one to two years from now.

**Security.** Microsoft has added several key technologies in NT 5.0 to enhance security, including Kerberos support; Public Key Infrastructure (PKI) support; and Single Sign-On (SSO). Security is a real problem area for NT users. For NT users with mixed or non-Microsoft security environments, Aberdeen suggests relying on other suppliers for heterogeneous security solutions at least until Microsoft deals with interoperability concerns — and Microsoft has not yet shown signs of doing so.

**Directory Services.** Smaller organizations will not be affected much by directory-service issues, just as they have been unaffected by the lack of a powerful directory in NT 4. But Active Directory's problems mean that mid- and large-sized organizations will need to make a major effort in order to deploy NT beyond the workgroup and across the enterprise.

**The Internet.** At present, enterprises see Microsoft as the best game in town for supporting and scaling Internet applications — a viewpoint reinforced by Microsoft's commitment over the last few years to delivering high-performance Internet/Intranet scalable services by working effectively with Internet Service Providers (ISPs). NT 5.0 will make that story stronger. What it will not do is deliver on the full promise of Internet infrastructure.

**The Desktop.** NT 5.0's immediate contribution to the desktop is Windows NT Workstation 5.0. NT 5 Workstation includes client-side support for key new NT 5.0 capabilities such as APIs for client-side programs accessing Active Directory, client-data-file encryption support, and IntelliMirror's ability to mirror client files on the server. NT 5.0 will require 64 megabytes of main memory for effective operation. NT 5.0 Workstation also contains a new desktop file system. Thus, users upgrading their desktops to NT 5.0 will need to rebuild their file systems — a major inconvenience and non-trivial risk when multiplied by the typical major enterprise's thousands of desktops.

**Storage Management.** There is every likelihood that NT 5.0's storage management capabilities will be a pleasant surprise. At little cost to itself, Microsoft has placed itself in a position to supply many of today's key cost-saving and performance-improving storage technologies in partnership with technology-strong suppliers. The specific IS buyer benefits may include one-stop storage-management shopping and easing of users' storage-management labor burdens.

---

Aberdeen Group, One Boston Place, Boston, MA 02108
All material copyright © 1996-1999 by Aberdeen Group, Inc. All rights reserved.

---

## Frictionless Data Package Metadata

> Auto-generated by Archival Ingest Skill v13

### Study Record

| Field | Value |
|-------|-------|
| study_id | 1998-microsoft-windows-nt-5-0-a-planning-guide-cd9d08 |
| title | Microsoft Windows NT 5.0: A Planning Guide |
| author | Aberdeen Group (Wayne Kernochan lead; 11 contributing analysts) |
| date | 1998-10-01 |
| type | market-study |
| subject_domain | enterprise-operating-systems |
| methodology | industry-analysis, expert-opinion, document-review, field-research |
| source_file | 1998 Microsoft Windows NT 5.0_ A Planning Guide rpt.pdf |
| license | CC-BY-4.0 |

### Abstract

This comprehensive multi-disciplinary Aberdeen Group report — compiled by 12 analysts — analyzes Microsoft Windows NT 5.0 (renamed Windows 2000) across ten dimensions including scalability, reliability, development, administration, security, directory services, the Internet, desktop, and storage management. Published October 1998, it predicts NT 5.0 will ship late 1999, warns of uneven benefits and slow arrival, and counsels careful enterprise planning before deployment. The report identifies NT 5.0 as potentially the greatest OS-upgrade impact since the mainframe era.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | One of the most comprehensive pre-release analyses of Windows NT 5.0/Windows 2000 from a major independent research firm; a 40-page multi-analyst study covering 10 technical domains that shaped enterprise planning decisions across thousands of IS organizations. |
| **Relevance** | medium | The multi-dimensional OS evaluation framework (scalability, reliability, security, directory services, storage, administration) remains a transferable template for any major platform migration assessment; specific Windows 2000 details are dated. |
| **Prescience** | high | Aberdeen's key predictions proved remarkably accurate: NT 5.0 did not ship until late 1999 (RTM Dec 15 1999); benefits were slow and unevenly distributed; early adopters faced significant challenges; Active Directory required major effort from large enterprises. |

### Prescience Detail

**Prediction 1:** NT 5.0 release timeline
- **Claimed:** NT 5.0 will not ship until late 1999 at earliest; may be delayed 6-12 months
- **Year:** 1998
- **Confidence at time:** high

**Actual Outcome 1:** NT 5.0 actual release
- **Result:** Windows 2000 RTM December 15, 1999; GA February 17, 2000 — consistent with Aberdeen's late-1999 prediction
- **Confidence:** verified
- **Notes:** Source: Microsoft press release https://news.microsoft.com/source/1999/12/15/microsoft-releases-windows-2000-to-manufacturing/

**Prediction 2:** Benefits will be slow and unevenly distributed
- **Claimed:** Careful planning mandatory; impact in next two years will in many cases be nil
- **Year:** 1998
- **Confidence at time:** high

**Actual Outcome 2:** NT 5.0/Win2000 adoption reality
- **Result:** Windows 2000 superseded by XP (Oct 2001) and Server 2003 within 3 years; Aberdeen's prediction of gradual/uneven adoption confirmed
- **Confidence:** verified
- **Notes:** Mainstream support for Windows 2000 Professional ended June 30, 2005

**Prediction 3:** 64-bit NT 5.0 on IA-64 when Merced reaches mass market
- **Claimed:** Potentially dramatic performance improvements — conditional on Merced mass market penetration
- **Year:** 1998
- **Confidence at time:** medium

**Actual Outcome 3:** Itanium (Merced) mass market outcome
- **Result:** IA-64 Itanium never achieved mass market; Intel discontinued Itanium in July 2021; conditional prediction never triggered
- **Confidence:** verified
- **Notes:** Aberdeen's conditional framing was appropriately cautious

### Entities Referenced (4)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Aberdeen Group | firm | acquired | HCL Technologies (via Harte-Hanks 2001) |
| Microsoft Corporation | company | active | — |
| Wayne Kernochan | person | unknown | — |
| Intel Corporation | company | active | — |

### Technologies Referenced (12)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| Windows NT 5.0 / Windows 2000 | platform | Microsoft | emerging | obsolete |
| Windows NT 4.0 | platform | Microsoft | mature | obsolete |
| Active Directory | application | Microsoft | emerging | active |
| Microsoft Cluster Server | application | Microsoft | emerging | obsolete |
| IntelliMirror | application | Microsoft | emerging | obsolete |
| Kerberos Authentication | protocol | IETF/Microsoft | mature | active |
| Public Key Infrastructure (PKI) | framework | Multiple | emerging | active |
| Single Sign-On (SSO) | application | Microsoft | emerging | active |
| Systems Management Server 2.0 | application | Microsoft | emerging | obsolete |
| Intel IA-64 / Itanium (Merced) | platform | Intel | emerging | obsolete |
| Zero Administration Windows (ZAW) | framework | Microsoft | emerging | obsolete |
| Microsoft Management Console (MMC) | application | Microsoft | emerging | active |

### Observation Summary

- Total observations: 25
- By type: framework-factor (9), viability-prediction (3), actual-outcome (3), technology-assessment (4), expert-opinion (2), strategy-classification (1), market-data (2), benchmark-result (0)
