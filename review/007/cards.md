# Flashcards

90 cards, grouped by module. Format: id, front, back.

## Module 1

**C1** What are the five Power Platform products?

> Power Apps (apps), Power Automate (automation), Power Pages (external websites), Copilot Studio (agents) and Power BI (analytics).

**C2** Which shared capabilities do all Power Platform products use?

> Microsoft Dataverse, connectors, Copilot and generative AI, AI Builder and the Power Fx formula language.

**C3** What is a maker?

> Anyone who builds with Power Platform, from a business user who knows the process to a professional developer.

**C4** Power Apps vs Power Pages: who uses the result?

> Power Apps builds apps for employees inside the organization. Power Pages builds websites for external visitors such as customers and partners.

**C5** What do connector triggers and actions do?

> A trigger starts a flow when something happens, such as a new item. An action performs a step, such as creating a file or sending an email.

**C6** When do you need a custom connector?

> When an API, such as the company's own REST API, has no prebuilt connector. You describe it, for example with an OpenAPI definition.

**C7** What does the on-premises data gateway do?

> It relays requests between cloud services and data inside the company network, using outbound connections only.

**C8** How does Copilot in Power Platform handle your data?

> It uses only data the user may access. Prompts are not used to train OpenAI models, nor Microsoft models unless an admin opts in.

**C9** Exam trap: Does premium mean a connector is better or made by Microsoft?

> No. Premium is a licensing category. Users of an app with a premium connector, such as Salesforce, need premium licensing.

**C10** Exam trap: Is Power BI tested as a skill on PL-900?

> No. Power BI is a Power Platform product, but the current skills do not test it. Recognize it as the analytics product.

## Module 2

**C11** What does Dataverse add compared with a traditional database?

> A managed platform with metadata, relationships, business logic, role-based security, standard tables and native use by Power Platform.

**C12** What is the Common Data Model?

> Shared definitions of business entities such as Account, Contact and Case, so Dynamics 365, Power Apps and Power BI use the same data.

**C13** What are the four Dataverse table types?

> Standard (common business data), activity (time-based, such as email or task), virtual (external data at runtime), elastic (very large volumes).

**C14** User or team owned vs organization owned tables?

> User or team owned rows allow per-row security. Organization owned suits reference data. Ownership cannot be changed after creation.

**C15** How is a one-to-many relationship created?

> By adding a lookup column on the child table. Many-to-one is the same relationship seen from the child side.

**C16** What are the four model-driven form types?

> Main (full record), Quick Create (add a row fast), Quick View (read-only data from a related row), Card (compact tile in lists).

**C17** Which system view defines the columns that search uses?

> Quick Find. Other system views are Advanced Find, Associated and Lookup. System views do not appear in the view selector.

**C18** What is Power Fx?

> The low-code formula language of Power Platform, modeled on Excel formulas. In Dataverse it is used in formula columns and low-code plug-ins.

**C19** Exam trap: Which Dataverse relationship needs an extra table?

> Many-to-many. Dataverse creates the hidden intersect table for you. One-to-many only needs a lookup column.

**C20** Exam trap: Simplest way to validate data without code?

> A business rule (or a formula column for calculated values). Plug-ins are .NET code for professional developers.

## Module 3

**C21** What is a Power Platform environment?

> A container and security boundary for apps, flows, agents and data, in one region, with zero or one Dataverse database.

**C22** What are the environment types?

> Default (shared by all, experiments), production (business solutions), sandbox (dev and test, copy and reset), trial (30 days), developer (personal).

**C23** Dataverse access levels from narrowest to widest?

> None, User, Business Unit, Parent: Child Business Units, Organization. Privileges from several roles add up.

**C24** Owner team vs access team vs Microsoft Entra group team?

> Owner teams own rows and have roles. Access teams share single records. Entra group teams take members from an Entra group.

**C25** What does column-level security do?

> A column security profile controls who may read, read unmasked, update or create a protected column such as salary. System Administrators are exempt.

**C26** What are the data policy connector groups?

> Business, Non-business and Blocked. One app or flow cannot combine Business and Non-business connectors.

**C27** Managed vs unmanaged solutions?

> Unmanaged is the editable source in development. Managed is a locked package for test and production, deployed by pipelines.

**C28** Where does Microsoft publish its privacy and compliance information?

> In the Microsoft Trust Center. Audit reports and compliance documents are in the Service Trust Portal.

**C29** Exam trap: Does sharing an app give access to its Dataverse data?

> No. App access and data access are separate. Users also need a security role that grants access to the tables.

**C30** Exam trap: Who administers an environment that has a Dataverse database?

> A user with the System Administrator security role. Environment Admin applies only to environments without Dataverse.

## Module 4

**C31** When is a canvas app the best fit?

> When you need full control of the layout, mobile device features such as camera, GPS or barcodes, or several data sources in one app.

**C32** When is a model-driven app the best fit?

> For complex related data in Dataverse with business process flows, dashboards and a consistent, responsive interface generated by the platform.

**C33** Which components make up a model-driven app?

> Forms, views, charts, dashboards, business process flows and navigation (site map and pages), assembled in the app designer.

**C34** What are code apps?

> Web apps that professional developers write in code, such as React, and run on Power Platform with connectors and platform governance.

**C35** What must be in place before code apps can be used?

> An admin turns on code apps for the environment, and users need premium Power Apps rights such as Power Apps Premium.

**C36** What is a plan in Power Apps?

> A solution design generated from a plain-language business description: requirements, Dataverse tables and a proposal of apps, flows and agents.

**C37** What do the three plan agents produce?

> The requirement agent lists user roles and needs, the data agent suggests tables, the solution agent proposes apps, flows, sites and agents.

**C38** Where can canvas apps be embedded?

> In Microsoft Teams, SharePoint pages, Power BI reports and model-driven apps, besides running in a browser and on mobile.

**C39** Exam trap: Which data source must a model-driven app use?

> Dataverse only. Canvas apps can use many sources through connectors, such as SharePoint, Excel and SQL Server.

**C40** Exam trap: Are Dynamics 365 Sales and Customer Service canvas apps?

> No. Microsoft's training says they are model-driven apps built on Dataverse.

## Module 5

**C41** What is the common pattern for building apps with AI?

> Describe the need, review what AI proposes, refine it by conversation, then save, test and share.

**C42** What does Copilot generate for a canvas app?

> First Dataverse tables with sample data, then a canvas app with screens to browse the rows and create or edit them.

**C43** What does Power Apps generate for a model-driven app built with AI?

> Forms, views such as active and my rows, and navigation. The maker continues in the model-driven app designer.

**C44** What is a generative page?

> A page type in the model-driven app designer that an AI agent builds from the maker's description, such as a custom summary screen.

**C45** What is the vibe experience in Power Apps?

> An AI-native way to build: describe the app and AI generates data model, logic and interface together in one workspace.

**C46** What is plan mode in the vibe experience?

> A step where AI shows what it will build or change, and the maker reviews and approves it before AI makes the changes.

**C47** What is the sample data that Copilot creates?

> Made-up rows for checking the table structure. Replace them with real data before the app is used.

**C48** Which requirements apply to building apps through conversation?

> A Dataverse database in the environment and a role that can create tables, such as System Customizer.

**C49** Exam trap: With Copilot, which is built first: the app or the data?

> The data. Copilot proposes Dataverse tables first, and the app is generated on top of them.

**C50** Exam trap: Does AI remove the maker's responsibility for the app?

> No. The maker checks data types and relationships, replaces sample data, sets security roles and tests with real users.

## Module 6

**C51** What are the three cloud flow types?

> Automated (starts on an event), instant (a person starts it), scheduled (runs at a set time or interval).

**C52** What are desktop flows?

> Power Automate's RPA: they automate work through a computer's user interface, for legacy apps and websites without an API.

**C53** Attended vs unattended desktop flows?

> Attended runs while a user is signed in. Unattended runs in the background on a machine without a signed-in user.

**C54** What are the approval types?

> Everyone must approve, first to respond, custom responses (wait for all or one) and sequential approval in a set order.

**C55** Where can approvers respond?

> In an Outlook email, in Microsoft Teams (Approvals app or a chat card) or in the Power Automate approvals center.

**C56** How does a flow get Microsoft Forms answers?

> The trigger When a new response is submitted starts the flow, and the action Get response details returns the answers.

**C57** How does AI Builder document processing work in a flow?

> Train a model with at least five sample documents of the same layout, add Process documents to a cloud flow, then use the extracted fields.

**C58** Which SharePoint triggers and actions are common in flows?

> Triggers: when an item is created, modified or deleted, when a file is created. Actions: create item, update item, get items.

**C59** Exam trap: When should you choose a desktop flow?

> Only when the work must go through a user interface. If the system has a connector or API, use a cloud flow.

**C60** Exam trap: Two people must both approve. Which approval type?

> Everyone must approve. First to respond would let one person decide alone.

## Module 7

**C61** What are the parts of a cloud flow?

> One trigger, actions in order, connections, dynamic content (outputs of earlier steps) and expressions.

**C62** Polling vs webhook trigger?

> A polling trigger checks the service at an interval. A webhook trigger is notified by the service when the event happens.

**C63** What are trigger conditions for?

> They filter events before the flow runs, such as only emails with an attachment, which avoids runs that do nothing.

**C64** Condition, Switch, Apply to each, Do until?

> Condition: yes or no path. Switch: one of several paths. Apply to each: once per item. Do until: repeat until true.

**C65** How do you troubleshoot a cloud flow?

> Test runs the flow, run history shows each step's inputs and outputs, and the flow checker finds problems before saving.

**C66** In which language are cloud flow expressions written?

> The Workflow Definition Language, for example utcNow() for the current date and time. Not in Power Fx.

**C67** How do you describe a cloud flow to Copilot?

> Use "when X happens, do Y", name the services, spell out conditions and data. Review the connections and test before turning it on.

**C68** What can Copilot in Power Automate for desktop do?

> Create flows from a description, add steps with Add a step that, answer product questions and summarize actions and subflows.

**C69** Exam trap: How many triggers does a cloud flow have?

> Exactly one. Send an email is an action; When a new email arrives is a trigger.

**C70** Exam trap: Does Copilot record browser steps of a desktop flow by itself?

> No. Copilot leaves a recording placeholder that the maker completes with the recorder or removes.

## Module 8

**C71** What are the parts of a Copilot Studio agent?

> Instructions (role and rules), knowledge (content to answer from), tools (actions), topics (fixed paths) and channels (where users chat).

**C72** Conversational vs autonomous agents?

> Conversational agents answer and act while a person talks to them. Autonomous agents act on events or schedules on their own.

**C73** What does generative orchestration do?

> It is on by default and lets the model choose knowledge, tools and topics at runtime, based on their names and descriptions.

**C74** Which knowledge sources need users to sign in?

> SharePoint, Dataverse and enterprise data through connectors, so the agent only uses content the user may see. Public websites and uploads do not.

**C75** Which tool types can an agent use?

> Prebuilt and custom connectors, agent flows, prompts, REST APIs, MCP servers and computer use.

**C76** What is an MCP server for an agent?

> A server using the open Model Context Protocol that publishes tools and resources. They appear in the agent automatically. Needs generative orchestration.

**C77** What are the agent authentication options?

> Authenticate with Microsoft (default, organization users), no authentication (anyone with the link) and authenticate manually (other providers).

**C78** What must happen after you change an agent?

> Publish it again. Users get the new version in a new conversation; in Teams they can type start over.

**C79** Exam trap: Knowledge or tools?

> Knowledge is for answering: the agent reads content. Tools are for acting: the agent changes something or fetches live data.

**C80** Exam trap: Is the demo website a production channel?

> No. It is for testers and stakeholders before go-live. Customers use a custom website.

## Module 9

**C81** Monitoring vs evaluation?

> Monitoring looks at real conversations after publishing. Evaluation tests a prepared set of questions before publishing and after changes.

**C82** What are the session outcomes on the Monitor page?

> Resolved, escalated (handed to a human) and abandoned. A session ends after 30 minutes of inactivity.

**C83** When does the Monitor page show active users?

> Only when the agent requires users to sign in, because it must know who each user is.

**C84** Which roles give access to agent analytics?

> Analytics Viewer gives view-only access to the Monitor page. Reading transcripts also needs the Bot Transcript Viewer role.

**C85** What is the Copilot Agent Kit agent inventory?

> A separately installed toolkit view that gives admins a tenant-wide list of all custom agents and the features they use.

**C86** What are test cases and test sets?

> A test case is a question with an optional expected answer. A test set holds up to 100 cases, generated, imported or written.

**C87** Which evaluation methods exist?

> Answer quality (default), content safety, meaning, text, exact and keyword match, tool use and custom methods.

**C88** What results does an evaluation give?

> Each case gets pass, fail, invalid or error, and the set gets a pass rate. Two runs can be compared. Results are kept 89 days.

**C89** Exam trap: Test pane, evaluation or monitoring?

> Test pane: manual trial while building. Evaluation: repeatable test sets. Monitoring: real usage after publishing.

**C90** Exam trap: How do you test that an agent correctly declines a request?

> With a custom test method that defines the refusal. Answer quality can flag a refusal, because it checks whether the agent attempted an answer.
