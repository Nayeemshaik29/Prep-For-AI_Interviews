# Chapter 9: Claude Code, Skills, Subagents, Cowork, Design and MCP

> **Video chapters covered:** Claude Code Introduction, Getting Started, GitHub and CLAUDE.md, All Commands, Skills and Subagents, Full End-to-End Project, Claude Cowork, Claude Design, Claude MCP + n8n Automation. About 7 hours of the video. **Interview weight:** high and growing. AI-assisted development is now a normal skill for engineers.

> **Accuracy note:** Claude Code and the other products change quickly. Command names, settings and features below are the stable ideas as of late 2026. Always check the official documentation for the exact current names.

## 9.1 What is Claude Code?

**Claude Code** is an AI coding agent from Anthropic. You use it from a terminal (and also from IDE extensions, desktop and web). You describe a task in plain language, and it **reads your project, edits files, runs commands and tests, and works with Git**, asking permission for actions according to your settings.

### How it differs from a chat assistant

| Chat assistant | Coding agent (Claude Code) |
|---|---|
| You copy and paste code | It reads and edits files in your project directly |
| It cannot run your code | It can run commands, tests and linters and read the results |
| One answer per question | It works in a loop: plan, edit, run, check, fix |
| You are the integrator | It does the integration work, you review |

It is an **agent** in the sense of Chapter 3: a model with tools (read file, edit file, run shell command, search, web, MCP tools) in a loop.

### Key ideas

- **Context is everything.** The agent only knows what is in its context window: the files it has read, your instructions and the conversation. Good results come from managing context well.
- **You are the engineer.** You define the goal, the standards and the review. The agent writes code, you stay responsible for it.
- **Verify, do not trust.** Tests, linters, type checks and code review are your safety net.

## 9.2 Getting started (the general flow)

1. **Install** Claude Code using the method in the official docs for your system, and sign in with your account.
2. **Open a terminal in your project folder** and start it with the `claude` command.
3. **Ask it to explore:** "Give me an overview of this codebase."
4. **Give a small task** and review the proposed changes.
5. **Approve or reject** each action based on the permission prompts.
6. **Run tests**, commit when satisfied.

### Permission modes (idea)

Claude Code asks before risky actions like editing files or running commands. Typical modes:

| Mode | Behavior |
|---|---|
| Default (ask) | Asks permission for edits and commands |
| Accept edits | Auto-accepts file edits, still asks for commands |
| Plan mode | Read-only. It explores and proposes a plan, makes no changes |
| Allow rules | You pre-approve safe commands (like running tests) |
| Skip all permissions (dangerous) | Runs without asking. Only inside an isolated sandbox or container |

> **Interview tip:** Never run an agent in "skip permissions" mode on your real machine with real credentials. Use a sandbox, and keep secrets out of reach.

## 9.3 Working well with Claude Code

### Start with a plan for non-trivial tasks

Use plan mode (or just ask for a plan first). Review the plan, correct it, then let it implement. Fixing a wrong plan is cheap. Fixing wrong code is expensive.

### The explore, plan, implement, verify, commit loop

1. **Explore:** read the relevant files, no changes yet.
2. **Plan:** write the steps and the files to change.
3. **Implement:** make the changes in small steps.
4. **Verify:** run tests, lints, type checks, and try the feature.
5. **Commit:** small, clear commits.

### Write specific prompts

```
WEAK:   Add login.
STRONG: Add JWT login to the Spring Boot service.
        - POST /auth/login takes email and password, returns an access token
          (15 min) and a refresh token (7 days).
        - Use the existing UserRepository. Passwords are BCrypt hashed.
        - Follow the style of OrderController (DTOs, validation, error format).
        - Add unit tests and one integration test.
        - Do not change the database schema without asking me first.
```

### Give it a way to check itself

The strongest tip: **give the agent a feedback loop.** Tests it can run, a linter, a type checker, a script that starts the app and checks an endpoint. An agent that can verify its own work produces much better results than one that only writes code.

### Keep context clean

- Long sessions fill up the context window and quality drops.
- Start a **fresh session** for a new task.
- Use **compacting** to summarize a long session when you need to continue.
- Point the agent to **specific files** instead of "look at everything".
- Large outputs (huge logs) waste context. Ask it to filter them.

## 9.4 GitHub and CLAUDE.md

### Git and GitHub with Claude Code

Claude Code can use Git and the GitHub command line (`gh`) if installed and authorized:

- Create a branch, stage changes and write commit messages.
- Open pull requests, with a summary of the changes.
- Read issues and PR comments, and address review feedback.
- Help with merge conflicts.
- Some setups run it in GitHub Actions to respond to issues and PRs automatically.

Good practices:

- Work on a **feature branch**, never directly on main.
- Ask for **small commits** with clear messages.
- **Review the diff yourself** before pushing.
- Do not let it force-push or rewrite shared history.
- Keep secrets out of commits (use `.gitignore` and environment variables, and consider secret scanning).

### CLAUDE.md: the project memory file

**CLAUDE.md** is a plain Markdown file in your project (and optionally in your home folder for global preferences) that Claude Code reads at the start of every session. It is where you put **instructions that should always apply**.

What to put in it:

- **What the project is** (one short paragraph).
- **How to build, run and test** (the exact commands).
- **Code style and conventions** (naming, formatting, patterns to follow).
- **Architecture notes** (folders, important modules).
- **Rules and warnings** ("Never edit generated files in /build", "Do not change database migrations already merged").
- **Workflow rules** (branch naming, commit message format, run tests before finishing).

```
# CLAUDE.md

## Project
Banking microservices demo (Spring Boot 3, Java 21, Kafka, PostgreSQL).

## Commands
- Build: ./mvnw clean package
- Run tests: ./mvnw test
- Start services: docker compose up -d

## Conventions
- Package by feature, not by layer.
- Use DTOs for all API input and output. No entities in controllers.
- Validation with Jakarta annotations. Errors use the ApiError format.
- Every new endpoint needs a unit test and an integration test.

## Rules
- Never commit secrets. Config goes in application.yml with env variables.
- Do not modify existing Flyway migrations. Add new ones.
- Run ./mvnw test before saying a task is done.
```

Tips for a good CLAUDE.md:

- **Keep it short and specific.** Every line costs context on every session.
- Write what the agent **cannot guess**, not general knowledge.
- Update it when you see the agent make the same mistake twice.
- There is usually an `init` command that drafts one by analyzing your project. Edit the result.
- Larger projects can have CLAUDE.md files in subfolders for local rules.

## 9.5 Commands and controls (the important ones)

Names below are the common ones. Type the help command inside the tool to see the current list.

| Command or key | What it does |
|---|---|
| `/help` | Lists commands |
| `/init` | Creates a starter CLAUDE.md for the project |
| `/clear` | Clears the conversation context (start fresh) |
| `/compact` | Summarizes the conversation to free context |
| `/model` | Switches the model |
| `/permissions` | Views or changes permission rules |
| `/memory` | Edit memory files such as CLAUDE.md |
| `/agents` | Create and manage subagents |
| `/mcp` | Manage MCP server connections |
| `/resume` or continue option | Return to a previous session |
| `/cost` or usage view | Check token use and cost |
| `/review` or similar | Review code changes |
| Escape key | Interrupt the agent |
| `@` file reference | Point to a file or folder in your prompt |
| `!` prefix | Run a shell command directly |
| `#` shortcut | Quickly add a note to memory (in some versions) |

### Custom slash commands

You can create your own reusable prompts as Markdown files in the project (in a commands folder). Example: a `/fix-issue` command that takes an issue number, reads the issue, finds the code, fixes it, runs tests and opens a PR. This turns a repeated workflow into one command.

### Hooks

**Hooks** are scripts that run automatically at certain moments (before or after a tool is used, when the agent finishes, and so on). They give you **guaranteed behavior**, unlike prompts, which the model may forget.

Examples: run a formatter after every file edit, block edits to protected files, run tests after changes, send a notification when a long task finishes.

> Rule of thumb: **CLAUDE.md is advice, hooks are enforcement.**

### Headless mode and automation

Claude Code can run **non-interactively** from scripts (a print mode with a prompt), so you can use it in CI pipelines, scheduled jobs, or other tools. Example uses: automated code review on pull requests, generating release notes, migrating many files in a loop.

## 9.6 Skills

A **skill** is a **folder of instructions (and optional scripts and resources)** that teaches Claude how to do a specific kind of task well. A skill has a `SKILL.md` file with a name and a description, and the body with the instructions.

How skills work:

1. Claude sees the **name and short description** of each available skill.
2. When your request matches, it **loads the full instructions** of that skill.
3. It follows them, and can use scripts or reference files in the skill folder.

This is called **progressive disclosure**: only the small description is always in context, and the full content is loaded **only when needed**. It saves context.

### When to create a skill

- You keep explaining the same procedure ("how we write release notes").
- A task needs a precise format or checklist.
- You want teammates to share the same way of working.

### A small skill example

```
---
name: release-notes
description: Write release notes from merged pull requests. Use when the
  user asks for release notes or a changelog.
---

# Release notes

1. List merged PRs since the last tag using the GitHub CLI.
2. Group them: Features, Fixes, Breaking changes, Internal.
3. Write one plain-English line per item. No PR numbers in the sentence.
4. Put breaking changes first, with a migration hint.
5. Output Markdown using the template in template.md.
```

### Skills vs CLAUDE.md vs slash commands vs subagents

| Tool | Loaded when | Best for |
|---|---|---|
| CLAUDE.md | Always, every session | Project facts and rules that always apply |
| Skill | When relevant to the task | Reusable procedures and expertise |
| Slash command | When you type it | A prompt you trigger by hand |
| Subagent | When delegated to | Isolated tasks with their own context and tools |
| Hook | On an event | Guaranteed automated actions |
| MCP server | When tools are needed | Connect to external systems |

## 9.7 Subagents

A **subagent** is a separate Claude instance with its **own context window, its own system prompt and its own set of allowed tools**. The main agent delegates a task to it, and only the **result** comes back.

### Why use subagents

- **Context isolation:** exploring 50 files for a question does not fill the main conversation. Only the summary returns.
- **Specialization:** a security reviewer, a test writer, a documentation writer, each with a focused prompt.
- **Tool restriction:** a reviewer subagent can be given **read-only** tools.
- **Parallel work:** several subagents can work on separate tasks at the same time.
- **Model choice:** use a cheaper, faster model for simple subtasks.

### A subagent definition (idea)

```
---
name: code-reviewer
description: Reviews code changes for bugs, security issues and style. Use
  after finishing a feature or before a commit.
tools: Read, Grep, Glob
---

You are a strict senior code reviewer.
Check for: correctness, error handling, security (injection, secrets,
authorization), performance traps, tests missing, naming and readability.
Report findings in order of severity, each with the file, line and a fix
suggestion. Do not edit files.
```

### Subagents vs a team of agents

- Subagents report **back to the main agent**, which stays in control. This is the simplest and most reliable pattern.
- More complex setups let several agents coordinate with each other, which adds power but also cost, conflicts and debugging effort.

### When NOT to use subagents

- Small tasks (overhead is bigger than the benefit).
- Tasks where all pieces depend closely on each other.
- When you cannot review the results of many parallel agents.

## 9.8 A full end-to-end project with Claude Code (the method)

The course builds a complete project. Whatever the project, the method is the same:

1. **Define the goal** in a short spec: users, features, tech stack, constraints.
2. **Create CLAUDE.md** with stack, commands and rules.
3. **Plan mode:** ask for architecture and a step-by-step plan. Review and adjust.
4. **Scaffold** the project (structure, config, tooling).
5. **Build feature by feature.** After each: run tests, try it, commit.
6. **Add tests** early, not at the end.
7. **Use a subagent** for review, and a skill for repeated procedures.
8. **Document:** README with setup and usage.
9. **Deploy** and add basic monitoring.
10. **Refactor and clean** before calling it done.

### Common beginner mistakes with AI coding

- Asking for the whole app in one prompt.
- Not reading the code it wrote.
- No tests, so bugs hide.
- Letting the context grow until quality drops.
- Accepting everything, including unnecessary libraries.
- Committing secrets.
- Not understanding the generated code well enough to explain it in an interview.

> **Interview tip:** You may be asked, "How do you use AI tools when coding, and how do you make sure the code is good?" Say: "I plan first, work in small steps, give the agent tests to run, review every diff, and I only keep code I can explain. I stay responsible for the result."

## 9.9 Claude Cowork and Claude Design

The course includes chapters on **Claude Cowork** and **Claude Design**. These are Anthropic products for work beyond pure coding.

- **Claude Cowork** is an agentic mode for knowledge work: you describe a task (research, document or spreadsheet creation, organizing files, working across apps), and Claude carries it out using tools, files and connected apps, with you reviewing the result.
- **Claude Design** is for creating visual work such as designs, slides and prototypes with Claude, which you can edit and share.

The product details and names are updated often, so check the official pages for what is available to you today. The concepts that matter for interviews are the same as for any agent:

- A clear goal, the right context and permissions.
- Tools and connectors for the apps involved.
- Human review of the final output.
- Control over what the agent can access and change.

## 9.10 MCP and connecting Claude with n8n

### What is MCP?

**Model Context Protocol (MCP)** is an **open standard** for connecting AI applications to external tools and data. Think of it like a **USB-C port for AI tools**: instead of building a separate custom integration for every app and every tool, a tool provider builds **one MCP server**, and any MCP-capable AI app can use it.

### Parts of MCP

| Part | Role | Example |
|---|---|---|
| **Host / client** | The AI application that connects to servers | Claude Code, a chat app, an IDE |
| **Server** | A program that exposes capabilities | A GitHub server, a database server, an n8n server |
| **Tools** | Actions the model can call | `create_issue`, `run_query` |
| **Resources** | Data the model can read | Files, records, documents |
| **Prompts** | Reusable prompt templates the server offers | "Summarize this ticket" |

### Transports (how they talk)

- **Local (stdio):** the client starts the server as a local process on your machine.
- **Remote (HTTP-based):** the server runs somewhere else and the client connects over the network, usually with authentication such as OAuth.

### Adding an MCP server to Claude Code (idea)

Claude Code has a command to add servers (and a `/mcp` command to manage them). You provide a name and either a command to run (local) or a URL (remote). After that, the server's tools appear for the agent to use, subject to your permissions.

### MCP and n8n together

There are two directions:

1. **n8n as an MCP server:** you expose n8n workflows as tools. Claude (or another client) can then say "run the invoice workflow" or "add this lead" through MCP. In n8n, this uses an MCP Server Trigger node that exposes selected tools.
2. **n8n as an MCP client:** an n8n AI Agent uses an MCP Client tool node to call tools from outside MCP servers.

Why this combination is powerful: **Claude Code or Claude handles reasoning and coding, while n8n handles reliable, scheduled, integrated workflows.** For example, you can ask Claude to build or adjust an automation, and the automation exposes simple tools back to Claude.

### MCP security (very important)

- **Only connect servers you trust.** An MCP server can run code or access your data.
- **Prompt injection through tool results:** a tool might return text that tries to instruct the model. Treat tool output as untrusted.
- **Least privilege:** give servers read-only or narrow access where possible.
- **Review permissions** before approving tool calls, especially for write actions.
- **Protect tokens and secrets.** Use scoped tokens and rotate them.
- **Audit and log** tool use in production systems.

### MCP vs a normal API or function calling

| | Function calling | REST API | MCP |
|---|---|---|---|
| What it is | A model feature to request a function call | A service interface for programs | A standard way for AI apps to discover and use tools and data |
| Discovery | You define each function in your prompt or code | Read docs, write client code | The client asks the server what tools it offers |
| Reuse across AI apps | You rewrite for each app | Needs custom glue for each | One server works with any MCP client |

MCP does not replace APIs. An MCP server **usually wraps** an API in a form that models can use well.

## 9.11 Interview questions for Chapter 9

**Q1. What is Claude Code and how does it differ from a chat assistant?**
It is an agent that works inside your project: it reads and edits files, runs commands and tests, and uses Git, in a loop, with permission controls. A chat assistant only gives text that you must copy and run yourself.

**Q2. How do you get good results from an AI coding agent?**
Plan before coding, give specific prompts with constraints, work in small steps, give the agent tests and tools to verify, keep context clean, review every diff, and commit often.

**Q3. What is CLAUDE.md and what goes in it?**
A Markdown file read at the start of every session that holds always-applicable project instructions: how to build and test, conventions, architecture notes and rules. I keep it short and specific, and update it when the agent repeats a mistake.

**Q4. CLAUDE.md vs skills vs hooks?**
CLAUDE.md is always-loaded advice. A skill is a procedure loaded only when relevant. A hook is a script that runs automatically on an event, so it is enforced rather than suggested.

**Q5. What are subagents and when would you use them?**
Separate agent instances with their own context, prompt and tools. I use them to isolate large exploration, to specialize (reviewer, test writer), to restrict tools, and to run work in parallel. I avoid them for small, tightly coupled tasks.

**Q6. What is MCP?**
An open standard for connecting AI apps to external tools and data. A provider builds one MCP server and any MCP client can discover and call its tools. It reduces custom integration work.

**Q7. What are the security risks of MCP?**
Untrusted servers running code or reading data, prompt injection through tool results, over-broad permissions, and leaked tokens. I mitigate with trusted servers only, least privilege, approval for write actions, scoped tokens, and logging.

**Q8. How would you combine n8n and Claude through MCP?**
Expose n8n workflows as MCP tools so Claude can trigger reliable automations, or let an n8n agent call external MCP servers. Claude handles reasoning and building, n8n handles scheduled, integrated, auditable workflows.

**Q9. How do you make sure AI-written code is safe to merge?**
Tests and CI, linting and type checks, security scanning, human code review of the full diff, small pull requests, and no secrets in code. I only merge code I can explain.

**Q10. What are the risks of running an agent with all permissions?**
It can delete files, leak secrets, run harmful commands, or push bad code without review. I use a sandbox or container, least-privilege credentials, allow-lists for commands, and approval for risky actions.

**Q11. How do you manage the context window in a long coding session?**
Clear between tasks, compact when needed, reference specific files, ask for filtered output, use subagents for exploration, and keep CLAUDE.md lean.

**Q12. What would you not delegate to an AI coding agent?**
Final architectural decisions, security-critical design without expert review, handling of production secrets, and anything I could not verify or explain.
