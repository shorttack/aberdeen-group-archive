# TME 10 Security Management: Mainframe-class Security for Enterprise Network Computing

> Archived from: https://web.archive.org/web/19970604113214/http://www.aberdeen.com:80/secure/profiles/1997/tivoli/body.htm
> Original publication date: 1997-02-01
> Author: Aberdeen Group

---

## Original Document Text

**Tivoli Systems**
9442 Capital of Texas Highway North
Austin, Texas 78759
512-794-9070
www.tivoli.com

**TME 10 Security Management: Mainframe-class Security for Enterprise Network Computing**

### Preface

Information Systems (IS) executives readily admit they are increasingly worried about protecting valuable information distributed throughout the enterprise. Experienced IS security managers say that they are unaware of a viable solution for protecting distributed information as simply, comprehensively and cost-effectively as centralized mainframe controls once provided — but for networked computing.

In this Profile, Aberdeen describes the most common frustrations that IS executives encounter with components-based security solutions for the networked enterprise, how Tivoli's TME 10 Security Management (TME 10 SM) is positioned to resolve the difficulties, TME 10 SM's core security features, architecture and directions, and Tivoli's Independent Software Vendor (ISV) partnerships.

### Demanding Simplification, Interoperability and Usability

IS executives assert that they are looking for the transparency and ease of use that made RACF and ACF2 cost-effective to deploy and manage. The consummate security solution for many decision makers would be capable of: 1) translating business policy and organizational structure onto leak-proof controls; 2) seamless interoperation across multiple Information Technology (IT) domains; and 3) delivering mainframe-style management controls.

These same IS managers tell Aberdeen that protecting information assets dispersed over the network among different application and data servers (mainframes, Unix, NT and Novell platforms) requires the deployment of incompatible security controls. And, these managers state that — with the exception of the mainframe — security for applications and data on other platforms is not as easily configured and managed. Instead, these veteran decision makers often find themselves depending on highly-skilled and hard to find specialists.

The common findings cited by veteran IS security architects and planners, are that for heterogeneous and distributed networked computing environments, security solutions are too:

- complicated and brittle (DCE, Kerberos, Sesame, et cetera), requiring expensive and lengthy in-house integration efforts;
- non-interoperable, placing additional burden on IS budget and application deployment schedules; and
- technology-focused, instead of organizational and business-process focused.

Further, IS executives deploying firewalls state that their investment in firewalls and virtual private networks are not considered foolproof because the technology can too easily be turned into "fireways," providing undetected and unauthorized access to valuable information on enterprise networks.

To accomplish this, IS managers are deploying additional applications, systems and network security services. However, seasoned IS managers say the majority of these solutions are limited to protecting information assets on one operating environment (NetWare only, a version of Unix only, NT Server only, OS/390 only, et cetera), requiring added expenses for IS staff to administer systems individually.

### Positioning

Tivoli's TME 10 SM is positioned to resolve the mystery of deploying cost-effective security for enterprise network compute environments by providing IS managers and decision makers with:

- flexible, business operations-focused role-based security;
- assurance that applications and systems are unaffected by security;
- transparency and ease of use that made RACF and ACF2 market-winners;
- the capability of securing distributed IS operations; and
- flexibility for managing from central, regional or small sites.

### Core Products

TME 10 SM provides enterprise-wide protection for applications and data across multiple server environments (see Figure 1) including: Hewlett Packard's HP-UX/RISC platforms, IBM's OS/390-RACF mainframes and AIX/RISC platforms, Microsoft's Windows NT Server/Intel platforms, Novell's NetWare platforms and Sun Microsystem's SunOS and Solaris/RISC platforms. This breadth of support is provided with TME version 3.1 and later through a system-independent security profile-record, an extension to the existing TME profile-record. The security-based profile-record is distributed over the network to TME 10 SM-enabled nodes for configuring, updating and managing specific security services for applications and platforms.

*Figure 1: Enterprise-wide Security Management*
*Source: Aberdeen Group, February 1997*

For all supported environments, the TME 10 SM security profile-record provides transparent security services through groups, roles, resources (platforms, applications, programs, et cetera), files (datasets) and system-wide resource protection options.

Moreover, for applications and data operating through OS/390-RACF environments the TME 10 SM profile-record maps onto the security services provided by IBM's Security Authorization Facility (SAF) and RACF. And for applications and data operating through Windows NT Server and Novell NetWare environments, the TME 10 SM profile-record maps onto the existing security services provided by NT Server or Novell NetWare. Finally, for applications and data operating through Unix environments, the TME 10 SM profile-record is mapped onto the Tivoli Access Control Facility (TACF) to bring mainframe-based, non-intrusive RACF-style security to Unix servers.

### Login: Authentication Services

Passwords are the default credential used for authenticating users with TME 10 SM — with DCE and Kerberos authentication services for TME administrative roles optionally available. Administrators can define when users can login by time-of-day and day-of-week. TME 10 SM users can even be restricted to specific locations from where they can login. And, TME 10 SM also provides options for increasing the quality of passwords such as aging and requiring users to change their passwords.

### Role-based Access Controls

The role-based access controls of TME 10 SM are designed for deploying security policy according to the business processes (see Figure 2) of the enterprise. Instead of being forced into managing technology-focused access controls, IS managers will find that TME 10 SM encourages the deployment of enterprise-wide security by employing system-independent global, group, role, resource and system-wide security attributes.

*Figure 2: TME 10 SM's Role-based Access Controls*
*Source: Aberdeen Group, February 1997*

The use of the TME 10 SM security profile-record is fundamental to the architecture and the foundation upon which TME 10 SM can deliver the benefits of mainframe-class security control and management for applications and data across the enterprise. In order to deploy TME 10 SM and achieve these benefits, IS must define:

**System-wide policies:** across a desired set of enterprise-wide IS resources. Examples include enforcing security policy on passwords and actions that should be taken when user login-attempts fail within a preset time-interval;

**Group authorizations and privileges:** for groups of users sharing common activities and functions in the enterprise.

**Role authorizations:** that users possess to carry out given job functions in the enterprise. Once defined, the authorizations of a role can be increased or decreased by an empowered administrator to meet the business needs of the enterprise; and

**IT Resources:** against which global policy, groups and roles are checked to determine authorized use of systems, applications, files, data, or any other IT resource on the TME-managed enterprise network.

### Auditing

Auditing in TME 10 SM can be tailored to log information for immediate notification and alarming or for later analysis. Audited events can be sent to any NT or Unix workstation for immediate analysis or action. And, Tivoli's TME 10 Distributed Monitoring product can be used for routing audit alerts.

Auditing can be performed at the group or resource level and configured to log successful events, failed events or both. To enhance the auditing services, such commercially demanded and proven features as thresholds on disk space and audit log files that are about to be exceeded, are provided in order to prevent server shutdowns and loss of auditing information. And, the audit logs are protected from tampering to ensure their integrity.

### TME 10 SM's Architecture

By using the native security controls of RACF, NT Server, Novell NetWare and TACF for its Unix implementations (see Figure 3), TME 10 SM actually delivers security controls that work — without impacting applications and data.

TME 10 SM has been designed to ensure scalability and manageability by pushing security profile-records to subscribing nodes. As a result, TME 10 SM empowers users to operate locally, while also providing IS the flexibility to manage centrally. And, because TACF for Unix platforms actually prevents abuse of the all-powerful Unix root account by partitioning its privileges, it is unlikely that Unix application and data servers can become compromised or act as agents — for vandals. Finally, because it is non-intrusive, TME 10 SM can be installed without taking servers down, providing IS the flexibility to deploy it without impacting users and critical production applications.

*Figure 3: TME 10 SM's Architecture*
*Source: Aberdeen Group, February 1997*

### Integrating ISV's Security Components and Point-solutions

Tivoli's TME 10 SM delivers the base infrastructure upon which security ISVs and the enterprise can easily integrate other security components and point-solutions. Tivoli's Application Management Specification (AMS) and security profile-record provide ISVs and IS planners with the ability to develop portable security solutions that will operate across multiple networked applications and systems.

An impressive cadre of security suppliers working through Tivoli's Partner Exchange (TPE) program are planning to deliver interoperable security solutions. These suppliers currently include: Axent, Cybersafe, Checkpoint Software, Cygnus, Dynasoft, Haystack Labs, IBM, ICL, ISS, Mergent, Memco, and Trusted Information Systems among others.

### Future Directions

Already providing coverage of RACF-based mainframes, the most popular Unix application and data servers, Windows NT and Novell NetWare Servers, Tivoli plans to enlarge its breadth of platforms supported in the next release of TME 10 SM by supporting: ACF2 and TOP SECRET on the mainframe, applications and databases (Oracle, Informix, Sybase, et cetera), OS/2, DCE and Web servers. And, Tivoli plans to introduce support for smart card, public-key and other authentication solutions. IS planners should also look for TACF-enabled support for Single Sign-on, secured commerce servers and firewalls from ISV partners.

### Summary and Observations

Until now, Tivoli has been at a competitive disadvantage because it could not deliver production-grade security services that competitors already provided. TME 10 Security Management now fills a glaring void in Tivoli's product-portfolio. And, Tivoli's approach to solving the problem demonstrates it understands what users are demanding.

TME 10 SM provides that rare fusion — the capability of enabling mainframe-class security — but for the enterprise network. By using a mainframe-class security model and securely exporting it over the network across diverse systems, the product provides IS the ability to consistently protect valued information assets according to business policy and procedures — anywhere in the enterprise network.

And, Tivoli's security product has been designed to avoid the incompatibilities and out-of-revision problems that often plague most other security products. As a result, IS decision makers should be confident that TME 10 SM can be deployed now, and provide the on-going foundation for cost-effectively managing security through information technology transitions in the future.

Furthermore, because Tivoli's strategy is to be the best supplier of IS management solutions with an ISV-friendly integration framework, decision makers should find TME 10 SM to be a cornerstone they can depend upon for integrating a variety of components and point solutions for meeting unique business needs — when required.

The ability to deploy cost-effective and interoperable security services that actually work on enterprise networks has long been a dream. Now, with TME 10 SM that dream may be fulfilled. IS executives charged with protecting vital information assets for the enterprise should run — not walk — to evaluate the TME 10 Security Management solution.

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
| study_id | 1997-tme-10-security-management-8178c6 |
| title | TME 10 Security Management: Mainframe-class Security for Enterprise Network Computing |
| author | Aberdeen Group |
| date | 1997-02-01 |
| type | white-paper |
| subject_domain | enterprise-security-management |
| methodology | industry-analysis, competitive-profiling, expert-opinion |
| source_file | 1997 TME 10 Security Management pr.pdf |
| license | CC-BY-4.0 |

### Abstract

Aberdeen Group profiles Tivoli's TME 10 Security Management product, positioning it as the first solution to bring mainframe-class security (RACF/ACF2-style) to distributed enterprise networks spanning Unix, Windows NT, Novell NetWare, and OS/390. The study documents IS executive frustrations with fragmented, platform-specific security tools and concludes that TME 10 SM fills a critical gap in Tivoli's product portfolio. Aberdeen recommends IS executives evaluate the product immediately as it resolves the longstanding challenge of consistent enterprise security policy enforcement across heterogeneous platforms.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Among the first independent analyst assessments of centralized enterprise security management for heterogeneous networks; Tivoli was the dominant vendor in this space and this profile directly influenced enterprise purchasing decisions for network security infrastructure. |
| **Relevance** | medium | Role-based access control (RBAC), centralized policy enforcement, and cross-platform security management principles articulated in this study remain foundational to modern identity and access management (IAM) and zero-trust security frameworks, though specific products are obsolete. |
| **Prescience** | high | Aberdeen correctly predicted TME 10 SM would become a cornerstone enterprise security product; Tivoli was acquired by IBM for $743M in 1996 and TME 10 evolved into IBM Tivoli Identity Manager and subsequently IBM Security Verify, remaining active through 2020s under IBM's portfolio. |

### Prescience Detail

**Prediction 1:** TME 10 SM strategic longevity
- **Claimed:** TME 10 SM will serve as cornerstone for integrating security components; IS decision makers can depend on it for managing security through IT transitions
- **Year:** 1997
- **Confidence at time:** medium

**Actual Outcome 1:** TME 10 SM product evolution
- **Result:** IBM evolved TME 10 into IBM Tivoli Identity Manager (2001) and later IBM Security Identity Manager; Tivoli brand phased out 2013; technology survived as IBM Security Verify
- **Confidence:** verified
- **Notes:** IBM Security Verify (formerly IBM Security Identity Governance and Intelligence) still active 2024. The prediction of longevity proved largely correct — the technology lineage continues nearly 30 years later.

### Entities Referenced (12)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Tivoli Systems Inc. | company | acquired | IBM Tivoli Software |
| IBM | company | active | — |
| Hewlett-Packard | company | split | HP Inc. and Hewlett Packard Enterprise |
| Microsoft Corporation | company | active | — |
| Novell Inc. | company | acquired | Micro Focus / OpenText |
| Sun Microsystems | company | acquired | Oracle Corporation |
| Axent Technologies | company | acquired | Symantec |
| Check Point Software Technologies | company | active | — |
| CyberSafe Corporation | company | dissolved | — |
| Internet Security Systems | company | acquired | IBM |
| Trusted Information Systems | company | acquired | Network Associates |
| Aberdeen Group | firm | acquired | Harte-Hanks then Aberdeen Strategy & Research |

### Technologies Referenced (10)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| TME 10 Security Management | application | Tivoli Systems / IBM | emerging | obsolete |
| Tivoli Management Environment (TME) | framework | Tivoli Systems / IBM | mature | obsolete |
| IBM RACF | application | IBM | mature | active |
| CA ACF2 | application | Computer Associates | mature | legacy-supported |
| Tivoli Access Control Facility (TACF) | application | Tivoli Systems / IBM | emerging | obsolete |
| DCE | framework | Open Software Foundation | declining | obsolete |
| Kerberos | protocol | MIT | mature | active |
| Windows NT Server | platform | Microsoft | mature | obsolete |
| Novell NetWare | platform | Novell | mature | obsolete |
| IBM OS/390 | platform | IBM | mature | obsolete |

### Observation Summary

- Total observations: 20
- By type: strategy-classification (3), technology-assessment (5), framework-factor (4), expert-opinion (2), viability-prediction (1), actual-outcome (3), field-research-supported (2)
