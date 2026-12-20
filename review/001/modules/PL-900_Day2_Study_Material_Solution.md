# Microsoft Dataverse

*Review from Module 1: Dataverse is the managed cloud data store shared by Power Apps, Power Automate, Power BI and
Dynamics 365.*

## Traditional Databases and Dataverse

A traditional relational database, such as Microsoft SQL Server or Oracle Database, stores data in tables of rows and
columns. It is powerful, but everything around the tables is your job: someone designs the schema, tunes indexes,
writes stored procedures, sets up user permissions and builds the application screens and APIs. In practice this needs
a database administrator and developers.

**Dataverse** also stores data in tables, but it is a **managed data platform**. Microsoft runs the infrastructure and
scaling, and the platform adds the parts that a business app always needs: metadata, relationships, business logic,
security and ready-made integration with Power Platform
(What is Dataverse,
Learn: traditional databases and Dataverse).

| Area | Traditional database | Dataverse |
|---|---|---|
| Infrastructure | You install, patch, back up and scale the server | Managed cloud service |
| Schema | Designed and changed by a DBA | Makers create tables and columns in the browser; standard tables are ready to use |
| Security | Custom scripts, stored procedures and database permissions | Built-in role-based security, plus row-level and column-level control |
| Business logic | Triggers and stored procedures written by developers | Business rules, formula columns and Power Fx; code only when needed |
| Building apps | Developers write queries, APIs and screens | Power Apps, Power Automate and Copilot Studio use the data directly |
| Shared meaning of data | Each system defines its own structure | Common Data Model: shared definitions such as Account and Contact |

The **Common Data Model (CDM)** is a standard set of definitions for common business entities such as accounts,
contacts, products and cases. Because Dynamics 365, Power Apps and Power BI share these definitions, data created in
one product can be used in another without conversion.

Dataverse data is also available to AI: agents built in Copilot Studio can use Dataverse records as knowledge, so an
employee can ask a question in plain language and get an answer based on live business data.

**Real-life example:** a medical equipment distributor keeps its service contracts in an on-premises SQL Server
database. Every new report or app is an IT ticket, and field technicians have no mobile access. After moving the
contracts to Dataverse, a maker in the service team builds a model-driven app for the office and a canvas app for
technicians in two weeks. Security roles limit each technician to their region, and nobody had to write database code.

***Exam Trap***
> Dataverse is not "just a database in the cloud". The exam answer for "why Dataverse instead of SQL Server or a
> spreadsheet" is the built-in parts: security model, business logic, metadata, standard tables and native use by
> Power Platform, not raw storage or speed.

## Tables

A **table** holds one kind of business data, such as customers, orders or inspections. Each **row** is one record and
each **column** is one property of it. (Older documentation calls these entities, records and fields; the current terms
are table, row and column.)

Dataverse ships with a base set of **standard tables** for common needs, for example Account, Contact, Task and User.
You can use them, customize them or add your own **custom tables**
(Tables overview).

| Table type | What it is for | Example |
|---|---|---|
| Standard | Out-of-the-box tables for common business data | Account, Contact |
| Activity | Things that happen at a time: they have a subject, start, end or due date | Email, phone call, appointment, task |
| Virtual | Shows data from an external system at runtime; the data is not stored in Dataverse | Orders read live from an ERP system |
| Elastic | Very large data volumes (tens of millions of rows or more) | IoT sensor readings |

Source: Types of tables
(as of 2026-12-20).

When you create a custom table you also choose its **ownership**, which cannot be changed later:

- **User or team owned:** each row belongs to a user or a team, so security can differ per row. Good for customer
  records, where each salesperson owns their accounts.
- **Organization owned:** rows belong to the whole organization; access is all or nothing. Good for reference data,
  such as a list of product categories.

Every table has a **primary column**, the column that names a row (for example the account name). Lookups to the table
show this value.

You create tables in the Power Apps maker portal under **Tables**, by describing the table to Copilot, importing a
SharePoint list or an Excel or CSV file, or starting from a blank table
(Create and edit tables).

## Columns

A **column** stores one property of a row and has a **data type** that decides what values it accepts. Choosing the
right type gives you validation for free: a Date column cannot hold "next Tuesday-ish".

| Data type | Holds | Example |
|---|---|---|
| Text, Multiline Text | Words; single line or longer text | Customer name, comments |
| Whole Number, Decimal Number, Floating Point Number | Numbers | Quantity, weight |
| Currency | Money, with currency and exchange rate handled for you | Order value |
| Date Only, Date and Time | Dates and times | Contract start date |
| Yes/No | Two options | Is VIP |
| Choice | One value from a fixed list | Status: New, In progress, Closed |
| Choices | Several values from a fixed list | Languages spoken |
| Lookup | A link to a row in another table | The customer of an order |
| File, Image | Documents and pictures | Signed contract, product photo |
| Email, Phone, URL | Formatted text with validation | Contact details |

Source: Column data types
(as of 2026-12-20).

A **formula column** calculates its value with a Power Fx formula instead of storing input, for example a full name
from first and last name, covered under business logic below.

## Relationships

A **relationship** links rows in two tables, so an order knows its customer and a customer shows all its orders
(Table relationships).

| Relationship | Meaning | How it is built | Example |
|---|---|---|---|
| One-to-many (1:N) | One parent row has many child rows | A **lookup column** on the child table | One customer has many orders |
| Many-to-one (N:1) | The same relationship seen from the child side | Same lookup column | Many orders belong to one customer |
| Many-to-many (N:N) | Many rows on each side are linked | A hidden **intersect table** that Dataverse manages | Students and courses: a student takes many courses, a course has many students |

When you add a lookup column, Dataverse creates the 1:N relationship for you.

A relationship also has **behavior**: what happens to the child rows when you delete, assign or share the parent.

| Behavior | Effect on child rows | Example |
|---|---|---|
| Parental (cascade all) | The action is applied to the children too; deleting the parent deletes its children | Deleting an order deletes its order lines |
| Referential, remove link | The children stay; their lookup is cleared | Deleting a sales region keeps the customers, without a region |
| Referential, restrict | The parent cannot be deleted while children exist | A product cannot be deleted while orders use it |

***Exam Trap***
> 1:N and N:1 are one relationship seen from two sides, created by one lookup column. N:N is the only type that needs an
> extra (intersect) table, and Dataverse creates it for you.

## Forms and Views

Model-driven apps (covered later) show Dataverse data through **forms** and **views** that you define on the table.
They live with the table, so every app that uses the table can reuse them.

A **view** is a list of rows: which columns to show, how to filter and how to sort, for example "Active accounts in
Germany, sorted by name"
(Create and edit views).

| View type | Who sees it | Purpose |
|---|---|---|
| Public | All users of the app, in the view selector | Shared lists such as "My open cases" |
| Personal | The user who created it, unless shared | A user's own filtered list |
| System | Used by the app itself, not in the view selector | Quick Find (which columns search uses), Advanced Find, Associated (related rows), Lookup (the list shown when picking a value) |

A **form** shows and edits one row
(Form types):

| Form type | Purpose | Example |
|---|---|---|
| Main | The full form for viewing and editing a row | The complete customer record with tabs and sections |
| Quick Create | A short form for adding a row fast, without leaving the current screen | Adding a contact while working on an account |
| Quick View | A read-only block inside another form that shows data from a related row | Showing the customer's phone number on an order form |
| Card | A compact form for lists, mainly on mobile | A small tile per case in a list |

**Real-life example:** a support team works from the public view "Open cases by priority". An agent opens a case on
the main form, sees the customer's contract level through a quick view, and adds a new contact through quick create
without leaving the case.

## Business Logic in Dataverse

Business logic keeps data correct and processes consistent. In Dataverse you define it once on the table, and it
applies wherever the data is used. Microsoft recommends the no-code and low-code options first and custom code only when
they are not enough
(Plug-ins).

| Option | What it does | Skill needed | Example |
|---|---|---|---|
| Business rule | If a condition is true, set or clear a value, set a default, show an error; on forms also make a column required, hide or lock it | No code, visual designer | If the discount is above 20%, show an error unless a manager approved |
| Formula column | Calculates a value with a Power Fx formula | Low-code (Power Fx) | Total price = quantity times unit price |
| Business process flow | Guides users through fixed stages and steps on a form | No code | Lead to opportunity: qualify, develop, propose, close |
| Power Automate cloud flow | Runs a process when data changes | Low-code | When a case is closed, email a satisfaction survey |
| Low-code plug-in (preview) | Power Fx logic that runs on the server when a row is created, updated or deleted | Low-code (Power Fx) | Reject a booking whose end date is before its start date |
| Plug-in | Custom .NET code that runs on Dataverse events | Professional developer | Check a credit limit in an external system before saving an order |

Details from Microsoft Learn (as of 2026-12-20):

- **Business rules** (create a business rule)
  have a scope. With scope **Entity** (table) the rule runs in model-driven forms and on the server; with **All Forms**
  or one specific form it runs only on forms. Canvas apps need table scope and get only the actions that do not depend on
  a form.
- **Formula columns** (formula columns)
  are written in Power Fx; they cannot use currency output, and a formula is limited to 1,000 characters.
- **Low-code plug-ins** (low-code plug-ins)
  are a preview feature.

### Power Fx

**Power Fx** is the low-code formula language of Power Platform
(Power Fx overview). It is modeled on Excel
formulas: you write an expression, and its value recalculates automatically when the inputs change, like a cell in a
worksheet. The same language is used in canvas apps, formula columns, low-code plug-ins and other places in the platform.

A formula column for an order line could be:

```
Quantity * 'Unit Price'
```

**Real-life example:** a sales operations analyst knows Excel well but has never programmed. Because Power Fx looks
like Excel, the analyst writes the formula column for order totals and a business rule for discount limits without help
from IT.

***Exam Trap***
> When a question asks for the simplest way to enforce a rule on data, without code, the answer is usually a business
> rule (or a formula column for calculated values). Plug-ins are for professional developers and complex or external
> logic.

## Using AI to Create and Edit Tables

Copilot in Power Apps lets you design Dataverse tables by describing them in everyday language
(Learn: create and edit tables through conversations,
FAQ: build apps and tables through conversation).

How it works:

1. In the maker portal, open **Tables** and choose to start with Copilot.
2. Describe the data, for example: "A table to track employee training: course name, employee, completion date and
   score."
3. Copilot proposes the table with column names, data types and sample rows, so you can check that the structure makes
   sense. The sample data is made up.
4. Refine it with follow-up prompts: "Make the provider column required", "Change the score to a whole number",
   "Add a choice column for category with Compliance, Technical and Safety".
5. Describe relationships in plain words, for example "each employee takes many courses and each course has many
   employees", and Copilot proposes a many-to-many relationship.
6. Review and save. The table is then available to apps, flows and agents in the environment.

Copilot also helps when importing data: it suggests how columns in a spreadsheet map to existing Dataverse columns.

Requirements named by Microsoft: a Dataverse database in the environment and a supported browser language; the feature
can have usage limits and may not be available in every region.

**Real-life example:** an HR coordinator needs to track safety certificates. Instead of learning the table designer,
the coordinator describes the data to Copilot, reviews the proposed columns, changes one data type and links the table
to the existing Employee table with one more prompt.

Always review what Copilot proposes: data types and relationships are hard to change once real data exists.

## Hands-On Practice

Optional, recommended practice.

| Practice | What you do | Requirements stated by the page |
|---|---|---|
| Microsoft Learn: Describe Microsoft Dataverse | Read the official module (databases vs Dataverse, tables, business logic, forms and views, Copilot, Power Fx) and answer its assessment | Free; reading units with a module assessment |
| Create a table in the maker portal | Create a custom table with a few columns, then try "start with Copilot" | A Dataverse environment and the System Customizer role or higher |

> Cost Warning: a Dataverse environment comes with a trial or a paid license. Use a trial or a developer environment
> for practice, not a company production environment.

## Key Concepts for Review

- **Dataverse vs traditional database:** both use tables, but Dataverse is managed and adds metadata, security roles,
  business logic, standard tables and native Power Platform use; no DBA or custom code needed for the basics.
- **Common Data Model:** shared definitions (Account, Contact, Product, Case) so data works across Dynamics 365,
  Power Apps and Power BI.
- **Table types:** standard, activity (time-based, such as email or task), virtual (external data at runtime), elastic
  (very large volumes).
- **Ownership:** user or team owned (per-row security) or organization owned (reference data); fixed at creation.
- **Primary column:** names each row; shown in lookups.
- **Column data types:** decide valid values; lookup links tables; choice is one value, choices is several.
- **Relationships:** 1:N (lookup column, N:1 is the same seen from the child) and N:N (intersect table). Behavior:
  parental cascades actions to children; referential keeps them or blocks the delete.
- **Views:** public, personal, system (Quick Find, Advanced Find, Associated, Lookup).
- **Forms:** main, quick create, quick view, card.
- **Business logic:** business rules (no code), formula columns and low-code plug-ins (Power Fx), business process
  flows, cloud flows, plug-ins (.NET code, last resort).
- **Power Fx:** Excel-like low-code formula language used across Power Platform.
- **AI for tables:** describe the table to Copilot, review the proposed columns, data types, sample data and
  relationships, refine by prompts, then save.

## Microsoft PL-900 Skills Measured Covered

**Domain 2: Manage the Microsoft Power Platform environment (20-25%)**

- 2.1 Describe Microsoft Dataverse
