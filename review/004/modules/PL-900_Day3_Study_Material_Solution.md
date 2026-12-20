# Administration, Security and Governance

When anyone in a company can build an app or a flow, someone has to make sure that test work does not break production,
that people only see the data they should, and that a flow does not quietly copy customer data to a personal Dropbox.
This is **governance**. Power Platform handles it with environments, a layered security model, data policies,
monitoring and controlled deployments.

## Environments

An **environment** is a container for an organization's apps, flows, agents, connections and business data. It is also a
**security and separation boundary**: you use different environments for different purposes, teams or audiences
(Environments overview).

Key facts about every environment:

- It belongs to one Microsoft Entra tenant; only users of that tenant can use its resources.
- It is created in a **geographic region**, and its data stays in that region.
- It has **zero or one Dataverse database**.
- Apps and flows connect to data in **their own environment**. An app in Test does not read the database in Dev.

| Environment type | Purpose | Facts to remember |
|---|---|---|
| Default | Created automatically, one per tenant | Every licensed user can build here; meant for experiments and trial development, not production workloads; cannot be deleted |
| Production | Permanent business solutions | Recommended for anything the business depends on |
| Sandbox | Development and testing | Non-production; can be copied and reset |
| Trial | Short-term evaluation | Expires after 30 days; one per user |
| Developer | A personal environment for one maker | Created by a user with the Developer Plan license; one per user; only the owner uses it |

Source: Environments overview (as of 2026-12-20).

**Real-life example:** a bank's operations team builds a loan document tracker. The maker develops it in a developer
environment, the team tests it in a sandbox with test data, and the finished app runs in a production environment that
only the operations department can use. A bug fix in development never touches the live app until it is tested and
deployed.

Environment-level roles decide who can manage and build in an environment:

| Role | Can do |
|---|---|
| Environment Admin | All admin tasks in an environment **without** a Dataverse database: manage members, add a Dataverse database, set data policies |
| Environment Maker | Create apps, flows, connections and custom connectors; no automatic access to the data |

Once an environment has a Dataverse database, full administration needs the Dataverse **System Administrator** security
role, described below
(Dataverse security roles).

***Exam Trap***
> The default environment is shared by every licensed user in the tenant. It is fine for experiments, but
> business-critical solutions belong in a dedicated production environment with controlled access.

## The Power Platform Security Model

Security in Power Platform works in **layers**. A user must pass each one to reach data
(Security in Dataverse).

| Layer | Question it answers | How it works |
|---|---|---|
| Authentication | Who are you? | Microsoft Entra ID signs the user in |
| Licensing | May you use this product at all? | The license is the first gate to Power Apps, Power Automate and other components |
| Environment | Which workspace can you enter? | Environments separate apps and data; each can have its own security |
| Security roles | What may you do with which tables? | Dataverse security roles grant privileges per table |
| Business units and teams | Whose data can you reach? | Data is grouped by organizational unit; teams share access |
| Record and column security | Which rows and fields exactly? | Ownership, sharing, hierarchy and column-level security |

### Security roles

A **security role** is a set of **privileges** on tables, each with an **access level**
(Security roles and privileges).

- **Privileges:** Create, Read, Write, Delete, Append, Append To, Assign and Share. Append links the current row to
  another row (a note to an account); Append To allows other rows to be linked to this row; Assign gives ownership of a
  row to someone else; Share gives another user access while you keep yours.
- **Access levels**, from narrowest to widest: None (no access), User (rows the user owns or that are shared with
  them, their team or the organization), Business Unit, Parent: Child Business Units, Organization (all rows).
- A user can have several roles. Privileges **add up**: the user gets the widest access of all their roles.

Some predefined roles in an environment with Dataverse
(Dataverse security roles):

| Role | Typical holder | Can do |
|---|---|---|
| System Administrator | IT admin of the environment | Full access, including all data and settings |
| System Customizer | Maker who designs tables | Customize the environment, such as create tables and columns |
| Environment Maker | Maker | Build apps, flows and connections, without data access |
| Basic User | End user | Basic access for people who use apps; a common starting point for custom roles |

Admins of the whole tenant, such as a Power Platform administrator, get their role in the Microsoft 365 admin
center. They manage environments, but they do **not** automatically see Dataverse data; that needs the System
Administrator role in the environment.

### Business units and teams

A **business unit** groups users and data by department or division, such as Sales Germany or Service Poland. Business
units form a hierarchy under one **root business unit**. Every user belongs to exactly one business unit. Membership
alone does not open the data: the access level in the user's security role decides whether they see only their own rows
or all rows of their business unit
(Business units,
ownership-based security).

A **team** gives a group of users shared access
(Teams in Dataverse):

| Team type | Owns rows and has roles | Membership | Used for |
|---|---|---|---|
| Owner team | Yes | Added manually | A team that owns records together, such as a regional sales team |
| Access team | No | Added manually or per record | Sharing a single record with a group, such as a deal team on one large opportunity |
| Microsoft Entra group team | Yes | Taken from a Microsoft Entra security group or Microsoft 365 group | Reusing groups IT already manages |

### Record and column access

For a single row, Dataverse checks the user's privileges and then whether the user owns the row, has role access to it,
received it through **sharing**, or reaches it through the manager **hierarchy**
(How record access is determined).

**Column-level security** protects individual columns, such as a salary or a national ID number. A **column security
profile** lists the users or teams who may read, read unmasked, update or create the column. Values can be fully hidden
or masked. System Administrators are never restricted by it
(Column-level security).

**Sharing apps:** a canvas app is shared directly with users or Microsoft Entra groups; a model-driven app is shared
through security roles. In both cases the user still only sees the data that Dataverse security allows.

**Real-life example:** an HR app stores employee records. Managers in Sales Germany see only their business unit's
employees (business unit access level). The salary column has column-level security, so only the HR compensation team,
through a column security profile, can read it. Everyone else sees the employee row without the salary.

***Exam Trap***
> Sharing an app does not share its data. A user who gets the app but has no security role with read access to the
> table sees an empty app or an error. App access and data access are separate.

## Data Policies

**Data policies** (formerly called data loss prevention or DLP policies) are guardrails that control **which connectors**
makers can use together
(Data policies,
Manage data policies).

An admin sorts connectors into three groups:

| Group | Meaning | Example placement |
|---|---|---|
| Business | Connectors allowed for business data | SharePoint, Office 365 Outlook, Dataverse |
| Non-business | Connectors allowed, but for non-sensitive data; new connectors land here by default | Weather, news feeds |
| Blocked | Connectors that cannot be used | A consumer file-sharing service |

The rule: one app or flow **cannot combine** a Business connector with a Non-business connector, so business data cannot
flow to a service outside the business group. Some connectors, such as SharePoint, cannot be blocked.

Scope: a **tenant-level** policy is created by a Power Platform administrator and can cover all or selected
environments. An **environment-level** policy is created by an environment admin (in an environment with Dataverse, by a System
Administrator) and cannot override tenant policies.

What a maker sees: a flow that breaks a policy cannot be saved, with an error that it is blocked by policy. Existing
apps and flows that violate a new policy are suspended.

**Real-life example:** a marketing employee builds a flow that copies new SharePoint leads to a personal Gmail account.
SharePoint is in the Business group and Gmail in Non-business, so the flow is blocked at save time. Customer data stays
inside approved services without anyone reviewing each flow by hand.

## Data Privacy and Accessibility

### Data privacy

Privacy laws such as the GDPR give people rights over their personal data. Organizations must be able to respond to a
**data subject request (DSR)**: find a person's data and then show, correct, export, restrict or delete it. Microsoft
documents how to do this for Power Apps, Power Automate, Copilot Studio and Dataverse with the admin tools
(Responding to data subject requests).

| DSR action | What the admin does in Power Platform |
|---|---|
| Discover | Find the person's apps, flows, connections, environments and Dataverse rows, with admin portals and PowerShell |
| Access and export | Provide the personal data in a machine-readable format |
| Rectify | Correct the data where the service allows it; identity data is corrected in Microsoft Entra ID |
| Restrict | Remove licenses or turn off access while keeping the data |
| Delete | Remove the personal data; resources a departed user created are reviewed and reassigned or deleted |

Microsoft publishes its privacy and compliance information in the **Microsoft Trust Center** and its audit reports and
compliance documents in the **Service Trust Portal**, which organizations use to check how Microsoft handles their data.

Privacy also comes from the security model itself: environments in a chosen region, security roles, column-level
security and data policies limit who can see and move personal data.

**Real-life example:** a former customer of an online retailer asks for all data the company holds about them. The
admin searches the Dataverse customer tables and the apps and flows that handle orders, exports the records for the
customer and, after the legal check, deletes them.

### Accessibility

Apps must be usable by people with disabilities, for example people who use a screen reader or only a keyboard. The common
reference is the Web Content Accessibility Guidelines (WCAG), which Microsoft's PL-900 training names at level
WCAG 2.2 AA
(Learn: data privacy and accessibility guidelines).
Power Apps supports this, and the maker is responsible for using it
(Accessible canvas apps):

| Accessibility need | What the maker does |
|---|---|
| Find problems | Run the **Accessibility checker** in Power Apps Studio |
| Screen readers | Set the **AccessibleLabel** property on inputs and meaningful images; leave it empty for decorative images |
| Keyboard only | Make every interactive control reachable with the keyboard (the AcceptsFocus property; TabIndex 0 on classic controls), in a logical order |
| Low vision | Keep a text contrast ratio of at least 4.5:1 and support zoom with responsive layouts |
| Structure | Give each screen a heading, use buttons for clickable text |
| Video | Add captions and transcripts |

Microsoft lists screen readers it has verified with Power Apps, including Narrator, JAWS, NVDA, TalkBack and VoiceOver.

**Real-life example:** a public agency publishes an internal leave request app. The accessibility checker flags image
buttons without labels. The maker adds AccessibleLabel text ("Submit request"), and a colleague who uses a screen reader
can now use the app.

## Monitoring and Analytics

Admins and makers need to know what is used, what fails and what is risky. The **Power Platform admin center** provides
several views:

| Tool | What it shows | Who uses it |
|---|---|---|
| Monitor | Operational health of apps (canvas, model-driven, code), cloud and desktop flows and Copilot Studio agents, with alerts and recommendations | Makers improve their resources; admins watch tenant or environment health |
| Dataverse analytics | Active users, API calls, plug-in and workflow results, per environment | Environment and Power Platform admins |
| Security overview | A security score (preview) with recommendations, such as turning on auditing or limiting sharing | Tenant admins |
| Managed Environments usage insights | Weekly summaries of what makers build and use | Admins |

Facts from Microsoft Learn (as of 2026-12-20):

- **Monitor** metrics come from daily aggregated logs, not real time; metrics are kept 28 days
  (Monitoring overview).
- **Dataverse analytics** dashboards show mostly the last 30 days and can be downloaded to Excel
  (Dataverse analytics).
- The **security score** (preview) is Low, Medium or High, updates about once a day and needs tenant-wide analytics
  turned on
  (Security overview).

**Managed Environments** is a premium set of governance features that an admin turns on for an environment, for example
limits on sharing, weekly usage insights, a view of all data policies that apply to the environment, pipelines, the
solution checker and IP firewall. It is included
with standalone Power Apps, Power Automate, Copilot Studio, Power Pages and Dynamics 365 licenses
(Managed Environments).

**Real-life example:** a Center of Excellence team sees in Monitor that a widely used expense flow fails 15% of its
runs. The recommendation points to a timeout in one action. The maker fixes it, and the next week the failure rate is
near zero.

## Application Lifecycle Management with Pipelines

**Application lifecycle management (ALM)** is the process of moving a solution from development through testing to
production in a controlled, repeatable way. In Power Platform, the unit you move is a **solution**.

A **solution** is a package of components: tables, columns, forms, views, business rules, apps, flows and more
(Solution concepts).

| Solution type | Used where | Can be edited |
|---|---|---|
| Unmanaged | Development environment; the working source | Yes |
| Managed | Test and production; a finished, locked package | No; you change the unmanaged source and deploy again |

**Pipelines in Power Platform** let makers and admins deploy solutions through defined stages, for example development,
then test, then production, from inside the product
(Pipelines overview):

- An admin sets up the pipeline in a **host environment** and defines the stages and target environments.
- A maker starts a deployment from the development environment with a few clicks.
- The pipeline exports the solution once and moves the **same managed artifact** through the stages in order, so
  nobody can change it on the way.
- Admins can require **approvals** before a stage with **delegated deployments**, where a service principal or a
  designated user owns the deployment.
- Target environments such as test and production must be **Managed Environments**; developer environments and the
  host do not have to be.
- Earlier versions can be redeployed if the rollback setting is turned on.
- Pipelines deploy solution components and configuration (connections, environment variables), not the table data.

**Real-life example:** the bank's loan tracker from earlier gets a new column. The maker adds it in the development
environment's unmanaged solution and starts the pipeline. It deploys to the test environment; after the business tests
it, a manager approves the production stage, and the pipeline deploys the same managed solution to production.

***Exam Trap***
> Managed solutions go to test and production; unmanaged solutions stay in development. If a question asks how to
> change an app in production, the answer is to change it in development and deploy a new version, not to edit it in
> production.

## Hands-On Practice

Optional, recommended practice.

| Practice | What you do | Requirements stated by the page |
|---|---|---|
| Microsoft Learn: Describe Power Platform governance and administration | Read the official module on environments, security, privacy and accessibility, monitoring and pipelines, and answer its assessment | Free; reading units with a module assessment |
| Power Platform admin center | Open Environments and look at the types and regions; open Security and Monitor | Admin roles are needed to see most pages; use a trial tenant, never a company tenant without permission |
| Accessibility checker in a canvas app | Run the checker on any app you built and fix one finding | Power Apps maker access |

> Cost Warning: Managed Environments and production environments need paid licenses. For practice, use trial
> environments only.

## Key Concepts for Review

- **Environment:** container and security boundary for apps, flows, agents and data; one tenant, one region, zero or one
  Dataverse database.
- **Environment types:** default (shared by all, experiments), production (business solutions), sandbox (dev and test,
  copy and reset), trial (30 days), developer (personal).
- **Security layers:** Entra ID authentication, license, environment, security roles, business units and teams, record
  and column security.
- **Security role:** privileges (Create, Read, Write, Delete, Append, Append To, Assign, Share) with access levels
  (None, User, Business Unit, Parent: Child, Organization); multiple roles add up.
- **Business unit:** groups users and data by department in a hierarchy under the root business unit.
- **Teams:** owner (owns rows, has roles), access (shares single records), Microsoft Entra group (membership from Entra).
- **Column-level security:** column security profiles control read, unmasked read, update and create per column.
- **App sharing vs data access:** sharing an app does not grant data; security roles do.
- **Data policies:** Business, Non-business and Blocked connector groups; business and non-business connectors cannot
  be mixed in one app or flow; tenant and environment scope.
- **Privacy:** data subject requests (discover, access, rectify, restrict, delete, export) handled with admin tools;
  Microsoft Trust Center and Service Trust Portal for Microsoft's own privacy and compliance information.
- **Accessibility:** WCAG as the guideline; accessibility checker, AccessibleLabel, keyboard access, contrast, headings,
  captions.
- **Monitoring:** Monitor (health of apps, flows, agents), Dataverse analytics, security score, Managed Environments
  insights.
- **ALM:** solutions (unmanaged in development, managed in test and production) deployed through pipelines with stages
  and approvals; pipeline targets must be Managed Environments.

## Microsoft PL-900 Skills Measured Covered

**Domain 2: Manage the Microsoft Power Platform environment (20-25%)**

- 2.2 Describe Microsoft Power Platform administration and governance
