# Aberdeen Group Flash Report: High Availability Marketing Messages

This report is the result of a meeting held on October 28, 1998 with Jim Murphy, Grant
Dodson, Jody Stiely, Gary Price, Bonnie Rogers, Wesley Sawyer, John Atwell, and
Jennifer Carr of Hewlett-Packard. Attending for Aberdeen Group, Inc. were Peter
Kastner, Thomas Willmott, and John Logan.

## Summary

Aberdeen Group field research confirms that a large minority (40%-plus) of commercial
server buyers consider availability as an important buying attribute. This research
includes both the NT and Unix markets. HP's proposal to use high availability (HA) as a
major computing message is in alignment with buyer's concerns.

High availability, per se, is a ho-hum message. All market-leaders pay at least some
attention in their messages to high availability. Therefore, HP must make its HA
message and market position stand out as clearly differentiated and superior to the
competition.

Three competitive differentiators that could be used to achieve such a differentiated
position include:

- A focus on end-to-end HA as opposed to box-level HA that everybody else talks about
- Uptime commitments as contractual guarantees, perhaps with insurance
- High Availability Observatory (HAO) remote monitoring.

## Market Considerations

1. HA covers more than high-end Unix servers. HP must ensure that its HA messages
include both Unix and NT, directly sold and indirectly sold channels, and, where
practical, mainstream ISV applications. In addition, the "end-to-end" concept
dictates more and deeper relationships such as that with Cisco and EMC.

2. At this time, no single HP product can improve HA over both the NT and Unix
platforms. The lack of an NT version of MCservice Guard will not be fixed for
technology reasons. Therefore, the NT HA story will have to be part reassurance that
"HP is doing everything practical to improve on Microsoft's base platform, and that
base platform, services, practices, and remote management can improve NT
availability levels." Longer term, NT and Unix products and services should
approach parity. In 1999 and 2000, HP must clearly tell the market what the limits
are for HA on Intel/NT.

3. For a market-leading HA campaign, Aberdeen would recommend the acquisition of
NT fault-tolerance provider, Marathon Technologies. Such an acquisition would give
HP the industry's only "FT on NT" capability — a capability that can leverage much
more in systems and service revenues than just the FT boxes because the buyers will
strongly consider using HP for all of the application's servers and infrastructure.

4. HP's single-Unix-system availability story is average today based on the September
1998 clustering white paper by DH Brown and conceded by the HA marketing team.
However, improvements in 1999 will make HP's offering on single systems more
competitive. In the interim, Aberdeen recommends that HP consider bundling in
MCservice Guard as the lowest level of HA – thereby improving the competitive
picture against Sun and IBM.

5. End-to-end HA almost requires that ISV applications plug into the HP HA
infrastructure. To an ISV, this represents a significant investment in a HP-only
version of the ISV's software – a generally unpalatable investment.

6. While "high availability" resonates with a large market segment, Aberdeen does not
believe that HP's "five nines" message is understood by nearly as wide an audience;
the lowest understanding for five nines would be in the critical line-of-business
executive and CEO/CFO/COO management categories. Aberdeen recommends a
transition away from the techie-term "five nines" and towards a broader and better
understood "end-to-end high availability" super-message.

7. The HA application space should be painted with a broad brush. It is significantly
wider that just Unix OLTP, the current focus of HP's HA marketing. HP will gain
the greatest advantage by widening the HA umbrella to include user-defined mission-
critical applications that include e-mail, data warehouses, e-business, supply chain,
and call centers. The vertical focus of HA starts with telcos, finance, and retail in-
store systems.

8. Aberdeen believes that the "end-to-end HA" theme is credible. HP already has
considerable experience over time in this space. Second, Aberdeen sees a 12-18
month useful window for the end-to-end-HA umbrella message – a respectable life.
Third, HP's HA advantage has a high level of services components, raising the bar for
box-technology-only competitors such as Sun and Compaq. Overall, Aberdeen
Group rates HP's end-to-end HA position as defendable and sustainable.

9. Competitively:

- IBM clearly understands the technologies but has not said anything about HA on its
four disparate hardware platforms nor has IBM made any market moves towards end-
to-end beyond custom projects by Global Services.
- Sun is focused on single-box HA issues. Sun is poor-to-fair in a cluster, lacks global
services comparable to IBM and HP, and lacks any concept of end-to-end.
- Compaq has limited its HA thrust to rack-mounted clusters. The Digital services
capability is not widely deployed in HA, and Compaq has not worked on end-to-end.
While the Tandem division of Compaq certainly understands HA issues in depth,
Tandem is presently focused on selling to its installed base with no likely change in
that focus.

---

## Frictionless Data Package Metadata

**Study ID:** `1998-hp-high-availability-and-metadata-7d1276`

**Source file:** `1998 HP high availability and metadata.pdf`

**Date:** 1998-10-28

**Authors:** Peter Kastner, Thomas Willmott, John Logan (Aberdeen Group, Inc.)

**Type:** Advisory Report (Flash Report)

**Subject Domain:** Enterprise Computing; High Availability; Marketing Strategy

**License:** CC-BY-4.0

### Scoring

| Dimension | Score | Rationale |
|-----------|-------|-----------|
| Importance | 0.72 | Captures a pivotal moment in enterprise HA strategy when the industry was transitioning from proprietary Unix dominance toward NT/Intel platforms. Documents the strategic thinking of a major vendor at a time when availability paradigms were being redefined. The advisory recommendations reflect real market dynamics confirmed by field research. |
| Relevance | 0.55 | Many concepts remain relevant: end-to-end availability thinking prefigured modern cloud-native resilience engineering; the tension between platform-specific and cross-platform HA persists in hybrid-cloud and multi-cloud contexts. The emphasis on services over box-level technology anticipated the shift to managed services and SRE practices. |
| Prescience | 0.68 | Several predictions proved accurate: the report correctly identified that NT/Windows availability would improve but remain behind Unix for years; it foresaw that end-to-end HA would become the dominant paradigm over box-level solutions; and the competitive assessments of Sun (single-box focus) and Compaq/Tandem (installed-base focus) accurately predicted their market trajectories. The recommendation to acquire Marathon Technologies was strategically sound even though HP did not act on it. The advice to move beyond "five nines" jargon toward business-understandable availability messaging anticipated the SLA-driven language of cloud computing. |

### Prescience Detail

**Predictions that proved correct:**

1. **End-to-end HA becomes dominant paradigm** (OBS-003, OBS-032): Aberdeen predicted a 12-18 month window for the end-to-end HA message, but the underlying concept of holistic, stack-wide availability became the foundational principle of modern distributed systems, SRE, and cloud-native resilience engineering. The concept far outlived the marketing message.

2. **NT/Windows HA gradually improves** (OBS-019, OBS-020): The prediction that NT and Unix HA would approach parity "longer term" was confirmed as Windows Server 2003 and subsequent editions significantly closed the availability gap, though Unix/Linux remained preferred for the most critical workloads for many years.

3. **Sun's single-box focus limits competitiveness** (OBS-013, OBS-014, OBS-029): Sun's inability to develop end-to-end HA or competitive global services was accurately diagnosed. Sun's market position declined through the 2000s, culminating in acquisition by Oracle in 2010.

4. **Services component raises competitive bar** (OBS-022): The insight that HP's services advantage would be hard for "box-technology-only competitors" to match anticipated the industry-wide shift toward services, managed infrastructure, and eventually cloud computing.

5. **Broadening HA beyond Unix OLTP** (OBS-018): The recommendation to include e-mail, data warehouses, e-business, supply chain, and call centers under the HA umbrella anticipated the reality that virtually all enterprise applications now require high availability.

6. **"Five nines" messaging limitations** (OBS-010, OBS-011, OBS-033): The advice to move away from technical jargon toward business-understandable messaging anticipated the SLA-driven and error-budget-based communication frameworks that became standard in cloud computing.

**Predictions that were partially correct or not acted upon:**

7. **Marathon Technologies acquisition** (OBS-008, OBS-009): The recommendation was strategically sound, but HP did not act on it. Marathon was later acquired by Stratus Technologies. HP addressed NT HA through other means over time.

8. **ISV integration challenge** (OBS-025): The observation that ISVs would resist HP-only HA integration proved accurate, but the industry eventually solved this through standardized APIs, containerization, and platform-agnostic orchestration rather than vendor-specific plug-ins.

**Entity status as of 2026:**

| Entity | Status | Successor/Current State |
|--------|--------|------------------------|
| Hewlett-Packard | Split (2015) | HP Inc + Hewlett Packard Enterprise |
| Aberdeen Group | Acquired (2008) | Spiceworks Ziff Davis |
| IBM | Active | IBM Consulting (formerly Global Services) |
| Sun Microsystems | Acquired (2010) | Oracle |
| Compaq | Acquired (2002) | Hewlett-Packard |
| Marathon Technologies | Acquired (~2005) | Stratus Technologies |
| Cisco | Active | -- |
| EMC | Acquired (2016) | Dell EMC / Dell Technologies |
| Tandem Computers | Acquired (1997 by Compaq) | HPE NonStop |
| DH Brown Associates | Defunct | -- |
| MC/ServiceGuard | Renamed | HPE Serviceguard |
