# The Accidental Empire

## How Microsoft Was Pulled Into Enterprise IT From the Bottom Up

*A historical narrative by Peter S. Kastner. What follows is my account of how a desktop software company came to own half the market for building enterprise applications — told from the analyst's chair I occupied while it happened, and corrected against my own archive where memory and the record disagree. I have named what Aberdeen Group called correctly and what we missed, without softening either.*

***

Bill Gates told me he had no vision for the enterprise.

Not in those words, and not for the record. It was the early 1990s. A dozen analysts had flown by seaplane to his family's summer home on Hood Canal for a buffet dinner. I told the story in Volume 2 of my memoirs, and I repeat it here in full:¹

> Later that same evening, Bill Gates walked over to poke the fire. There was a scotch to refresh. We talked alone for 45 minutes.
>
> Gates had received a death threat that morning. Someone had sent him a photograph taken through his car window, his head framed in a gunsight. He had no security detail until that day; one was being assembled urgently. His life — the open, accessible life of a wealthy technology founder who moved through Seattle without an entourage — was ending. He understood that as clearly as he had understood anything.
>
> He needed someone to talk to. The conversation ranged widely. When Oracle came up as a competitor, he pushed back — "No, they're a good partner." My retort: "Well, coopetition." He was a man of famously strong strategic views, well-read and confident in his frameworks. But he did not see, standing by that fire, what Windows NT on x86 servers was about to become: one of the two dominant enterprise development platforms of the late 1990s and 2000's. He did not see that completing that platform would require a relational database alongside NT. He was solving a different problem, protecting the desktop market. He had no interest in the enterprise server market, which I saw as destiny.
>
> The decision formed quickly: there would be no Kastner retainer with Microsoft. Not because of hostility, but because the advisory relationship would require educating Gates toward a strategic framework he was not yet ready to hear — and Gates, in that moment and on those terms, was not going to listen. Better to write the research clearly, publish the critique honestly, and leave the relationship at arm's length. From that point forward, Microsoft was, professionally speaking, "don't go there" territory. One peripheral product group, nothing more.

What I took from that talk, and from the evening as a whole, was that Microsoft had low enterprise aspirations beyond a large market for departmental systems. That is my recollection, not a published statement, and it has organized my thinking about Microsoft for more than thirty years. He was interested in the desktop. Beyond the desktop, he was interested in whatever protected the desktop. The enterprise — the glass house, the mainframe, the AS/400 shop, the Unix data center — was not a place he was trying to conquer. It was a place he did not particularly want to go. Oracle was a partner, not a competitor.

I have watched people react to that story with disbelief, because it seems to contradict everything that followed. Microsoft did come to sit at the center of enterprise IT. It runs the desktops, the email, the directory, an enormous share of the departmental databases, and — the claim this whole narrative exists to defend — roughly half of the market in which enterprises actually build their business applications. So how can it be true that the founder disclaimed the ambition?

It is true because the disclaimer is not evidence against the conquest. It is the explanation for its shape. Microsoft did not take the enterprise the way Rome took Gaul, marching in from the top with a strategy and a map. Microsoft was pulled in from below, through the small-and-medium-business middle that no one else was serving, one departmental server and one copy of Office at a time, until the enterprise woke up one morning and discovered it could not decommission Microsoft without unwinding its own supply chain. Bill Gates was accurate as intent. The vision that eventually mattered was not his. It was Steve Ballmer's, and it came late, and it worked anyway.

That is the story. Here is how the record shows it happening.

## The Founding Decision, and an Inherited Database

MS-DOS shipped for the IBM PC in August 1981, and the founding structural decision of the entire personal-computer industry was made in the licensing terms: nonexclusive. Microsoft could sell the same operating system to anyone who built a compatible machine. That single clause is why there was a PC industry and not an IBM product line, and it is the first instance of a pattern that repeats through this whole history. Microsoft's genius was rarely invention. It was in taking something inherited or acquired and turning it into ecosystem gravity. DOS itself was bought from Seattle Computer Products. The pattern was set at the beginning.

Through the 1980s, everything Microsoft did in the shared-network world was defensive of the desktop, exactly as the fireside Gates would have predicted. LAN Manager in 1988, the OS/2 co-development with IBM begun in 1987 and destined to end in acrimony, the OEM'd XENIX — none of it was an offensive into the enterprise. It was a perimeter around the thing Microsoft actually cared about.

But 1988 also produced the free option that would matter most, and Microsoft almost certainly did not understand at the time how much it would matter. In a three-way deal with Sybase and Ashton-Tate, announced in January 1988, Microsoft acquired the rights to the OS/2 — and later the NT — version of Sybase SQL Server.² The archive still carries the lineage explicitly: the technology record for what became Microsoft SQL Server is named, in the data, "Microsoft SQL Server (Sybase SQLServer)," with an era stamped "1988-present." Aberdeen was already studying online transaction processing on Unix minicomputers, for Encore in 1988, and by 1990 was surveying Ingres and Sybase customers for Bull.³ ⁴ The Bull survey remains the earliest properly sourced Sybase field data in my corpus. This was pre-fork Sybase, running on Unix, years from any relevance to Microsoft's fortunes.

The point is worth stating plainly because it governs the RDBMS chapter of this story: Microsoft did not enter the database market by building a database. It entered by inheriting one. It would later fork that code and rewrite it and win with it. But the door it walked through in 1988 was opened by a partnership, not by R&D.

And the other half of the market I am going to spend this narrative describing — the Java half — did not exist yet. Sun Microsystems was in the archive throughout the late 1980s, but as a workstation and Unix-server company. Sun's programming language, the one that would eventually anchor the parallel enterprise-application-development stack, would not arrive until 1995.

## Two Bets, Neither of Them the Enterprise

By 1993 the coverage density in my files jumps, because the industry had reached a genuine hinge. Windows 3.1 was the desktop everyone actually used. Windows NT had been announced. The question in the market was not whether NT would ship. It was whether NT was aimed at the enterprise or at the departmental workgroup.

My recollection is clear on this. NT started life as a workstation and departmental office server. It had no cluster support and limited multiprocessor support. Clustering did not arrive until the Enterprise Edition of NT Server 4.0 in 1997.⁵ And my talk with Gates had told me not to expect a push beyond large departmental systems.

What Aberdeen published in 1993 was narrower. Our operating-systems study told buyers that Unix with a relational database was the clear choice for mid-range systems, and would stay so for at least 18 to 24 months "no matter what happens to Windows/NT."⁶ Our companion study covered the PC and workstation desktop.⁷ The same year's development-toolsets study named Powersoft and Gupta as the leaders in graphical tools for Windows.⁸ Powersoft's PowerBuilder is the road not taken here. It was a better client-server development tool than Visual Basic on most technical merits of the day. Visual Basic was the road Microsoft was already on, and being on the road Microsoft was on turned out to matter more than being technically better. That judgment is mine, not the study's.

Java, when it arrived in 1995, would come at both of them from a third direction entirely — not a better client tool, but write-once-run-anywhere on the server, with the client reduced to a browser or a stripped-down terminal. That reframing is the beginning of the fork that never closed.

## The Jungle, and the Number That Explains Everything

Windows NT 3.1 shipped in July 1993, 3.51 in 1995, 4.0 in July 1996. The anchor document of the RDBMS market in this period — the one I still measure everything downstream against — is Aberdeen's two-volume 1995 consulting report, "Welcome to the RDBMS Jungle."⁹ It recorded three things that turned out to matter enormously for the Microsoft story, and I want to take them in the order of their importance, which is the reverse of the order most people would guess.

Sybase was the second-largest RDBMS supplier by revenue, with $826 million in 1994, up 71 percent year over year, and it was in trouble. A 41 percent stock drop in a single week in April 1995, and a hard scalability ceiling above four CPUs. The Jungle called it what it was: *1980s architecture running out of steam*. That judgment held. Sybase System 11 did not save Sybase; the company was eventually absorbed by SAP in 2010.¹⁰

Microsoft SQL Server 6.0, running on a Digital Alpha, had hit 2,800 tpmC on three CPUs in mid-1995 — leading price/performance for the class. Respectable. But not the number that mattered.

The number that mattered was this: by 1994–1995, Microsoft was already the largest DBMS supplier *by unit sales*. Not by revenue — by units. Because Access shipped inside every copy of Office, and SQL Server was priced to move on the departmental server. That single observation is the entire conquest in miniature, five years before anyone would have called it a conquest. Microsoft was winning on units, at price points the top-down enterprise vendors did not bother to defend, in exactly the small-and-medium-business (and enterprise department) middle that the same archive already understood was un-served. The enterprise vendors were counting revenue and feeling fine. They were losing the count that predicts the future, which is the count of how many organizations are building their next application on your stack.

## The Java Half Comes Into Being

While NT was consolidating the departmental x86 server, Sun was making the opposing bet, and Aberdeen was there for it. Our 1996 study of Sun UltraComputing for Business said Java had taken the software industry by storm and that Sun had again set the industry's vision.¹¹ A companion study covered Sun's data-warehouse servers.¹² The pitch was write once, run anywhere, with the server on Sun hardware and the client dissolved into a JavaStation or a browser-hosted applet.

Aberdeen did not speak with one voice. Our 1996 Internet-architecture report called Java one of the "most overhyped new technologies of the Internet" and told users to expect little from it in the immediate future.¹³ On the near term that was fair. As a guide to the next decade it was a miss. The object-relational database movement was aligning with Java on the enterprise-server side at the same moment.

On the Microsoft side of the same year, Aberdeen delivered its most bullish contemporaneous NT verdict in "Windows NT Server 4.0 — A Giant Step Forward."¹⁴ It got the near-term future right in almost every particular. It predicted NT 4.0 would become a heavy workhorse as a database and application server at the workgroup and departmental level within a year — correct. It predicted NT would displace NetWare in new deployments — correct, and Novell was effectively obsolete by the 2010s. It predicted the LDAP directory promised for NT 5.0 would ship and become the enterprise directory standard — correct, arriving as Active Directory in Windows 2000 Server in February 2000. And it produced the single most durable characterization in the whole archive: Microsoft had become the IBM of the 1990s — a safe bet, not because of technical superiority in any given domain, but because of marketing clout, the ability to attract key ISVs, and sheer persistence in improving core products. That is the exactly-right SMB thesis at the exactly-right moment.

And the same year's companion papers ran the counter-story with equal accuracy. "The Challenge That Is Not" predicted that Microsoft's direct AS/400 attack program would be back-burnered by 1997 — that BackOffice at scale needed eighteen to twenty-four months and millions of dollars of migration with no demonstrated economic advantage, that fewer than 10,000 BackOffice installations were running business-critical OLTP, and that better than 95 percent of AS/400 customers would evolve rather than migrate.¹⁵ All correct. The paper even flagged the irony that Microsoft was running its own business on an AS/400 at the time. A cluster of debunking papers — on the NT/SMP scalability myth, on what it actually took to make NT fail-safe — argued in concert that NT in 1996 was not an SMP-scalable production platform and could only be made to look like one with Digital's Alpha or NCR's hardware underneath it.¹⁶

This is the moment the two markets line up as a structure. The Java-side pitch — a portable enterprise runtime on Unix — and the NT-side pitch — a departmental server on x86 — click into place as the fork that will define enterprise application development for two decades. Neither one is the enterprise mainframe. Both are aimed at everything below it.

## The Emperor and the Joker

May 1997. Microsoft convened Scalability Day in New York — multimillion-dollar staging, the full apparatus of a company announcing its arrival. Bill Gates opened with the sentence that this whole narrative is, in a sense, a response to: "Any business of any size can now run its enterprise applications on Microsoft software and industry-standard hardware."¹⁷

I wrote the response. It was titled "The Emperor Has No Clothes," and it carried the most confrontational framing in the archive: let's not be distracted by marketing hype from reality — or caught by the Big Lie. I use that phrase deliberately, in the technical sense of the term: not an ordinary exaggeration but a claim so large it becomes hard to challenge precisely because of its size. The response went through each Scalability Day demonstration one at a time and found the same defect in every one:

-   One hundred million web hits per day on a two-CPU Pentium Pro — impressive until you noticed it was spread over twenty-four hours, and that Microsoft's own website could not run its actual traffic on a single server.
-   One billion transactions per day — the features of the obsolete TPC-A test, a far cry from a real bank application's functionality.
-   1.8 million emails per day, 50,000 users per Exchange server — on a product that would not ship until the first quarter of 1998, with a benchmark that ignored normal email peaks, while real customers were reporting they could not scale past a few hundred Exchange clients.
-   A terabyte imagery database — no big deal, since every SQL Server competitor already supported large databases.
-   Very Large Memory in SQL Server — something Oracle and Informix had done for over a year on Digital Unix and Alpha.

The bottom line was that the real enterprise high-end legitimately remained the province of Unix, the AS/400, and the mainframe, and my prediction was that Scalability Day would distance Microsoft even further from scalability reality and open a hard-to-close trust gap. Looking back, I think that was right. Windows 2000 and 2003 did substantially improve enterprise scalability, but Unix and then Linux held the enterprise high end through 2005 and well beyond. I was correct on the 1997 state of the world. I was slightly bearish on how fast Windows 2000 would improve. Structurally, the call was right.

Alongside the Emperor paper, my colleague John R. Logan wrote "Microsoft: The Joker of Enterprise IS Computing," and it sharpened the Emperor's tactical critique into a structural one that has aged even better than mine.¹⁸ Logan's thesis was simple and devastating: desktop DNA does not transfer to enterprise IS. He granted Microsoft its superlative desktop record without qualification, and then pivoted — Aberdeen research had yet to discover enterprises, including Microsoft itself, with a history of successfully running mission-critical applications on Microsoft's products. The Joker was the wildcard: a player that can disrupt any hand but cannot be relied upon to deliver a specific one. And his actionable guidance was not "avoid Microsoft." It was "decide deliberately where — and where not — to use Microsoft beyond the desktop." Selective, not wholesale.

In hindsight I would score Logan this way. Microsoft achieved enterprise presence, but not the wholesale replacement of Unix and the mainframe that Gates proclaimed. The desktop-DNA problem Logan identified in 1997 persisted through the Ballmer era and was explicitly addressed only by Satya Nadella's "mobile-first, cloud-first" pivot. Logan's structural insight proved durable. Fixing it became the strategic content of a CEO transition seventeen years later.

Two 1997 papers. Two thesis anchors. Both right for the reasons we articulated at the time, which is the standard I hold my old work to, because being right for the wrong reasons does not count.

And the Java half was coalescing in exactly this window, mirror-imaging every Microsoft move. Aberdeen covered Sun's workgroup-server defense, its attempt to hold a footprint against NT.¹⁹ Sun was meanwhile extending Java up into the enterprise-application tier. IBM was building its enterprise-Java stack, VisualAge for Java and then WebSphere. Forte and the other pre-J2EE Java development environments were contending for the same ground.²⁰ The Java half was assembling itself precisely as the NT half was being called on overreach. The fork was not an accident of hindsight. It was visible in real time to anyone reading both piles of paper.

## The Fork Completes

Microsoft SQL Server 6.5, shipped in 1996, still had Sybase code inside it. SQL Server 7.0, shipped in November 1998, was a major rewrite of that engine, though the last of the Sybase code was not gone until SQL Server 2005.²¹ After the mid-1990s dissolution of the Microsoft-Sybase partnership, 7.0 is the moment Microsoft entered the RDBMS market on its own terms.²² The archive's coverage is dense across the transition — migration studies documenting the choices users were making, the CA market overviews showing a landscape in flux, and the 1998 data-management practice summary marking the post-fork phase shift. This is the tenth year of the option Microsoft bought in 1988 finally paying off as something Microsoft owned outright.

J2EE — the Java 2 Platform, Enterprise Edition — arrived in December 1999, and it became the framing of the Java half for the next decade: Enterprise JavaBeans, servlets, JSPs, JDBC. Aberdeen's May 1998 development-tools practice summary, written before J2EE existed, already tracked Visual Basic and Visual Studio on one side and Java on the other.²³ The web-application tier had forked the same way. The two-market structure was now the working assumption of my own practice's coverage, not a prediction.

On the operating-system side, NT 5.0 became Windows 2000 Server, and here is where I have to mark Aberdeen slightly bearish rather than correct.²⁴ Windows 2000 shipped Active Directory, Kerberos authentication, and the Microsoft Management Console, and it finally buried the LAN Manager ancestry that had been dragging behind NT since 1987. Active Directory plus Exchange became the enterprise identity and mail platform of the entire 2000s decade. This was a larger leap forward than we had expected from the vantage of 1997. The gap between the Emperor's marketing and the product's reality, which had been a chasm in 1997, closed faster than my own analysis predicted. It did not close all the way — Unix and Linux held the high-end — but it closed faster.

## The Belated Pivot

Windows XP shipped in October 2001, and it is the moment the Windows client became genuinely universal.²⁵ Every business in the un-served SMB middle standardized on it. Our coverage tracked the long client-side transition and, two years later, the enterprise-replacement companion argument for finally retiring the Windows 98 and NT machines still in the field.²⁶

But the move that defines this period — the move I had been saying should happen for the better part of a decade — was Microsoft finally buying its way into small-business applications. Great Plains Software, the leading Windows-based accounting package for small businesses, was announced in December 2000 and closed in April 2001 for about $1.1 billion in stock.²⁷ Navision, a Danish ERP vendor with a strong European channel, was acquired in July 2002 for about $1.45 billion.²⁸ The combined unit was branded Microsoft Business Solutions.

Aberdeen's coverage of MBS at the Stampede partner event in 2002 caught the strategy well, and I want to be precise about what that means.²⁹ My colleague Katherine Jones named it as a surround strategy: MBS placed business-specific applications on top of a common business platform to surround and own the SME stack. She named the target market, the VAR channel, the three initial application categories of CRM, PSA, and Manufacturing. The step from there to .NET as the glue between Office, tools and SMB applications is mine, not the paper's. MBS later became Microsoft Dynamics, and Navision's line became Dynamics 365 Business Central.

The .NET Framework itself shipped in February 2002, and I see it as the developer-tool binding that tied the SMB application layer to Windows Server and SQL Server. This is the lock-in mechanism at maturity, and it is worth stating as bluntly as I can: once your small-business applications are written on .NET, running on SQL Server, embedded in Office workflows, your enterprise IT development budget belongs to Microsoft — whether or not you ever run a single mission-critical mainframe workload on Windows. That is the Microsoft half of the enterprise-application-development market, described mechanically rather than as a share number.

I have to name the timing, because it is the crux of my entire argument about Gates. This move should have happened a decade earlier. The un-served SMB middle Aberdeen was writing about in 1996 — the AS/400 small-business base Microsoft was failing to displace — was visible in the early 1990s, to Microsoft and to me. The right time to acquire a small-business applications vendor was 1994 to 1996, not 2001. And Microsoft made the move only after Steve Ballmer had replaced Gates as CEO in January 2000. The Gates-era disclaimer of enterprise vision, the one I mentally recorded over that drink, is entirely consistent with this timing. The SMB applications play was not Gates's play. It was Ballmer's play. It was late. And it closed the loop: Office for productivity, SQL Server for data, Windows Server for infrastructure, Exchange for mail, Active Directory for identity, .NET and Visual Studio for tools, and now MBS for the ERP layer. Everything else became integration — and the integration tax is Microsoft's business model.

On the Java side, the same window ran on a parallel track with a parallel buyer motion. BEA WebLogic and IBM WebSphere absorbed the J2EE enterprise-application tier. JBoss took the open-source middleware share. Eclipse displaced VisualAge and JBuilder to become the dominant Java IDE. And Aberdeen was consulting *inside* that half too — in 2002 we wrote a report directly for Sun's management analyzing its opportunity to take AS/400 workloads.³⁰ The Java half was never a peripheral competitor. It was the parallel enterprise-application-development market, using the same SMB-and-mid-market VAR channel motion as MBS, sitting on a different developer stack. Oracle's E-Business Suite sat on the Java half; MBS sat on the Microsoft half; both sold to the same buyers.

## The SOA Moment Names the Structure

Between 2003 and 2005, the character of my coverage changed, and this is where I have to be scrupulous about attribution, because the central claim of this narrative gets made here.

For years, the Microsoft-side studies and the Java-side studies had run past each other, each describing its own half. The service-oriented-architecture (SOA) benchmark reports of 2005 and 2006 had to look at both. The SOA in IT Benchmark Report of December 2005 treated SOA as something a shop could build on a framework such as .NET or J2EE.³¹ The Composite Applications Benchmark of 2006 documented the platform-consolidation motive directly, with nearly half of respondents naming "simplify IT infrastructure and platforms" as the top business driver.³² And my own authored Q&A that year — a memoir-type piece — named the problems that only make sense in a two-stack world: the "chewing gum and baling wire" problem of stitching heterogeneous systems together, the "accidental architecture" warning against letting integration accrete without design, and the cross-platform, cross-process, cross-application criteria that presuppose more than one application-development stack that has to interoperate.³³

This is where I make the central claim. Java and .NET split the market for enterprise online applications, roughly half each. That was my own research conclusion from the SOA work of those years. Shops chose per project, not per organization: one system on .NET, the next on J2EE. Aberdeen did not publish the fraction, and no sentence in the archive states it. I own it.

The one direct count we did publish should sit beside it. In our 2006 survey on the enterprise service bus, 51 percent of respondents were targeting Java alone for their SOA development, 31 percent both Java and .NET, and 10 percent .NET alone.³⁴ On that measure Java was well ahead. The question was about SOA projects, which were one part of enterprise application work. My conclusion is about the wider market. Readers should weigh the two together.

I think the accidental-architecture warning has held up. The microservices era, from roughly 2015 on, repeatedly produced what I had warned about, in the form of microservices sprawl and distributed monoliths, and teams adopted service meshes and platform engineering to contain them. A 2006 warning about integration accreting without design described a later problem under a different name. That is the kind of thing that makes an analyst feel both vindicated and old. And states a caveat to today's emerging AI agent infrastructure sprawl.

The enterprise-service-bus studies of 2005 and 2006 treated the ESB as the middleware layer bridging the two halves, and by the close of 2007, with the BPM-alignment and SOA-testing work, the SOA arc had moved from "which stack do you choose" to "how do the two halves interoperate and get governed." The two-market structure was stable. The question had become plumbing.

## The Clouds Gather

Through the 2000s the SQL Server line escaped the Sybase codebase entirely and began competing head-to-head with Oracle and DB2 on the industry benchmarks. Exchange grew to dominate enterprise email. Microsoft's Internet arc ran through Internet Explorer against Netscape, through IIS bundled into NT Server 4.0 in 1996, and through the failed attempt to make the web an application platform on Microsoft's own terms with ActiveX and COM and DCOM. Gates's 1995 "Internet Tidal Wave" memo is referenced across several studies as the documented pivot point of Microsoft's Internet awakening — and it is worth noticing that even Gates' most celebrated act of strategic foresight was defensive of the desktop. The tidal wave he was worried about was one that could wash away the franchise, not one that opened a new frontier.

The Java half ran its own Internet arc in parallel. WebSphere became the J2EE web-application server that absorbed the failed client-side applet bet into a dominant server-side position. BEA's Liquid Data layered data integration over WebLogic. Sun spent its late years — the 2003 UltraSPARC coverage, the aggressive Comdex postures — trying to hold the Java half against the .NET half, and losing altitude the whole time. Oracle acquired Sun in January 2010 and folded Java's stewardship into its own enterprise-applications stack.³⁵ The Java half did not die. Its landlord changed. And it had already been reborn in Android.

## The DNA Gets Rewritten

Here is the miss. The largest one, and the one I have the least defense for, so I will state it before I qualify it.

The archive understood compute commoditization. It did not anticipate that infrastructure would migrate to shared utility services managed by Amazon, Microsoft, and Google, rather than remaining enterprise-owned commodity hardware. Public cloud as the dominant enterprise infrastructure model was not seen ex ante.³⁶ And I mark this as the single largest miss in the Microsoft coverage precisely because it is what created Microsoft's second act — the very thing I had spent a decade explaining did not exist could not have been predicted by me to become the engine of everything. But then again, I stepped away from fifty-hour a week analysis plus travel in 2007.

Azure was announced in October 2008, opened for business in February 2010 and matured through the late 2010s into Microsoft's second act,³⁷ and the mechanism was the same SMB-pull mechanism at cloud scale. Office became Office 365 and then added Teams. SQL Server added Azure SQL Database. MBS became Dynamics 365. And .NET became .NET Core — open-source, cross-platform, running on Linux. The desktop DNA never became enterprise DNA; Logan was right about that to the end. But the SMB DNA became cloud DNA. Microsoft's move under Nadella from 2014 forward, from Windows-centric to cloud-first, acknowledged the DNA problem Logan had named in 1997. In January 2024 Microsoft's market value passed three trillion dollars.³⁸

I owe the reader my rebuttal, and I owe it in the same breath as the confession, because otherwise the confession is just theater. I took retirement between 2003 and 2006, during the exact window in which the cloud model coalesced, returning only to run the SOA studies before the sale of Aberdeen Group. And the cloud that was visible at the time I could still see it was not the cloud that won. Early shared-tenant hosting was a privacy non-starter for the enterprise buyers I was advising. The virtualization hardware was immature. Containerization did not exist; Docker arrived in 2013 and Kubernetes in 2015, years after my last active call. The miss is real. I will not pretend it was not. But the reasoning at the time was defensible against the constraints then visible, largely “what will enterprise buyers buy?”, and I would rather a reader judge me on what I could see than on what I could not.

There were other misses, smaller. I was slightly bearish on the *rate* at which Windows 2000 and 2003 would close the enterprise-readiness gap — the structural call was right, the speed was underestimated. The composite conquest mechanism itself — "Office plus Tools plus SMB apps on .NET, running on SQL Server" as one coherent half of a two-stack market — was something the archive covered piece by piece, correctly, on both sides, but did not name as a composite until the mid-2000s SOA work forced the naming. And mobile-first enterprise architecture I under-called: the consumerization thesis was right at the interface level, but the architectural implications of mobile-first were not something I saw in 2005, and Microsoft's own Windows Mobile line died as a consequence while iOS and Android inherited the enterprise mobile footprint. I was retired for that one too, which is an explanation and not an excuse.

## The View From 2026

The two-market structure holds. It has survived Sun's absorption into Oracle, .NET's cross-platform pivot, the containerization wave, and the entire cloud transition — and it holds today.

The Microsoft half is now .NET, C#, TypeScript, Azure Functions, Power Platform, Dynamics 365, and SQL Server with Azure SQL — much of it, by a delicious historical irony, running on Linux under the covers via .NET Core. The Java half is OpenJDK and Oracle Java, Kotlin on the JVM, Spring Boot and Quarkus, WebSphere Liberty and JBoss and WildFly — running on Kubernetes. Both halves ship to the same clouds. Neither half is going away. The platforms the two sides run on have converged — Linux, containers, Kubernetes — far more than the languages and the developer cultures have. A .NET shop and a Spring Boot shop deploy to the same infrastructure and still would not trade developers. Both halves are just waking up too late to the artificial-intelligence development frenzy that is inundating their stacks and surrounding them with agents. The past described here will soon be history.

The claim I have been defending is narrow and I will restate its boundaries so no one over-reads it. Microsoft does not hold half of enterprise IT. AWS wins infrastructure. IBM and Unix retain the mainframe workloads. Apple and Google own enterprise mobile. The claim is about one market — the market where enterprises actually build their line-of-business applications, integrations, workflows, and services — and in that market Microsoft holds roughly half, Java holds roughly the other half, and everything else is a rounding error.

## The Mechanism

So how did it happen? Not the way anyone drew it up, because — and this is the whole point — no one drew it up.

Every top-down enterprise pitch Microsoft ran between 1995 and 2001 was called correctly as overreach at the time it was running. The AS/400 attack: overreach, back-burnered on schedule. Scalability Day: the Big Lie, a trust gap that opened as predicted. The "any business of any size" declaration: an emperor with no clothes, described as such at the time. If Microsoft had needed the top-down conquest to work, it would have lost.

The actual conquest ran through the SMB middle. Office as the identity layer people already lived inside. Visual Basic and Visual Studio and .NET as the ISV tools everyone already knew. SQL Server as the departmental database that shipped cheap and scaled far enough. Windows Server as the departmental server. And, a decade too late but not too late, MBS and Dynamics as the small-business application suite. The enterprise share arrived because the SMB share arrived first — and then the enterprise found it could not decommission the SMB layer without unwinding its own supply chain, its own line-of-business systems, its own developer talent pool. Ecosystem gravity is not a strategy you execute. It is a condition you create and then benefit from, and Microsoft was better at creating it than any company in the history of the industry.

Which brings me back to the excellent scotch whisky, and to the man who never exactly told me he had no enterprise vision. And he certainly did not say he did.

He was interested in the desktop, and beyond the desktop in whatever protected the desktop, and that is a precise description of Microsoft's intent for the entire 1990s period in which the foundations of its enterprise dominance were laid. The database it inherited rather than built protected the desktop by keeping departmental data in the Windows world. The server protected the desktop by keeping the network in the Windows world. Even the Internet Tidal Wave was a defense of the desktop. The vision that turned all that protection into an empire — the vision that finally reached down and bought the SMB applications and bound them to .NET — was not his. It was Ballmer's. And it was late by a decade, which is exactly what you would expect from a vision that had to wait for a change of CEO to exist at all.

Microsoft did not conquer enterprise IT top-down. Microsoft was pulled into it, bottom-up, from the SMB middle it owned almost by accident — and once pulled in, the gravity of Office and Tools and SMB apps on .NET and SQL Server made decommissioning impossible. That is the mechanism. That is the whole story. And Bill Gates was accurate as intent when he told me, over scotch by a fire, though not in those words, that he had no vision for the enterprise. He didn't. The enterprise came to him.

There is a counter-argument to my thesis that I will let readers ponder. Gates is the centi-billionaire and I am not. It is plausible but with scant evidence that Gates knew from the beginning that the way to the enterprise brass ring could only come from the bottom up, through small and mid-size businesses (SMB) to the large companies. But he couldn’t lay out a 15-year strategy to an analyst, me, or anyone else lest competitors grab his profits before he could earn them. My talk with Bill Gates came right after a deep dive with Jim Allchin, who was then leading the Apollo-moonshot-size Windows NT project. Windows NT first shipped in July 1993. Bill must have known it would be a long road to NT and protecting his desktops was a survive-to-prosper strategy.

-- Peter S. Kastner, December 2026

***

## References

Items with an ID in code type are in the Kastner IT Research Archive.

1. `volume-2-ch01-managed-conversation-analyst-relations`: Memoirs, Volume 2, Chapter 1, source of the quoted passage. Kastner's recollection.
2. Visual Studio Magazine, "Microsoft SQL Server Turns 17," May 2, 2006. <http://archive.visualstudiomagazine.com/special/sqlserver/rjennings-overview/>
3. `1988-encore-oltp-market-tps-needs-deee45`: OLTP Market: TPS Needs for Encore.
4. `1990-bull-rdbms-1990-and-2024-metadata-fe61bf`: Ingres/Sybase Customer Satisfaction Survey (Bull).
5. Microsoft, "Sweet Sixteen: A Milestone for Windows Clustering!" <https://techcommunity.microsoft.com/blog/coreinfrastructureandsecurityblog/sweet-sixteen-a-milestone-for-windows-clustering/256507>
6. `nti-4-nextgen-os-timing-1993-a45049`: Timing Your Move to Next-Generation Operating Systems.
7. `nti-3-pc-and-ws-1993-17d49b`: PCs and Workstations: Vying for the 1990's Desktop.
8. `nti-5-development-toolsets-0e71c5`: Advanced Software Toolsets.
9. `jungle-1-5-675c58`: Welcome to the RDBMS Jungle, Chapters 1-5.
10. SAP, "SAP Completes Acquisition of Sybase, Inc.," July 30, 2010. <https://www.sec.gov/Archives/edgar/data/768262/000119312510172265/dex993.htm>
11. `aberdeen-1996-sun-microsystems-ultracomputing-business`: Sun UltraComputing for Business.
12. `aberdeen-1996-sun-microsystems-decision-warehouse`: Sun Decision Warehouse.
13. `aberdeen-1996-computer-telephony-integration`: Internet Architecture: Prescription For Success.
14. `aberdeen-1996-microsoft-windows-nt-server-40`: Windows NT Server 4.0: A Giant Step Forward.
15. `aberdeen-1996-ibm-as400-vs-microsoft-nt-server`: The Challenge That Is Not.
16. `aberdeen-1996-debunking-ntsmp-scalability-myth`: Debunking the NT/SMP Scalability Myth.
17. `1997-microsoft-nt-scalability-day--the-e-6460e2`: The Emperor Has No Clothes.
18. `1997-microsoft--the-joker-of-enterprise--158636`: Microsoft: The Joker of Enterprise IS Computing (John R. Logan).
19. `1997-sun-workgroup-servers-balancing-competition-and-co-cc57b7`: Sun Workgroup Servers: Balancing Competition and Coexistence With Wintel Rivals.
20. `1997-forte-enterprise-development-enviro-a07cf9`: Forte Enterprise Development Environment.
21. Wikipedia, "History of Microsoft SQL Server." <https://en.wikipedia.org/wiki/History_of_Microsoft_SQL_Server>
22. `dbmspr~1-7c854e`: Data Management: 1998 Practice Summary.
23. `develo~1-d25652`: Development Tools: 1998 Practice Summary.
24. `1998-microsoft-windows-nt-5-0-a-planning-guide-cd9d08`: Windows NT 5.0: A Planning Guide.
25. `2001-upgrading-to-windows-xp-a-long-and-winding-road-ps-81e090`: Upgrading to Windows XP: A Long and Winding Road.
26. `why-you-need-to-replace-those-windows-98-and-nt-ma-9b9622`: Why You Need to Replace Those Windows 98 and NT Machines.
27. Microsoft, "Microsoft Completes Acquisition of Great Plains," April 5, 2001. <https://news.microsoft.com/source/2001/04/05/microsoft-completes-acquisition-of-great-plains/>
28. Microsoft, "Microsoft Acquires Navision," July 11, 2002. The price announced in May was about $1.3 billion. <https://news.microsoft.com/source/2002/07/11/microsoft-acquires-navision/>
29. `2002-microsoft-business-solutions-the-new-wave-at-stamp-532ae4`: Microsoft Business Solutions: The New Wave at Stampede (Katherine Jones). The archive holds only the summary.
30. `sun-as400-main-report-2002-c37e2a`: Competing for the IBM AS/400 Market: A Report to the Management of Sun Microsystems.
31. `soa-in-it-e5b373`: The SOA in IT Benchmark Report, December 2005.
32. `ra-composite-apps-289c2f`: The Composite Applications Benchmark Report.
33. `q-a-achieving-more-value-from-enterprise-d1d7dd`: Q&A: Achieving More Value from Enterprise Applications (Kastner).
34. `esb-0617-5cc5fa`: Enterprise Service Bus: SOA Middleware Foundation, July 2006, Figure 5.
35. Oracle, "Oracle Completes Acquisition of Sun," January 27, 2010. <https://www.sec.gov/Archives/edgar/data/0001341439/000119312510015241/dex991.htm>
36. `volume-1-ch10-the-long-view-1966-2026`: Memoirs, Volume 1, Chapter 10, The Long View, on missing public cloud.
37. InfoWorld, "Microsoft Windows Azure cloud reaches general availability stage," February 1, 2010. <https://www.infoworld.com/article/2300071/microsoft-windows-azure-cloud-reaches-general-availability-stage-2.html>
38. Reuters, "Microsoft hits $3 trillion market value, second to Apple," January 24, 2024. <https://www.reuters.com/technology/microsoft-hits-3-trillion-market-value-2024-01-24/>
