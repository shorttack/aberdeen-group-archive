# Directory to the Network
## Aberdeen Group Strategic Profile — Novell Inc. (1997)

**Source URL:** https://web.archive.org/web/19971210211945/http://www.aberdeen.com:80/secure/profiles/1997/novell1/body.htm  
**Original Filename:** 1997 Novell Directory to the Network strat pr.pdf

---

The Wayback Machine - https://web.archive.org/web/19971210211945/http://www.aberdeen.com:80/secure/proﬁles/1997/novell1/body.htm
Novell, Inc.
1555 N. Technology Way
Orem, UT 84097
801-429-7000
www.novell.com
Directory to the Network
Preface
Ongoing interviews with Information Systems (IS) and Line of Business (LOB)
executives conﬁrm that they all are discussing ways to increase and improve their
implementation of network computing activities over the next eighteen months.
For those who have the luxury of time and resources to create an implementation
plan, it usually begins with completing and stabilizing the enterprise-wide
internal network infrastructure — which includes intranets. The next stages of
development include building virtual private networks linking key suppliers and
customers to the internal network, as well as expanding the ubiquitous Web site to
include some form of e-commerce.
While the content of the conversations differs given the unique characteristics of
the individual organizations, there are some common issues and concerns which
cut across industry segments and organizational size. These include a disturbing
gap between IS and LOB executives' understanding and appreciation of what is
needed to build and maintain a healthy network computing environment. This gap
causes tension between those responsible for running the business, and those
responsible for running the network on which the business now runs.
One critical difference of opinion between IS and LOB has to do with how each
views the role directory services play in building and maintaining a world-wide,
world-class network on which the enterprise's mission-critical applications need
to be deployed. While most executives agree that directory services are
mandatory, few LOB executives fully understand how much scalability,
extensibility and availability impact services throughout the enterprise.
Novell is basing much of its corporate strategy around its directory services and
the Java development environment as a means for Novell's re-emergence as a
leader in the network services arena. This Proﬁle describes Novell's strategy for
its Novell Directory Services (NDS). Concurrently, this Proﬁle reviews the
tremendous technical and business beneﬁts that can be derived from an
organization implementing an enterprise-wide directory service strategy now.
Directory Services
Sitting at his PC in his ofﬁce in Boston, a manager looks at his "to-do" list: send
an e-mail to a customer in Hong Kong, monitor the progress of the customer's
order on the Oracle manufacturing application, check progress against goal on the
Sales intranet site, distribute the new account management software to 1000 sales
reps, and call the help desk to ﬁnd out why there is trouble sending ﬁles to the
home ofﬁce when he is visiting Frankfurt. To do all this, at least ﬁve different
directories have to be maintained in order for each task to be completed or
authorized: one each for the e-mail system, Oracle application, Sales application,
software distribution and licensing program, and the network management
application. The ideal would be one central directory servicing all these business
needs. For this to happen, such a directory must satisfy several key criteria,
including:
Extensible. Able to maintain in-depth, hierarchically linked information
about a range of "objects" — people, devices, applications, resources, and
services. Only a handful of directories meet this criterion — thus the odds
are that each of the dozens of directories existing within any enterprise are
not linked. Without a hierarchical directory service, when an object changes
— i.e., adding a new hire, or a user logging on from a different location —
the directories for each application impacted have to be manually changed.
Scalable. Able to maintain information on thousands of objects in the same
directory. Without this ability, multiple directories for a single application —
such as Microsoft's Exchange — have to be maintained and coordinated
when the number of users exceeds the directory's limits.

Portable. Able to work with multiple operating systems and applications,
either directly or through a standards based directory interface such as LDAP
(Lightweight Directory Access Protocol). Again, very few directory services
are capable of operating on more than one operating system.
Available. Simply put, can the extensible, scalable and portable directory be
bought and implemented today or is it just marketware; announced but with
a receding delivery date.
Figure 1: Traditional Directory Services — Platform Speciﬁc &
Stand-Alone
Source: AberdeenGroup, June 1997
Novell Directory Services — Strategic Direction
It is Novell's goal to have its Novell Directory Services (NDS) become the de
facto standard for the enterprise meta directory, and is executing well against its
plan. Currently available directories which compete with NDS include several
X.500 based directories, Banyan's StreetTalk, IBM's DCE- Directory and
Security Server, and several other niche players. However, Novell's major
competition is the inertia created by Microsoft saying that a corporate directory is
not needed until its Active Directory is released — in mid-1998 at the earliest.
Having a goal to become the standard is meaningless unless there is a capable
product tied to a capable strategy which has a realistic chance of being
implemented.
Novell has been re-engineering NDS to break the NetWare only ties, and is
porting it to NT Server and various Unix ﬂavors. Novell's stated goal is to have
the NT version ready in the summer of 1997, and 75% of the Unix servers
shipping with NDS by the end of 1997. Figure 1 depicts how most directories,
including NDS, worked through 1996 — most platforms needing their own stand-
alone directory. Figure 2 depicts where NDS is going this year — cross platform
either directly or through other directories.
To accomplish this goal, Novell is licensing NDS to all the major Unix suppliers
at no cost, so that they can ship their systems with a fully LDAP-enabled single-
server NDS license at no extra cost to the customer. Novell is also working with
major software and database suppliers — such as Oracle — to have NDS
integrated in their products as well. Aberdeen expects a rolling series of
announcements from suppliers throughout 1997 about the embedding of NDS in
their product — operating system for the hardware suppliers and applications for
the ISVs. Novell has embraced the concept of LDAP as the standards-based
"mini" directory as a front-end to NDS. Each version of an application-speciﬁc
directory would contain a sub-set of the information contained in NDS, and each
would be managed by NDS to eliminate the need for manual updates.
Figure 2: Novell's Directory Services Strategy — Connected &
Synchronized
Source: AberdeenGroup, June 1997
Novell's Strategy
IntranetWare
Aberdeen's October 1996 Proﬁle (Novell's IntranetWare — Look What You've
Got) described the latest version of the NetWare Network Operating System
(NOS). IntranetWare is maintaining Novell's long dominance of the Network
Operating System market, and is used as the key component of the enterprise-
wide network infrastructure and its link to the outside world via the Internet and
Extranet.

It is Aberdeen's contention that a network operating system should not be given
serious consideration for use across mid- to large-sized enterprises if it does not
have a strong set of directory services. At the moment, only Novell Directory
Services (NDS), IBM's Warp Server with Directory and Security Server and
Banyan's StreetTalk meet the criterion — Microsoft's NT Server does not.
NDS uses objects to create user and resource proﬁles. Each user object, for
instance, has information about a person, including access rights, location, and
other vital information. Printer objects, as another example, have information on
location, type, speed, etc. Anyone on the network with the proper authority has
access to any other "object" on the network without having to ﬁgure out where it
is located and how it works.
With IntranetWare, the directory can be viewed using Netscape's browser and
changes are seen dynamically. For instance, if Hong Kong is adding pictures of
users to the directory while a user in New York is browsing the directory, she
would see the pictures immediately as they are added. Also, with NDS, an
administrator can manage multiple directory trees simultaneously — the directory
for Atlanta and the directory for Boston, for instance. To reﬂect the transfer of
employees from Boston to Atlanta, the administrator simply opens browse
windows for the two trees and drags-and-drops Directory objects between
windows.
Another beneﬁt of NDS more companies will be taking advantage of is the single
logon function. The user "object" can contain information about access rights to a
range of servers and applications, each of which might have its own unique
password and access controls. If so desired, administrators can allow users to gain
access to authorized servers and applications without requiring them to go
through each individual logon process. This also beneﬁts mobile users —
allowing worldwide access to the network from any server on the network
without having to "dial-back" to the home server.
ManageWise
Managers need a cohesive network management solution-set which
simultaneously addresses IS management needs and bottom line issues. By
proactively monitoring systems performance, ManageWise alerts the system
administrator to potential problems based on real-time activity and historical
performance trends.
ManageWise agents can link NT and NetWare servers, enabling a standardization
of applications across the enterprise as well as increasing user access to data.
Through its asset management function, ManageWise automatically discovers
hardware and software components, tracks down redundant IP addresses, and
alerts the network administrator to any changes in network topology.
Through its Novell Application Launcher, the system administrator can launch
software upgrades to any workstation or server on the network, from any location,
ensuring consistency throughout the network enterprise.
All of the above features and functions rely on NDS — each requires that the
management application be aware of the "personalities" of the users, systems and
applications on the network. When ManageWise runs on-top of IntranetWare,
both use the same directory — obviating duplication.
ManageWise is primarily used for managing LANs, and is not often deployed
across the WAN — although Novell and several customers do use it to manage
their world-wide networks. To provide "end-to-end" coverage, Novell and
Computer Associates announced a joint effort to integrate ManageWise with CA's
Unicenter enterprise level management product set. In turn, Novell will bundle a
special version of Unicenter TNG with IntranetWare. The two companies are also
integrating NDS with Unicenter and CA's upcoming object-oriented database.
This provides Unicenter the ability to have all the information necessary to
manage the total network — fulﬁlling the promise of an enterprise-wide
management console.
GroupWise
Over the past twelve-to-eighteen months, e-mail has moved from a "nice-to-have"
to a "critical-to-have" tool used to run the business. Three suppliers dominated the
LAN-based e-mail market: IBM's Lotus, Novell and Microsoft. There are pockets
of other LAN-based e-mail packages and some legacy systems still in use, but
those are being replaced by one of the big three. Most companies Aberdeen has
interviewed have already migrated or plan to soon migrate to client/server mail
versions: cc:Mail to Notes, MS Mail to Exchange, and GroupWise 4.x to
GroupWise 5.x. Each of these newer products are classiﬁed as "groupware" by
having added scheduling, calendar, document management, and collaborative
features to the basic messaging package.
Notes and Exchange each have their own proprietary directory services — with
Notes considered the more robust and scalable of the two. However, not
surprisingly, Novell's GroupWise uses NDS as the underlying directory.
Non-Novell NDS Platforms

The announcements of suppliers agreeing to ship NDS with their systems or
applications is expanding daily. Currently, SCO, ICL, Siemens Nixdorf, Olivetti,
NCR, Data General, and Unisys are shipping NDS with NetWare File and Print
services on their Intel based RV4.2 version of Unix.
Caldera is porting it for the Linux operating system, SunSoft is porting it for
every version of Solaris, while Hewlett-Packard will ship a free copy of NDS
with every HP/UX platform. Aberdeen expects Novell to meet its goal of having
75% of all Unix servers shipping by the end of 1997 with NDS integrated and
supported. NDS on NT server has been accelerated and will be delivered in mid
1997 — up to a year before Microsoft releases its ﬁrst version of Active
Directory. Oracle has agreed to use NDS authentication and management on all
shared platforms, and other ISVs are expected to have announcements throughout
1997. Additionally, three of the world's largest Internet Service Providers —
AT&T, Deutsche Telekom and NTT — host NDS on the Internet, leading to over
500,000 new users in 1997.
Aberdeen Conclusions
The numbers of users, devices, applications, and other resources of all types on
the corporate network is expanding daily, as is the addition of connections to
suppliers and customers through the use of public and private networks. Logic
dictates that some mechanism be used to keep track of all those people and things
and events and their respective attributes.
Once it is agreed that a directory is needed, the next discussion centers around the
type. It is Aberdeen's contention that maintaining multiple directories that cannot
be replicated or synchronized automatically is neither cost effective nor efﬁcient.
The strategy for most organizations should include a single standards-based
hierarchical directory service replicated across several platforms — synchronized
with several application-speciﬁc directories via LDAP, once that technology is
ﬁnalized and stabilized.
Of the hierarchical directories available or promised, NDS has the best match
with Aberdeen's criteria — Extensible, Scalable, Portable, and Available — and
has the largest market and mind share of the group. Importantly, just as
organizations must include directories in their networking strategy, Novell has put
NDS in the middle of its product and marketing strategy.
When business executives and their IS peers make the smart decision to
implement a directory service for their enterprise, they will ﬁnd Novell in an ideal
position to assist.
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
This Document is for Electronic Distribution Only
-- REPRODUCTION PROHIBITED --
Copyright 1997 Aberdeen Group, Inc., Boston, Massachusetts
The trademarks and registered trademarks of the corporations mentioned in this publication
are the property of their respective holders. Unless otherwise noted, the entire contents of
this publication are copyrighted by Aberdeen Group, Inc. and may not be reproduced, stored
in a retrieval system, or transmitted in any form or by any means without prior written
consent of the publisher.

---

## Frictionless Data Package Metadata

**Package ID:** 1997-novell-directory-to-the-network-str-048b05  
**Archived:** 2026-03-15  
**License:** CC-BY-4.0  
**Source:** https://web.archive.org/web/19971210211945/http://www.aberdeen.com:80/secure/profiles/1997/novell1/body.htm

### Ratings
| Dimension | Score (1-5) |
|-----------|-------------|
| Importance | 5 |
| Relevance | 5 |
| Prescience | 5 |

### Entities: 12 | Technologies: 12 | Observations: 20

---

## Prescience Detail

### Predictions and Outcomes

**PREDICTION (1997):** NDS will become the de facto enterprise meta-directory standard.  
**OUTCOME:** INCORRECT. Microsoft Active Directory, shipped with Windows 2000 in February 2000, became the dominant enterprise directory service. Novell's market position eroded through the early 2000s; NDS was rebranded eDirectory but never regained market leadership. Novell was acquired by Attachmate in 2011 for $2.2 billion — far below its peak valuation.

**PREDICTION (1997):** Microsoft Active Directory will ship in mid-1998 at the earliest.  
**OUTCOME:** PARTIALLY CORRECT on timing direction. Active Directory was included with Windows 2000, released to manufacturing December 15, 1999, and to retail February 17, 2000 — roughly 1.5 years later than the mid-1998 estimate Aberdeen cited, validating the "receding delivery date" concern.

**PREDICTION (1997):** 75% of Unix servers will ship NDS by end of 1997.  
**OUTCOME:** PARTIALLY VERIFIED. Multiple major Unix vendors (HP, Sun, SCO, Caldera) did ship or agree to ship NDS. However NDS never achieved true dominance on Unix — Sun later developed its own Directory Services and LDAP server based on University of Michigan code.

**PREDICTION (1997):** Rolling series of ISV NDS embedding announcements throughout 1997.  
**OUTCOME:** CORRECT SHORT-TERM. Oracle, multiple hardware vendors, and ISPs announced NDS support in 1997. However the broader ecosystem adoption did not sustain against the Windows 2000 tide.

**PRESCIENT INSIGHT:** Aberdeen's fundamental prescription — single standards-based hierarchical LDAP-synchronized enterprise directory — accurately described the architecture that Active Directory implemented, and that every enterprise directory service follows today. The vision was correct; the vendor winner was wrong.

**PRESCIENT INSIGHT:** Aberdeen's identification of the IS/LOB gap around directory services understanding proved durable. The complexity of Active Directory deployment was cited as a major adoption barrier as late as 2001 (per Giga Information Group surveys), validating Aberdeen's emphasis on bridging this understanding gap.

### Sources for Outcome Verification
- Novell Wikipedia: https://en.wikipedia.org/wiki/Novell
- Windows 2000 Wikipedia: https://en.wikipedia.org/wiki/Windows_2000
- Attachmate acquires Novell (CNET, 2010): https://www.cnet.com/culture/attachmate-acquires-novell-for-2-2-billion/
- Active Directory history (joeware.net, 2008): https://blog.joeware.net/2008/08/11/1420/
- Directory Services history (idmdude.com, 2012): https://idmdude.com/2012/04/13/the-most-complete-history-of-directory-services-you-will-ever-find/
