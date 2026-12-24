# Experiment 2: Work breakdown structure and estimation

Blood Donor Network · BCSE301P Software Engineering Lab · Faculty: Prof Anil Kumar K, SCOPE, VIT Vellore

Name: Naman Jain · Registration number: 24BKT0140

## 1. Experiment number, title and date

Experiment 2: Work breakdown structure and estimation. Date: 16 December 2026.

## 2. Aim

To decompose the Blood Donor Network project into a work breakdown structure in four ways (process, product, geographic and role based), to estimate effort, duration, staffing and cost, and to produce a schedule with dependencies, milestones and a critical path.

## 3. Tools used (with versions)

| Tool | Purpose | Version used |
| --- | --- | --- |
| Python (matplotlib) and Graphviz | Gantt chart, network diagram, resource histogram | Python 3.13.1, matplotlib 3.11.0, Graphviz |
| draw.io | WBS trees | draw.io web (app.diagrams.net) |
| LibreOffice Calc or Excel | COCOMO and PERT sheet | Microsoft Excel (Microsoft 365) |
| LibreOffice Writer, MS Word or Google Docs | Report | Microsoft Word (Microsoft 365) |
| ProjectLibre | Project plan (.pod files) | 1.9.8 |
| Git and GitHub | Repository | Git 2.47.1.windows.2 |

*Table: Tools*

## 4. Brief theory

A work breakdown structure splits the whole scope into smaller deliverables until each piece, called a work package, can be estimated, given to one owner and finished in about 8 to 80 hours. The **100% rule** says the children of a node together cover all of its work and nothing extra, so nothing is forgotten and nothing is counted twice.

The same work can be grouped in four ways. A **product** view follows the parts of the system, a **process** view follows life-cycle phases, a **geographic** view follows where the work is done, and a **role** view follows who is responsible. The packages are identical; only the grouping changes.

**Basic COCOMO** (organic mode) estimates the whole project from its size in thousands of lines of code: effort E = 2.4 × KLOC^1.05 person-months, duration D = 2.5 × E^0.38 months, and average staff = E ÷ D. **Three-point (PERT) estimation** handles single tasks: with optimistic O, most likely M and pessimistic P durations, the expected time is Te = (O + 4M + P) ÷ 6 and the uncertainty is σ = (P − O) ÷ 6. The **critical path** is the longest chain of dependent tasks; any delay on it delays the project.

## 5. Procedure followed, including deviations

1. Took the main deliverables from the Experiment 1 backlog.
2. Built the product-based WBS, three levels deep, with 25 work packages, and checked the 100% rule.
3. Rearranged the same 25 packages into process, geographic and role views.
4. Wrote dictionary entries for 8 work packages.
5. Estimated size in KLOC and applied basic COCOMO.
6. Gave O, M and P for every package and calculated Te and σ in a spreadsheet.
7. Linked the tasks with finish-to-start dependencies, added milestones, and worked out the critical path and a one-person levelled schedule.
8. Drew the Gantt chart, network diagram and resource histogram from the same task data, and prepared a ProjectLibre plan (two .pod files).

**Deviations from the lab sheet:**

- The project is done by one student, so the role view and the resource assignment use one person who holds every role.
- The geographic view assumes one person working from two places (Vellore and Chennai) plus the cloud. This split is an assumption, not a real team.
- Sprint review milestones are fixed to every Friday of the one-week sprints. Five extra module-complete milestones are tied to task completion.
- The charts in this report were drawn by script, not in ProjectLibre. The same tasks were then imported into ProjectLibre 1.9.8 and saved as two .pod files: the critical path plan and the one-person schedule. They have no module headings, because headings made it drop a link.
- Durations assume one person working 8 productive hours a day, Monday to Friday, with no holidays, starting Monday 21 December 2026. At 4 hours a day the schedule would take about twice as long.

## 6. Outputs

### 6.1 Main deliverables

| Branch | Deliverable | Backlog stories |
| --- | --- | --- |
| 1 Donor management | Registration, consent, availability, history | US01, US02, US12 |
| 2 Blood requests | Raising, answering, tracking and closing requests | US05, US07, US08, US10 |
| 3 Matching and alerts | Compatibility, distance ranking, SMS alerts | US05, US06, US09 |
| 4 Hospital and blood bank administration | Donor and hospital verification, donations, stock | US03, US04, US11 |
| 5 Platform | Database, security, testing, deployment | Supports all stories |
| 6 Project management and documentation | Planning, requirements, design models, reviews | Supports all stories |

*Table: Main deliverables taken from the Experiment 1 backlog*

### 6.2 Four WBS views

Each view below contains the same 25 work packages exactly once; this was checked by script. Editable draw.io files for all four are in the repository folder.

![Product-based WBS (three levels, 25 work packages)](wbs-1-product.png)

*Figure: Product-based WBS (three levels, 25 work packages)*

![Process-based WBS (work package IDs from the product view in square brackets)](wbs-2-process.png)

*Figure: Process-based WBS (work package IDs from the product view in square brackets)*

![Geographic-based WBS](wbs-3-geographic.png)

*Figure: Geographic-based WBS*

![Role-based WBS](wbs-4-role.png)

*Figure: Role-based WBS*

**100% rule check:** in the product view the six branches cover donor, request, matching, administration, platform and management work, and each level-2 group is the sum of its work packages. In the other three views the six phases, three locations and five roles each cover all 25 packages with no package repeated. The out-of-scope items from Experiment 1 (laboratory testing, patient records and payments) have no work package.

### 6.3 The same work packages in all four views

| ID | Work package | Process phase | Location | Role | Te (days) |
| --- | --- | --- | --- | --- | --- |
| 1.1.1 | Registration form and validation | Implementation | Chennai | Developer | 5.2 |
| 1.1.2 | Consent records | Implementation | Vellore | Developer | 3.3 |
| 1.2.1 | Availability and location update | Implementation | Chennai | Developer | 5.3 |
| 1.2.2 | Donation history view | Implementation | Chennai | Developer | 3.2 |
| 2.1.1 | Raise blood request | Implementation | Chennai | Developer | 6.5 |
| 2.1.2 | Accept or decline response | Implementation | Chennai | Developer | 5.3 |
| 2.2.1 | Response tracking | Implementation | Chennai | Developer | 5.3 |
| 2.2.2 | Close fulfilled request | Implementation | Chennai | Developer | 2.2 |
| 3.1.1 | Blood group compatibility rules | Implementation | Vellore | Developer | 6.5 |
| 3.1.2 | Distance ranking | Implementation | Vellore | Architect | 8.7 |
| 3.2.1 | SMS gateway integration | Implementation | Vellore | Developer | 7.5 |
| 3.2.2 | Delivery status and retry | Implementation | Vellore | Developer | 5.3 |
| 4.1.1 | Donor verification | Implementation | Chennai | Developer | 4.2 |
| 4.1.2 | Hospital account approval | Implementation | Chennai | Developer | 4.2 |
| 4.2.1 | Record donation | Implementation | Vellore | Developer | 5.2 |
| 4.2.2 | Update blood stock | Implementation | Vellore | Developer | 5.3 |
| 5.1.1 | Database schema | Design | Vellore | Architect | 5.2 |
| 5.1.2 | Authentication and roles | Implementation | Vellore | Developer | 6.7 |
| 5.1.3 | Access control and privacy | Design | Vellore | Architect | 5.3 |
| 5.2.1 | Testing | Testing | Cloud | Quality lead | 9.3 |
| 5.2.2 | Deployment and CI | Deployment | Cloud | Scrum master and DevOps | 5.3 |
| 6.1.1 | Sprint planning and board upkeep | Project management | Vellore | Scrum master and DevOps | 6.3 |
| 6.1.2 | Requirements and backlog | Requirements | Vellore | Product owner | 6.2 |
| 6.2.1 | Design models and diagrams | Design | Vellore | Architect | 8.3 |
| 6.2.2 | Diagram review and consistency checks | Testing | Vellore | Quality lead | 5.2 |

*Table: Cross-reference of the 25 work packages*

### 6.4 WBS dictionary

| ID | Description | Deliverable | Owner | Acceptance criterion |
| --- | --- | --- | --- | --- |
| 1.1.1 | Donor enters name, blood group, contact and location; the system validates each field and saves the donor. | Registration screen and API with field validation | Developer | A donor with valid data is saved; invalid blood group, phone or missing consent is rejected with a clear message. |
| 2.1.1 | Hospital creates a request with blood group, units, urgency and needed-by time. | Request form and API | Developer | Only an approved hospital can submit; a request with all fields is stored with status Open. |
| 3.1.1 | Rules that decide which donor groups can serve a requested group. | Rules module with unit tests | Developer | All 8 requested groups return the correct donor groups in a test table agreed with the product owner. |
| 3.1.2 | Orders eligible donors by distance from the hospital and filters out unavailable ones. | Ranking function and test data | Architect | For 20 sample donors the order matches hand-calculated distances; unavailable donors never appear. |
| 3.2.1 | Sends an alert to shortlisted donors through the external SMS service. | SMS client with configuration and a test message | Developer | A test alert reaches a test phone within 1 minute and the gateway response is stored. |
| 4.1.1 | Blood bank staff confirm a registered donor before the donor can be alerted. | Verification screen and status field | Developer | Only verified donors are matched; every verification records who did it and when. |
| 5.1.1 | Tables, keys and constraints for donors, hospitals, requests, responses, donations and stock. | Schema script and entity-relationship model | Architect | Schema creates without errors and every story in the backlog can be stored and retrieved. |
| 5.2.1 | Test plan, test cases and results for all modules. | Test cases, results and defect list | Quality lead | Every Must story has at least one passing test; no open critical defect. |

*Table: WBS dictionary (8 of 25 work packages)*

### 6.5 Size and COCOMO estimate

| Module | KLOC |
| --- | --- |
| Donor management | 0.6 |
| Blood requests | 0.6 |
| Matching and alerts | 0.7 |
| Hospital and blood bank administration | 0.5 |
| Platform (authentication, database, access control) | 0.6 |
| Total | 3.0 |

*Table: Size estimate (my own analogy-based assumption)*

Basic COCOMO in organic mode, with size 3.0 KLOC:

- Effort E = 2.4 × 3.0^1.05 ≈ **7.6 person-months**
- Duration D = 2.5 × 7.6^0.38 ≈ **5.4 months**
- Average staff = 7.6 ÷ 5.4 ≈ **1.4 full-time people**

**Cost** = effort × monthly cost per person. I assume a notional Rs 50,000 per person-month, so cost = 7.6 × 50,000 ≈ **Rs 3.8 lakh**. This is an assumed figure for planning, not a real salary.

### 6.6 PERT estimates

| ID | Work package | O | M | P | Te | σ |
| --- | --- | --- | --- | --- | --- | --- |
| 1.1.1 | Registration form and validation | 3 | 5 | 8 | 5.2 | 0.83 |
| 1.1.2 | Consent records | 2 | 3 | 6 | 3.3 | 0.67 |
| 1.2.1 | Availability and location update | 3 | 5 | 9 | 5.3 | 1.00 |
| 1.2.2 | Donation history view | 2 | 3 | 5 | 3.2 | 0.50 |
| 2.1.1 | Raise blood request | 4 | 6 | 11 | 6.5 | 1.17 |
| 2.1.2 | Accept or decline response | 3 | 5 | 9 | 5.3 | 1.00 |
| 2.2.1 | Response tracking | 3 | 5 | 9 | 5.3 | 1.00 |
| 2.2.2 | Close fulfilled request | 1 | 2 | 4 | 2.2 | 0.50 |
| 3.1.1 | Blood group compatibility rules | 4 | 6 | 11 | 6.5 | 1.17 |
| 3.1.2 | Distance ranking | 5 | 8 | 15 | 8.7 | 1.67 |
| 3.2.1 | SMS gateway integration | 4 | 7 | 13 | 7.5 | 1.50 |
| 3.2.2 | Delivery status and retry | 3 | 5 | 9 | 5.3 | 1.00 |
| 4.1.1 | Donor verification | 2 | 4 | 7 | 4.2 | 0.83 |
| 4.1.2 | Hospital account approval | 2 | 4 | 7 | 4.2 | 0.83 |
| 4.2.1 | Record donation | 3 | 5 | 8 | 5.2 | 0.83 |
| 4.2.2 | Update blood stock | 3 | 5 | 9 | 5.3 | 1.00 |
| 5.1.1 | Database schema | 3 | 5 | 8 | 5.2 | 0.83 |
| 5.1.2 | Authentication and roles | 4 | 6 | 12 | 6.7 | 1.33 |
| 5.1.3 | Access control and privacy | 3 | 5 | 9 | 5.3 | 1.00 |
| 5.2.1 | Testing | 6 | 9 | 14 | 9.3 | 1.33 |
| 5.2.2 | Deployment and CI | 3 | 5 | 9 | 5.3 | 1.00 |
| 6.1.1 | Sprint planning and board upkeep | 4 | 6 | 10 | 6.3 | 1.00 |
| 6.1.2 | Requirements and backlog | 4 | 6 | 9 | 6.2 | 0.83 |
| 6.2.1 | Design models and diagrams | 5 | 8 | 13 | 8.3 | 1.33 |
| 6.2.2 | Diagram review and consistency checks | 3 | 5 | 8 | 5.2 | 0.83 |

*Table: Three-point estimates for the 25 work packages (days)*

| Branch | Te total (days) |
| --- | --- |
| 1 Donor management | 17.0 |
| 2 Blood requests | 19.3 |
| 3 Matching and alerts | 28.0 |
| 4 Hospital and blood bank administration | 18.8 |
| 5 Platform | 31.8 |
| 6 Project management and documentation | 26.0 |
| Total | 141.0 |

*Table: Expected effort by branch*

Total expected effort is 141.0 person-days, which is 6.7 person-months at 21 working days per month. COCOMO gives 7.6 person-months, so the two methods differ by 12%. The two are not fully independent: I set the size after drafting the task estimates, so the match is a consistency check on my size assumption, not independent proof.

### 6.7 Schedule, critical path and resources

The 25 tasks are linked with finish-to-start dependencies, five module-complete milestones are tied to the last task of each module, and a sprint review milestone of zero duration is fixed to every Friday (29 in total). The network gives a **critical path of 95.7 days** through 16 tasks, with a standard deviation of 4.4 days.

**Critical path:** 6.1.1 → 6.1.2 → 5.1.1 → 5.1.2 → 4.1.2 → 2.1.1 → 3.1.1 → 3.1.2 → 3.2.1 → 2.1.2 → 2.2.1 → 2.2.2 → 4.2.1 → 4.2.2 → 5.2.1 → 5.2.2.

| ID | Task | Predecessors | Te | Start | Finish | Critical |
| --- | --- | --- | --- | --- | --- | --- |
| 6.1.1 | Sprint planning and board upkeep | - | 6.3 | 21 Dec 2026 | 29 Dec 2026 | Yes |
| 6.1.2 | Requirements and backlog | 6.1.1 | 6.2 | 29 Dec 2026 | 06 Jan 2027 | Yes |
| 5.1.1 | Database schema | 6.1.2 | 5.2 | 06 Jan 2027 | 13 Jan 2027 | Yes |
| 6.2.1 | Design models and diagrams | 6.1.2 | 8.3 | 13 Jan 2027 | 25 Jan 2027 |  |
| 5.1.2 | Authentication and roles | 5.1.1 | 6.7 | 26 Jan 2027 | 03 Feb 2027 | Yes |
| 4.1.2 | Hospital account approval | 5.1.2 | 4.2 | 03 Feb 2027 | 09 Feb 2027 | Yes |
| 1.1.1 | Registration form and validation | 5.1.2, 6.2.1 | 5.2 | 09 Feb 2027 | 16 Feb 2027 |  |
| 5.1.3 | Access control and privacy | 5.1.2 | 5.3 | 17 Feb 2027 | 24 Feb 2027 |  |
| 2.1.1 | Raise blood request | 4.1.2 | 6.5 | 24 Feb 2027 | 04 Mar 2027 | Yes |
| 1.2.1 | Availability and location update | 1.1.1 | 5.3 | 04 Mar 2027 | 12 Mar 2027 |  |
| 4.1.1 | Donor verification | 1.1.1 | 4.2 | 12 Mar 2027 | 18 Mar 2027 |  |
| 1.1.2 | Consent records | 1.1.1, 5.1.3 | 3.3 | 18 Mar 2027 | 23 Mar 2027 |  |
| 1.2.2 | Donation history view | 1.2.1 | 3.2 | 23 Mar 2027 | 26 Mar 2027 |  |
| 3.1.1 | Blood group compatibility rules | 2.1.1, 1.2.1 | 6.5 | 26 Mar 2027 | 06 Apr 2027 | Yes |
| 3.1.2 | Distance ranking | 3.1.1 | 8.7 | 06 Apr 2027 | 16 Apr 2027 | Yes |
| 3.2.1 | SMS gateway integration | 3.1.2 | 7.5 | 19 Apr 2027 | 28 Apr 2027 | Yes |
| 2.1.2 | Accept or decline response | 3.2.1 | 5.3 | 28 Apr 2027 | 05 May 2027 | Yes |
| 3.2.2 | Delivery status and retry | 3.2.1 | 5.3 | 05 May 2027 | 13 May 2027 |  |
| 2.2.1 | Response tracking | 2.1.2 | 5.3 | 13 May 2027 | 20 May 2027 | Yes |
| 2.2.2 | Close fulfilled request | 2.2.1 | 2.2 | 20 May 2027 | 24 May 2027 | Yes |
| 4.2.1 | Record donation | 4.1.1, 2.2.2 | 5.2 | 24 May 2027 | 31 May 2027 | Yes |
| 4.2.2 | Update blood stock | 4.2.1 | 5.3 | 31 May 2027 | 08 Jun 2027 | Yes |
| 5.2.1 | Testing | 1.1.2, 1.2.2, 3.2.2, 2.2.2, 4.2.2, 4.1.2 | 9.3 | 08 Jun 2027 | 21 Jun 2027 | Yes |
| 5.2.2 | Deployment and CI | 5.2.1 | 5.3 | 21 Jun 2027 | 28 Jun 2027 | Yes |
| 6.2.2 | Diagram review and consistency checks | 6.2.1, 5.2.1 | 5.2 | 28 Jun 2027 | 05 Jul 2027 |  |
| M1 | Module complete: foundation ready | 5.1.3, 6.2.1 | 0 | 24 Feb 2027 | 24 Feb 2027 |  |
| M2 | Module complete: donor module | 1.1.2, 1.2.2 | 0 | 26 Mar 2027 | 26 Mar 2027 |  |
| M3 | Module complete: requests, matching and alerts | 2.2.2, 3.2.2 | 0 | 24 May 2027 | 24 May 2027 |  |
| M4 | Module complete: hospital and blood bank administration | 4.2.2, 4.1.2 | 0 | 08 Jun 2027 | 08 Jun 2027 |  |
| M5 | Release review | 5.2.2, 6.2.2 | 0 | 06 Jul 2027 | 06 Jul 2027 |  |
| S1 to S29 | Sprint review (weekly milestone) | - | 0 | 25 Dec 2026 | 09 Jul 2027 |  |

*Table: Task list with the one-person (levelled) schedule; sprint reviews are shown as one row*

![Gantt chart of the one-person schedule](gantt-chart.png)

*Figure: Gantt chart of the one-person schedule*

![Network diagram: red tasks and links are the critical path, dashed links go to milestones](network-diagram.png)

*Figure: Network diagram: red tasks and links are the critical path, dashed links go to milestones*

![Resource histogram before and after levelling](resource-histogram.png)

*Figure: Resource histogram before and after levelling*

**What the resource check shows:** if every task starts as early as its dependencies allow, up to six tasks overlap, which is 600% of one person. After levelling, one task runs at a time. The cost of levelling is time: the project takes **141 working days (about 28 weeks)** for one person, finishing on **05 Jul 2027**, against 96 days along the critical path. Sprint planning and board upkeep is entered as one task at the start for simplicity, although in practice it recurs every sprint. The critical path is therefore a lower bound; with one person the real duration is the sum of all task times.

**Baseline:** the schedule in the task list above is the baseline, saved as exp2-one-person-schedule.pod. The 96-day critical path is in exp2-critical-path.pod, with sprint reviews up to 30 April 2027 only. Both have the same tasks, links and resource.

## 7. Consistency check against earlier experiments

| Story | Work packages |
| --- | --- |
| US01 | 1.1.1, 1.1.2 |
| US02 | 1.2.1 |
| US03 | 4.1.1 |
| US04 | 4.1.2 |
| US05 | 2.1.1, 3.2.1 |
| US06 | 3.1.1, 3.1.2 |
| US07 | 2.1.2 |
| US08 | 2.2.1 |
| US09 | 3.2.2 |
| US10 | 2.2.2 |
| US11 | 4.2.1, 4.2.2 |
| US12 | 1.2.2 |

*Table: Backlog stories from Experiment 1 mapped to work packages*

| Check | Result |
| --- | --- |
| All 12 backlog stories have at least one work package | Yes, see table above |
| Scope matches Experiment 1 | No testing laboratory, patient record or payment packages |
| Roles match Experiment 1 | Product owner, Architect, Quality lead, Scrum master are kept; Developer and DevOps are added as the lab sheet lists them |
| Sprint length | One-week sprints are kept; a sprint review milestone falls on every Friday |
| Tool plan | Experiment 1 listed ProjectLibre; the plan is in two .pod files, charts are by script (see deviations). draw.io and a spreadsheet were used as planned |
| Same package IDs in all views | Yes, checked by script |
| COCOMO and PERT agree | 6.7 against 7.6 person-months |

*Table: Checks*

**Finding:** one person needs about 28 weeks for the full scope, which is longer than one semester, and that assumes full 8-hour days. The packages tied only to Should and Could stories (1.2.2, 2.2.1, 2.2.2, 3.2.2, 4.2.1, 4.2.2) total 26.5 days and are the first to defer.

## 8. Result

The Blood Donor Network project was broken into 25 work packages and viewed in four WBS forms with the 100% rule satisfied. Basic COCOMO for 3.0 KLOC gives 7.6 person-months, 5.4 months and about Rs 3.8 lakh, and the PERT total of 6.7 person-months is close to it. The network has a 96-day critical path, and levelling for one person gives a 28-week schedule from 21 December 2026.

## 9. Repository link and tag

Repository: https://github.com/Naman080706/blood-donor-network

Folder: docs/exp2-wbs/ · Tag: exp2-final

## 10. AI-use declaration

Claude (AI assistant) helped in procedure and report drafting.

## Appendix A: Formulas used

| Quantity | Formula |
| --- | --- |
| Effort E | = 2.4 × KLOC^1.05 |
| Duration D | = 2.5 × E^0.38 |
| Average staff | = E ÷ D |
| Cost | = E × cost per person-month |
| Expected time Te | = (O + 4M + P) ÷ 6 |
| Standard deviation σ | = (P − O) ÷ 6 |
| Critical path σ | = square root of the sum of σ² on the critical path |
| Work package size check | Te × 8 hours must be between 8 and 80 |

*Table: Formulas in the calculation sheet*

## Appendix B: Viva questions and answers

#### State the 100% rule. Why does it matter?

The children of every node together cover all of the node's work and nothing more. It stops work being forgotten or counted twice, so estimates add up to the real total.

#### What makes a good work package?

It has one owner, one clear deliverable, an acceptance test, and takes about 8 to 80 hours, so it can be estimated and tracked.

#### When would a geographic WBS be more useful than a product WBS?

When teams in different places do the work, for example offshore or distributed teams, so that each site's workload, time zone and hand-offs are visible.

#### What are the three modes of COCOMO and how do they differ?

Organic suits small teams on familiar problems; semi-detached suits mixed experience and medium size; embedded suits tight hardware or regulatory constraints. The constants grow from organic to embedded, so the same size needs more effort.

#### Why does PERT weight the most likely value by 4?

The most likely value is the best single guess, so it gets the largest share. The weights 1, 4 and 1 total 6 and approximate the mean of a skewed distribution.

#### What is the critical path, and what happens if a task on it slips?

It is the longest chain of dependent tasks and sets the shortest project duration. A slip of one day on it delays the whole project by one day, unless later tasks are shortened.

#### What is the difference between effort and duration?

Effort is the work content, in person-days or person-months. Duration is the elapsed calendar time. Two people can halve duration for the same effort, in theory.

#### Why is your levelled schedule longer than your critical path?

The critical path assumes tasks run in parallel. With one person they run one at a time, so the duration is the sum of all task times.

#### Why do COCOMO and PERT give different effort?

COCOMO works from size using general constants; PERT sums my own task estimates. They differ by 12%, which is a useful consistency check rather than an error. They are not fully independent, because I set the size with my task estimates in view.
