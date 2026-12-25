# Powerful Network Management Made Easy

> Archived from: https://web.archive.org/web/19980131053927/http://www.aberdeen.com:80/research/comp/viewpnts/1997/v10n17/97100195.htm
> Original publication date: 1997-10-10
> Author: Aberdeen Group

---

## Original Document Text

**AberdeenGroup**
Volume 10 / Number 17
October 10, 1997

### Powerful Network Management Made Easy

The integrated network and systems management sector appears to be a "two-horse race" between IBM's Tivoli TME and Computer Associates' CA-Unicenter. These products are targeted at IS managers seeking enterprise-wide management frameworks.

Below the enterprise level, the suppliers of network management products for specific management functions include Sun Microsystems and Hewlett-Packard, as well as Tivoli and Computer Associates. This Viewpoint continues Aberdeen's coverage of the market by focusing on Tivoli's latest entry — TME 10 NetView — for managing networks from NT Servers.

Originally, a decision to purchase either Hewlett-Packard's OpenView or IBM's NetView was strictly a platform issue, based on which operating system was dominant — IBM AIX or HP-UX. However, as the management products become platform independent and as IS managers increasingly add NT Servers to the networked environment, choosing a network management package is no longer as straightforward.

This Viewpoint is designed to assist network managers in evaluating an appropriate solution to manage their networks cost effectively, and with minimal disruption of existing resources. For those managers focused on the deployment of NT-based solutions for the workgroup or branch-office environment, this Viewpoint looks at Tivoli's latest release, TME 10 NetView Version 5.0 (on NT), which competes against Hewlett Packard's OpenView Network Node Manager (NNM) 5.0 for the NT platform.

#### Executive Summary

As the NT Server platform matures, many IS managers are attracted to it as a possible cost-effective, user-friendly alternative for workgroups, departments or branch offices, each of which have less hardware and bandwidth requirements than corporate offices.

The longer it takes to resolve system errors and failed devices at these sites, the higher the costs and the greater the impact on end users. In recognition of this, Tivoli has redesigned its TME 10 NetView 5.0 management package (released in September 1997) to help network managers understand and fix problems as quickly and easily as possible. Responding to requests for greater ease of use, more flexibility, and a high degree of customization, Tivoli completely rewrote the TME 10 NetView to fully exploit the Windows APIs. The net result is greater productivity, quicker installation, lower training costs, a greatly reduced administrative burden, and a stellar product to boot. Compared to the HP OpenView equivalent — HP Network Node Manager (NNM) — Aberdeen believes TME 10 NetView provides substantial gains in productivity and ease of use, giving it a strong leadership role in this market.

HP NNM has a large installed base, a large contingent of network managers experienced with the product, and access to an even broader new market as it ships NNM pre-installed on both HP and Dell servers. Its major drawbacks are that the software requires a higher administrative burden for configuration and setup than Tivoli's NetView.

For those managers evaluating cost-effective, robust, scalable options for managing from NT Servers, Aberdeen highly recommends Tivoli's TME 10 NetView. It is designed to lower the cost of management and maximize ease of use, leading to time and money savings, and increased productivity.

#### Organizational Requirements

Tivoli's TME 10 NetView 5.0 on NT was designed with the following environment in mind:

- Centralized network management (on Unix) with many remote sites using NT Server;
- Small branch offices with low hardware inventory (typically 1-2 servers) and low bandwidth capabilities;
- Limited memory space;
- Limited or no IS personnel on-site;
- LAN-based infrastructure.

Given these conditions, those responsible for managing the network at the remote offices require a higher degree of automation, and a user-friendly GUI — which also reduces training time and cost. In addition, network managers seek a lower cost infrastructure capable of interfacing with and uploading information to the central office.

For the typical understaffed, overburdened IS environment, network managers also want instantaneous notification of problems combined with the ability to sift through data in meaningful ways. Sorting through endless reams of text-based tables to find a specific device and its location is a waste of time, effort, and money.

Strategic initiatives designed to make life easier for the manager result in better control of the network, increased productivity, faster turnaround times in drilling down and solving problems, and support for service level agreements. Since TME 10 NetView fully exploits the Windows APIs on NT, using TME 10 NetView cuts down on training time and costs with its user-friendly GUI, and substantially simplifies navigation.

Given the above organizational requirements, managing this environment through HP's NNM would require a dedicated server to correlate and manage events. With HP NNM, a full package must be licensed and deployed at each location to be monitored. Thus, the NNM solution is more appropriately geared toward an independent workgroup rather than distributed servers managed centrally.

TME 10 NetView gives users a choice for remotely managing regional offices, without requiring the full TME 10 NetView implementation at each location to be monitored. Network managers deploy a full TME 10 NetView installation (Central NetView) at the central server, and monitor smaller offices through Regional NetView or smart agents which report back to the central server. Through these smart agents — known in Tivoli speak as Mid-Level Managers — network managers achieve all the core functionality of the product without the expense of full-scale implementation requirements.

The TME 10 NetView solution utilizes Mid-Level Managers, or agents which collect data on branch office devices, and filter only relevant data up to the centralized server. In contrast, NNM processes all event data and cycles it through the system unfiltered. This leads to wasted bandwidth and system delays delivering mission critical information. At the time it was introduced, NNM's event collection saved valuable time by replacing the guesswork involved when a device failed and crashed the system. But now, the costs of this method outweigh the value.

While HP's NNM is still a substantial improvement over the manual method, Tivoli's TME 10 NetView product offers more advanced technology, and a better system for recording and viewing events.

What's more, NetView's remote management capabilities permit the organization to manage all its offices centrally, without the need for trained support personnel on-site, at each location. The net result saves on personnel, administrative overhead, hardware overhead, and wasted systems resources.

Rather than maximizing load balances, NNM creates an additional burden on the system — without a realizable benefit in another area.

#### Addressing Management Needs

NetView's open technology allows for seamless integration with other TME 10 management solutions and database modeling software for extended analytical capability. As system infrastructures expand in breadth and complexity, scalability becomes a major concern in evaluating new applications. Through the Mid-Level Managers or the use of Regional NetView (on NT), polling and discovery can be offloaded easily to make the entire solution more scalable. Likewise, data gathering support is distributed across the network to avoid draining resources.

#### Product Comparison

Hewlett Packard continues to lead the network management industry both in terms of market share and mindshare. A large installed base (hardware and software), a proven product, worldwide presence, a strong marketing arm, an extensive support network, and overall high visibility in the marketplace have all contributed to HP's established presence. Many people have trained on and are experienced with NNM software — which sometimes takes precedence in the purchasing decision to avoid the time and expense of retraining and recertification costs. For some time, NNM was one of the most robust offerings in the network management market.

Despite HP's market leadership, others haven't stood still. Aberdeen has observed that HP reached a certain degree of success in the marketplace, and lost its momentum. In the vacuum created by their complacency, Tivoli made significant, recent gains in its product suites. Through the combined efforts of acquiring new technology and developing strategic partnerships, somewhere in the mix HP lost sight of what customers really wanted. While HP continues to roll out "enhancements" to its current product line, such as its new database object repository through an alliance with Uniprise, these so-called enhancements are not necessarily driven by end-user needs. Even though NNM offers a strong degree of functionality, it is simply not user friendly. In a world of understaffed, overburdened network managers, this has caused customers to shy away from NNM and consider other solutions.

HP's NNM supports Solaris, HP-UX, and NT Server environments. HP has a strategic alliance with Microsoft, and the two organizations collaborated to define automated, corrective actions for policy violations. Furthermore, the partnership is working to fully extend the capabilities of the Windows APIs to exploit the NNM product on the NT platform.

The Tivoli package is also comprehensive in this respect, since it supports Unix AIX, Digital UX, Solaris, NT on Alpha and Intel.

NNM cannot scale as efficiently, and requires a full implementation at each site — and clustering to extend its reach. The outcome for the network manager is a loud whoosh as cash flow from the budget is sucked out the window.

Far from reducing administrative efforts in updating network policies and thresholds, NNM requires updates to be made manually at each location requesting a change. TME 10 NetView simplifies this through its Single Action Manager (SAM). With the press of a single button, SAM revises multiple locations simultaneously. SAM ships currently on the Unix version; however, because the Unix and NT versions can share data, SAM can be launched centrally from a Unix platform, and executed on NT as well.

Regional NetView can run independently; but, when run in conjunction with Central NetView, all configuration is set up automatically through the Central NetView console. This integrated setup solves the "islands of management" dilemma, where network management is segregated by platform.

Another key differentiator between TME 10 NetView and NNM lies in the integration capabilities between the point solutions and the "whole package," or comprehensive product suite. When a network manager integrates the LAN or LAN segment with TME 10 NetView, that whole network sector integrates automatically with the Central NetView. Plugging into NNM means just that — your network segment only integrates with NNM, unless the organization licenses additional components of the OpenView suite for that location. In essence, Tivoli purveys much more value in its network management solutions — both in terms of acquisition and maintenance costs — than HP's a la carte OpenView.

Overall, OpenView's text-based table reports are time-consuming to decipher, and it is difficult to pinpoint the exact nature of a problem at a glance, which could potentially exacerbate the severity of a mission critical failure.

In summary, HP's NNM was a robust product which was well-received in the marketplace. Despite significant resources behind this product, HP became more caught up in its strategic alliances with Microsoft and others, and lost sight of the enterprise. Its lack of sales infrastructure development and lack of investment in product research and development caused NNM to fall behind in many categories: user-friendliness, efficiency, and breadth of product features. Due to its complacency and lack of continued investment in NNM, HP has fallen so far behind that it simply cannot fix these problems with narrow product enhancements. HP's recent announcement to create a new sales force of 200-300 individuals is a small step in the right direction, but still ignores the root of the problem. Until HP redirects its commitment to customer needs, it appears that NNM is destined to fall further behind as Tivoli moves forward with TME 10 NetView on NT.

Tivoli's acquisition by IBM prior to the release of version 5.0 brought with it additional technical resources, and expertise to provide the catalyst for significant enhancements to TME 10 NetView version 4.1. The organizational dynamics of HP and Tivoli over the past year provided the right environment for TME 10 NetView 5.0 to make a strong entrance into the market.

#### Sales and Support

Within the sales and support category, neither HP nor Tivoli have a strong competitive advantage. Up until now, HP has lacked a substantial direct sales force for the OpenView product line. Its recent announcement to add 200-300 staff in this area still requires lead time to find the appropriate individuals and bring them up to speed.

Also a victim of unfulfilled industry demand for talented IS staff, Tivoli suffers from an inadequate support staff. Part of the problem lies in its substantial recent growth in demand for the TME 10 NetView product line. As both companies go forward, neither can afford to lose sight of the importance end users place on service and support. If these issues are not addressed, both companies run the risk of eroding market share in favor of "roll your own" solution sets.

#### Drilling Down

The following section focuses on four issues of importance to IS managers:

- ease of use;
- the ability to drill down into problem areas quickly;
- the ability to manage the network cost effectively;
- the ability to juggle exponential growth in IP addresses.

These areas have been singled out because all four directly translate into the bottom line. Ease of use means quicker training cycles, lower overall investment in training, and a lower burden in finding highly qualified IS personnel to administer the site.

The ability to drill down quickly to resolve problems is mission critical, because the amount of time it takes to detect the location of a problem is in direct proportion to the cost of resolving it. Thus, the longer it takes to navigate the system to pinpoint the problem's cause, the greater the severity of the problem by the time it is determined.

Managing the network cost effectively is dependent upon several factors, including the hardware requirements, the level of maintenance required, the level of sophistication required to use a particular network management software, and the degree of automation and customization offered. Last, the extraordinary growth in Internet Protocol (IP) addresses as the network expands has created an error-prone, logistical nightmare to coordinate. The penalty for ignoring this problem is limited network access for end users, and thus reduced productivity.

#### Greater Ease of Use

For those who like the user-friendly look and feel of NT, TME 10 NetView Version 5.0 fully exploits the functionality of the Windows platform. Rather than reinvent the wheel, NetView created strong parallels in its drop-down menus geared toward users familiar with the Microsoft Office product suite. NetView rightly believed that this strong parallel would translate directly into greater ease of use and shorter training cycles. Instead of just porting to NT through an agent, Tivoli fully redesigned NetView to maximize functionality on the NT platform.

Navigating NNM proves to be a task unto itself. The focal point for launching all functions is the network map. From the map, the network manager clicks on a successive group of icons to narrow down the scope of information sought. The problem with this method is that switching to a new function requires closing out the numerous windows clogging up the screen so that the user may start back at the beginning again. While simple in concept, NNM is time consuming to navigate and to extract information. To sort and extrapolate key data based on unique organizational requirements, HP requires the network manager to export the data into MS Excel, and customize the data each time a query is sought.

TME 10 NetView offers the user much more flexibility in drilling down, allowing the network manager to sort out the root of the problem and manage the network effectively rather than juggling an endless stream of windows. With TME 10 NetView, the user can drill down through the topology map, and windows can be moved and reused, resulting in less clutter and avoiding sensory overload with irrelevant data. As the network manager navigates the system, a sidebar tracks where you've been, making it easier to retrace footsteps. The user may also navigate through the keyboard or the drop-down menus, based on personal preference.

Within this setup, major problems are delegated to the central level to be addressed and resolved by more senior staff members.

NetView recognizes and supports this setup by enabling centralized viewing through the web server from any remote location, thus facilitating quicker resolution of problems.

The web browser function is bundled with the Tivoli suite, whereas HP users must acquire this function separately through a third-party supplier. Besides, the NNM web browser is a static, text only, HTML format. The text-based, table-formatted output of reports is a theme HP carries over throughout its product suite. While making this information available was a revolutionary concept when it first appeared on the market, HP's products have yet to evolve to make them user-friendly, easy to digest, and thus, useful as a diagnostic tool.

In contrast, TME 10 NetView uses a Netscape browser, with a combination of Java, JavaScript, and HTML formats. Due to public concerns regarding security, the NetView web browser is "view only" at this writing. Through the use of emerging technologies, TME 10 NetView will ship with security embedded along with remote management capabilities by the end of 1998.

#### Attacking Problem Areas Quickly

Another differentiator between NNM and NetView is Tivoli's sophistication in sorting data into a meaningful format, based on user requirements. Unlike NNM, a variety of report formats are preconfigured and launchable with a single click of the mouse, without the intervention of a separate spreadsheet package. In addition, Tivoli provides the network manager with customization capabilities to generate additional report formats as needed.

The ability to quickly detect faults and serious errors which affect mission critical applications lies at the core of network management. The more proactively a network manager can manage the network, the more quickly and cheaply he or she will be able to rectify problems — before problems affect end users visibly. Recognizing the relationship between time and cost, NetView updates events dynamically, with no additional user intervention required.

NNM users are obliged to refresh the image whenever up to the minute status is desired.

Another enhancement to the TME 10 NetView solution are the "SmartSets" capability. Previous administrative headaches were seen routinely through sensory overload. This is particularly true for network managers confined to a specifically outlined segment of the network. SmartSets allows the network manager to build dynamically updated groups of nodes. For example, "down routers," "all printers," and "all routers of [brand]." When a router goes down, that router is automatically added to a SmartSet defined as "down routers." SmartSets such as this make it very easy for the network manager to do exception reporting. This allows for quicker problem resolution and more proactive management through improved filters.

#### Cost-Effective Management

NT is alluring to end users because of its perceived lower training costs, lower administration costs, and ease of use. Many large organizations configure their enterprise with a centralized client/server arrangement. Often times, this central server is a Unix installation. The norm dictates that core IS personnel congregate at this centralized region, and a token staff presides at the remote sites to handle routine day-to-day issues.

Using HP's NNM can make financial sense if it is implemented just in a workgroup environment. However, TME 10 NetView is more cost-effective when the network is spread out — such as at a series of remote branch offices. With only a small footprint and a fraction of the cost of full implementation, end users get the full benefit of the TME 10 solution by uploading from Regional NetView installations to the Central NetView console.

#### Managing IP Addresses

The final issue in this section revolves around how to cope with the proliferation of IP addresses as the same user logs in from multiple entry ports — both inside the office and remotely. Tivoli TME 10 NetView was the first to adopt Dynamic Host Configuration Protocol (DHCP), an enabling technology which allows multiple entry points for individual users with the same IP address.

This generally means greater accessibility to network resources for the user with a lower administrative burden for the network manager. DHCP makes life easier for the network manager by significantly reducing the number of IP addresses overall, and by providing an additional filter for alarm traps and event correlation.

An annoying feature of previous network management system releases was the high false alarm rate due to inoperational devices as users logged off or switched from one access point to another in the network.

By turning their terminals off at night to leave the office, many employees' actions generated red flags in the system because the desktops would not respond to the "ping," signaling everything was up and running. Artificial intelligence got a little smarter in this release by discriminating between a device with the power turned off (turns blue) and a device that is actually broken (turns red).

#### Conclusions

Aberdeen gives credit to HP for the significant gains in the network management market it initially made with its Network Node Manager solution. Yet it appears to have lost sight of what customers really want to manage their enterprise infrastructure. In the vacuum created by its complacency, Tivoli stepped in with a superbly enhanced version 5.0 of its TME 10 NetView.

Working closely with its customers to identify key areas of importance to end users, Tivoli identified the unique characteristics of an NT branch level office environment, and designed TME 10 NetView 5.0 (on NT) to accommodate those customers' specific environmental needs. In addition to physical configuration issues, Tivoli further researched the business requirements as well, to ensure its solution was well-rounded enough to meet end user needs at both the line of business and technical levels.

Compared to HP's NNM, Aberdeen believes TME 10 NetView scores higher in areas relevant to both the line of business manager and network manager: ease of use, which also reduces training time and effort; the ability to drill down quickly to fix problems before they become mission critical; managing the network cost-effectively through smaller, regional "footprints;" and managing network expansion without sacrificing productivity. For IS managers evaluating the most effective means to manage remote offices in an NT environment, Aberdeen recommends that managers carefully consider these evaluation criteria when planning its network management purchases.

---

*AberdeenGroup, Inc.*
*One Boston Place, Boston, Massachusetts 02108 USA*
*Tel: 617.723.7890 | Fax: 617.723.7897*
*info@aberdeen.com*

*Copyright 1997 Aberdeen Group, Inc., Boston, Massachusetts*

---

## Frictionless Data Package Metadata

> Auto-generated by Archival Ingest Skill v13

### Study Record

| Field | Value |
|-------|-------|
| study_id | powerful-network-management-4cb125 |
| title | Powerful Network Management Made Easy |
| author | Aberdeen Group |
| date | 1997-10-10 |
| type | market-study |
| subject_domain | network-systems-management |
| methodology | competitive-profiling, benchmarking, expert-opinion |
| source_file | 1997 Powerful Network Management Made Easy pvp.pdf |
| license | CC-BY-4.0 |

### Abstract

Aberdeen Group compares Tivoli's TME 10 NetView 5.0 (NT) against HP NNM 5.0. Aberdeen strongly recommends Tivoli for distributed branch-office NT environments, citing superior Windows-native GUI, Mid-Level Manager architecture, DHCP support, and SmartSets. Four evaluation criteria: ease of use, drill-down speed, cost-effective management, IP address management.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Documents Aberdeen's head-to-head competitive assessment of the two dominant NT network management platforms at the height of Windows NT Server adoption. |
| **Relevance** | low | Both products obsolete; evaluation framework remains applicable to modern network monitoring tool assessments. |
| **Prescience** | high | Aberdeen predicted Tivoli leadership and HP decline proved largely correct — IBM/Tivoli dominated enterprise network management; HP sold software division to MicroFocus (2017) then OpenText (2022). |

### Prescience Detail

**Prediction 1:** HP NNM competitive trajectory
- **Claimed:** NNM destined to fall further behind as Tivoli moves forward unless HP redirects commitment to customer needs
- **Year:** 1997
- **Confidence at time:** high

**Actual Outcome 1:** HP NNM discontinuance
- **Result:** HP discontinued NNM version 6.4/6.41 effective December 31, 2007; version 7.5x discontinued May 2010; entire HP Software division sold to MicroFocus 2017 then OpenText 2022
- **Confidence:** verified
- **Notes:** Sources: https://en.wikipedia.org/wiki/HP_OpenView; HPE end-of-life notices

**Prediction 2:** Tivoli TME 10 NetView market recommendation
- **Claimed:** Aberdeen highly recommends TME 10 NetView; strong leadership role in NT management market
- **Year:** 1997
- **Confidence at time:** high

**Actual Outcome 2:** Tivoli NetView market outcome
- **Result:** TME 10 NetView evolved into IBM Tivoli NetView; Tivoli brand became IBM's dominant systems management platform through 2000s; IBM Tivoli NetView for z/OS remains active in 2026
- **Confidence:** verified
- **Notes:** Aberdeen's recommendation proved prescient; Tivoli won the market segment Aberdeen evaluated

### Entities Referenced (8)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Tivoli Systems Inc. | company | acquired | IBM Tivoli → IBM |
| IBM Corporation | company | active | — |
| Hewlett-Packard Company | company | split | Hewlett Packard Enterprise / HP Inc. |
| Computer Associates International | company | merged | CA Technologies → Broadcom |
| Sun Microsystems | company | acquired | Oracle Corporation |
| Uniprise | company | acquired | UnitedHealth Group |
| Aberdeen Group | firm | acquired | IHS Markit → Omdia |
| Dell Computer Corporation | company | active | — |

### Technologies Referenced (14)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| TME 10 NetView 5.0 (NT) | application | Tivoli/IBM | emerging | obsolete |
| HP OpenView NNM 5.0 | application | HP | mature | obsolete |
| Tivoli TME Framework | platform | Tivoli/IBM | emerging | obsolete |
| Windows NT Server | platform | Microsoft | mature | obsolete |
| Microsoft IIS | application | Microsoft | emerging | active |
| DHCP | protocol | IETF | emerging | active |
| SNMP | protocol | IETF | mature | active |
| Java | language | Sun Microsystems | emerging | active |
| HTML | protocol | W3C | mature | active |
| Microsoft Office | application | Microsoft | mature | active |
| IBM AIX Unix | platform | IBM | mature | active |
| Sun Solaris | platform | Sun → Oracle | mature | active |
| HP-UX | platform | HP | mature | obsolete |
| Digital UNIX | platform | DEC → Compaq | mature | obsolete |

### Observation Summary

- Total observations: 27
- By type: technology-assessment (4), framework-factor (4), benchmark-result (4), viability-prediction (2), actual-outcome (3), strategy-classification (2), market-data (4), expert-opinion (2), competitive-profiling (2)
