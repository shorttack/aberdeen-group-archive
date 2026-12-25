# When Does Remote Control Benefit Remote Node Architecture?

> Archived from: https://web.archive.org/web/19970604114242/http://www.aberdeen.com:80/secure/impacts/1997/laplink2/body.htm
> Original publication date: 1997-06-01
> Author: Aberdeen Group (Virginia Brooks)

---

## Original Document Text

**June 1, 1997**

Remote node solutions dominate corporate remote access environments, but they have limitations. Savvy IS departments have discovered that hybrid architectures combining remote node with remote control solutions such as Traveling Software's LapLink offer the full benefits of both technologies.

### Remote Access Architecture Evolution

Remote access was originally based on a remote control model in which the remote user's computing device acted like a dumb terminal, with computing tasks performed on the corporate LAN.

Remote access has evolved to a more intuitive architecture, that of client-to-LAN remote node dial-up. Connections to the network are made through a remote access server or access concentrator. This architecture is frequently referred to as RAS.

With remote node, users gain more functionality for their remote devices because they are treated like actual nodes on the corporate LAN. Files and applications are downloaded from the LAN to the remote user, and computing functions are performed entirely at the remote site, rather than at the corporate desktop.

### Remote Node Shortcomings

Aberdeen end-user research reveals that this remote architecture migration has posed its own set of challenges. IT managers and users are finding that the move to remote node sacrifices important benefits provided by remote control. These lost capabilities can be regained by running remote control solutions such as Traveling Software's LapLink over remote node architectures, bringing IT and users the best of both remote access worlds.

### Optimizing Wide-Area Bandwidth

Remote node performance is limited by the relatively small amount of bandwidth currently available over the wide-area (most remote connections run at 28.8 kbps). Remote node puts stress on the link and decreases the efficiency of the network as volumes of data continuously stream across the slow bandwidth link. Applications that generate a great deal of network traffic can clog the remote "pipes", creating problems for users and IT managers alike.

Large amounts of information that need to be transferred are much better suited to a remote control architecture, which creates a traffic pattern that differs from that of remote node. When a user works with remote control software, there is an almost continuous but small traffic flow, rather than big, bursty downloads. Remote control requires a minimal exchange of data because only GUIs, mouse movements and keystrokes traverse the remote connection — resulting in a much more appropriate utilization of wide-area bandwidth. Consequently, there is significantly less traffic, even though it is fairly constant.

### Limitations at the Remote Site

Computing devices at the corporate site are often the biggest and best, and IT has traditionally invested many person-hours and dollars to configure and tune corporate desktops. This is certainly not the case with the home or remote office, where equipment is often older, less powerful, and has not received the sort of configuration fine-tuning given to its corporate brethren. Remote control brings users the ability to take full advantage of the horsepower of their corporate desktops from a remote location, since it is the corporate desktop that actually performs computing tasks.

### Support: A Critical Factor

A major concern for IT is the cost of supporting remote users, which can run higher than the cost of implementing remote access. Remote control solutions such as LapLink offer an easy support mechanism for remote users. Support personnel can accurately configure, fine-tune and update remote devices via remote control, as well as take control of the remote PC, notebook or laptop in order to diagnose and troubleshoot problems.

### Security Enhancements

Security is a major concern in remote access deployment. Remote node is considered secure because users are subject to the same security as non-remote users in the LAN. However, should remote node data streams be captured, the damage can be far more harmful than the capture of the screen/mouse clicks that typify remote control data transfers.

When used modem to modem, remote control can also pose a security risk. The combination of remote control over remote node provides encryption, access control and parameter-setting capabilities for heightened security.

### When Business Benefits

Aberdeen research indicates businesses can benefit from the adoption of remote control over remote node when:

- A 10% or higher concentration of mobile users need access to LAN applications when out of the office;
- Access to large databases and legacy applications from remote locations is required;
- Software/systems are upgraded every 90–120 days;
- IT needs to provide continuous support to remote users; or
- Data interception by outsiders is a concern.

### Aberdeen Conclusions

Remote control implementation is on the rise as business users become increasingly frustrated waiting for data to stream across 28.8 connections and IT wrestles with remote support issues. Remote control solutions such as LapLink reduce costs, save time and enhance the remote computing experience. IT decision-makers would be well-served to consider the benefits of remote control over remote node when evaluating remote access solutions.

— *Virginia Brooks*

Traveling Software Website: www.travsoft.com

---

**Aberdeen Group, Inc.**
One Boston Place
Boston, Massachusetts 02108 USA
Tel: 617.723.7890 | Fax: 617.723.7897
info@aberdeen.com

*Copyright © 1997 Aberdeen Group, Inc., Boston, Massachusetts. This Document is for Electronic Distribution Only — REPRODUCTION PROHIBITED.*

---

## Frictionless Data Package Metadata

> Auto-generated by Archival Ingest Skill v13

### Study Record

| Field | Value |
|-------|-------|
| study_id | when-does-remote-control-benefit-9bd6e4 |
| title | When Does Remote Control Benefit Remote Node Architecture? |
| author | Aberdeen Group (Virginia Brooks) |
| date | 1997-06-01 |
| type | impact-study |
| subject_domain | remote-access-technology |
| methodology | industry-analysis, expert-opinion, field-research |
| source_file | 1997 When Does Remote Control Benefit Remote Node Architecture im.pdf |
| license | CC-BY-4.0 |

### Abstract

This 1997 Aberdeen Group impact study examines the trade-offs between remote node and remote control architectures for corporate remote access, finding that hybrid deployments combining remote node with remote control software (specifically Traveling Software's LapLink) deliver superior performance. Aberdeen's end-user research identifies five specific deployment conditions where remote control over remote node is advantageous, including mobile user concentrations above 10%, large database access, and frequent software upgrade cycles.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | medium | A vendor-sponsored impact study for Traveling Software's LapLink; documents the remote node vs. remote control architectural debate at the 28.8kbps modem era peak. Useful primary source for the era but scope limited by sponsorship. |
| **Relevance** | low | The specific architectural debate (remote node vs. remote control over dial-up) is entirely obsolete; succeeded by broadband VPN and cloud desktops. No modern applicability beyond historical interest. |
| **Prescience** | medium | Aberdeen predicted rising remote control adoption as users frustrated with 28.8kbps; directionally correct—RDP/Citrix became dominant. But the mechanism was broadband+VPN not dial-up remote control, and Traveling Software/LapLink pivoted to PC migration rather than enterprise remote access. |

### Prescience Detail

**Prediction 1:** Remote control adoption trajectory
- **Claimed:** Remote control implementation on the rise as business users frustrated with 28.8kbps data streaming
- **Year:** 1997
- **Confidence at time:** high

**Actual Outcome 1:** Remote control protocol evolution outcome
- **Result:** Remote Desktop Protocol (RDP) and Citrix ICA became dominant enterprise remote access solutions; remote node/dial-up displaced by VPN over broadband by 2003-2005
- **Confidence:** verified
- **Notes:** Aberdeen's directional prediction proved correct (remote control won), but the enabling mechanism was broadband + VPN, not the dial-up hybrid Aberdeen described.

---

**Prediction 2:** LapLink long-term viability prediction
- **Claimed:** LapLink positions as solving core remote access cost/time/experience problems for IT
- **Year:** 1997
- **Confidence at time:** medium

**Actual Outcome 2:** LapLink/Traveling Software survival outcome
- **Result:** Traveling Software renamed Laplink Software circa 2003; still active in 2026; pivoted from remote access to PC migration (PCmover); partnered with Microsoft (2014) and Intel (2022 Laplink Everywhere)
- **Confidence:** verified
- **Notes:** Company survived but the specific remote-access use case was displaced. The brand pivot to PC migration was successful.

### Entities Referenced (3)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Aberdeen Group | firm | acquired | Harte-Hanks -> Aberdeen (standalone 2014) |
| Traveling Software Inc. | company | active (rebranded) | Laplink Software Inc. (~2003) |
| Virginia Brooks | person | unknown | — |

### Technologies Referenced (6)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| LapLink | application | Traveling Software | mature | active |
| Remote Node / RAS | protocol | multiple-vendors | mature | obsolete |
| Remote Control Architecture | protocol | multiple-vendors | mature | obsolete |
| 28.8 kbps Dial-Up Modem | platform | multiple-vendors | mature | obsolete |
| VPN (context, not mentioned in study) | protocol | multiple-vendors | emerging | active |
| Corporate LAN | platform | multiple-vendors | mature | active |

### Observation Summary

- Total observations: 20
- By type: framework-factor (5), technology-assessment (6), viability-prediction (2), actual-outcome (3), strategy-classification (1), benchmark-result (1), expert-opinion (1), market-data (1)
