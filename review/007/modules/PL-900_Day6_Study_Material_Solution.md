# Power Automate: Flow Types and Use Cases

*Review from Module 1: Power Automate builds flows that move data and trigger actions between apps and services;
cloud flows can be automated, instant or scheduled, and desktop flows automate work on a computer.*

## Cloud Flows and Desktop Flows

Power Automate has two families of flows. The difference is **where the work happens**
(Learn: cloud and desktop flows).

| | Cloud flows | Desktop flows |
|---|---|---|
| Runs | In the Microsoft cloud | On a Windows computer, through its user interface |
| Talks to systems through | Connectors and APIs | Mouse clicks, keyboard input and reading the screen, like a person |
| Best for | Cloud services with connectors: Outlook, SharePoint, Teams, Dataverse, Salesforce | Legacy and desktop applications without an API, websites without a connector, files and folders |
| Built in | The flow designer at make.powerautomate.com | Power Automate for desktop |

### Cloud flow types

A cloud flow always starts with **one trigger**. The trigger type decides what kind of cloud flow it is
(cloud flows overview):

| Type | Starts when | Example |
|---|---|---|
| Automated | An event happens in a connected service | A new email arrives, a SharePoint item is created, a Dataverse row changes |
| Instant | A person starts it | Run in the Power Automate portal, a button in a canvas app, a selected message in Teams |
| Scheduled | A set time or interval is reached | Every Monday at 07:00, every hour |

### Desktop flows

**Desktop flows** are Power Automate's robotic process automation (RPA). They automate work on a computer the way a
person would do it: open the application, click, type, copy
values, save files. You build them in **Power Automate for desktop** with drag-and-drop actions or by recording your own
steps (desktop flows introduction).

Desktop flows run in two modes:

| Mode | Meaning | Example |
|---|---|---|
| Attended | Runs while a user is signed in, often next to the user's own work | A clerk starts a flow that fills in a form in an old system while they watch |
| Unattended | Runs in the background on a machine without a signed-in user | Every night, a flow enters the day's orders into the ERP system |

**Use cases Microsoft gives for desktop flows:** data entry into a legacy ERP application, copying data from government
or supplier websites into a spreadsheet, sorting downloaded files into folders, and running a report in an old system
and saving it to a network share.

### Cloud and desktop flows together

The two families are often combined. A cloud flow handles the cloud part and calls a desktop flow for the part that
needs a user interface.

**Real-life example (based on Microsoft's own example):** supplier invoices arrive by email. An automated **cloud flow**
notices each new invoice in Outlook and starts a **desktop flow**, which types the invoice data into an old accounting
application that has no API. When the desktop flow finishes, the cloud flow emails the supplier a confirmation and
updates a SharePoint tracking list.

***Exam Trap***
> If the target system has a connector or an API, use a cloud flow. Choose a desktop flow only when the work must go
> through a user interface, typically a legacy desktop application or a website without a connector.

## Common Use Cases

The skills measured name six areas: approvals, Microsoft Teams, Outlook, SharePoint, Microsoft Forms and document
automation. Microsoft's PL-900 training gives typical scenarios for each
(Learn: Power Automate use cases).

### Approvals

Approvals are one of the most common reasons to use Power Automate: expense reports, purchase requests, contract
reviews, leave requests and content publishing. The key action is **Start and wait for an approval**: the flow sends the
request, pauses until the approvers respond and then continues with the result
(get started with approvals).

| Approval type | How it completes | Fits when |
|---|---|---|
| Approve/Reject, everyone must approve | All approvers must approve; one rejection ends it | Several people must all agree, such as finance and legal on a contract |
| Approve/Reject, first to respond | The first answer decides | Any one manager in a group may approve |
| Custom responses, wait for all | You define the answer options; everyone answers | A team votes between options |
| Custom responses, wait for one | You define the options; the first answer decides | One person picks from options, such as "Approve", "Reject", "Needs changes" |
| Sequential | Approvers answer one after another in a set order | First the team lead, then the department head |

Approvers respond where they already work: in an **Outlook** email with approve and reject buttons, in **Microsoft
Teams** (the Approvals app or a card in a chat), or in the Power Automate approvals center.

Requirements named by Microsoft (as of 2026-12-20): approvals use a Dataverse database in the environment, created
automatically on first use (outside the default environment, an environment admin must run the first approval flow),
and a license that includes standard connectors.

**Real-life example:** an employee submits a laptop purchase request in a canvas app. A flow starts a sequential approval:
the team lead approves in Teams, then the IT budget owner approves from Outlook. After the final approval, the flow
creates an order in the purchasing system and tells the employee.

### Microsoft Teams

Flows can **react to Teams** (for example a selected message or an adaptive card response) and **act in Teams** (post a
message, send an approval card, create a channel or a meeting)
(Power Automate in Teams).

Example scenarios: post to a project channel when a milestone is reached; send a leave request to the manager as an
approval card; route a channel message that contains a keyword to the right team; when a new client is onboarded,
create a Teams channel and schedule a kickoff meeting.

### Outlook

Flows can start on **incoming email**, for example with the Office 365 Outlook trigger **When a new email arrives (V3)**,
filtered by sender, subject or attachments, and they can **send email** with the **Send an email (V2)** action or create
calendar events (Office 365 Outlook connector).

Example scenarios: save email attachments to SharePoint, forward certain emails to a team mailbox, log new contacts in
a CRM, start an approval from an email.

### SharePoint

SharePoint lists and document libraries often work as a simple business database, and flows add the process around
them (SharePoint triggers and actions).

| Kind | Examples |
|---|---|
| Triggers | When an item is created; when an item or a file is modified; when a file is created; when an item is deleted |
| Actions | Create item, update item, get items, create file |

Example scenarios: send a new vendor onboarding request in a list for approval; when a file is uploaded to a library,
classify it and move it to the right folder; notify the manager in Teams when a project status changes to "At risk";
archive old items on a schedule.

### Microsoft Forms

**Microsoft Forms** collects answers from surveys, registrations and requests. The trigger **When a new response is
submitted**, followed by the action **Get response details**, gives a flow the answers to work with
(Microsoft Forms connector). Forms is a standard
connector in Power Automate and is not available in Power Apps, so a flow is the usual bridge that moves Forms answers
into SharePoint, Excel or Dataverse.

Example scenarios: save each response to Excel or Dataverse and send a confirmation email; route high-priority support
requests to a senior technician based on one answer; for a training registration, add the person to a SharePoint list,
send a calendar invitation and post a welcome message in Teams.

### Document automation

Many processes start with a document: an invoice, a receipt, a contract, an application form. **Document automation**
uses AI Builder to **read documents** and extract the data, so nobody has to type it.

How it works in the Microsoft training example:

1. **Train a document processing model** in AI Builder by uploading at least five sample documents with the same layout and
   marking the
   fields to extract, such as invoice number, vendor, total and dates. AI Builder also offers prebuilt models for common
   business scenarios.
2. **Add the "Process documents" action** (AI Builder) to a cloud flow.
3. **Use the extracted values** in the next actions: create a Dataverse row, update a SharePoint list, start an approval.

AI Builder document processing uses AI Builder credits, separate from the standard Power Automate license.

**Real-life example:** a company receives more than 200 supplier invoices a month as PDF attachments. A flow takes each
attachment, extracts the invoice fields with AI Builder, creates a pending record and sends an approval to the cost
center manager. After approval, the flow creates the payable entry. Accounts payable only handles the exceptions.

## Matching Needs to Flows

| Business need | Flow choice |
|---|---|
| Save every attachment from a supplier's emails to SharePoint | Automated cloud flow, Outlook trigger, SharePoint action |
| A manager clicks a button to send a reminder to the team | Instant cloud flow |
| Copy yesterday's figures into a report every morning | Scheduled cloud flow |
| Enter data into a legacy application without an API | Desktop flow, often called from a cloud flow |
| Two managers must both approve a contract | Approval, everyone must approve |
| Survey answers go to Excel and the person gets a confirmation | Automated cloud flow, Forms trigger |
| Read invoice data from PDFs automatically | Cloud flow with AI Builder document processing |

## Hands-On Practice

Optional, recommended practice.

| Practice | What you do | Requirements stated by the page |
|---|---|---|
| Microsoft Learn: use cases for cloud and desktop flows and Power Automate use cases | Read the official units with the scenarios for approvals, Teams, Outlook, SharePoint, Forms and document processing | Free reading units |
| Get started with approvals | Build a simple approval flow from a template and approve it from Outlook or Teams | A license that includes standard connectors and a Dataverse database in the environment |

> Cost Warning: AI Builder document processing uses AI Builder credits. Practice it only in a trial.

## Key Concepts for Review

- **Cloud flow:** runs in the cloud with connectors; automated (event), instant (person), scheduled (time).
- **Desktop flow:** RPA in Power Automate for desktop; works through the user interface; for legacy apps and websites
  without connectors; attended (user signed in) or unattended (background, no user).
- **Combine them:** a cloud flow can start a desktop flow for the part that needs a user interface.
- **Approvals:** Start and wait for an approval; everyone must approve, first to respond, custom responses (all or one),
  sequential; answered in Outlook, Teams or the approvals center.
- **Teams:** trigger flows from messages or cards; post messages, approval cards, channels and meetings.
- **Outlook:** When a new email arrives trigger; send email and calendar actions.
- **SharePoint:** list and file triggers (created, modified, deleted) and actions (create, update, get items).
- **Forms:** When a new response is submitted plus Get response details.
- **Document automation:** AI Builder document processing extracts fields from invoices and forms; uses AI Builder
  credits.

## Microsoft PL-900 Skills Measured Covered

**Domain 4: Demonstrate the capabilities of Power Automate (20-25%)**

- 4.1 Describe Power Automate use cases and capabilities
