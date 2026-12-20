# Building Agents in Copilot Studio

*Review from Module 1: Copilot Studio is where makers create AI agents that answer from knowledge, act with tools and
are published to channels such as Teams and websites.*

## What an Agent Is

An **agent** is an AI-powered assistant that can hold a conversation, look up information and **take action**. A
classic chatbot follows a fixed script; an agent uses a language model to understand the request, decide what to do and
write the answer in natural language
(Learn: use cases for agents).

An agent in Copilot Studio is built from a few parts
(What is Copilot Studio):

| Part | What it does | Example |
|---|---|---|
| Instructions | Describe the agent's role, tone and rules in plain language | "You help employees with HR policies. Always answer politely. Never give legal advice." |
| Knowledge | Sources the agent searches to answer questions | The HR policy site in SharePoint |
| Tools | Actions the agent can perform | Create a leave request through a connector |
| Topics | Fixed conversation paths for situations that must always go the same way | A greeting, or an escalation to a human |
| Channels | Where users talk to the agent | Microsoft Teams, a company website |

A new agent can start from a **plain-language description** of what it should do, up to 1,024 characters
(create an agent, as of 2026-12-20);
Copilot Studio drafts the setup, and you review and adjust the instructions, knowledge and tools. Before publishing you **test** it in the test pane.

**Generative orchestration** is on by default for new agents. With it, the language model decides at runtime which knowledge source, tool or topic
to use for each request, based on their names and descriptions. This is why good descriptions matter
(add tools).

## Use Cases for Agents

Microsoft groups agents into two categories:

| Category | How it works | Examples Microsoft gives |
|---|---|---|
| Conversational agents | A person asks, the agent answers or acts during the conversation | HR self-service, IT help desk, customer service, sales support, knowledge search |
| Autonomous agents | The agent acts on its own, triggered by an event or a schedule, without a person starting each step | Lead qualification, contract processing, invoice and expense processing, supply chain monitoring, compliance checks |

**Real-life example (based on Microsoft's own example):** an HR department builds two agents. A conversational
"Benefits Advisor" in Teams answers employees' questions from the benefits guide in SharePoint. An autonomous
"Enrollment Processor" watches the HR mailbox, reads enrollment forms and updates the HR system without anyone starting
it.

**When an agent is a good fit:**

- Many people ask the same kinds of questions, and the answers exist in documents or systems.
- A task follows clear rules and needs data from several systems.
- People need help outside office hours.

**When to be careful:** decisions with legal, medical or financial consequences need a human in the loop. The agent can
prepare the work, and a person approves it.

## Knowledge Sources

**Knowledge** lets an agent answer from your organization's own content instead of only from the language model's
general training. The agent searches the sources, takes the relevant passages and writes an answer grounded in them,
usually with citations. This is called **generative answers**
(knowledge sources).

| Knowledge source | What it is | Sign-in needed for the user |
|---|---|---|
| Public websites | Sites you list, searched with Bing | No |
| Documents | Files you upload to the agent | No |
| SharePoint | Sites and documents in SharePoint | Yes, Microsoft Entra ID |
| Dataverse | Tables in Dataverse | Yes, Microsoft Entra ID |
| Enterprise data through connectors | Data from other systems indexed by Microsoft Search, such as a ticketing system | Yes, Microsoft Entra ID |

Key points (as of 2026-12-20):

- **Permissions are respected.** For SharePoint, Dataverse and connector sources, users sign in and the agent only uses
  content that user is allowed to see. Two employees can get different answers to the same question.
- **Limits differ by mode.** With generative orchestration an agent can use, for example, up to 25 public websites and 25
  SharePoint URLs.
- **Descriptions guide selection.** With many sources, the agent picks the relevant ones based on their descriptions.

**Real-life example:** an IT help desk agent uses three sources: the public product documentation website of the
company's VPN vendor, the internal IT knowledge base in SharePoint and a Dataverse table of known outages. When an
employee asks "why can't I connect to the VPN?", the agent finds today's outage in Dataverse and answers with a
citation.

## Tools, Including MCP Servers

**Tools** let an agent **do** things, not just answer. Each tool has a name and a description; with generative
orchestration, the agent chooses a tool when the description matches what the user wants
(add tools to agents).

| Tool type | What it does | Example |
|---|---|---|
| Prebuilt connector | Uses a Power Platform connector action | Create an item in a SharePoint list, send an Outlook email |
| Custom connector | Uses your organization's own API through a custom connector | Check an order in the company's order system |
| Agent flow | Runs a flow with one or more actions | Collect approval from a manager, then update two systems |
| Prompt | Runs a single prompt to a language model | Summarize a long document in five bullet points |
| REST API | Calls selected endpoints of an API | Read a delivery status from a carrier API |
| MCP server | Connects to the tools and resources an MCP server offers | Use a project management system's MCP server to create tasks |
| Computer use | Clicks and types in websites and desktop applications, the way a person would | Enter data into an old web portal without an API |

Useful settings for a tool: whether to **ask the user before running** it (for actions that change data), whose
**credentials** it uses (the end user's or the maker's), and how to respond when it finishes.

*Review from Module 3: data policies apply here too; a blocked connector cannot be added as a tool.*

### MCP servers

The **Model Context Protocol (MCP)** is an open standard for connecting AI agents to external systems. An **MCP server**
publishes a list of tools and resources, each with a name, a description, inputs and outputs. When you connect an agent
to an MCP server in Copilot Studio, the server's tools and resources appear automatically, and changes on the server
show up in the agent without rebuilding it
(extend your agent with MCP).

What to remember (as of 2026-12-20):

- Copilot Studio uses the **tools** and **resources** that an MCP server offers.
- MCP needs **generative orchestration** to be turned on.
- You add a server with the MCP onboarding wizard.
- The maker is responsible for trusting a server that is not from Microsoft: review its tools, know who runs it and
  control its changes.

**Why MCP matters:** instead of building a separate connector for every system, a vendor publishes one MCP server, and
any MCP-capable agent can use it. When the vendor adds a new tool to the server, the agent can use it right away.

**Real-life example:** a software team uses an issue tracker that offers an MCP server. The team's Copilot Studio agent
connects to it and can now search issues, create new ones and add comments. When the vendor adds a "link issues" tool to
the server, the agent gets it automatically.

***Exam Trap***
> Knowledge is for **answering** (the agent reads content). Tools are for **acting** (the agent changes something or
> fetches live data through an action). An MCP server is a way to add tools (and resources) from another system, not a
> knowledge source type of its own.

## Topics as Conversation Paths

Some conversations must always run the same way: a greeting, a fixed data collection, an escalation to a human. For
these, Copilot Studio uses **topics**. A topic is a part of a conversation built on a visual canvas from nodes:
messages, questions, conditions, tool calls and more
(create and edit topics).

- **System topics** come with every agent, such as escalation, start over and end of conversation.
- **Custom topics** are the ones you create.
- With generative orchestration, the agent picks a topic from its **description**; in classic mode it matches **trigger
  phrases** the user types.

**Example:** a "Report a lost badge" topic asks for the employee number, the building and the time, then calls a tool
that blocks the badge. Every report collects the same information in the same order.

## Publishing Agents to Channels

An agent is used by people only after it is **published**. You select **Publish** in Copilot Studio, and the current
version goes live in the connected channels. After every change you publish again; users get the new version when they
start a new conversation. In Teams, a user can type "start over" to get it at once; otherwise the update can take up
to an hour to reach them
(publish to channels).

| Channel | Typical audience |
|---|---|
| Microsoft Teams and Microsoft Copilot | Employees, inside the tools they use every day |
| SharePoint | Employees on an intranet site |
| Custom website | Customers or partners on a company website |
| Demo website | Testers and stakeholders, for feedback before go-live (not for production) |
| Mobile app | Users of the company's own app |
| WhatsApp, Facebook | Customers on social messaging |
| Other channels through Azure Bot Service | Such as Slack, Telegram or email |

**Authentication** decides who can talk to the agent and what it can do:

| Setting | Who can chat | Consequence |
|---|---|---|
| Authenticate with Microsoft (default) | Signed-in users of your organization in Teams, Power Apps and Microsoft Copilot | The agent knows the user and can use their permissions |
| No authentication | Anyone with the link | The agent cannot use tools or knowledge that need the user's credentials |
| Authenticate manually | Users signed in through an identity provider you configure | Used for other channels such as a custom website with sign-in |

**Real-life example:** a travel company first publishes its booking assistant to the demo website for the sales team to
try. After two rounds of fixes, it publishes to the custom website for customers with no authentication, so it can only
answer from public travel information. A second agent for employees runs in Teams with Microsoft authentication and can
look up bookings.

## Hands-On Practice

Optional, recommended practice.

| Practice | What you do | Requirements stated by the page |
|---|---|---|
| Microsoft Learn: describe the agent development process and build an agent | Read the official walkthrough of building an IT support agent with knowledge and a tool | Free reading unit |
| Copilot Studio trial | Create an agent by describing it, add a public website as knowledge and test it in the test pane | Free trial for individuals with a work or school account; personal email addresses are rejected; trial agents can be tested but not published |

> Cost Warning: the trial ends after its period and can be extended by 30 days. Do not connect company systems or
> confidential data to a practice agent.

## Key Concepts for Review

- **Agent:** AI assistant that converses, answers from knowledge and acts with tools; built from instructions,
  knowledge, tools, topics and channels; created by describing it, then tested and published.
- **Generative orchestration:** the model chooses knowledge, tools and topics at runtime from their descriptions.
- **Use cases:** conversational agents (HR, IT help desk, customer service) and autonomous agents (triggered by events
  or schedules: invoices, leads, monitoring).
- **Knowledge sources:** public websites, uploaded documents, SharePoint, Dataverse, enterprise data through connectors;
  sign-in sources respect the user's permissions; generative answers cite sources.
- **Tools:** prebuilt and custom connectors, agent flows, prompts, REST APIs, MCP servers, computer use; ask before
  running, credentials, descriptions drive selection; data policies apply.
- **MCP:** open standard; an MCP server publishes tools and resources that appear in the agent automatically; needs
  generative orchestration; the maker vets non-Microsoft servers.
- **Knowledge vs tools:** knowledge answers, tools act.
- **Topics:** fixed conversation paths from nodes; system and custom topics; chosen by description or trigger phrases.
- **Channels:** Teams and Microsoft Copilot, SharePoint, custom and demo website, mobile app, WhatsApp, Facebook, Azure
  Bot Service channels; publish again after each change.
- **Authentication:** Microsoft (default, organization users), none (anyone, no user credentials), manual (other
  identity providers).

## Microsoft PL-900 Skills Measured Covered

**Domain 5: Describe features and capabilities of agents in Microsoft Copilot Studio (20-25%)**

- 5.1 Describe how to build agents in Copilot Studio
