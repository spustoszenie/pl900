# Building Flows: Connectors, Triggers, Actions and AI

*Review from Module 1: a connector wraps a service's API and offers triggers and actions; standard and premium are
licensing categories.*

*Review from Module 6: a cloud flow starts with one trigger; automated, instant and scheduled flows differ by trigger.*

## Anatomy of a Cloud Flow

Every cloud flow has the same parts
(Learn: building cloud flows):

| Part | What it is | Example |
|---|---|---|
| Trigger | The one event that starts the flow | When a new email arrives |
| Actions | The steps that run after the trigger, in order | Save the attachment, post a message |
| Connections | The signed-in account a connector uses to reach a service | Your Office 365 account for Outlook |
| Dynamic content | Values produced by earlier steps that later steps can use | The sender and subject of the email |
| Expressions | Formulas that calculate or transform values; written in the expression language of cloud flows (the Workflow Definition Language), not in Power Fx (expressions) | `utcNow()` returns the current date and time |

You build cloud flows in the flow designer at make.powerautomate.com, starting from a blank flow or from a **template**
in the templates gallery.

## Connector Triggers

Each cloud flow has exactly one **trigger**: the event that makes it run
(triggers in Power Automate,
Learn: triggers for cloud flows).

| Trigger kind | Starts the flow when | Examples |
|---|---|---|
| Automated (connector event) | Something happens in a connected service | When a new email arrives (V3) in Outlook; when an item is created in SharePoint; when a new response is submitted in Forms; when a Dataverse row is added or modified |
| Instant (manual) | A person starts it | Manually trigger a flow; a button in a canvas app; for a selected SharePoint item or file; for a selected Teams message |
| Scheduled | A time or interval is reached | Recurrence: every day at 08:00, every 15 minutes, only on weekdays |
| HTTP request | Another system calls the flow's web address | When an HTTP request is received, for a service that has no connector |

**How connector triggers find out about events:**

- **Polling trigger:** Power Automate checks the service at an interval ("anything new?"). There can be a short delay
  between the event and the flow run.
- **Webhook trigger:** the service notifies Power Automate the moment the event happens.

**Trigger conditions** filter events before the flow runs, for example only emails from a certain sender, with
attachments or with high importance. Filtering at the trigger avoids thousands of runs that do nothing.

**Real-life example:** a sales team gets 500 emails a day but only wants a flow for emails with "RFQ" in the subject and
an attachment. The Outlook trigger uses a subject filter and "only with attachments", so the flow runs ten times a day
instead of 500.

## Connector Actions

An **action** is a step the flow performs. Actions run **in order** by default, and each action's output becomes
dynamic content for the next ones
(Learn: actions for cloud flows).

| Action group | Examples |
|---|---|
| Connector actions | Send an email (V2) in Outlook; create item in SharePoint; post a message in Teams; add a row in Dataverse; get rows from Excel |
| Approvals | Start and wait for an approval |
| Control | Condition (yes or no), Switch (several cases), Apply to each (loop over items), Do until (repeat until true), parallel branches, Scope, Terminate |
| Data operations | Compose, Filter array, Select, Create HTML table, Parse JSON |
| AI Builder | Process documents, run a prompt, analyze sentiment, extract entities |
| HTTP | Call any REST API |

### Logic in a flow

- **Condition** splits the flow into a yes path and a no path: "If the amount is over 1,000, ask for approval; otherwise
  approve automatically."
- **Switch** chooses one of several paths based on a value, such as the region.
- **Apply to each** runs the same actions once per item, for example once per attachment or once per row.
- **Do until** repeats actions until something is true, for example checking a status until it is "Done".
- **Parallel branches** run independent actions at the same time.

### Test and troubleshoot

Use **Test** to run the flow, read the **run history** to see the input and output of each step, and use the **flow
checker** to find missing fields and invalid expressions before saving.

**Real-life example:** a flow processes a SharePoint list of overdue invoices. Apply to each loops over the invoices; a
condition checks the amount; small amounts get a reminder email, large amounts go to a Teams channel for the collections
team. Run history shows exactly which invoice failed and why.

***Exam Trap***
> A flow has **one** trigger and **many** actions. "Send an email" is an action, not a trigger. "When a new email
> arrives" is a trigger, not an action.

## Using AI to Create and Modify Cloud Flows

Copilot in Power Automate lets you build a cloud flow by describing it in plain language
(Learn: create cloud flows with Copilot).

**Creating a flow:**

1. On the Power Automate home page, type what you want to automate, for example: "When a new response is submitted in
   the Customer Feedback form, save it to a SharePoint list and post a summary in the Support channel in Teams."
2. Copilot proposes a flow with a trigger, actions and conditions. You refine it in the conversation.
3. Copilot sets up the **connections** the flow needs and fills in parameters it can work out.
4. You create the flow; it opens in the designer, where you review it, complete missing settings and test it.

**Modifying a flow:** in the designer, the Copilot pane takes requests such as "replace the email action with a Teams
message", "add a condition that checks if the rating is below 3", "run this every weekday at 7" or "put these actions in
an Apply to each". Copilot also explains what an existing flow does.

**Writing good prompts:**

- Use the pattern "When X happens, do Y".
- Name the services: Outlook, SharePoint, Teams, Dataverse.
- Spell out decisions: "if the amount is over 1,000, then ..., otherwise ...".
- Say which data moves between steps: "include the customer name and rating".

Always review the generated flow: check the trigger, the connections (whose account is used), conditions and where data
goes, then test it before switching it on.

**Real-life example:** an office manager types "Every Friday at 3 PM, send the team a Teams message with the list of
SharePoint tasks due next week." Copilot proposes a Recurrence trigger, a SharePoint "get items" action with a filter
and a Teams "post message" action. The manager checks the filter, runs a test and turns the flow on.

## Using AI to Create and Modify Desktop Flows

Copilot is also built into **Power Automate for desktop**
(Copilot in Power Automate for desktop,
Learn: create desktop flows with Copilot).

What it can do:

| Capability | What you do | Example |
|---|---|---|
| Create a flow | Describe the task in natural language; Copilot generates the actions | "Read the Excel file of new customers and send each one a welcome email in Outlook" |
| Add steps | Use the "Add a step that" option in the Copilot pane | "Add a step that sends an Outlook email when the loop is finished" |
| Answer questions | Ask how to do something in Power Automate for desktop | "How do I run a PowerShell script?" |
| Summarize | Ask Copilot to explain an action or a subflow | "Summarize the subflow Main" |

Things to know:

- Generated actions are marked in the designer so you can see what Copilot added.
- Steps that must click in a browser or an application get a **placeholder** for a recording; you complete it with the
  recorder or remove it.
- Copilot generates actions from a set of supported categories, such as Excel, email, Outlook, Word, text, variables
  and loops.
- Creating flows with Copilot is a preview feature that needs a work or school account and an environment in the United
  States; it is optimized for English. Answering questions and summarizing work in more regions (as of 2026-12-20).
- Test a generated desktop flow in **attended** mode before you schedule it to run unattended.

**Real-life example:** an accountant downloads the same bank statement every morning and copies figures into Excel. They
describe the task to Copilot in Power Automate for desktop. Copilot generates the Excel and file actions and leaves a
placeholder for the bank website login steps, which the accountant records. After a week of attended test runs, the flow
runs unattended every morning.

| | AI for cloud flows | AI for desktop flows |
|---|---|---|
| Where | Power Automate home page and the flow designer | Power Automate for desktop |
| Generates | Trigger, actions, conditions and connections | Desktop actions; recording placeholders for UI steps |
| Modify | Requests in the Copilot pane of the designer | "Add a step that" in the Copilot pane |
| Also | Explains an existing flow | Answers product questions, summarizes actions and subflows |

## Hands-On Practice

Optional, recommended practice.

| Practice | What you do | Requirements stated by the page |
|---|---|---|
| Microsoft Learn: triggers, actions and building cloud flows | Read the official units on triggers, actions, conditions, loops and testing | Free reading units |
| Microsoft Learn: create cloud flows with Copilot and desktop flows with Copilot | Read the official units with example prompts | Free reading units; Copilot for desktop flows needs a work or school account |
| Power Automate | Build a scheduled flow from a template that posts a message to yourself in Teams, then check the run history | The Microsoft Teams connector is a standard connector, so no premium license is needed |

> Cost Warning: premium connectors, desktop flows run unattended and AI Builder actions need paid licenses or credits.
> Practice with standard connectors and trials.

## Key Concepts for Review

- **Cloud flow parts:** one trigger, actions in order, connections, dynamic content, expressions.
- **Triggers:** automated (connector event), instant (manual, canvas app button, selected item or message), scheduled
  (Recurrence), HTTP request; polling vs webhook; trigger conditions filter runs.
- **Actions:** connector actions, approvals, control (Condition, Switch, Apply to each, Do until, parallel branches),
  data operations, AI Builder, HTTP.
- **Testing:** Test, run history, flow checker.
- **AI for cloud flows:** describe the flow, Copilot proposes trigger, actions and conditions and sets up connections;
  modify and explain flows in the designer's Copilot pane; review and test before turning on.
- **Good prompts:** "When X happens, do Y", name services, spell out conditions and data.
- **AI for desktop flows:** create flows from a description, "Add a step that", answer questions, summarize actions and
  subflows; recording placeholders for UI steps; preview, work or school account.

## Microsoft PL-900 Skills Measured Covered

**Domain 4: Demonstrate the capabilities of Power Automate (20-25%)**

- 4.2 Describe how to build basic flows by using Power Automate
