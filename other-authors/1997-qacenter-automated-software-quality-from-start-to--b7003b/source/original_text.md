# QACenter: Automated Software Quality From Start to Finish

> Archived from: https://web.archive.org/web/19970604113125/http://www.aberdeen.com:80/secure/profiles/1997/cqa/body.htm
> Original publication date: 1997-01-01
> Author: Aberdeen Group

---

## Original Document Text

**Compuware Corporation**
31440 Northwestern Highway
Farmington Hills, MI 48334-2564
Tel: (888) 531-5106
Internet: www.compuware.com

### Preface

Organizations are facing the hard truth that software complexity breeds errors — the more difficult the application, the more room for potential mistakes. The development of sophisticated systems, Internet/Intranet-based information collection/delivery, and integration with existing technology and legacy systems exact a price in software quality and speed of development.

Automated software testing is the means that many are using to rescue their efforts from ignominy or interminable development delays that, in the end, deliver unreliable software. It is not enough to merely automate an existing manual process, an act which may only perpetuate current problems. Key to the success of the automated testing approach is good software test design, a comprehensive suite of reusable test scripts, a reliable testing methodology, and good test process management, including a test asset repository.

This Profile discusses the benefits of automated testing and highlights Compuware's QACenter, a full suite of such tools that deliver centralized process management, interactive text script creation, an intuitive testing interface, and a reliable, reusable test environment.

### QACenter: The Centerpiece of an Automated Test-Implementation Lifecycle

Automated testing constantly places stress on coordination, mechanisms, and organizations. Testing requires balancing multiple projects, teams of programmers, volumes of testing statistics, and many different versions of software, hardware platforms and operating systems. Thus, QACenter provides a family of integrated testing products for client-server, multitier, and mainframe applications, all of which offer a broad range of capabilities and platform support. QACenter is the middle phase of the three part build-test-implement development process for which Compuware delivers solutions and can be used with UNIFACE 7 development and EcoTOOLS application/database management environments for full application lifecycle support.

The QACenter family is available for Windows, Windows 95, Windows NT, DOS and Unix applications, running on TCP/IP, NETBIOS, and IPX/SPX networks. Supported large systems environments include, CICS, VTAM, IMS/DC, and TSO among others. Databases supported include Oracle, Sybase, and SQL Server as well as the ODBC database access specification. Several major client-server application development environments are supported, such as — Developer/2000, PowerBuilder, SQLWindows, Visual Basic, and UNIFACE. Applications incorporating Web-HTML or Tuxedo can also be tested within QACenter. The tools are available as an integrated package or can be used independently to address specific testing concerns.

QA Center is comprised of three major categories of tools: client/server automated testing tools, test process management products, and mainframe test tools.

**Automated Testing Tools**
- QARun, a client-based tool for character and GUI capture and playback
- QAStress, for effective client load testing of Windows applications
- QALoad, for server load testing of database applications

**Test Process Management Products**
- QADirector, a repository-based framework for test process management and centralized script execution for client-server and mainframe test automation
- QATrack, a defect tracking and management facility

**Mainframe Testing Tools**
- QAHiperstation, a full testing environment for VTAM applications
- QAPlayback, an automated testing tool for use with CICS applications

### Automated Testing Benefits

Aberdeen research shows that automated software testing has a significant positive impact on software quality, timely application delivery, and ongoing maintenance costs, especially when integrated early on in the product development cycle. As an automated software testing suite, QACenter can help developers to achieve polished and bug-free applications, shortened QA cycles, highly maintainable code, cost effective development cycles, and quicker software delivery. Aberdeen believes that organizations with a serious eye towards future success will consider purchasing and using an automated testing tool and/or testing environment in the next two years. Most importantly, automated testing, compared to manual testing processes and executed effectively, can dramatically reduce the application testing cycle and its cost by as much as 50-75 percent.

Faced with shortened delivery deadlines, more complex applications, increased systems integration needs, and increased end-user demands, IS management is looking to integrate a testing methodology earlier, in the coding phase of the development cycle rather than a separate testing phase, and to provide a comprehensive set of tools for use in creating and managing the process. Automated testing will enable fewer testers to clean up more code, run more types of tests on the same code, target code inconsistencies early in the development phase, and constantly execute unattended processes for better results. Centralized process management can help to ensure that all test results are recorded, bugs are tracked, team development techniques are efficiently employed, assignments are allotted, and reliable software is delivered. In this manner, QACenter can deliver benefits that extend throughout the application's lifecycle.

**Figure 1: Basic Principles for Automated Testing**

- Make a long-term and high-level commitment to automated testing
- Follow a methodology that is designed for handling automated testing
- Re-prioritize developers' and testers' assignments to reflect new skill requirements
- Start the testing process early and continuously test code until the final version
- Keep track of all reported bugs and prioritize them
- Generate tests and run test cases that reflect as closely as possible the demands of the target execution environment
- Test database and "backend" operations, not just the client software
- Retest everything when one change occurs
- Ensure that the testing environment mirrors the application target environment
- Establish testing goals at the outset and stick to them throughout a development cycle
- Test every combination for interoperability between client, middleware, and server
- Keep historical data on the testing process
- Test custom components before distribution

*Source: AberdeenGroup, January 1997*

### Centralized Test Process Management

Aberdeen research has shown that an organized and well-thought-out testing process can significantly improve QA results, especially when testing large systems in a team environment. Tests that are improperly thought out or incorrectly implemented can return false results and cause more problems than they solve. Thus it is especially important to both manage the process of testing and the creation of the test scripts themselves.

QADirector is the maestro that orchestrates the test management process within QACenter. It allows development managers to coordinate teams of programmers, create test scripts, maintain a baseline of the tested software, keep documentation up to date, and act as an archive for test scripts and a clearinghouse for development tools. QADirector takes this a step further by allowing organizations to capture and retain the effort expended in producing viable test scripts. An integrated test asset repository lets developers manage test scripts as assets, which can be adapted and reapplied to new versions of the software as they need to be tested or used on similar projects in the future. The test scripts themselves gain value and become more important to the overall QA process. The process becomes more efficient as it is fine-tuned over time, and the user avoids delays or other difficulties caused by bad test scripts or a mismanaged process. This is a key advantage of QACenter, since testing costs are often 1/3 of the overall development budget.

Developers can use QADirector to control the complicated test process. For example, developers can build test scenarios (specific instances of requirements and test cases); execute multiple test cases in a selected sequence; can provide centralized access to these testing resources to developers; and can tie the management of the testing process closely to its execution—a gap that many non-integrated tools cannot fill and where many costly mistakes are often made. Via QADirector test planners can not only create, plan, and track testing scripts and scenarios, but also view the statistics associated with the test's execution. QADirector automatically records the success or failure of every test and maintains a testing history. This data can then be viewed through customizable graphs and reports.

### A Scalable and Flexible Test Environment

Aberdeen research has determined that for a testing environment to be truly effective it must be able to adapt easily to the immediate needs of the developer — particularly when applied to testing methodologies — and it must be able to scale up or down depending upon the project for which it is needed.

QADirector automates the testing process from test planning and design until the project is "out the door" and does this across multiple platforms. QARun, QATrack, QAStress, and QALoad are client-server applications that focus on the rapidly growing market for object- and text-based client-server applications deployed on Windows and Unix, including Web sites.

At several stages in the planning and implementation of the test process QACenter allows developers to customize the process or incorporate their own methodology and requirements into the test specifications. It does not force developers to bow to a rigidly predefined way of testing or set of testing criteria. QADirector does not tie developers down to any particular methodology, but instead offers a set of user definable fields or templates that let developers adapt the testing process to suit their own or industry-established testing methodologies or guidelines. This decreases the possible staff resistance to implementing automated testing that can create barriers to effectiveness, and helps to make developers more productive by merging familiar and proven requirements with a new process.

### Dynamic Test Scripting Environment

The scripting language used to create tests must be robust and powerful, or the tester may not be able to create the best test scenarios and the test process will not work as well. Moreover, users are constantly clamoring for an intuitive visual environment that makes script coding easier and test coders more productive. QARun delivers a comprehensive, robust, and powerful scripting language merged with rapid, easy testing. The process is simplified by automating the creation of test scripts as much as possible through a QARun function that automatically translates user action into script commands.

For each user action, a corresponding piece of test code is written that will repeat that same operation. Therefore, to create a test, the tester merely sits down and executes all those operations and commands that are to be tested; QARun writes the scripts. This also ensures that developers who have more programming skills are focused on finding and correcting bugs, not generating time-consuming and repetitive test scripts.

QARun Workshop provides a test development environment that includes a Script Editor, a Logfile Viewer for viewing feedback from tests that have been run, and a Dialog Editor for changing the input to a particular test run.

### A Full Range of Testing Types

QACenter delivers a comprehensive set of testing capabilities that target the major testing types. But not all tests are created equal. According to Aberdeen research, developers find a large percentage of application bugs and inconsistencies when stress testing an application for performance under maximum loads and load testing database servers for user capacity.

QAStress helps developers to determine how an application will react when burdened with a large number of concurrent users or when other stressful situations occur. Since a healthy percentage of client-server applications fail because they cannot scale to meet the demands of the production environment, stress testing is a critical part of the testing process.

Database-connection performance can be a real bottleneck to application performance. QALoad can simulate hundreds or thousands of users executing multiple operations. QALoad aids developers in determining if the database server can handle the load that it will be required to bear and deliver acceptable performance levels. It offers a dynamic scripting environment that creates scripts rapidly through a capture/playback metaphor. QALoad also features EasyScript, which allows test scripts to be customized for specific applications and test environments and provides a set of pre-written scripts for Oracle, Sybase, and SQLServer RDBMSs, the Tuxedo transaction processing monitor, and Distributed Computing Environment (DCE) middleware.

### Internet Application Testing

QACenter can aid organizations with the delivery of Internet applications through its support of such Internet protocols and languages such as HTTP, HTML, and Java. QACenter focuses on testing from the client perspective, where application requests are generated, and works within a Netscape or Microsoft Internet browser to test Web applications. QADirector is able to set up all the tests into one executable scenario. The QALoad recorder can capture standard end-user actions to create testing scripts that are executed, simulating thousands of users for standard load testing. In this manner Internet applications can be tested just like client-server applications, in a familiar environment, and without purchasing a new and separate testing suite for Internet applications.

While QACenter delivers the expected testing benefits for Internet applications, it also offers a couple of innovative ways to get around characteristics specific to Internet applications that can cause difficulties for many testing tools, such as entirely visual elements and waiting for server responses to client requests. A technique called **visual scripting** enables developers to automatically test applications that contain visual elements that do not contain any text clues as to their purpose (buttons with graphics, bitmapped screen hotspots, and maps). Another unique feature, **automatic variable replacement**, allows developers to test the response of the server to the client by substituting variables for data.

### Integration With Existing Software

QACenter offers a unique value proposition. Its mainframe automated testing tools, in conjunction with their client-server counterparts, allow developers to test related GUI and character-based applications in parallel so that new ones can be deployed and older ones can be updated with less effort and cost.

QAHiperstation is a mainframe capture/playback and load testing tool that records the actions of users, allows testers to play back the test scripts in a slow or fast mode, and produces comparisons of the test results. IBM's REXX scripting language is used to customize scripts or add further capabilities. QAHiperstation's Global Recording and Unattended Mode features allow developers to execute stress and volume testing by recording any number of users and running the tests any number of times.

QAHiperstation includes several options. The Advanced Program to Program Communications (APPC) option allows developers to test LU6.2 applications and a version of QAHiperstation for SAP automates the testing of SAP R/2 applications by capturing and replaying SQP transactions at the VTAM level.

QAPlayback is a mainframe testing environment for CICS applications. It captures transactions and automatically generates test scripts that are played back in a simulated production environment while delivering reports that compare one test run's results to another. Tailored to test CICS applications, QAPlayback can simulate large concurrent transaction volumes. It supports Distributed Transaction Processing (DTP), so that developers can capture and re-execute transactions that involve file and database information from multiple CICS regions.

### Strategic Testing and Implementation Support

**Defect Tracking and Management.** The majority of users have voted for defect tracking and resolution management as one of the most important features in an automated testing system. QATrack identifies software bugs, documents the defects, assigns defects to a particular developer for correction, and helps resolve those defects with clean code.

Defects that are discovered in the testing process are loaded from the QARun logfile into QATrack, where the defects are fully documented in the Test Asset Repository. QATrack is designed for use in a team programming environment and can track the resolution of a defect through the process of flagging a defect, attempting to resolve the defect, and re-testing the software to determine if the defect has been corrected.

**Test Maintenance and Reuse.** Carefully designed and scripted tests are considered important enterprise software assets. They can be archived, managed, and made available for reuse. QACenter's QADirector has its own repository for storing and managing test assets.

### Application Testing and the Year 2000 Challenge

The Year 2000 data rollover has organizations rushing to inspect and fix COBOL applications. However, the problem is not just to find a glitch in the code and fix it, but to make sure that all other applications are not affected by the changes and potentially to use this as an opportunity to optimize for performance or correct other issues. Compuware's QACenter is unique in its span of client-server and mainframe automated testing tools which will allow developers to test every aspect of its mission-critical applications from the mainframe to a PC.

QACenter, especially QAHiperstation and QADirector, can be a crucial part of the effort to plan, create, and execute a Year 2000 conversion effort. Automated testing is the only answer to ensuring bulletproof systems at this date, since it is too late and too expensive to implement entirely new systems. Compuware provides the tools and the expertise for Year 2000 conversion activities with its PRODUCTION 2000 consulting approach that integrates its tools, processes, and staff to ensure the most timely and cost effective conversion. The automated testing tools also complement Compuware's other offerings for Year 2000 success, such as XPEDITER and File-AID.

### Competition

QACenter competes most directly with other vendors, such as Mercury Interactive, that provide automated testing tools for a variety of platforms. It also competes, but not directly, with Windows-specific testing tools provided by SQA and Segue.

Compuware differentiates QACenter from all of these suppliers through its support of the full implementation lifecycle — create test (data management), execute repeatable test (automated testing), identify errors (fault management), correct errors (interactive analysis and debugging). Many vendors only address automated testing areas and do not identify system level errors, or include data management and defect tracking. In addition, Compuware's status as a consistent financially stable supplier and its long-term commitment in the development-related tools marketplace are matched by few, if any suppliers. Also, Compuware's large stable of testing services professional places it in a premier position among cross-platform automated testing tool suppliers in the industry.

### Compuware Automated Testing Services

The expertise that Compuware has obtained over the years as a consulting organization can be transferred to others through its testing implementation services. Consultants are available to help implement a testing methodology, choose an appropriate testing architecture, and install and customize QACenter to meet almost any organization's needs.

### Financials

Founded in 1973, Compuware Corp. saw more than $600 million in revenues for fiscal year 1996. Total revenues for the second quarter of fiscal 1997 were $184.3 million, an increase of 31.7% over the second quarter of fiscal 1996, a trend that bodes well for Compuware.

### Conclusions

Automated software can be used as a preemptive strike against defective software, overloaded development budgets, and untimely software delivery. QACenter has addressed several key needs in this realm; providing centralized test process management, support for multiple platforms and protocols, a scalable and customizable test environment, a dynamic test scripting capability, support for a full-range of test types, a Year 2000 testing ability, and Internet testing functionality.

QACenter is a fully-capable enterprise-level testing environment that sports an integrated test asset management repository for making the most of the time and energy spent in planning, creating, and executing automated testing. QACenter should help developers deliver better software in the short term and can become an integral part of a long term strategic IS test process management initiative across the organization.

Compuware has several challenges that it must face to keep its position as a premier vendor of cross-platform automated testing tools and to leverage QACenter as a key role in the Build, Test, Implement, Manage synergistic cycle embodied by UNIFACE, QACenter and EcoTOOLS. Aberdeen expects that QACenter will continue to deliver tight integration with such high end tools such as Oracle's Developer/2000; will incorporate an integrated framework under which all of the QACenter tools will more closely work together and will be viewed as one overall testing environment; and provide a common scripting language that will encompass all tools.

It is clear that automated testing combined with QACenter's test process management capabilities, client-server-to-mainframe testing functionality, and data/systems management features will deliver a sizable and valuable improvement in overall software quality and delivery. No IS decision maker can now overlook the need for the automated testing tools that have fast become a necessity in the complex application development lifecycle, nor should they overlook the power and premier status of Compuware's QACenter.

---

*Copyright 1997 Aberdeen Group, Inc., Boston, Massachusetts*
*AberdeenGroup, Inc. | One Boston Place | Boston, Massachusetts 02108 USA*

---

## Frictionless Data Package Metadata

> Auto-generated by Archival Ingest Skill v13

### Study Record

| Field | Value |
|-------|-------|
| study_id | qacenter-automated-software-quality-from-start-to--b7003b |
| title | QACenter: Automated Software Quality From Start to Finish |
| author | Aberdeen Group |
| date | 1997-01-01 |
| type | market-study |
| subject_domain | automated-software-testing |
| methodology | industry-analysis, competitive-profiling |
| source_file | 1997 QACenter_ Automated Software Quality From Start to Finish pr.pdf |
| license | CC-BY-4.0 |

### Abstract

Aberdeen Group profiles Compuware's QACenter, a comprehensive automated software testing suite spanning client-server and mainframe platforms. The study documents QACenter's component tools (QARun, QAStress, QALoad, QADirector, QATrack, QAHiperstation, QAPlayback), evaluates its competitive position against Mercury Interactive and SQA/Segue, and presents Aberdeen's research showing that automated testing can reduce application testing cycles and costs by 50-75%. Aberdeen concludes that QACenter is a fully capable enterprise-level testing environment and that automated testing tools have become a necessity in the complex application development lifecycle.

### Document Assessment

| Dimension | Rating | Rationale |
|-----------|--------|-----------|
| **Importance** | high | Aberdeen Group's 1997 study was an early authoritative analyst endorsement of enterprise automated software testing at a time when the practice was not yet standard; it articulates the foundational rationale (cost reduction 50-75%, Y2K urgency, Internet testing) that drove adoption across the industry. |
| **Relevance** | medium | The study's core thesis — that automated testing reduces cost and improves quality — remains directly applicable; however specific platforms (CICS, VTAM, client-server toolsets) are dated; the broader framework for automated testing evaluation transfers strongly to modern CI/CD and DevOps contexts. |
| **Prescience** | medium | Aberdeen predicted Compuware QACenter would maintain leadership via tight Oracle Developer/2000 integration and a unified scripting language — Compuware was acquired by Thoma Bravo in 2014 and by BMC in 2020 where the products were absorbed; QACenter did not maintain independent market leadership but the automated testing market it helped define grew enormously. |

### Prescience Detail

**Prediction 1:** QACenter future requirements — Oracle Developer/2000 integration
- **Claimed:** Tight integration with Oracle Developer/2000 expected to be maintained and extended
- **Year:** 1997
- **Confidence at time:** medium

**Actual Outcome 1:** QACenter market position outcome
- **Result:** Compuware taken private by Thoma Bravo 2014; acquired by BMC 2020; QACenter brand absorbed into BMC AMI; Mercury Interactive (acquired by HP 2006) became market leader; Oracle Developer/2000 itself was discontinued
- **Confidence:** verified
- **Notes:** The specific product predictions did not materialize; the broader market prediction (automated testing becomes essential) was fully correct

**Prediction 2:** QACenter unified scripting language
- **Claimed:** Common scripting language encompassing all QACenter tools needed for product coherence
- **Year:** 1997
- **Confidence at time:** medium

**Actual Outcome 2:** QACenter scripting unification
- **Result:** QACenter was not unified before Compuware's privatization; this gap contributed to Mercury Interactive's dominance
- **Confidence:** verified
- **Notes:** Aberdeen correctly identified this as a challenge but QACenter failed to overcome it

### Entities Referenced (6)

| Entity | Type | Status | Successor |
|--------|------|--------|-----------|
| Compuware Corporation | company | acquired | BMC Software (2020) |
| Mercury Interactive | company | acquired | HP (2006) |
| SQA Inc. | company | acquired | Rational Software (1997) |
| Segue Software | company | acquired | Borland (2007) |
| Oracle Corporation | company | active | — |
| Aberdeen Group | firm | acquired | HCL Technologies / Harte-Hanks |

### Technologies Referenced (15)

| Technology | Category | Vendor | Lifecycle (at study) | Lifecycle (current) |
|------------|----------|--------|---------------------|---------------------|
| QACenter | framework | Compuware | mature | obsolete |
| QARun | application | Compuware | mature | obsolete |
| QADirector | application | Compuware | mature | obsolete |
| QALoad | application | Compuware | mature | obsolete |
| QAStress | application | Compuware | mature | obsolete |
| QATrack | application | Compuware | mature | obsolete |
| QAHiperstation | application | Compuware | mature | obsolete |
| QAPlayback | application | Compuware | mature | obsolete |
| UNIFACE | framework | Compuware | mature | legacy-supported |
| EcoTOOLS | application | Compuware | mature | obsolete |
| Windows NT | platform | Microsoft | emerging | obsolete |
| Java | language | Sun Microsystems | emerging | active |
| Oracle Developer/2000 | framework | Oracle | mature | obsolete |
| PowerBuilder | framework | Sybase | mature | legacy-supported |
| Visual Basic | language | Microsoft | mature | legacy-supported |

### Observation Summary

- Total observations: 25
- By type: framework-factor (8), market-data (4), strategy-classification (4), technology-assessment (2), viability-prediction (2), actual-outcome (2), expert-opinion (2), benchmark-result (1)
