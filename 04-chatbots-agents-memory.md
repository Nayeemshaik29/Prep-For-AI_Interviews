# Chapter 4: Chatbots, AI Agent vs Chain Nodes, Memory and Tools

> **Video chapters covered:** Build Your First Chatbot, AI Agent vs Chain Nodes (Theory and Practical Build). **Interview weight:** high. This is where "agent vs chain" decisions are tested.

## 4.1 Building a first chatbot in n8n

A basic AI chatbot in n8n has just four parts:

1. **Chat Trigger:** receives the user's message (and gives a chat window for testing).
2. **AI node:** an AI Agent or a Basic LLM Chain.
3. **Chat Model:** the LLM connected to that AI node (you choose the provider and model and attach credentials).
4. **Memory:** so the bot remembers the earlier messages in the same chat.

### What each part does

| Part | Role | Common mistake |
|---|---|---|
| Chat Trigger | Starts the flow and passes `chatInput` and a `sessionId` | Forgetting that each user needs their own session ID |
| System message | Sets the personality and rules | Leaving it empty, so the bot has no boundaries |
| Chat Model | Generates the text | Using an expensive model for a simple task |
| Memory | Keeps recent messages | Using one shared memory for all users |

### Session ID and memory

The model has no memory by itself. A "memory" node stores past messages under a **session ID** and adds them to each new call. If two users share a session ID, they see each other's conversation. This is a real privacy bug.

Types of memory you should know:

| Memory type | How it works | Good for | Weakness |
|---|---|---|---|
| Buffer / window | Keeps the last N messages | Short chats | Forgets older details |
| Summary memory | Keeps a running summary | Long chats | Summary can lose detail |
| Database-backed (Postgres, Redis) | Stores messages outside the workflow | Production, restarts, many users | More setup |
| Vector memory | Stores facts as embeddings, retrieves relevant ones | Long-term personal facts | More complex, can retrieve wrong facts |

The simple in-workflow memory is often lost on restart and does not scale. For production use a database.

### Good chatbot system prompt (example)

```
You are "Ria", a support assistant for BrightHome Electricals.
Goals: answer questions about orders, returns and product basics.
Rules:
- Use only the information given in the tools or the knowledge base.
- If you do not know, say you do not know and offer to connect a human.
- Never ask for card numbers or passwords.
- Keep answers under 80 words unless the user asks for detail.
- Reply in the same language as the user.
```

## 4.2 AI Agent node vs Basic LLM Chain

This is the main theory topic of this part of the course.

### Basic LLM Chain

- One input, one model call, one output.
- **No tools**, no loop. The path is fixed.
- You can add a prompt template and an output parser.
- Fast, cheap, predictable, easy to test.

### AI Agent

- The model can **choose tools** and loop: think, act, observe, repeat.
- You attach tools (HTTP request, Google Sheets, a calculator, another workflow, a vector store, and so on).
- More flexible, but slower, costlier and less predictable.

### Comparison table

| Question | Basic LLM Chain | AI Agent |
|---|---|---|
| Who decides the steps? | You | The model |
| Can it use tools? | No | Yes |
| Number of model calls | 1 | 1 or many |
| Speed | Fast | Slower |
| Cost | Low | Higher and variable |
| Predictability | High | Lower |
| Debugging | Easy | Harder, read each step |
| Best for | Summarize, classify, extract, rewrite | Answering with live data, multi-step tasks |

### How to choose (a simple decision guide)

1. Can you write the steps as a fixed list? **Use a chain or a normal workflow.**
2. Does the answer need live data from a system the model must pick? **Use an agent with tools.**
3. Do the steps depend on what earlier steps returned in ways you cannot predict? **Use an agent.**
4. Is the task high-risk, regulated or must be audited step by step? **Prefer a fixed workflow with an LLM only for small steps.**

> **Interview tip:** The strongest answer is "chain first, agent only when needed". Many real systems are **a workflow with an agent inside one step**, not an agent running everything.

### Example: support email assistant

- **Chain version:** Gmail trigger, then an LLM chain that classifies the email (billing, technical, other), then a Switch node, then a fixed reply template. Cheap, predictable.
- **Agent version:** one agent with tools: `lookup_order`, `check_refund_policy`, `create_ticket`. It decides which to call. More helpful, but needs limits and logging.
- **Hybrid (often best):** the chain classifies first. Only "order status" emails go to the agent. Others use templates.

## 4.3 Tools for agents

A **tool** is a function the agent can call. In n8n you attach tool nodes to the agent. Examples: HTTP Request tool, Google Sheets tool, Gmail tool, Calculator, Code tool, Call n8n Workflow tool, Vector Store tool, Wikipedia or web search tool.

### Writing good tool descriptions

The model decides what to call **only from the tool name and description**. Bad descriptions are the number one reason agents choose wrong.

```
BAD:   name: sheet1       description: gets data
GOOD:  name: lookup_order
       description: Find one order by order_id. Returns status, items,
       delivery date. Use when the customer asks about an existing order.
       Input: order_id (string, like "ORD-10432").
```

Tips:

- Use clear verbs: `lookup_order`, `create_ticket`, `send_email`.
- Say **when to use** it and **when not to**.
- Describe each input and its format.
- Return **small, clean results** (only the fields needed), not huge JSON.
- Return **helpful error text** ("Order not found. Ask the user to confirm the order ID.").
- Give **read-only** tools freely. Be careful with **write** tools (send, delete, pay).

### Tool safety

- **Least privilege:** give each tool only the access it needs (a read-only database user, for example).
- **Confirm before acting:** for emails, payments, deletes, ask a human to approve.
- **Validate inputs** inside the tool. Never trust the model's arguments blindly (think SQL injection).
- **Limit loops:** set a maximum number of iterations.
- **Log** every tool call with inputs and outputs.

## 4.4 Prompting an agent

An agent's system prompt should say:

1. **Who it is** and who it serves.
2. **What tools exist** and **when to use each**.
3. **How to think:** "Check the order first, then the policy, then answer."
4. **What to do when unsure:** ask a clarifying question or hand off.
5. **Output format** for the final answer.
6. **Hard rules:** never do X without approval.

```
You are an order support agent.
Tools: lookup_order, check_refund_policy, create_ticket.
Process:
1. If the user mentions an order, call lookup_order first.
2. If they ask about returns or refunds, call check_refund_policy.
3. Only call create_ticket if you cannot solve the issue.
Rules:
- Never promise a refund. Say "I will raise a request for you".
- If a tool fails twice, apologize and create a ticket.
- Final answer: max 3 short sentences.
```

## 4.5 Structured output and output parsers

When the next node needs data, not chat text, ask for structured output.

- An **output parser** tells the model the exact schema and checks the response.
- The **auto-fix** option can ask the model to repair a bad format once.
- Even so, add an IF node or code check, and have a fallback path.

```
Schema for the next node:
{
  "intent": "refund | order_status | other",
  "order_id": "string or null",
  "needs_human": true | false
}
```

## 4.6 Testing and debugging an agent

- Open the **execution log** and read the agent's steps: which tool it chose, the input it sent, the output it got, and what it concluded.
- Use a **test set** of 20 or more realistic messages, including tricky ones: missing order ID, angry tone, two questions in one, wrong language, prompt injection attempts.
- Change **one thing at a time** (prompt, model, tool description) and re-run the test set.
- Watch **token use and cost per run**.

### Common agent bugs

| Symptom | Likely cause | Fix |
|---|---|---|
| Calls the wrong tool | Vague descriptions | Rewrite descriptions with "use when" |
| Calls the same tool again and again | Tool result unclear | Return clear success or error text, set max iterations |
| Makes up an order status | Did not call the tool | Tell it to always call the tool before answering |
| Ignores memory | Wrong or new session ID each time | Pass a stable session ID |
| Very slow | Too many steps or a large model | Smaller model, fewer tools, cache |
| Leaks other users' data | Shared memory or broad tool access | Separate sessions, scope queries by user |

## 4.7 Interview questions for Chapter 4

**Q1. What is the difference between an AI Agent node and a Basic LLM Chain?**
A chain is one fixed model call with no tools. An agent can choose tools and loop until the task is done. Chains are faster, cheaper and predictable. Agents are flexible but slower, costlier and harder to debug.

**Q2. When would you choose a chain over an agent?**
When the steps are known in advance, such as summarizing, classifying, extracting or rewriting. I only use an agent when the model must decide which data or action it needs.

**Q3. How does memory work in a chatbot?**
The model has no built-in memory. The app stores earlier messages under a session ID and sends them with each new request. For long chats I summarize or retrieve only relevant parts.

**Q4. What is a session ID and why does it matter?**
It identifies one conversation. If two users share an ID, their histories mix, which is a privacy bug. I use a unique stable ID per user and conversation.

**Q5. How do you make an agent choose the right tool?**
By writing clear tool names and descriptions that say what it does, when to use it, and what inputs it needs. I keep the number of tools small, and I test with realistic messages.

**Q6. How do you stop an agent from looping forever or costing too much?**
Set a maximum iteration count, give clear tool errors, use a smaller model for easy steps, log token usage, and add a timeout.

**Q7. How do you make an agent safe to connect to real systems?**
Least-privilege access, read-only tools by default, validation of tool inputs, human approval for risky actions, logging and alerts, and per-user scoping of data.

**Q8. How would you design a support bot that must never invent order details?**
I would force a tool call (`lookup_order`) before any order answer, instruct the model to use only the tool result, return "not found" cleanly, and add a check that the final answer matches the tool output. For anything uncertain it hands off to a human.

**Q9. What is the hybrid pattern?**
A normal workflow handles the predictable parts, and an agent is used only inside the step that really needs flexible decisions. It gives most of the benefit with less risk and cost.

**Q10. How do you test an agent?**
With a fixed test set that has normal, edge and adversarial cases. I compare tool choices and final answers after every change, and track success rate, latency and cost.
