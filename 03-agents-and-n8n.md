# Chapter 3: Agentic AI and n8n Fundamentals

> **Video chapters covered:** Agentic Concepts and n8n Settings, Self-Host n8n, n8n Triggers, What Happens After the Trigger, How Data Flows Between n8n Nodes. **Interview weight:** very high for AI Engineer and Forward Deployed roles.

## 3.1 What is an AI agent?

A simple definition for interviews:

> An AI agent is a system where an LLM **decides what to do next**, uses **tools** to act, looks at the **results**, and repeats until a goal is reached.

Compare these three:

| | Chatbot | Workflow (automation) | Agent |
|---|---|---|---|
| Who decides the steps? | The user, one message at a time | The developer, fixed in advance | The model, at run time |
| Uses tools? | Usually not | Yes, in fixed order | Yes, chosen by the model |
| Predictable? | Medium | Very | Less |
| Best for | Q and A | Repeatable processes | Open-ended tasks |

> **Key idea:** do not use an agent when a workflow will do. A fixed workflow is cheaper, faster and easier to debug. Use an agent only when the path **cannot be known in advance**.

### The agent loop

1. **Goal:** receive the task.
2. **Think (plan):** decide the next step.
3. **Act:** call a tool (search, database, API, email).
4. **Observe:** read the tool result.
5. **Decide:** is the goal done? If not, go back to step 2.
6. **Answer:** produce the final result.

This pattern is often called **ReAct** (Reason and Act).

### Parts of an agent

| Part | Meaning |
|---|---|
| Model (brain) | The LLM that reasons and chooses actions |
| System prompt | Role, rules, and how to use tools |
| Tools | Functions the agent can call (search, calendar, DB, HTTP) |
| Memory | What it remembers (short-term chat, long-term facts) |
| Knowledge | Retrieved documents (RAG) |
| Guardrails | Limits and checks on inputs, outputs and actions |
| Orchestrator | The code or platform that runs the loop |

### Workflow patterns (from simple to complex)

- **Prompt chaining:** step A output feeds step B. Fixed order.
- **Routing:** classify the input, then send it to a different path.
- **Parallelization:** run several independent steps at the same time, then combine.
- **Orchestrator and workers:** one model splits a task and others do the parts.
- **Evaluator and optimizer:** one model writes, another reviews and asks for fixes.
- **Autonomous agent:** the model loops by itself with tools.

Start at the top of this list. Move down only when you need to.

### Single agent vs multi-agent

- **Single agent with many tools** is simpler and works for most cases.
- **Multi-agent** (several specialized agents) can help when tasks are clearly different, but adds cost, latency and debugging pain.
- A good answer in an interview: "I start with one agent or a workflow. I add more agents only if one agent's prompt becomes too long or confused."

### Why agents fail

- Too many tools, so the model picks the wrong one.
- Vague tool descriptions.
- Infinite loops (no step limit).
- Wrong or missing context.
- Tool errors that the agent does not understand.
- No way to say "I need help".

**Fixes:** clear tool names and descriptions, a maximum number of steps, good error messages from tools, small tool sets, logging every step, and human approval for risky actions.

## 3.2 What is n8n?

**n8n** is a workflow automation tool. You build workflows visually by connecting **nodes** on a canvas. It has built-in integrations (Gmail, Google Sheets, Slack, databases, WhatsApp and many more), an HTTP Request node for any API, and AI nodes for LLMs, agents, memory and vector stores.

Why people use it in AI projects:

- Quick to build and easy to show a client.
- Many ready integrations.
- You can self-host it, so data stays under your control.
- You can add code (JavaScript or Python) when the visual nodes are not enough.

### Key vocabulary

| Term | Meaning |
|---|---|
| Workflow | A set of connected nodes that does a job |
| Node | One step (trigger, action, logic, AI) |
| Trigger | The node that starts the workflow |
| Connection | The line that passes data from one node to the next |
| Item | One unit of data. A node can pass many items |
| Execution | One run of a workflow |
| Credentials | Saved logins and API keys, stored encrypted |
| Expression | A small piece of code inside a field, like `{{ $json.email }}` |
| Active / Inactive | Only active workflows run on production triggers |

## 3.3 Triggers: how a workflow starts

Every workflow needs a trigger. Know these types.

| Trigger | When it starts | Example use |
|---|---|---|
| Manual | You click "Execute workflow" | Testing |
| Schedule | On a time rule or cron | Daily report at 9 AM |
| Webhook | When another system sends an HTTP request | Website form, payment event |
| App trigger | When something happens in an app | New Gmail email, new row in Sheets |
| Chat trigger | When a user sends a chat message | AI chatbot |
| Form trigger | When a hosted n8n form is submitted | Lead capture |
| Error trigger | When another workflow fails | Send an alert |
| Execute Workflow trigger | When called from another workflow | Reusable sub-workflows |

### Webhook details (very common in interviews)

- A **webhook** is a URL. When someone sends a request to it, the workflow runs.
- n8n gives two URLs: a **test URL** (works while you are testing in the editor) and a **production URL** (works only when the workflow is **active**). Mixing these up is a very common beginner mistake.
- You choose the HTTP method (GET, POST, etc.), and can protect it with authentication (a header, basic auth).
- You decide how the workflow responds: immediately, after the last node, or using a "Respond to Webhook" node. This matters when the caller waits for an answer.
- For a webhook to work from outside, your n8n must be reachable from the internet over HTTPS. Locally this is done with a tunnel. In production, a proper domain and certificate.

### Polling vs push

- **Polling triggers** (like Gmail trigger) check every X minutes for new items. Simple, but there is a delay.
- **Webhook (push) triggers** run instantly when an event is sent. Faster, but the sender must be able to reach your URL.

## 3.4 What happens after the trigger

After the trigger, data moves from node to node along the connections. Common node groups:

| Group | Examples | Purpose |
|---|---|---|
| Edit data | Edit Fields (Set), Rename Keys, Remove Duplicates, Aggregate | Clean and shape data |
| Flow control | IF, Switch, Merge, Loop Over Items, Wait, Stop and Error | Branching, joining, repeating |
| Code | Code node (JavaScript or Python) | Custom logic |
| Network | HTTP Request, Webhook | Talk to any API |
| Apps | Gmail, Sheets, Slack, Notion, Postgres | Read and write in apps |
| AI | AI Agent, Basic LLM Chain, Chat Model, Memory, Tools, Vector Store | LLM features |

### Flow control in detail

- **IF:** two branches, true and false.
- **Switch:** many branches (like a multi-way if).
- **Merge:** joins two branches. You pick how: append, combine by position, or combine by matching a field (like a SQL join).
- **Loop Over Items:** processes items in batches. Needed when an API has rate limits.
- **Wait:** pauses the workflow (for a time, or until a webhook arrives). Useful for approvals.
- **Stop and Error:** ends a run with a clear error message.

## 3.5 How data flows between nodes

This is the most important n8n concept, and the most common source of bugs.

### Items and JSON

Data in n8n is a **list of items**. Each item is a JSON object. Most nodes run **once per item**.

```
// Output of the Gmail Trigger (2 items)
[
  { "json": { "from": "ravi@example.com", "subject": "Refund", "snippet": "I want my money back" } },
  { "json": { "from": "anu@example.com",  "subject": "Invoice", "snippet": "Attached is the PDF" } }
]
```

If the next node is an AI node, it runs **twice**, once per email. This is called the "run once for each item" behavior. If you wanted a single summary of both, you would first add an **Aggregate** node to join them into one item.

### Expressions

Anywhere you see a field, you can switch to **Expression** mode and write code between double curly braces.

```
{{ $json.from }}                      // field from the previous node
{{ $json.subject.toUpperCase() }}     // JavaScript works inside
{{ $('Webhook').item.json.body.name }} // field from a specific earlier node
{{ $now.toFormat('yyyy-MM-dd') }}     // current date
{{ $input.all().length }}             // how many items came in
```

Key variables:

- `$json` is the data of the current item from the **previous** node.
- `$('Node Name')` reads data from **any earlier** node by its name.
- `$input` gives access to all input items.
- `$now`, `$today` give date and time helpers.
- `$env` reads environment variables (if allowed on your instance).

### Pairing: why `.item` matters

When items are processed one by one, n8n keeps track of which output item came from which input item. When you reference an earlier node, `.item` follows that link. Using `.first()` or `.all()` instead ignores the link and may give the wrong item. If your workflow gives mixed-up data when there are many items, this is the first thing to check.

### Pinning and testing data

- **Execute step** runs one node and shows input and output.
- **Pin data** freezes a node's output so you can build the next steps without calling the API again. This saves API cost and time.
- The editor shows input and output data for each node. Always read it. Do not guess.

### The Code node

Use it when no node does what you need. Modes: run once for all items, or once for each item. It must return items in the right shape.

```javascript
// Code node: Run Once for All Items
const out = [];
for (const item of $input.all()) {
  const text = item.json.snippet || "";
  out.push({
    json: {
      from: item.json.from,
      wordCount: text.split(/\s+/).filter(Boolean).length,
      isUrgent: /urgent|asap|immediately/i.test(text),
    },
  });
}
return out;
```

> Rule: use normal nodes first. Use Code only when needed. Code nodes are harder for non-developers to maintain.

### Error handling basics

- Each node can be set to **continue on error** or to use an **error output** branch.
- Set a workflow-level **Error Workflow** that runs the Error Trigger. Send yourself a message with the workflow name, the failed node and the error text.
- Use **retry on fail** for network calls, with a delay.
- Validate data early with an IF node, so bad input fails clearly and does not reach the LLM.

## 3.6 n8n settings and good habits

- **Name every node clearly** ("Classify email", not "OpenAI1"). Expressions refer to node names.
- **Use sticky notes** to explain the workflow to your future self and to clients.
- **Use credentials**, never paste API keys into nodes or code.
- **Use sub-workflows** for logic you repeat, so you fix it in one place.
- **Version and export:** workflows can be exported as JSON. Keep them in Git.
- **Execution history:** n8n stores past runs so you can debug. For production, set a limit on how long you keep them, so the database does not grow forever.
- **Timezone:** set the instance timezone correctly or schedules will fire at the wrong hour.

## 3.7 Self-hosting n8n

The video has a chapter on self-hosting. In interviews, be ready to explain **why** and **what you need**.

### Why self-host instead of using the cloud version?

| Reason | Explanation |
|---|---|
| Data control | Data stays on your server, important for privacy rules |
| Cost at scale | No per-execution pricing from a hosted plan, you pay for the server |
| Customization | Install extra packages, control the environment |
| Integration | Run next to your own databases on a private network |

**Trade-offs:** you are now responsible for updates, backups, security, monitoring and uptime.

### What a production setup needs

1. **A server:** a small cloud VM is enough to start.
2. **Docker and Docker Compose:** the common way to run n8n.
3. **A real database:** PostgreSQL instead of the default SQLite for anything serious.
4. **A domain and HTTPS:** through a reverse proxy such as Nginx, Caddy or Traefik. Webhooks need a public HTTPS URL.
5. **Persistent storage:** a volume, so data survives restarts.
6. **Environment variables:** such as the webhook URL, timezone, and the **encryption key**.
7. **Backups:** of the database and the encryption key.
8. **Monitoring and updates.**

### A simplified Docker Compose idea

```yaml
services:
  postgres:
    image: postgres:16
    environment:
      POSTGRES_USER: n8n
      POSTGRES_PASSWORD: change_me
      POSTGRES_DB: n8n
    volumes:
      - pg_data:/var/lib/postgresql/data

  n8n:
    image: docker.n8n.io/n8nio/n8n
    ports:
      - "5678:5678"
    environment:
      DB_TYPE: postgresdb
      DB_POSTGRESDB_HOST: postgres
      DB_POSTGRESDB_DATABASE: n8n
      DB_POSTGRESDB_USER: n8n
      DB_POSTGRESDB_PASSWORD: change_me
      N8N_ENCRYPTION_KEY: a-long-random-secret
      WEBHOOK_URL: https://n8n.yourdomain.com/
      GENERIC_TIMEZONE: Asia/Kolkata
    volumes:
      - n8n_data:/home/node/.n8n
    depends_on:
      - postgres

volumes:
  pg_data:
  n8n_data:
```

This is a teaching sketch. Always check the current official n8n docs for exact variable names and recommended settings.

### Important self-hosting points

- **`N8N_ENCRYPTION_KEY`:** n8n uses it to encrypt saved credentials. If you lose it, you lose access to every saved credential. Back it up safely, and keep it the same when you move servers.
- **`WEBHOOK_URL`:** tells n8n its public address, so webhook URLs show correctly behind a proxy.
- **Never expose n8n without authentication and HTTPS.**
- **Scaling:** for heavy load, n8n has a **queue mode** where a main instance puts jobs in Redis and separate worker processes run them.
- **Updates:** pin image versions, read release notes, test updates before production, and keep a backup.

## 3.8 Interview questions for Chapter 3

**Q1. What is an AI agent and how is it different from a workflow?**
A workflow has fixed steps decided by the developer. An agent lets the model decide the next step at run time, using tools and looking at results in a loop. I use workflows when the path is known and agents when it is not.

**Q2. Explain the ReAct pattern.**
The model alternates between reasoning about what to do and acting with a tool, then reads the result and reasons again. It continues until it can give the final answer.

**Q3. What can make an agent unreliable and how do you fix it?**
Too many or unclear tools, no step limit, bad tool errors, missing context and no oversight. I fix this with a small set of well-described tools, a maximum step count, clear error messages, logging of every step, and human approval for risky actions.

**Q4. What is a webhook, and what is the difference between test and production URLs in n8n?**
A webhook is a URL that starts a workflow when it receives a request. The test URL works only while I am listening in the editor. The production URL works only when the workflow is active.

**Q5. How does data move between nodes in n8n?**
As a list of items, where each item is a JSON object. Most nodes run once per item. I refer to values with expressions, like `$json.field` for the previous node, or `$('Node').item.json.field` for an earlier node.

**Q6. A workflow processed 50 items but only sent one email. What do you check?**
Whether a node like Aggregate or a setting like "execute once" is collapsing the items, and whether the email node receives all 50 items. I check the input and output data on each node.

**Q7. How do you handle errors in n8n?**
Validate input early, set retries for network calls, use the error output or continue-on-error where needed, and attach an error workflow that sends an alert with the workflow name, node and message.

**Q8. Why self-host n8n and what must you set up?**
For data control and cost at scale. I need a server, Docker, PostgreSQL, a domain with HTTPS, persistent volumes, a stable encryption key, backups, and a plan for updates and monitoring.

**Q9. What happens if you lose the n8n encryption key?**
The saved credentials cannot be decrypted, so I would need to re-enter every credential. This is why the key must be backed up and kept identical when migrating.

**Q10. When would you use the Code node?**
When normal nodes cannot do the job, like complex data reshaping or custom logic. I prefer normal nodes for readability, and keep code small and commented.

**Q11. How would you handle API rate limits in a workflow?**
Use Loop Over Items with a batch size, add a Wait node between batches, retry on failure with backoff, and cache results when possible.

**Q12. How would you scale n8n for heavy traffic?**
Use PostgreSQL, run in queue mode with Redis and multiple workers, put a load balancer or reverse proxy in front, limit execution history, and monitor memory and queue length.
