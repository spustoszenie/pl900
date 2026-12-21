# Power Apps: App Types and Use Cases

*Review from Module 1: Power Apps builds custom business apps for employees on phone, tablet and browser.*

Power Apps offers several ways to build an app. They differ in **who builds**, **where the data lives** and **how much
control** you have over the screen. Picking the right one is the main exam skill in this module.

| App type | Starting point | Built by | Data |
|---|---|---|---|
| Canvas app | A blank screen you design | Makers, citizen developers | Many sources through connectors |
| Model-driven app | The data model in Dataverse | Makers, business analysts | Dataverse only |
| Code app | Code in a developer's editor | Professional developers | Power Platform data sources and connectors, called from code |
| Plan (with plan agents) | A description of the business problem | Anyone who knows the problem | Proposes Dataverse tables, then apps, flows and agents |

## Canvas Apps

A **canvas app** starts from an empty screen, like a slide in PowerPoint. You place controls (text boxes, buttons,
galleries, forms, images, a camera) exactly where you want them and write the logic in **Power Fx**, the Excel-like
formula language
(Learn: canvas apps,
canvas apps overview).

**What canvas apps are good at:**

- **Full control of the layout.** Every pixel is yours, so you can design a simple, task-focused screen.
- **Many data sources in one app.** A canvas app can read SharePoint, Excel in OneDrive, SQL Server, Dataverse and
  Salesforce at the same time, through connectors.
- **Mobile and device features.** Camera, GPS location, barcode scanning and signatures make canvas apps a natural fit
  for field work.
- **Runs almost everywhere.** In a browser, on Windows, iOS and Android, and embedded in Microsoft Teams, SharePoint
  pages, Power BI reports and model-driven apps.
- **Quick start from data.** Power Apps can generate a working app from an existing table or list.
  The screen layout depends on the app template in the environment, for example one responsive screen for browsing
  and editing.

**What to keep in mind:**

- You design the layout, so you also design for different screen sizes.
- There are no built-in business process flows; guided stages are a model-driven feature.

**Use cases Microsoft gives:** field inspections with photos, signatures and GPS; IT and facilities service requests;
inventory checks on a phone; event and project tracking; customer-facing tools embedded in Teams or SharePoint.

**Real-life example:** a supermarket chain wants store staff to report damaged goods. A canvas app on a phone lets an
employee scan the barcode, take a photo, pick a reason and submit. The data goes to a SharePoint list that the regional
manager already uses. Simple screen, mobile, camera and barcode: a typical canvas app.

## Model-Driven Apps

A **model-driven app** starts from the **data model** in Dataverse: tables, columns, relationships and business rules.
You choose which tables and components to include, and Power Apps generates the user interface for you. Microsoft
suggests reading the name as "data model driven"
(Learn: model-driven apps,
model-driven apps overview).

*Review from Module 2: forms, views, business rules and business process flows are defined on Dataverse tables.*

A model-driven app is assembled from these components in the **app designer**:

| Component | What it gives the user |
|---|---|
| Forms | View and edit one row |
| Views | Lists of rows, filtered and sorted |
| Charts and dashboards | Visual summaries of the data |
| Business process flows | Guided stages, such as qualify, propose, close |
| Navigation (site map and pages) | The menu that takes the user to each area of the app |

**What model-driven apps are good at:**

- **Consistent, responsive and accessible interface by default.** Every model-driven app looks and behaves the same,
  on desktop and mobile, without layout work.
- **Complex data and processes.** Many related tables, navigation between related rows and guided processes.
- **Security from Dataverse.** Security roles, business units, row-level and column-level security apply automatically.
- **Easy to move between environments** in solutions.

**What to keep in mind:**

- **Dataverse only.** A model-driven app cannot be built without a Dataverse data model.
- **Less layout control.** The screen comes from the components; you customize rather than design.

**Use cases Microsoft gives:** customer relationship management (accounts, contacts, opportunities), case and incident
management, field service dispatch, employee onboarding, project management and management dashboards. Dynamics 365
Sales, Customer Service and Field Service are themselves model-driven apps.

**Real-life example:** an insurance company handles claims through intake, assessment, approval and payment, with each
claim linked to a customer, a policy and several documents. A model-driven app with a business process flow guides the
claim handler through the stages, and the claims manager uses a dashboard of open claims by stage. Many related tables
and a fixed process: a typical model-driven app.

***Exam Trap***
> If the requirement stresses a custom, pixel-precise layout, mobile device features or many different data sources,
> choose a canvas app. If it stresses complex related data in Dataverse, a consistent interface, business process flows
> or dashboards, choose a model-driven app.

## Code Apps

**Code apps** are custom web apps that **professional developers** write in code and then run on Power Platform
(Learn: code apps,
code apps overview).

- **Built outside the maker portal:** the developer works in an editor such as Visual Studio Code, with HTML,
  TypeScript or JavaScript and frameworks such as React, Vue or Angular, keeps the code in Git and publishes with the
  Power Platform CLI.
- **Uses Power Platform data:** the app calls connectors and Power Platform data sources from its code, with
  Microsoft Entra sign-in.
- **Keeps platform governance:** sharing limits, Conditional Access, data policies and solution-based ALM apply, just
  like for other Power Apps.

Requirements named by Microsoft (as of 2026-12-20): an admin turns on code apps for the environment in the Power Platform
admin center, and users of a code app need premium Power Apps rights: a Power Apps Premium license, or another
qualifying option such as pay-as-you-go, an App Pass or a Dynamics 365 license that includes Power Apps use rights.

**Use cases Microsoft gives:** apps that need a fully custom user interface, bringing an existing React, Angular or Vue
web app onto the platform, and developer-led projects with code review and CI/CD.

**Real-life example:** a logistics company already has an internal React dashboard for route planning. Rebuilding it as
a canvas app would lose its custom map view. As a code app, the developers keep their code and tools, connect to
Dataverse and SQL Server through connectors, and the app is governed by the same Power Platform policies as every other
app.

## Plans and Plan Agents

A **plan** is Power Apps' starting point for a whole business solution. You describe the business problem in plain
language, optionally with images such as a process diagram or a screenshot of an old app, and AI turns it into a plan
(Plans overview).

The plan is built by **plan agents**, AI assistants that each handle one part of the work
(Create a plan):

| Plan agent | What it produces |
|---|---|
| Requirement agent | User roles and their needs, from your description |
| Data agent | Suggested Dataverse tables with columns, data types and relationships |
| Solution agent | A proposal of technologies: canvas and model-driven apps, Power Automate flows, Power Pages sites, Copilot Studio agents |

You review and edit what each agent proposes, save the tables, and then create the apps, flows and agents from the plan.
The result is a Power Platform solution.

Plans are generally available and turned on by default. Requirements named by Microsoft (as of 2026-12-20): a
Dataverse database in the environment and a maker role that can create tables, such as System Customizer.

**Business value:** a plan connects the business problem to the technology choice. A process owner who does not know
whether they need an app, a flow or an agent gets a structured proposal, and IT gets documented requirements and a data
model to review.

**Real-life example:** an operations manager describes: "Employees request company cars, managers approve, the fleet
team hands out keys and records mileage." The requirement agent lists three roles (employee, manager, fleet team) and
their needs. The data agent proposes tables for vehicles, bookings and mileage. The solution agent proposes a canvas
app for employees, a model-driven app for the fleet team and a flow for manager approvals.

## Choosing the Right App Type

| Scenario | Best fit |
|---|---|
| Technicians fill in a checklist with photos on a tablet | Canvas app |
| An app combines a SharePoint list, an Excel file and SQL Server data | Canvas app |
| Back-office staff manage cases with stages, related records and dashboards | Model-driven app |
| Security must follow Dataverse roles and business units automatically, with a standard interface | Model-driven app |
| Developers bring an existing React app onto Power Platform | Code app |
| A process owner has a business problem and does not know which tools to use | Plan |

## Hands-On Practice

Optional, recommended practice.

| Practice | What you do | Requirements stated by the page |
|---|---|---|
| Microsoft Learn: canvas apps, model-driven apps and code apps units | Read the official units on the three app types | Free reading units |
| Microsoft Learn: Turn business ideas into Power Platform solutions with Plans | Follow how a plan is created from a business description | Free; 8 units; prerequisite listed by the page: a Power Apps environment with a Dataverse database |

> Cost Warning: use a trial environment for any hands-on steps. Plans and Dataverse need an environment with a
> Dataverse database.

## Key Concepts for Review

- **Canvas app:** blank design surface, full layout control, Power Fx, many data sources through connectors, device
  features (camera, GPS, barcode), embeddable in Teams, SharePoint and Power BI; you handle screen sizes.
- **Model-driven app:** generated from the Dataverse data model; forms, views, charts, dashboards, business process
  flows and navigation; responsive and consistent by default; Dataverse only; less layout control.
- **Code app:** professional developers write a web app in code (React, Vue, Angular, TypeScript), publish it to Power
  Platform and use connectors; platform governance still applies; admin must enable it; premium license for users.
- **Plan:** describe a business problem; plan agents produce requirements (requirement agent), Dataverse tables (data
  agent) and a technology proposal (solution agent); you review, save and create the apps, flows and agents.
- **Choosing:** layout and mixed sources point to canvas; complex Dataverse data and processes point to model-driven;
  existing code and pro developers point to code apps; an unclear business problem points to a plan.

## Microsoft PL-900 Skills Measured Covered

**Domain 3: Demonstrate the capabilities of Power Apps (20-25%)**

- 3.1 Describe Power Apps capabilities and use cases
