# Blind question sheet (no answers)

**B186** [single_choice] An HR department wants an agent that watches the HR mailbox, reads enrollment forms and updates the HR system without anyone starting each step. Which kind of agent is this?

- A. A conversational agent
- B. A Power Pages site
- C. An autonomous agent
- D. A business process flow

**B187** [single_choice] Employees want to ask questions about benefits in Teams and get answers from the benefits guide in SharePoint. Which kind of agent fits?

- A. An autonomous agent
- B. A desktop flow
- C. A scheduled cloud flow
- D. A conversational agent

**B188** [single_choice] Which part of a Copilot Studio agent describes its role, tone and rules in plain language?

- A. Knowledge
- B. Instructions
- C. Tools
- D. Channels

**B189** [single_choice] A new agent is created in Copilot Studio. Which statement about generative orchestration is correct?

- A. It is on by default and picks sources and tools at runtime
- B. It is off by default and must be bought separately
- C. It only works for agents published to websites
- D. It replaces the need to describe tools

**B190** [single_choice] An agent has many tools, but it often picks the wrong one. What should the maker improve first?

- A. The color theme of the agent
- B. The channel list
- C. The number of public websites in knowledge
- D. The names and descriptions of the tools

**B191** [single_choice] An agent must answer from the company's HR policy site in SharePoint, and each employee may only get answers from content they are allowed to see. What makes this work?

- A. Uploading every policy file without sign-in
- B. SharePoint knowledge with Entra ID sign-in
- C. A public website knowledge source
- D. A data policy that blocks SharePoint

**B192** [single_choice] What is the main difference between knowledge and tools in a Copilot Studio agent?

- A. Knowledge is used to answer; tools are used to act
- B. Knowledge is only for websites; tools are only for SharePoint
- C. Tools answer questions; knowledge changes data
- D. There is no difference; both are synonyms

**B193** [single_choice] A maker wants an agent to create a support ticket in the company's ticketing system, which has a REST API but no prebuilt connector. Which tool types could be used?

- A. A public website knowledge source
- B. A personal view
- C. A custom connector or a REST API tool
- D. A Quick View form

**B194** [single_choice] An agent must enter data into an old web portal that has no API. Which tool type operates the portal through its user interface?

- A. Prompt
- B. MCP server
- C. Computer use
- D. Prebuilt connector

**B195** [single_choice] A software vendor publishes an MCP server for its issue tracker. What happens when a maker connects an agent to it in Copilot Studio?

- A. The maker must rebuild every tool by hand
- B. The issue tracker becomes a Dataverse table
- C. The agent can no longer use other tools
- D. Its tools and resources appear automatically

**B196** [single_choice] Which setting must be on for an agent to use an MCP server?

- A. Manual authentication
- B. Generative orchestration
- C. The demo website channel
- D. Column-level security

**B197** [single_choice] A maker connects an agent to an MCP server run by an external company. Who is responsible for trusting that server?

- A. The maker, who vets its tools and operator
- B. Microsoft, which certifies every MCP server
- C. The end users of the agent
- D. Nobody, because MCP servers cannot change

**B198** [single_choice] A travel company publishes a customer agent on its website with No authentication. What is a consequence?

- A. Only employees of the company can chat with the agent
- B. The agent can read every customer's bookings
- C. Anyone can chat, but user-credential tools fail
- D. The agent is published to Teams automatically

**B199** [single_choice] A maker changes an agent's instructions. What must happen before users see the change?

- A. Nothing, changes go live while editing
- B. The maker deletes and recreates the channel
- C. Users install a new app from Microsoft Marketplace
- D. The maker publishes the agent again

**B200** [yes_no_grid] A maker adds knowledge sources to an agent. For each statement, select Yes if it is true. Otherwise, select No.

1. Files uploaded to the agent can be used as knowledge.
2. Public websites are searched with Bing and need no user sign-in.
3. Dataverse knowledge needs no user sign-in.

Answer with Yes or No per statement.

**B201** [yes_no_grid] A maker configures tools for an agent. For each statement, select Yes if it is true. Otherwise, select No.

1. A tool can be set to ask the user before it runs.
2. Data policies can hide blocked connectors from the list of tools.
3. Every tool must use the maker's credentials.

Answer with Yes or No per statement.

**B202** [yes_no_grid] A team evaluates MCP in Copilot Studio. For each statement, select Yes if it is true. Otherwise, select No.

1. MCP is a proprietary protocol owned by one vendor.
2. An MCP server describes its tools with names, descriptions, inputs and outputs.
3. MCP servers are added through the MCP onboarding wizard.

Answer with Yes or No per statement.

**B203** [yes_no_grid] A maker plans publishing for an agent. For each statement, select Yes if it is true. Otherwise, select No.

1. The demo website is meant for production customers.
2. An agent can be published to WhatsApp.
3. Authenticate with Microsoft is the default authentication setting.

Answer with Yes or No per statement.

**B204** [yes_no_grid] A company considers agents. For each statement, select Yes if it is true. Otherwise, select No.

1. Agents only answer questions and can never take action.
2. Decisions with legal or financial consequences should keep a human in the loop.
3. Lead qualification is an example of an autonomous agent use case.

Answer with Yes or No per statement.

**B205** [yes_no_grid] A maker creates a new agent in Copilot Studio. For each statement, select Yes if it is true. Otherwise, select No.

1. The agent must be published before the maker can test it.
2. The agent can start from a plain-language description of what it should do.
3. The maker reviews and adjusts the drafted instructions, knowledge and tools.

Answer with Yes or No per statement.

**B206** [dropdown] Select the tool type for each requirement.

- Send an Outlook email from the agent: Prebuilt connector / Agent flow / Prompt / Computer use
- Collect a manager's approval, then update two systems: Prebuilt connector / Agent flow / Prompt / Computer use
- Summarize a long document in five bullet points: Prebuilt connector / Agent flow / Prompt / Computer use
- Enter data into a web portal without an API: Prebuilt connector / Agent flow / Prompt / Computer use

**B207** [dropdown] Select the knowledge source for each need.

- The VPN vendor's public product documentation: Public website / SharePoint / Dataverse
- The internal IT knowledge base on the intranet: Public website / SharePoint / Dataverse
- A table of known outages used by IT apps: Public website / SharePoint / Dataverse

**B208** [dropdown] Select the authentication setting for each agent.

- An employee agent in Teams that uses the user's permissions: Authenticate with Microsoft / No authentication / Authenticate manually
- A public FAQ agent anyone can use from a link: Authenticate with Microsoft / No authentication / Authenticate manually
- A customer website agent that signs users in through the company's own identity provider: Authenticate with Microsoft / No authentication / Authenticate manually

**B209** [dropdown] Select the channel for each audience.

- Employees inside the tools they use every day: Microsoft Teams and Microsoft Copilot / Demo website / Custom website
- Testers giving feedback before go-live: Microsoft Teams and Microsoft Copilot / Demo website / Custom website
- Customers on the company's public site: Microsoft Teams and Microsoft Copilot / Demo website / Custom website

**B210** [multi_choice] Which two are tool types that a Copilot Studio agent can use? Each correct answer presents a complete solution. Choose two.

- A. A public website
- B. A SharePoint site
- C. A demo website
- D. An MCP server
- E. An agent flow

**B211** [multi_choice] Which two knowledge sources require users to sign in with Microsoft Entra ID? Each correct answer presents a complete solution. Choose two.

- A. Public websites
- B. SharePoint
- C. Dataverse
- D. Uploaded documents
- E. Instructions

**B212** [multi_choice] Which two statements about MCP in Copilot Studio are correct? Each correct answer presents a complete solution. Choose two.

- A. Copilot Studio uses the tools and resources an MCP server offers
- B. MCP servers can only be built by Microsoft
- C. Changes on the server show up in the agent without rebuilding
- D. MCP works only with classic orchestration
- E. MCP turns the server into a knowledge website

**B213** [drag_drop] Match each part of an agent to an example.

Items: Channels / Knowledge / Instructions / Tools
Targets, in order: You help employees with HR policies and never give legal advice / The HR policy site in SharePoint / Create a leave request through a connector / Microsoft Teams and the company website

**B214** [drag_drop] A maker builds an IT support agent. Put the steps in order.

Items: Add the IT knowledge base as knowledge / Describe the agent and write its instructions / Test the agent in the test pane / Add a tool that creates a support request / Delete the default environment
Targets, in order: Step 1 / Step 2 / Step 3 / Step 4

**B215** [drag_drop] Match each scenario to the kind of agent.

Items: Autonomous agent / Conversational agent / Conversational agent / Autonomous agent
Targets, in order: An IT help desk agent answering staff in Teams / An agent processing invoices from a mailbox / A customer service agent on a website / An agent monitoring supply chain events

**B216** [single_choice] A manager asks how many conversations with the agent ended with the user's request handled. Where does the maker find this?

- A. In the session outcomes on the Monitor page
- B. On the Evaluation page
- C. In the test pane
- D. In the Power Apps maker portal under Tables

**B217** [single_choice] Why does an agent's Monitor page show no daily and monthly active users?

- A. The agent has no knowledge sources
- B. Users are not required to sign in
- C. The agent was tested in the test pane
- D. Monitoring is kept for only one day

**B218** [single_choice] Many sessions about printer setup end without a result. Which session outcome describes this?

- A. Resolved
- B. Escalated
- C. Evaluated
- D. Abandoned

**B219** [single_choice] A team lead needs to view an agent's analytics but must not edit the agent. Which role does the agent owner share?

- A. System Customizer
- B. Environment Admin
- C. Analytics Viewer
- D. Bot Transcript Viewer only

**B220** [single_choice] An admin wants one view of all custom agents across the organization: when they were created, whether they are published and which features they use. What should the admin use?

- A. The Copilot Agent Kit inventory
- B. The Monitor page of one agent
- C. An evaluation test set
- D. The demo website channel

**B221** [single_choice] A maker wants detailed technical telemetry from an agent, queried and shown in custom dashboards. What should the maker connect?

- A. A public website knowledge source
- B. Azure Application Insights
- C. A custom metric in natural language
- D. Column-level security

**B222** [single_choice] What is the difference between monitoring an agent and evaluating it?

- A. Monitoring: real chats; evaluation: test sets
- B. Monitoring runs test sets; evaluation reads real transcripts
- C. Both are the same feature with two names
- D. Evaluation is only possible after one year of use

**B223** [single_choice] A maker adds a new knowledge file to an agent and wants to know whether answers that worked before still work. What should the maker do?

- A. Ask one question in the test pane
- B. Wait for the Monitor page to refresh
- C. Rerun the test set and compare the two runs
- D. Delete the old transcripts

**B224** [single_choice] A test case has no expected answer. Which test method can still grade it?

- A. Exact match
- B. Meaning match
- C. Keyword match
- D. Answer quality

**B225** [single_choice] The correct behavior for a question is that the agent declines to give legal advice. How should the maker test this?

- A. With answer quality only
- B. With a custom method defining the refusal
- C. With exact match on an empty answer
- D. With the Monitor page

**B226** [single_choice] How many test cases can a test set for single-response evaluation contain?

- A. Up to 10
- B. Up to 100
- C. Up to 1,000
- D. Unlimited

**B227** [yes_no_grid] A maker reviews the Monitor page of an agent. For each statement, select Yes if it is true. Otherwise, select No.

1. A conversation ends after 30 minutes of inactivity.
2. Conversations from the test pane are counted in the analytics.
3. Themes group the subjects users ask about.

Answer with Yes or No per statement.

**B228** [yes_no_grid] A team plans custom metrics for an agent. For each statement, select Yes if it is true. Otherwise, select No.

1. Custom metrics are marked as a preview feature.
2. Custom metrics are defined in natural language.
3. An agent can have unlimited custom metrics.

Answer with Yes or No per statement.

**B229** [yes_no_grid] A maker runs an evaluation. For each statement, select Yes if it is true. Otherwise, select No.

1. Each test case gets a result such as pass or fail.
2. Results can be exported to CSV.
3. Several test sets run at the same time.

Answer with Yes or No per statement.

**B230** [yes_no_grid] A team learns about agent evaluation. For each statement, select Yes if it is true. Otherwise, select No.

1. Evaluations run as the signed-in maker.
2. Evaluations can be started from Power Automate, for example in a deployment pipeline.
3. Evaluation results are kept forever without export.

Answer with Yes or No per statement.

**B231** [yes_no_grid] A maker creates a test set. For each statement, select Yes if it is true. Otherwise, select No.

1. Test cases can be imported from a CSV file.
2. Every test case must have an expected answer.
3. Test cases can be generated with AI from the agent's description or knowledge.

Answer with Yes or No per statement.

**B232** [dropdown] Select the test method for each check.

- Did the agent use the order lookup tool?: Tool use / Content safety / Keyword match / Answer quality
- Is the answer free of harmful content?: Tool use / Content safety / Keyword match / Answer quality
- Does the answer mention the words refund and 14 days?: Tool use / Content safety / Keyword match / Answer quality

**B233** [dropdown] Select the Monitor page section for each question.

- How do conversations end: resolved, escalated or abandoned?: Effectiveness / Satisfaction / Use / Themes
- Which knowledge sources and tools did the agent use?: Effectiveness / Satisfaction / Use / Themes
- What subjects do users ask about most?: Effectiveness / Satisfaction / Use / Themes

**B234** [dropdown] Select the role for each person.

- A manager who views analytics without editing the agent: Analytics Viewer / Bot Transcript Viewer
- An analyst who must read conversation transcripts: Analytics Viewer / Bot Transcript Viewer

**B235** [dropdown] Select the result a test case gets in each situation.

- The answer meets the method's criteria: Pass / Fail / Invalid
- Meaning match is used but the expected answer is missing: Pass / Fail / Invalid

**B236** [multi_choice] Which two are session outcomes on the Monitor page? Each correct answer presents a complete solution. Choose two.

- A. Escalated
- B. Abandoned
- C. Graded
- D. Invalid
- E. Published

**B237** [multi_choice] Which two test methods need an expected answer? Each correct answer presents a complete solution. Choose two.

- A. Answer quality
- B. Content safety
- C. Meaning match
- D. Exact match
- E. Tool use

**B238** [multi_choice] Which two statements about evaluation results are correct? Each correct answer presents a complete solution. Choose two.

- A. Results are kept forever in Copilot Studio
- B. Two runs of the same test set can be compared
- C. Only the maker who started a run sees the agent's full answers
- D. Every maker sees the full answers of every run
- E. Results replace the Monitor page

**B239** [drag_drop] Put the stages of the agent life cycle from Microsoft's training in order.

Items: Evaluate / Build / Deploy / Envision and design / Monitor and improve
Targets, in order: Stage 1 / Stage 2 / Stage 3 / Stage 4 / Stage 5

**B240** [drag_drop] Match each need to the right Copilot Studio feature.

Items: Test pane / Monitor page / Evaluation
Targets, in order: Try one question by hand while building / Repeat a prepared set of questions after every change / See how real users use the agent after publishing
