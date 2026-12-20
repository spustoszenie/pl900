# Building Apps with AI in Power Apps

*Review from Module 4: canvas apps give full layout control and many data sources; model-driven apps are generated from
the Dataverse data model.*

Building an app used to start with an empty screen or an empty table designer. With Copilot in Power Apps, it starts
with a sentence. You describe the app you need, AI proposes the data and the screens, and you refine the result by
talking to it. You still review and own the result: AI gives you a strong first draft, not a finished product.

All three ways covered here follow the same pattern:

1. **Describe** the business need in everyday language.
2. **Review** what AI proposes: tables, columns, relationships, sample data, screens.
3. **Refine** by conversation ("add a priority column", "make the status a choice").
4. **Save, test and share** the app.

## Using AI to Create a Canvas App

In the Power Apps maker portal you start from the home page by describing the app you want, or by choosing to start
with data and create new tables
(Learn: create a canvas app through conversations,
build apps through conversation).

What happens, step by step:

1. **You describe the app**, for example: "An app for hotel housekeeping staff to see which rooms to clean, mark them as
   done and report damage."
2. **Copilot creates the data first.** It proposes one or more Dataverse tables with columns, data types, relationships
   and made-up sample rows, shown in a workspace for new tables.
3. **You refine the data by conversation**: add or remove columns, change data types, add a related table. You can also
   import data from Excel, a CSV file or a SharePoint list.
4. **You choose "Save and open app".** Power Apps saves the tables and generates a canvas app with screens to browse the
   rows, see the details and create or edit a row.
5. **You keep improving the app in Power Apps Studio** with the Copilot pane, for example "add a filter for rooms on my
   floor" or "change the color of the header".
6. **You save, publish and share** the app, for example with a Microsoft Entra group.

Requirements named by Microsoft (as of 2026-12-20): an environment with a Dataverse database and a role that can create
tables, such as System Customizer.

**Real-life example:** a facilities coordinator at a university needs an equipment repair request app. They type one
paragraph describing the requests, the buildings and the status values. Copilot proposes a Repair Request table and a
Building table, linked by a lookup. The coordinator renames one column, adds a priority choice and opens the generated
app. Within an hour, technicians are testing it on their phones.

## Using AI to Create a Model-Driven App

The start is the same: you describe the business need and Copilot proposes Dataverse tables, columns, relationships and
sample data, which you refine by conversation. The difference is at the save step: you choose to create a
**model-driven app**
(Learn: create a model-driven app through conversations).

Power Apps then generates the model-driven parts for you:

- **Forms** to view and edit each row.
- **Views** such as active rows, inactive rows and my rows.
- **Navigation** to each table in the app.

You continue in the **model-driven app designer**: add custom views and dashboards, and add pages. Among the page types
is a **generative page**, which an AI agent builds from your description, for example a custom summary screen.

You can also turn on **Copilot for app users** in the app settings. Users who have the required Microsoft 365 Copilot
license can then ask questions about the app's data in natural language, and Copilot answers only with data their
security roles allow them to see.

**Real-life example:** an IT department wants a simple IT service management app: tickets, assets and users, with
tickets linked to assets. The IT lead describes it, Copilot proposes the three tables and their relationships, and the
lead saves it as a model-driven app. Forms, views and navigation are ready immediately. The lead then adds a dashboard of
open tickets by priority.

| Step | Canvas app with AI | Model-driven app with AI |
|---|---|---|
| Describe the need | Same | Same |
| Data | Copilot proposes Dataverse tables, you refine | Same |
| What is generated | Screens to browse, view and edit rows | Forms, views and navigation |
| Further building | Power Apps Studio with the Copilot pane | Model-driven app designer, generative pages, dashboards |
| AI for end users | A Copilot control that the maker adds to the app (preview) | Copilot for app users, answering questions about the data |

***Exam Trap***
> In both cases Copilot builds the **data model first** (Dataverse tables), then the app on top of it. The choice between
> canvas and model-driven still follows the rules from Module 4; AI only makes the first version faster.

## Creating AI-Powered Apps with the New Vibe Experience

The **vibe experience** in Power Apps is an AI-native way of building, sometimes called "vibe coding": you describe what
you want, and AI generates the **whole solution** in one workspace: the data model, the business logic and the user
interface (Power Apps vibe overview).

How it differs from building canvas and model-driven apps with Copilot:

| Aspect | Copilot in canvas and model-driven apps | Vibe experience |
|---|---|---|
| Workspace | Separate steps: tables first, then the app designer | One integrated workspace for plan, data and app |
| What AI generates | Tables, then a canvas or model-driven app | A complete app with data, logic and interface together |
| How changes work | You change tables and screens in their own designers | A change to the plan, the data or the app updates the others |
| Output | Canvas or model-driven app | A code-based app |

Main features of the vibe experience:

- **Plan mode:** before AI changes anything, it shows a plan of what it will build or change, and you review and approve
  it. This keeps you in control of larger changes.
- **Prompt enhancement:** AI improves your short description into a more complete prompt before building.
- **Dictation:** you can speak your description instead of typing it.

Microsoft marks the vibe experience as a preview feature, available in selected regions and in English (as of
2026-12-20). An admin must allow Copilot in Power Apps for the tenant.

**Real-life example:** a small sales team wants an app to log customer visits, record what was discussed and see
follow-ups due this week. The team lead describes this in two sentences. In plan mode, the vibe experience shows the
planned tables (customers, visits, follow-ups), the logic (a follow-up is due seven days after a visit) and the screens.
The lead approves the plan, AI builds the app, and the lead asks for one change: "show overdue follow-ups in red". The
plan, the data and the app are updated together.

## Working Responsibly with AI-Generated Apps

AI makes the first version fast, but the maker stays responsible for the result:

- **Check the data model.** Data types and relationships are hard to change once real data exists. Review them before
  saving.
- **Replace sample data.** The rows Copilot creates are made up, for testing only.
- **Check security.** Decide who gets the app and which security roles they need. Sharing the app does not grant data
  access.
- **Test with real users.** Generated screens are a starting point; users tell you what is missing.

*Review from Module 1: Copilot uses only data the signed-in user can access, and prompts are not used to train the
underlying models without admin opt-in.*

## Hands-On Practice

Optional, recommended practice.

| Practice | What you do | Requirements stated by the page |
|---|---|---|
| Microsoft Learn: create a canvas app through conversations | Read the official walkthrough, then describe a small app of your own in the maker portal and open the generated app | Dataverse database in the environment and a role that can create tables, such as System Customizer |
| Microsoft Learn: create a model-driven app through conversations | Read the walkthrough; save the same tables as a model-driven app and compare it with the canvas app | Same as above |

> Cost Warning: use a trial or developer environment for practice, never a company production environment.

## Key Concepts for Review

- **AI app building pattern:** describe the need, review what AI proposes, refine by conversation, save, test, share.
- **Canvas app with AI:** Copilot proposes Dataverse tables with sample data, you refine them, then Power Apps generates
  browse, detail and edit screens; continue in Power Apps Studio with the Copilot pane.
- **Model-driven app with AI:** same data step, then Power Apps generates forms, views and navigation; continue in the
  app designer with dashboards and generative pages; Copilot for app users answers questions about the data within
  security roles.
- **Data first:** in both cases Copilot builds the Dataverse data model first, then the app.
- **Vibe experience:** AI-native "vibe coding" in one workspace; generates data, logic and interface together; plan mode
  for review before changes; prompt enhancement and dictation; code-based output; preview.
- **Maker responsibility:** review data types and relationships, replace sample data, set security, test with users.

## Microsoft PL-900 Skills Measured Covered

**Domain 3: Demonstrate the capabilities of Power Apps (20-25%)**

- 3.2 Describe how to build basic apps by using Power Apps
