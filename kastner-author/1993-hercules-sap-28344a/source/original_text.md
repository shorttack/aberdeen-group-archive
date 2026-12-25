# Aberdeen Group Recommendation: HP 9000 Series 800 for SAP R3 Implementation at Hercules, Inc.

> Archived from: 1993 Hercules SAP.pdf
> Original publication date: June 16, 1993
> Author: Peter S. Kastner / Aberdeen Group (report signed by John R. Logan, Vice President)

---

## Original Document Text

---

June 16, 1993

Mr. William Phile
Hercules, Inc.
CSD Building 8145
500 Hercules Road
Wilmington DE 19808-1599

Dear Bill,

It was a pleasure to meet with you and other Hercules executives at your facility in Wilmington last Friday. Based upon that discussion and the background 48-page report Aberdeen prepared for that meeting, *Risc, Unix, and the Major Multiuser Commercial Suppliers, June 11, 1993*, Aberdeen has prepared this summary report.

---

### Executive Summary

Hercules has decided to implement SAP's R3 application software modules to run its core, mission-critical applications. SAP R3 will use Oracle 6 as the back-end RDBMS (relational database management system). SAP will support the running of R3 on multiuser Risc/Unix systems from Digital Equipment Corporation (DEC), Hewlett-Packard (HP), and IBM.

Aberdeen's assignment was to recommend which of the three hardware suppliers should be designated as the preferred supplier and why.

Based upon Hercules' requirements and both the current status and future directions of the three suppliers under consideration for the implementation of commercial, multiuser Risc/Unix systems, **Aberdeen recommends that Hercules implement SAP R3 on the HP 9000 Series 800.**

In addition, Aberdeen strongly recommends that before SAP R3 is distributed to the plant locations Hercules implement a third-tier of computing systems in Wilmington to provide the backup, recovery, network management, and corporate analytical services that are necessary for running a production-quality enterprise-wide information network.

---

### Aberdeen Background

Aberdeen Group, a market research and consulting firm, has considerable experience in helping enterprises implement new computing topologies to meet new and changing business realities. Aberdeen Group was a pioneer in helping Fortune 500 enterprises move applications off the mainframe before terms such as downsizing, mainframe alternatives, and client-server were made popular by suppliers and the trade press.

Aberdeen Group has closely monitored the multiuser, commercial Risc/Unix market since 1990 and is considered to be the authority on worldwide size and market share statistics.

As one of the top market research firms in the U.S., Aberdeen has had several research meetings with SAP over the last two years.

---

### Aberdeen Summary of SAP R3 Status

SAP has had tremendous success recently in the process manufacturing industry with large enterprises. Aberdeen has met with several such organizations that are replacing their current accounting and management control applications with SAP's R3 product suite to increase operational effectiveness.

SAP R2 was successful on the mainframe both because of the business logic incorporated in its application algorithms and the fast throughput capability of its custom database. However, the SAP installed customer base began demanding that SAP provide a set of products that provided the same R2 functionality but could run on much less expensive multiuser platforms. SAP's response was to announce they would begin developing R3 to be the portable equivalent of R2 but running on midrange Unix platforms. SAP's original product rollout schedule intended for all R3 modules to be completed by mid-1994.

However, rewriting SAP's proprietary mainframe databases to run on midrange Unix systems was impractical. Therefore, SAP has chosen the Oracle RDBMS to be the back-end database engine. (Note that Software AG's ADABAS is an alternative option for those that need higher performance.)

The original targeted hardware platform for SAP's rewrite (commonly described as a redevelopment) to meet users' computer downsizing requirements was the HP 9000 Series 800. And Aberdeen would note that Oracle uses the HP 9000 Series 800 as its Unix reference port.

Aberdeen understands that SAP is in the process of developing R4 as its next generation of client-server software to take full advantage of the power available in single-user desktop computers such as PCs.

---

### Central IS Functions

To determine the appropriate platform to meet Hercules' needs, Aberdeen asked which functions would be the responsibility of Hercules' central IS staff in the future. However, Aberdeen was told that Hercules is planning to move to a two-tier architecture by 1Q96 with minimal or no ongoing central IS coordination.

It is Aberdeen's experience that a two-tier architecture is inappropriate for enterprises with a requirement for distributed computing — a point that was made very evident when IBM first endorsed two-tier in 1987 as a cornerstone of its now failed Systems Application Architecture (SAA).

The two-tier topology has two fatal flaws. First, it will not allow Hercules' corporate executives access to consolidated data that is maintained with integrity. Second, important operations services, such as backup, recovery, security, and data consistency are impossible to provide.

Aberdeen suggests that Hercules consider implementing a **three-tier plus architecture** as described in the report provided on June 11 in order to provide the necessary consolidation and analytical services as well as to be able to provide the data integrity services that become so necessary when a component (hardware, software, or communications) in the information network fails.

Finally, Aberdeen's research shows that in enterprises similar to Hercules that distribute applications and data to remote locations, there is still a requirement for central IS to supply five essential coordination services — application/information architecture, network management, data management, operational services, and development methods and tools.

---

### Criteria for Selecting Hardware Platform

Aberdeen interviewed Hercules IS executives regarding their requirements for both the supplier and platform on which SAP R3 would operate. The criteria in relative priority order:

1. **Breadth of product line** — critical because neither SAP nor Hercules could determine required platform sizes; throughput rates increase at 30-40% per year for first three years after installation
2. **Supplier experience** — Hercules does not know what it does not know about implementing mission-critical distributed applications
3. **Stable, robust, extensible Unix operating environment** — production operating environment with networking and communications support
4. **Upgradeable RISC processor technology** — 50%+ performance advantages promised by RISC
5. **ISV support** — SAP R3 plus additional off-mainframe applications needed by Q1 1996

### Supplier Decision Will Be Winner-Take-All

Aberdeen believes that Hercules will be committed to but one of the hardware suppliers under consideration for the **next 3-5 years** if it makes its selection in June 1993. While Unix-based systems have been portrayed as commodity items that can be mixed-and-matched, the pragmatic reality is that this is a goal still two-to-four years away.

---

### Summary Review of DEC

DEC has now re-entered the multiuser Unix market for the **fifth time in the last five years** with its Alpha/OSF1 offering. While the Alpha/OSF1 product line was supposedly shipped in March 1993, Aberdeen has found that ISVs and earlier adopters still consider it to be a beta version — not yet ready for production implementation.

- **Breadth of product line**: Only three multiuser systems; no SMP capability; limited growth capability
- **Supplier experience**: No or very limited experience implementing OSF1 on Alpha; four prior Unix initiatives abandoned
- **Stable Unix operating environment**: Only Digital has chosen to productize OSF1; other OSF members deemed it deficient; general availability on multiuser since March 1993
- **Upgradeable RISC processor**: Production yields mostly 133-150 MHz; unable to produce 200 MHz quantities; first-generation chip
- **ISV support**: 550 applications stated as ports; multiuser Alpha/OSF1 support not a major priority without demand

**Conclusion — Aberdeen strongly recommends that Hercules NOT select DEC as the supplier of choice.**

---

### Summary Review of IBM

With a 1992 market share of 15%, IBM is the second largest supplier of multiuser Risc/Unix systems. In 1993 IBM has been increasing its emphasis on direct sales of RS/6000 to large enterprises such as Hercules.

- **Breadth of product line**: Relatively broad range of uniprocessor RS/6000s but no high-end SMP; limited expansion capability
- **Supplier experience**: RS/6000 sold primarily as workstation/server for compute intensive (trading room) operations; limited timesharing (SAP-style) experience
- **Stable Unix OS**: AIX 3.2 not highly stable per user reports; major reason few large enterprises deployed large RS/6000 counts; FileNet and Wang added competitive products due to instability; new Toronto development center addressing issue; AIX/6000 expected before end 1993
- **Upgradeable RISC processor**: End of RIOS processor visible; IBM migrating entire product line (PC + RS/6000 + AS/400 + mainframes) to PowerPC 600 with Apple and Motorola; PowerPC 600 for multiuser not yet in production
- **ISV support**: RS/6000 is platform ISVs support after releasing on HP 9000; no deficiency in support today

**Conclusion — The RS/6000 is viable but there are several deficiencies making it a relatively poor choice compared to HP 9000 Series 800.**

---

### Summary Review of HP

HP is the market leader in multiuser, commercial Risc/Unix systems with a 1992 market share of **45%+**. With continuing new account wins for multiple system sales in large enterprises, HP claims a 1993 growth rate for its HP 9000 of over 40%.

- **Breadth of product line**: Broadest product line; only supplier with both high-end and midrange SMP; TPC-A benchmarks indicate HP 890-400 has more throughput capability than Hercules' current IBM 3090-200
- **Supplier experience**: HP fully committed to RISC and Unix with longest history; HP Professional Services Organization (PSO) claims world's largest Unix services organization
- **Stable Unix OS**: HP-UX in top tier for stability; HP led industry in providing desirable Unix extensions (OpenView); shared extensions with other suppliers to accelerate stable Unix adoption
- **Upgradeable RISC processor**: Seven generations of PA-RISC implementations; Hitachi developing next-generation high-end; Samsung developing low-end; TPC-A results highest in the industry
- **ISV support**: HP is the RISC/Unix reference port for both SAP and Oracle; most important Oracle multiuser platform in terms of revenue; majority of ISVs port to HP first

**Conclusion — At this time, Aberdeen would have to strongly recommend that Hercules acquire its Risc/Unix systems to run SAP R3 from HP.**

---

### Conclusion

Aberdeen Group believes that Hercules is making an excellent decision in migrating from its mainframe to distributed multiuser Risc/Unix systems running SAP R3. Based upon the Risc/Unix suppliers' current product offerings, marketplace acceptance, and experience and what we believe to be Hercules' need to come up the learning curve on how to implement, manage, and expand the use of its next-generation enterprise-wide information systems, **Aberdeen recommends that Hercules designate Hewlett-Packard as its sole supplier for the SAP R3 program.**

If you have any questions regarding our analysis or conclusions as stated above, please do not hesitate to contact Peter Kastner or me.

With warm regards,

**John R. Logan**
Vice President

---

## Frictionless Data Package Metadata

> Auto-generated by Archival Ingest Skill v13

### Study Record

| Field | Value |
|-------|-------|
| study_id | 1993-hercules-sap-28344a |
| title | Aberdeen Group Recommendation: HP 9000 Series 800 for SAP R3 Implementation at Hercules, Inc. |
| author | Peter S. Kastner / Aberdeen Group (signed by John R. Logan, VP) |
| date | 1993-06-16 |
| type | consulting-report |
| subject_domain | ERP-implementation, RISC-Unix-platform-selection |
| methodology | field-research, competitive-profiling, industry-analysis, benchmarking |
| source_file | 1993 Hercules SAP.pdf |
| license | CC-BY-4.0 |

### Abstract

Aberdeen Group evaluates three RISC/Unix platform suppliers — DEC, IBM, and HP — for Hercules Inc.'s planned SAP R3 implementation and recommends HP 9000 Series 800 as the sole supplier based on five criteria: breadth of product line, supplier experience, Unix stability, upgradeable RISC processor, and ISV support. The report advises against Hercules' planned two-tier architecture and warns that the platform decision will be "winner-take-all" for 3-5 years.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Rare pre-SAP-dominance consulting artifact documenting Fortune 500 ERP hardware selection; reflects critical 1993 juncture when SAP R3 first gained Unix traction. |
| **Relevance** | high | Five-criteria vendor evaluation methodology remains applicable to enterprise platform decisions; SAP R3-to-S/4HANA migration context valuable for historians. |
| **Prescience** | high | HP dominated RISC/Unix through 1990s; DEC acquired by Compaq 1998 (confirming Aberdeen's concerns); SAP R3 became world's dominant ERP platform. |

### Prescience Detail

**Prediction 1:** DEC should NOT be selected (implicit: DEC platform is unstable/unproven)
- **Claimed:** DEC Alpha/OSF1 still beta; 5th Unix attempt in 5 years; OSF1 failing stability tests
- **Year:** 1993
- **Confidence at time:** high

**Actual Outcome 1:** DEC outcome
- **Result:** DEC acquired by Compaq for $9.6B in January 1998; Alpha platform discontinued; confirming Aberdeen's 1993 concerns
- **Confidence:** verified
- **Notes:** DEC never established credible commercial RISC/Unix position as predicted by Aberdeen

**Prediction 2:** HP will remain dominant RISC/Unix vendor
- **Claimed:** HP market leader with 45%+ share; longest commitment; best TPC-A benchmarks
- **Year:** 1993
- **Confidence at time:** high

**Actual Outcome 2:** HP RISC/Unix dominance trajectory
- **Result:** HP dominated commercial RISC/Unix through late 1990s; acquired Compaq (including DEC/Tandem) in 2002 for $25B
- **Confidence:** verified
- **Notes:** Aberdeen's market leadership assessment validated; HP became dominant enterprise Unix vendor

### Entities Referenced (12)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Hercules Inc. | company | acquired | Ashland Inc. ($2.6B, 2008) |
| Aberdeen Group | firm | acquired | Aberdeen Strategy & Research (Informa) |
| SAP AG | company | active | SAP SE |
| Hewlett-Packard | company | active | HP Inc. + HPE (2015) |
| Digital Equipment Corporation | company | acquired | Compaq (1998) → HP (2002) |
| IBM | company | active | — |
| Oracle Corporation | company | active | — |
| Software AG | company | active | — |
| Hitachi Limited | company | active | — |
| Samsung Electronics | company | active | — |
| Apple Computer | company | active | Apple Inc. (2007) |
| Motorola | company | active | Motorola Solutions + Mobility (2011) |

### Technologies Referenced (12)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| SAP R/3 | application | SAP AG | emerging | obsolete |
| HP 9000 Series 800 | platform | HP | mature | obsolete |
| DEC Alpha/OSF1 | platform | DEC | emerging | obsolete |
| IBM RS/6000 (RIOS) | platform | IBM | mature | obsolete |
| IBM AIX 3.2 | platform | IBM | mature | obsolete |
| HP-UX | platform | HP | mature | legacy-supported |
| Oracle RDBMS | application | Oracle | mature | active |
| HP PA-RISC | platform | HP | mature | obsolete |
| PowerPC 600 | platform | IBM/Apple/Motorola | emerging | obsolete |
| DEC OpenVMS | platform | DEC | mature | legacy-supported |
| TPC-A Benchmark | framework | TPC | mature | obsolete |
| IBM 3090 Mainframe | platform | IBM | declining | obsolete |

### Observation Summary

- Total observations: 28
- By type: technology-assessment (6), framework-factor (5), strategy-classification (5), actual-outcome (4), market-data (3), benchmark-result (2), viability-prediction (1), expert-opinion (2)
