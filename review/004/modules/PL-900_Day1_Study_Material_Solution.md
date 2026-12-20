# Power Platform and Its Business Value

## What Power Platform Is

Most companies run on a mix of big systems (ERP, CRM, email) and hundreds of small manual processes around them: a
spreadsheet that tracks equipment loans, an email chain that approves travel, a paper form that a technician fills in on
site. These small processes are too small for a full software project, but together they cost a lot of time.

Microsoft Power Platform is a set of **low-code** tools for exactly this gap. Low-code means you build mostly by
configuring and dragging components, with a formula language for the logic, instead of writing a full application in a
programming language. The people who build with it are called **makers**. A maker can be a business user who knows the
process well (often called a citizen developer) or a professional developer who wants to deliver faster.

The Power Platform documentation hub groups the platform into
products and shared capabilities:

| Product | What you build with it | Typical user of the result |
|---|---|---|
| Power Apps | Business apps for phone, tablet and browser | Employees |
| Power Automate | Automated workflows between apps and services, and automation of desktop tasks | Runs in the background for employees |
| Power Pages | Business websites for people outside the organization | Customers, partners, citizens |
| Copilot Studio | AI agents that hold conversations and take actions | Employees or customers |
| Power BI | Reports and dashboards for data analysis | Analysts and managers |

| Shared capability | What it adds to every product |
|---|---|
| Microsoft Dataverse | A managed cloud data store for business data |
| Connectors | Ready-made links to hundreds of services and data sources |
| Copilot and generative AI | Building and using solutions through natural language |
| AI Builder | Prebuilt and custom AI models (for example reading documents) |
| Power Fx | The low-code formula language used across the platform |

Power BI is part of the platform but not part of this exam's skills. You only need to recognize it as the analytics
product.

The products are designed to work together. A real solution usually combines several of them: an app collects data, a
flow processes it, Dataverse stores it, and an agent answers questions about it.

## Power Apps: Building Applications

**Power Apps** lets you build custom business apps quickly. According to the
Power Apps overview, an app can work with data in
Dataverse or in other sources such as SharePoint, Microsoft 365, Dynamics 365 and SQL Server. The apps are responsive:
the same app runs in a browser and on a phone or tablet.

Power Apps offers two main low-code app types, covered in detail in a later module, together with code apps (web apps
that professional developers write in code and run on Power Platform) and plans (AI-generated solution designs):

- **Canvas apps:** you design the screen freely, like a slide, and connect it to data. Good when the layout and user
  experience matter, for example a mobile app for field staff.
- **Model-driven apps:** you start from the data model in Dataverse, and the app's forms, views and navigation are
  generated from it. Good for process-heavy back-office work, for example case management.

**Business value:**

- **Digitize manual processes.** Paper forms, emails and spreadsheets become an app with validation and a single
  data store.
- **Speed.** A simple app can be built in days by someone who knows the process, without waiting for a development
  team's backlog.
- **One app on every device.** The same app works in the office and in the field.
- **Room to grow.** Professional developers can extend apps with code, plug-ins and custom connectors when the
  low-code options are not enough.

**Real-life example:** a regional facility management company tracks building inspections on paper. Inspectors fill in
a form on site, scan it at the office and a coordinator types the results into Excel. With a canvas app, the inspector
fills in the checklist on a tablet, takes photos with the tablet camera and submits. The data lands in one place
immediately, and the coordinator no longer retypes anything.

Building apps in the default environment is free; playing (running) the apps you make requires a license, and a 30-day
trial is available (Power Apps overview, as of 2026-12-20).

## Power Automate: Automating Processes

**Power Automate** automates repetitive tasks and business processes. It creates workflows, called **flows**, that move
data and trigger actions between apps and services. Typical jobs are syncing files, sending notifications and
collecting data.

| Flow type | What starts it | Real-life example |
|---|---|---|
| Automated cloud flow | An event, for example a new email or a new file | When a supplier emails an invoice, save the attachment to SharePoint and notify accounts payable |
| Instant cloud flow | A person pressing a button | A shift supervisor taps a button in a canvas app on their phone to send a "shift started" message to the team |
| Scheduled cloud flow | A schedule | Every morning at 06:00, copy yesterday's sales figures into a report list |
| Desktop flow | Runs on a Windows computer and works through the user interface | Copy data from an old desktop application that has no API into a web system, the way a person would click and type |
| Business process flow | Used inside model-driven apps | Guide a salesperson through fixed stages (qualify, propose, close) so no step is skipped |

The three cloud flow types come from the
cloud flows overview. **Desktop flows** are
Power Automate's robotic process automation (RPA): they automate work on a computer by recording or configuring
mouse clicks and keyboard input, which helps with legacy applications that have no API
(desktop flows introduction).

**Business value:**

- **Fewer manual steps and fewer errors.** A flow does the same steps the same way every time.
- **Faster processes.** Approvals and notifications happen in minutes instead of waiting in someone's inbox.
- **Automation of old systems.** Desktop flows reach applications that cloud services cannot talk to directly.
- **People focus on judgment, not copying.** Staff spend time on decisions instead of moving data.

**Real-life example:** an HR team onboards 20 new employees a month. Each time, someone emails IT for a laptop, asks
facilities for a badge and adds the person to three Teams channels. An automated cloud flow starts when HR adds a new
hire to a list and sends all the requests at once, with the start date filled in.

## Microsoft Dataverse: Organizing Business Data

**Microsoft Dataverse** is a cloud data store for business apps. Data lives in **tables** made of rows and columns,
similar to a database, but Dataverse also manages security, business logic and metadata for you
(What is Dataverse).

What Dataverse adds compared with a spreadsheet or a simple list:

| Need | What Dataverse provides |
|---|---|
| Common business data | A base set of **standard tables** (for example Account and Contact) plus your own custom tables |
| Security | Role-based security, with control by business unit, by row and by column |
| Data quality | Business rules, calculated columns and validation in one place, applied to every app and flow |
| Integration | Data from several sources in one store; import with Power Query or from Excel and CSV files |
| Reuse | The same data is used by Power Apps, Power Automate, Power BI and Dynamics 365 apps |

**Business value:** one trusted data store instead of copies of the same customer list in ten spreadsheets, with
security and rules defined once.

**Real-life example:** a training company stores course bookings in three Excel files owned by three sales reps. Prices
differ between files and nobody knows which file is current. Moving bookings into a Dataverse table gives one version of
the truth, a rule that a booking always needs a course date, and security roles so reps see only their own customers.

The next module covers Dataverse in depth.

## Connectors: Integrating Services and Data

A **connector** is a ready-made link to a service or data source, for example Office 365 Outlook, SharePoint,
Salesforce or Dropbox. Behind the scenes it wraps the service's API, so a maker can use the service without writing
API calls. Connectors are shared by Power Apps, Power Automate, Copilot Studio and Azure Logic Apps
(connectors overview).

A connector offers two kinds of operations:

- **Triggers** start a flow when something happens, for example "when a new item is added".
- **Actions** do something, for example "create a file" or "send an email".

| Connector category | Meaning | Example |
|---|---|---|
| Standard | Usable with the Power Apps and Power Automate rights in many Microsoft 365 licenses | SharePoint, Office 365 Outlook, Microsoft Teams |
| Premium | Needs a premium license such as Power Apps Premium or Power Automate Premium; marked with a premium icon in the connector list | Salesforce, SQL Server |
| Custom | Built by you for an API without a prebuilt connector | The company's own order API |

The connector reference marks premium connectors
with an icon, and the licensing overview
explains the split: the app and flow rights that come with many Microsoft 365 plans cover Microsoft 365 data and
standard connectors, and anything premium needs a standalone license. Each connector's own page shows its category,
for example Salesforce is premium and
SharePoint is standard (as of 2026-12-20).

A **custom connector** wraps a REST API that has no prebuilt connector. You describe the API with an OpenAPI definition,
a Postman collection or from scratch in the custom connector wizard (an OpenAPI definition is a standard file that
describes an API's operations; a Postman collection is a saved set of API requests from the Postman tool), and choose the authentication (OAuth 2.0, basic or
API key; Microsoft Entra ID is recommended)
(custom connectors).

Data that sits inside the company network, for example an on-premises SQL Server, is reached through the
**on-premises data gateway**: a Windows service installed inside the network that relays requests to the cloud using
outbound connections only, so no inbound firewall ports are needed. Power Apps, Power Automate and Power BI use it
(on-premises data gateway).

**Business value:** integration without code. A maker can connect an app to SharePoint, a flow to Outlook and an agent
to a CRM with configuration, and IT keeps one standard way of connecting to each service.

**Real-life example:** a manufacturer keeps its stock levels in an on-premises SQL Server database. Sales staff add
customer orders to a SharePoint list. A flow uses the SharePoint trigger "when an item is created" and then the SQL
Server action that reads the stock level, reaching the database through the on-premises data gateway. Because SQL
Server is a premium connector, the flow needs premium licensing, while SharePoint alone would not.

***Exam Trap***
> Premium does not mean "better" or "Microsoft-made". It is a licensing category. A Microsoft 365 user can build with
> standard connectors such as SharePoint and Outlook, but an app with a premium connector needs a premium license for
> its users. A flow with a premium connector needs premium licensing too: per user, or per flow with a Power Automate
> Process license, which covers everyone who uses that flow
> (Power Automate licensing).

## Power Pages: Building Websites

**Power Pages** is a low-code platform for building, hosting and managing secure **external-facing** business websites
(Power Pages introduction). Where Power Apps serves
employees, Power Pages serves people outside the organization: customers, partners, suppliers or citizens.

What a Power Pages site can do
(Power Pages capabilities):

- Show and collect **Dataverse** data through forms, views, charts and dashboards.
- Let visitors **sign in** with external identity providers, or allow anonymous access, with authorization rules that
  control who sees which data.
- Start from **templates** and design the site in the **design studio**, which has workspaces for pages, styling, data,
  setup and security.
- Add a **Copilot Studio agent** to the site so visitors can ask questions.
- Run on Microsoft-hosted infrastructure with TLS encryption and DDoS protection, without managing web servers.

**Business value:** a professional, secure portal on the same data the internal apps use, built far faster than a
custom web project.

**Real-life example:** a city council lets residents report broken streetlights. On a Power Pages site, a resident
signs in, submits the location and a photo, and later checks the status. The same report appears in the council's
internal model-driven app, where a technician is assigned. Both sides work on one Dataverse table.

| Need | Power Apps | Power Pages |
|---|---|---|
| Main audience | Employees inside the organization | External visitors |
| Sign-in | Organization accounts | External identity providers or anonymous |
| Result | An app on phone, tablet or browser | A public or partner website |

## Copilot and Generative AI in Power Platform

**Copilot** is Microsoft's name for its generative AI assistants. In Power Platform, Copilot lets makers describe what
they want in natural language, and it builds or changes the solution for them. **Generative AI** means AI that creates
new content (text, formulas, app screens, flows) from a prompt.

Microsoft lists Copilot features per product on its
Copilot in Power Platform page (Power Pages details:
Copilot and AI features in Power Pages):

| Product | What generative AI does for the maker or user |
|---|---|
| Power Apps | Build an app through conversation and change it with natural-language requests |
| Power Automate | Create and change flows by describing the process |
| Power Pages | Generate web pages, color themes, forms and text for the site, and add an agent for visitors |
| Copilot Studio | Build agents by describing them; agents generate answers from knowledge sources |
| AI Builder | Ready-made AI models, for example extracting fields from invoices, used in apps and flows |

**AI Builder** provides prebuilt models for common business scenarios and lets you create custom models for your own
data; it is used from Power Apps and Power Automate, for example to process documents in a flow
(AI Builder overview).

**How Copilot handles data** (from the
Copilot data security and privacy FAQ,
as of 2026-12-20):

- Copilot runs on Azure OpenAI in the Microsoft cloud.
- Prompts and responses are not used to train OpenAI's models, and are not used to train Microsoft's models unless
  the tenant admin opts in to data sharing.
- Copilot only uses data that the signed-in user is allowed to access.
- AI output can be wrong, so the maker or user reviews it before relying on it.

**Business value:**

- **Lower entry barrier.** A business user who has never built an app can describe the need and get a working
  starting point.
- **Faster delivery.** Experienced makers skip repetitive setup work.
- **Smarter processes.** AI reads documents, summarizes content and answers questions inside apps, flows and agents.

**Real-life example:** a logistics coordinator types "I need an app to track delivery complaints with customer, date,
type and status, and a screen to assign each complaint to a driver". Copilot proposes the table and the app screens.
The coordinator reviews the result, renames two columns and has a working prototype in an hour.

## Copilot Studio: Creating Agents

**Microsoft Copilot Studio** is where makers create, test and run AI **agents**, mostly by configuring rather than coding
(What is Copilot Studio).
An agent is an AI assistant that holds a conversation in natural language, answers from **knowledge sources** (for
example a SharePoint site or a website) and takes **actions** with tools (for example creating a ticket through a
connector).

A finished agent is **published to channels**, the places where people talk to it: Microsoft Teams, Microsoft
Copilot, a website or a mobile app.

**Business value:**

- **Answers around the clock.** Common questions are answered immediately, without waiting for a person.
- **Less load on support teams.** Staff handle the complex cases; the agent handles the routine ones.
- **Action, not just answers.** Through connectors and tools, an agent can check an order status or book a
  meeting, not only explain how to do it.
- **Low-code.** Business experts can build and maintain agents themselves.

**Real-life example:** an internal IT help desk gets 300 tickets a month asking how to reset a password or connect to
the VPN. An agent in Teams answers these questions from the IT knowledge base and, when it cannot help, creates a ticket
with the conversation attached. The help desk now sees mostly real problems.

## Putting It Together

| Business need | Power Platform answer |
|---|---|
| Employees need a mobile form instead of paper | Power Apps (canvas app) |
| A process waits in email inboxes for approval | Power Automate (cloud flow with approval) |
| Data is copied between an old desktop system and a web system | Power Automate (desktop flow) |
| Customer data is spread across many spreadsheets | Dataverse |
| An app must use data from Salesforce and SharePoint | Connectors |
| Customers need a portal to submit and track requests | Power Pages |
| Staff need answers to routine questions any time | Copilot Studio agent |
| A maker wants to build faster by describing the solution | Copilot and generative AI features |

## Hands-On Practice

Optional, recommended practice. The Microsoft Learn modules are reading units with knowledge checks.

| Practice | What you do | Requirements stated by the page |
|---|---|---|
| Microsoft Learn: Describe the business value of Microsoft Power Platform | Read the official module on the value of each product and answer its module assessment | Free; part of the learning path "Explore the fundamentals of Microsoft Power Platform" |
| Power Apps home page | Open the maker portal, look at the app templates and the Copilot prompt box | Building in the default environment is free; running apps needs a license or a 30-day trial |

> Cost Warning: trials end after their stated period. Do not enter payment details for practice; use only trials and
> free options.

## Key Concepts for Review

- **Power Platform:** low-code tools for apps (Power Apps), automation (Power Automate), websites (Power Pages), agents
  (Copilot Studio) and analytics (Power BI), sharing Dataverse, connectors, AI Builder, Copilot and Power Fx.
- **Maker:** anyone who builds with Power Platform, from a business user to a professional developer.
- **Power Apps:** custom business apps for employees on any device; canvas apps (free layout) and model-driven apps
  (generated from Dataverse data).
- **Power Automate:** cloud flows (automated, instant, scheduled), desktop flows (RPA for desktop and legacy apps) and
  business process flows (guided stages in model-driven apps).
- **Dataverse:** managed cloud data store with tables, security roles, business rules and standard tables, shared by
  apps, flows and Dynamics 365.
- **Connector:** ready-made link to a service; triggers start flows, actions do work. Standard vs premium is a licensing
  category; custom connectors wrap your own APIs; the on-premises data gateway reaches internal data.
- **Power Pages:** low-code external websites for customers and partners on Dataverse data.
- **Copilot and generative AI:** build and change solutions by describing them; Copilot uses only data the user can
  access, and prompts are not used to train the underlying models without admin opt-in.
- **AI Builder:** prebuilt and custom AI models (such as document processing) used in apps and flows.
- **Copilot Studio:** low-code tool for AI agents that answer from knowledge, act with tools and are published to
  channels such as Teams and websites.

## Microsoft PL-900 Skills Measured Covered

**Domain 1: Describe the business value of Microsoft Power Platform (5-10%)**

- 1.1 Describe the business value of Microsoft Power Platform services
