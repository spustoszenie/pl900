# Managing Agents: Monitoring and Evaluation

*Review from Module 8: an agent answers from knowledge, acts with tools and is published to channels.*

Publishing an agent is the start, not the end. Two questions follow every agent into production:

- **Is it used, and does it help?** That is **monitoring usage and adoption**: what happens in real conversations.
- **Does it give the right answers?** That is **evaluation**: testing the agent against a prepared set of questions
  before and after every change.

| | Monitoring | Evaluation |
|---|---|---|
| Looks at | Real conversations with real users | Test questions you prepare |
| When | Continuously, after publishing | Before publishing and after every change |
| Answers | How many use it, how often it resolves the request, where users give up, what they ask about | Whether answers are correct, grounded, safe and use the right tools |
| Where in Copilot Studio | The **Monitor** page of the agent | The **Evaluation** page of the agent |

## Monitoring Agent Usage and Adoption

### The Monitor page

Each agent has a **Monitor** page with analytics on its real conversations
(analytics overview):

| Section | What it shows |
|---|---|
| Summary | An AI-generated summary of the main insights |
| Overview | Sessions, user questions and the overall trend |
| Effectiveness | How conversations end: resolved, escalated to a human or abandoned |
| Satisfaction | User reactions and satisfaction survey scores, where a survey is set up |
| Use | Which knowledge sources and tools the agent used |
| Themes | The main subjects users ask about, grouped by AI |

Key terms:

- **Session:** one conversation. A conversation ends after 30 minutes of inactivity.
- **Session outcome:** **resolved** (the user got what they needed), **escalated** (handed to a human) or **abandoned**
  (the user left without a result).
- **Active users:** daily and monthly active users; shown only when the agent requires users to sign in, because the
  agent must know who the user is.
- **Custom metrics (preview):** up to three of your own measures, defined in natural language
  (improve agent effectiveness).

Facts to remember (as of 2026-12-20):

- Monitoring data is kept for up to 360 days; session details and transcripts for the last 28 days.
- General metrics refresh within about two hours; AI-based metrics such as themes and sentiment refresh daily or
  weekly.
- Conversations from the test pane are not counted.
- The agent owner can give someone **view-only access** to the Monitor page with the Analytics Viewer role, shared with individual users, not groups; reading
  transcripts also needs the Bot Transcript Viewer security role.

### Conversation transcripts

**Transcripts** are the full text of conversations. They show exactly what users asked and how the agent answered, which
helps when a metric looks wrong. You can download them as a CSV file from the Monitor page; this needs the Bot Transcript
Viewer role, which only admins can grant (download transcripts).

### Deeper telemetry with Application Insights

For more detailed technical monitoring, an agent can send its telemetry to **Azure Application Insights**, where admins
query it and build dashboards
(capture telemetry with Application Insights).

### Adoption across many agents

Monitoring one agent is not enough when a company has dozens. The **Copilot Agent Kit** (called Copilot Studio Kit in
the PL-900 training) is a separately installed toolkit whose **agent inventory** gives admins a tenant-wide view of all
custom agents: when they were created, whether they are published and which features they use
(Copilot Agent Kit overview,
Learn: monitor agent usage and adoption).

### Reading the numbers

| What you see | What it may mean | What to do |
|---|---|---|
| Many abandoned sessions on one subject | The agent cannot answer that kind of question | Add a knowledge source or a tool for it |
| High escalation rate | Users need a person for many requests | Check the transcripts; add answers for the common cases |
| A new theme appears | Users ask about something new | Decide whether the agent should cover it |
| Low active users after launch | The agent is not known or not useful | Promote it in Teams, ask users for feedback |

**Real-life example:** an IT help desk agent has been live for a month. The Monitor page shows 4,000 sessions, 70%
resolved, 10% escalated and 20% abandoned. The themes show that most abandoned sessions are about printer setup. The
transcripts reveal that the printer guide is not in the agent's knowledge. The maker adds the guide, republishes, and the
next month the abandoned share drops.

## Agent Evaluation

**Agent evaluation** is automated, repeatable testing of an agent. Instead of typing questions into the test pane one
by one, you build a set of test questions once and run it every time you change the agent
(about agent evaluation).

### Test cases and test sets

- A **test case** is one question or one short conversation, optionally with an **expected answer**.
- A **test set** is a group of test cases; a test set for single-response evaluation holds up to 100.
- You can **generate** test cases with AI from the agent's description, instructions or knowledge, **import** them from a
  CSV file, take them from the test pane, or **write** them yourself
  (create a test set).

### Test methods

Each test set can use one or more **test methods** (graders) that decide whether an answer passes
(evaluation methods):

| Test method | How it judges | Needs an expected answer |
|---|---|---|
| Answer quality (default) | An AI judge rates relevance, groundedness, completeness and abstention (whether the agent attempted to answer) | No |
| Content safety | Checks for harmful content such as hate, sexual content, violence and self-harm | No |
| Meaning match | Does the answer mean the same as the expected answer? | Yes |
| Text match | How similar is the wording to the expected answer? | Yes |
| Exact match | Is the answer identical, character by character? | Yes |
| Keyword match | Does the answer contain any or all of the expected keywords? | Keywords |
| Tool use | Did the agent use the expected tool or topic? | The expected tool |
| Custom | Your own grading instructions and labels | Depends on your instructions |

### Results

When you run an evaluation, each test case gets **Pass**, **Fail**, **Invalid** (for example, the method needs an
expected answer that is missing) or **Error**, and the test set gets a **pass rate**. For each case you can see the
expected and actual answer, the reasoning, which knowledge, topics and tools were used, and the transcript. Putting
**two runs side by side** shows which cases improved or got worse, and you can export the results to CSV
(run evaluations and view results).

Facts to remember (as of 2026-12-20): evaluations run as the signed-in maker, so the agent sees what that maker can see;
results are kept for 89 days unless exported; evaluations can also be started through APIs, connectors or Power Automate,
for example as a step in a deployment pipeline. Only one test set runs at a time, and only the maker who started a run
sees the agent's full answers; other makers see the status and scores.

**Testing refusals:** when the right behavior is to decline (for example, "I can't give legal advice"), answer quality
can mark the refusal for improvement, because abstention checks whether the agent attempted an answer. Microsoft
recommends a **custom** test method whose instructions define the expected refusal.

### Why evaluation matters

Language models do not always answer the same way, and a small change (a new knowledge source, a reworded instruction)
can break answers that worked yesterday. Evaluation turns "it seemed fine when I tried it" into a measurable pass rate.

**Real-life example:** an HR agent answers benefit questions. The maker builds a test set of 60 real employee questions
with expected answers, using answer quality and meaning match. Baseline pass rate: 88%. After adding the new 2027
benefits guide, the maker runs the test set again. Pass rate drops to 80%, and comparing the runs shows that questions
about dental cover now get answers from the old guide. The maker removes the outdated file, reruns the test, gets 92% and
publishes.

***Exam Trap***
> The **test pane** is for trying the agent by hand while building it. **Evaluation** is repeatable, automated testing
> with test sets and test methods. **Monitoring** looks at real users after publishing. Know which one a scenario asks
> for.

## The Agent Life Cycle

Microsoft's PL-900 training describes agent development as a cycle
(Learn: agent development process):

1. **Envision and design:** the use case, the data needed, which actions need human approval and how success is
   measured.
2. **Build:** describe the agent, write instructions, add knowledge, tools and topics, test in the test pane.
3. **Evaluate:** build a test set and record a baseline pass rate.
4. **Deploy:** publish, often first to a small pilot group, and move the agent between environments with pipelines.
5. **Monitor and improve:** watch outcomes and themes, read transcripts, rerun evaluations after every change.

*Review from Module 3: pipelines move solutions, including agents, from development to test to production.*

## Hands-On Practice

Optional, recommended practice.

| Practice | What you do | Requirements stated by the page |
|---|---|---|
| Microsoft Learn: monitor agent usage and adoption | Read the official unit on agent analytics | Free reading unit |
| Create a test set for a trial agent | Generate a quick set of test questions for the agent from Module 8, run it and read the results | Copilot Studio access with at least editor rights on the agent |

> Cost Warning: practice only in a Copilot Studio trial, and delete test agents when you finish.

## Key Concepts for Review

- **Monitoring vs evaluation:** monitoring looks at real conversations after publishing; evaluation tests prepared
  questions before and after changes.
- **Monitor page:** summary, overview, effectiveness, satisfaction, use, themes; data up to 360 days, transcripts 28
  days; test pane not counted.
- **Session outcomes:** resolved, escalated, abandoned; sessions end after 30 minutes of inactivity.
- **Active users:** only when users must sign in.
- **Access:** Analytics Viewer role for view-only analytics; Bot Transcript Viewer role for transcripts.
- **Application Insights:** detailed telemetry for technical monitoring.
- **Agent inventory (Copilot Agent Kit):** a tenant-wide view of all custom agents for admins.
- **Evaluation:** test cases (question plus optional expected answer) in test sets (up to 100 for single-response evaluation); generated, imported or
  written; test methods: answer quality, content safety, meaning, text, exact and keyword match, tool use, custom.
- **Results:** pass, fail, invalid, error; pass rate; compare runs; export; kept 89 days.
- **Test pane vs evaluation vs monitoring:** manual trial vs repeatable automated tests vs real usage.
- **Life cycle:** envision, build, evaluate, deploy, monitor and improve.

## Microsoft PL-900 Skills Measured Covered

**Domain 5: Describe features and capabilities of agents in Microsoft Copilot Studio (20-25%)**

- 5.2 Describe how to manage agents in Copilot Studio
