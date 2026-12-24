# Process model selection for Blood Donor Network

## 1. Experiment number, title and date

Experiment 1: Analysis and identification of suitable process models. Date: 9 December 2026.

## 2. Aim

To analyse the characteristics of the Blood Donor Network project and select, with written justification, the most suitable software process model.

## 3. Tools used (with versions)

| Tool | Purpose | Version used |
| --- | --- | --- |
| LibreOffice Writer, MS Word or Google Docs | Report | ____________ |
| LibreOffice Calc or Excel | Decision matrix | ____________ |
| Git and GitHub | Repository | Git 2.47.1.windows.2 |
| GitHub Projects | Scrum board | Web service |

*Table: Tools*

## 4. Brief theory

A process model describes what activities a team carries out to build software, in what order, and what each one produces. No single model suits every project.

**Sequential models** such as Waterfall and the V-Model finish one phase before the next. They give clear documents but make late changes costly. The V-Model also pairs each development phase with a level of testing.

**Evolutionary models** build understanding over repeated passes. Incremental delivery adds features in planned portions, prototyping clarifies unclear needs, and the Spiral model begins each cycle by analysing risk. The Unified Process is a use-case-driven iterative model.

**Agile methods** such as Scrum, Extreme Programming and Kanban favour short feedback loops and working software. The choice depends mainly on how stable the requirements are, how risky the project is and how often users can respond.

## 5. Procedure followed, including deviations

1. Described the project, its users and its main features.
2. Rated six project factors from 1 (low) to 5 (high).
3. Shortlisted six process models.
4. Set selection weights totalling 100.
5. Scored each model from 1 to 5 against each criterion.
6. Calculated weighted scores in a spreadsheet.
7. Selected the model and combined the two closest.
8. Tailored the model and wrote the report.

**Deviations from the lab sheet:**

- The project is done by one student, so all four roles are held by one person.
- Weights were not agreed by a team, and "fits a 4-person team" was replaced with "fits a solo developer".
- Teammate review of pull requests is replaced by a self-review checklist, with a classmate or faculty review where possible.
- Daily stand-up is replaced by a short written log.
- An AI assistant drafted the material, as declared in section 10.

## 6. Outputs: process-model report

### 6.1 Project title, team members and roles

**Project:** Blood Donor Network (project 9)

| Member | Roles held (nominal) |
| --- | --- |
| Naman Jain | Product owner, Architect, Quality lead, Scrum master and repository owner |

*Table: Member and roles*

### 6.2 Project description

Blood Donor Network is a web and mobile system that helps hospitals and blood banks find suitable donors quickly. Donors register, give consent and keep their availability and location up to date. A hospital raises a request with blood group, units and urgency. The system shortlists donors by blood group compatibility and distance, then alerts them through an SMS service. Blood banks verify donors, record donations and update stock. The system only finds and contacts potential donors. Medical screening and cross-matching remain with qualified staff.

| Actor | What they do |
| --- | --- |
| Donor | Registers, sets availability, accepts or declines requests, views donation history |
| Hospital | Raises urgent and planned requests, tracks responses |
| Blood bank | Verifies donors and hospital accounts, records donations, manages stock |
| SMS service (external) | Delivers alerts and returns delivery status |

*Table: Actors*

**In scope:** registration, requests, matching, SMS alerts, response tracking, donation history and stock updates. **Out of scope:** laboratory testing, patient medical records and payments.

### 6.3 Project characteristics

| Factor | Rating | Reason |
| --- | --- | --- |
| Requirement clarity | 3 | Core flow is clear; eligibility and escalation rules need confirmation |
| Expected requirement change | 4 | Matching radius, urgency levels and alert rules will change after trials |
| Technical risk | 4 | Matching, location, SMS delivery and privacy can each fail |
| Need for early delivery | 3 | An early demo helps, but there is no fixed launch event |
| Availability of users for feedback | 2 | Hospital and blood bank staff are busy |
| Need for documentation or compliance | 4 | Health and location data require consent records |

*Table: Ratings of the six factors*

### 6.4 Models considered

| Model | How it works | Strength here | Weakness here |
| --- | --- | --- | --- |
| Waterfall | Phases run once, in sequence | Complete documentation | Cannot absorb changing rules |
| V-Model | Each phase has a matching test level | Traceability for safety features | Change is expensive |
| Incremental | Planned increments add features | Registration can ship first | Architecture may not be planned up front |
| Spiral | Cycles of planning, risk analysis, building, evaluation | Tackles risks first | Too heavy for one person |
| Prototyping | Quick model clarifies requirements | Tests screens early | Prototype may be mistaken for product |
| Scrum | Fixed-length sprints deliver increments | Handles change well | Light documentation; designed for teams |

*Table: Shortlisted models*

### 6.5 Weighted decision matrix

| Criterion | Weight | Waterfall | V-Model | Incremental | Spiral | Prototyping | Scrum |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Risk control | 30 | 1 | 3 | 3 | 5 | 3 | 3 |
| Handles changing requirements | 20 | 1 | 1 | 3 | 4 | 4 | 5 |
| Documentation and traceability | 15 | 5 | 5 | 3 | 4 | 2 | 2 |
| Early working release | 15 | 1 | 1 | 4 | 2 | 3 | 5 |
| Frequent user feedback | 10 | 1 | 1 | 3 | 3 | 5 | 4 |
| Fits a solo developer | 10 | 4 | 3 | 5 | 1 | 4 | 3 |
| Weighted score | 100 | 1.90 | 2.40 | 3.35 | 3.60 | 3.35 | 3.65 |

*Table: Weighted decision matrix (scores from 1 to 5)*

Weighted score = Σ (weight × score) ÷ 100.

- Scrum = (30×3 + 20×5 + 15×2 + 15×5 + 10×4 + 10×3) ÷ 100 = **3.65**
- Spiral = (30×5 + 20×4 + 15×4 + 15×2 + 10×3 + 10×1) ÷ 100 = **3.60**

**Sensitivity check:** moving 5 points of weight from early release to risk control gives Spiral 3.75 and Scrum 3.55. The two are close, so they are combined.

### 6.6 Selected model and justification

The selected model is **Scrum adapted for one person, with risk-driven planning** borrowed from the Spiral model.

1. **Rules will change.** Matching radius, urgency levels and alerts can be re-prioritised in the backlog.
2. **Risks are concentrated.** Matching, SMS delivery and privacy are tested early and reviewed every sprint.
3. **A working core arrives early.** Registration and a basic request flow can be shown before advanced matching.
4. **It can be kept light.** Meetings shrink to short written notes, unlike a full Spiral cycle.
5. **Documentation is covered.** Each story links to its diagrams and test cases.

```mermaid
flowchart LR
  A[Sprint 0] --> B[Plan and risk review] --> C[Build] --> D[Review] --> E[Retrospective] --> B
```

*Figure: Tailored process: one sprint per experiment*

### 6.7 Tailoring

**Iteration length:** one week, one sprint per experiment. Sprint 0 is a one-week prototype of the request flow plus trials of SMS delivery and distance matching. At most two cards are in progress at once.

| Ceremony | When | Output |
| --- | --- | --- |
| Sprint planning with risk review | Start of sprint | Sprint backlog and top three risks |
| Daily written log | Each working day | Progress and blockers |
| Sprint review | Lab session | Demo and feedback |
| Retrospective | End of sprint | One improvement to try |

*Table: Ceremonies*

| Experiment | Artefacts | Tools |
| --- | --- | --- |
| 2 | Work breakdown structure, Gantt chart | ProjectLibre |
| 3 | Entity-relationship model, schema | MySQL Workbench |
| 4 | Data flow diagrams, data dictionary | draw.io |
| 5 | State and activity diagrams | Modelio or draw.io |
| 6 | Use case and class diagrams | Modelio |
| 7 | Interaction diagrams | Modelio |
| 8 | Architecture model | Modelio or draw.io |
| 9 | Test cases and results | JUnit, Selenium, JMeter |
| 10 | User interface design | To be confirmed |

*Table: Artefacts and tools for Experiments 2 to 10*

**Definition of done:** self-review checklist passed, merged by pull request, linked diagrams updated and test cases recorded.

### 6.8 Risks of the chosen model and project

| Risk | Mitigation |
| --- | --- |
| Scrum is designed for teams; one person holds every role | Plan and review on fixed days; ask a classmate or faculty to review |
| Illness or exams stop all progress | Keep sprints small and leave spare capacity |
| Documentation falls behind | Diagram updates are part of the definition of done |
| Scope grows between sprints | Add work only at sprint planning |
| Little feedback from hospital staff | Use a proxy user and ask faculty for one domain review |
| An unsuitable donor is shortlisted | Test compatibility rules fully; staff confirm before donation |
| Donor contact or location data leaks | Role-based access, consent records, contact shared only after acceptance |
| SMS alerts are late or fail | Track delivery, retry, then alert the next donors |
| Availability or location is out of date | Ask donors to reconfirm periodically |
| False or repeated requests | Only verified hospitals can raise requests |

*Table: Risks and mitigation*

### 6.9 Initial product backlog

| ID | User story | Priority |
| --- | --- | --- |
| US01 | As a donor, I want to register with my blood group and consent, so that I can be contacted. | Must |
| US02 | As a donor, I want to set my availability, so that I am alerted only when I can help. | Must |
| US03 | As a blood bank, I want to verify donors, so that records are trustworthy. | Must |
| US04 | As a blood bank, I want to approve hospital accounts, so that false requests are blocked. | Must |
| US05 | As a hospital, I want to raise an urgent request, so that suitable donors are alerted. | Must |
| US06 | As a hospital, I want to have donors matched by blood group and distance, so that the nearest suitable people are contacted first. | Must |
| US07 | As a donor, I want to accept or decline a request, so that the hospital knows my answer. | Must |
| US08 | As a hospital, I want to track responses, so that I know how many donors are coming. | Should |
| US09 | As a hospital, I want to see SMS delivery status, so that I can act when alerts fail. | Should |
| US10 | As a hospital, I want to close a fulfilled request, so that donors stop being alerted. | Should |
| US11 | As a blood bank, I want to record donations and update stock, so that availability is accurate. | Should |
| US12 | As a donor, I want to view my donation history, so that I can track my donations. | Could |

*Table: Product backlog*

Board columns: Backlog, Sprint, In progress, Review, Done.

## 7. Consistency check against earlier experiments

This is the first experiment, so there are no earlier outputs. The report was checked against itself:

| Check | Result |
| --- | --- |
| Every actor appears in at least one user story or alert flow | Donor, hospital and blood bank have stories; SMS service is in US09 |
| Backlog stays within scope | No testing, patient record or payment stories |
| Weights total 100 | Yes |
| Matrix matches the selected model | Scrum 3.65 ranks first; Spiral 3.60 is combined |

*Table: Internal consistency*

## 8. Result

Six process models were compared for Blood Donor Network using a weighted decision matrix. Scrum scored 3.65 and Spiral 3.60. The project will use Scrum adapted for one developer, with one-week sprints, a one-week Sprint 0 and risk review at every sprint planning.

## 9. Repository link and tag

Repository: https://github.com/Naman080706/blood-donor-network

Tag: exp1-final

## 10. AI-use declaration

Claude (AI assistant) helped in procedure and report drafting.

**Prompts:**

1. "choose any1 of the most interesting topic from these and create a report after reading the whole pdf"
2. "i am solo on this one and create whatever is required in this pdf and give me a pdf report in the required format as listed in the given pdf"

**AI-generated:** project choice, description, theory, ratings, weights, scores, justification, tailoring, risks, backlog, figures and spreadsheet.

**What I accepted:** ____________________________________________

**What I corrected, and why:** _______________________________
