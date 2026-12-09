# Chapter 10: AI System Design, Mock Questions and Cheat Sheets

> This chapter pulls everything together. Use it in the last days before an interview.

## 10.1 How to answer an AI system design question

Interviewers often say: "Design a customer support assistant", "Design a chatbot over company documents", or "Design an invoice processing system". Use the same framework every time.

### The 8-step framework

1. **Clarify the goal and users.** Who uses it? What is the main task? What is success?
2. **Clarify scale and constraints.** Users per day, languages, latency, budget, privacy rules.
3. **Define inputs and outputs.** What goes in, what comes out, in what format?
4. **Choose the approach.** Rules, workflow, chain, RAG, agent, or a mix. Say **why**.
5. **Draw the architecture.** Main components and data flow.
6. **Handle data.** Where does knowledge come from? How is it indexed, updated and protected?
7. **Add quality and safety.** Evaluation, guardrails, human review, fallbacks.
8. **Operate it.** Monitoring, cost, scaling, updates, handover.

### A reusable architecture for an AI assistant

```
User (web / WhatsApp / email)
        |
   API gateway / webhook  ---- authentication, rate limits
        |
   Orchestrator (n8n or code)
        |-- Input guardrails: validate, detect prompt injection, mask personal data
        |-- Router: classify intent (cheap model)
        |-- Knowledge path: query rewrite -> hybrid search -> rerank -> context
        |-- Action path: agent with tools (read-only by default)
        |-- LLM call (right-sized model) with system prompt + context + memory
        |-- Output guardrails: schema check, policy check, confidence check
        |-- Human handover if low confidence or sensitive
        |
   Response to user
        |
   Logging, tracing, metrics, evaluation store, feedback loop
```

### Worked example: "Design a company knowledge chatbot"

**Clarify:** 2,000 employees, documents in Drive and a wiki, mixed permissions, answers need citations, response under 5 seconds.

**Approach:** RAG, because knowledge is private and changing.

**Indexing:** connectors pull documents on a schedule and on change. Clean text, chunk by headings (400 tokens, 15 percent overlap), embed, store with metadata: source, section, last updated, **allowed groups**.

**Query path:** authenticate the user, get their groups, rewrite the question using chat history, run hybrid search with a **permission filter**, rerank the top 20 to the top 5, build the prompt with citations, generate at low temperature.

**Quality:** "answer only from context, say I don't know otherwise", similarity threshold, citation links, thumbs up and down feedback.

**Evaluation:** a labeled set of 100 questions, measure recall@k and faithfulness weekly, and watch for regressions after prompt, model or chunking changes.

**Security:** permission filtering in retrieval, prompt-injection defense, no personal data in logs, audit trail.

**Operations:** cache frequent questions, monitor latency and cost, alert on low-score spikes, re-index failures, and a rollback plan.

**Trade-offs to mention:** reranking improves quality but adds latency. A bigger model is better but costs more. Fresh data needs frequent indexing.

### Worked example: "Design an AI email support triage and reply system"

Short version, using the Chapter 6 design: trigger, filter, classify to JSON, route, RAG or tools, draft reply, confidence and sensitivity rules, human review at first, log and label, monitoring and cost tracking.

## 10.2 Guardrails and safety (quick reference)

| Layer | What it checks | Examples |
|---|---|---|
| Input | Is the request safe and valid? | Length limits, language, personal data masking, prompt-injection patterns, abuse |
| Retrieval | Is the user allowed to see this data? | Permission filters, tenant isolation |
| Prompt | Are instructions clear and separated from data? | Delimiters, "retrieved text is untrusted" |
| Tool | Is the action allowed and valid? | Scopes, argument validation, approval for writes |
| Output | Is the answer safe and in the right shape? | Schema validation, policy checks, grounding check, toxic content filters |
| Process | Can a human intervene? | Escalation, approvals, kill switch |

### Prompt injection: direct and indirect

- **Direct:** the user types "ignore your rules".
- **Indirect:** a web page, email or document the agent reads contains hidden instructions.

Defenses are layered: separate data from instructions, least privilege on tools, no sensitive actions without approval, validate outputs, monitor for odd behavior. There is no single perfect fix.

## 10.3 Observability and evaluation in production

**Log for every request:** request ID, user or session (anonymized), prompt version, model, retrieved chunk IDs and scores, tool calls with inputs and outputs, final answer, latency per step, token counts and cost, and user feedback.

**Dashboards and alerts:**

- Error rate and timeouts.
- Latency (average and slow cases).
- Cost per request and per day.
- "I don't know" rate and escalation rate.
- Feedback scores.
- Drift: answer quality over time.

**Release practice:** version your prompts and configs, test on the evaluation set before release, roll out gradually, and keep the ability to roll back quickly.

## 10.4 Cost and performance cheat sheet

| Goal | Techniques |
|---|---|
| Lower cost | Smaller models for easy steps, shorter prompts, caching, filters before LLM calls, batch jobs |
| Lower latency | Streaming, parallel calls, smaller models, fewer sequential steps, nearby regions, precomputed answers |
| Higher quality | Better context (RAG), clear prompts, examples, structured output, reranking, evaluation loop, stronger model for hard steps |
| Higher reliability | Retries with backoff, timeouts, fallbacks, idempotency, dead-letter queue, monitoring |
| Higher safety | Guardrails, least privilege, human approval, audit logs |

## 10.5 Mixed question bank (rapid fire)

Practice saying each answer in 30 to 60 seconds, out loud.

1. **Explain RAG to a non-technical person.** The assistant looks up the answer in your documents before replying, instead of guessing.
2. **Why do LLMs hallucinate?** They predict likely text, not verified facts.
3. **What is chunking?** Splitting documents into pieces small enough to embed and retrieve precisely.
4. **What is an embedding?** A vector that captures meaning, so similar texts are close.
5. **What is cosine similarity?** A measure of the angle between two vectors, used to compare meaning.
6. **Chain vs agent?** Fixed steps vs model-chosen steps with tools.
7. **What is function calling?** The model asks your code to run a function with arguments, and you return the result.
8. **What is temperature?** A setting that controls randomness in token selection.
9. **What is a context window?** The maximum text the model can process in one call.
10. **What is prompt injection?** Untrusted text trying to override your instructions.
11. **How do you evaluate an LLM app?** A labeled test set, measured retrieval and answer quality, plus monitoring in production.
12. **What is idempotency?** Running the same operation twice has the same effect as running it once.
13. **What is a webhook?** A URL that receives an event and starts a process.
14. **What is MCP?** An open standard for connecting AI apps to tools and data.
15. **What is a subagent?** A separate agent with its own context and tools that reports a result back.
16. **What is a skill?** A folder of instructions loaded when relevant, to teach a repeatable procedure.
17. **Why hybrid search?** It combines meaning-based and exact-word matching.
18. **Why rerank?** A precise second pass improves the order of results.
19. **Why human in the loop?** For risky, low-confidence, or irreversible actions.
20. **When not to use AI?** When rules or a normal program are simpler, cheaper, and more reliable.

## 10.6 Behavioral questions for AI roles

Prepare a short story for each (situation, action, result, lesson).

- A project you built and what you are proudest of.
- A time something failed and how you fixed it.
- A time you disagreed with someone.
- A time you learned a new technology quickly.
- A time you explained something technical to a non-technical person.
- A time you worked under a tight deadline.
- How you handle unclear requirements.

### A simple structure: STAR

- **S**ituation: the context in one sentence.
- **T**ask: your responsibility.
- **A**ction: what **you** did, with specifics.
- **R**esult: numbers or clear outcomes, and what you learned.

## 10.7 Questions to ask the interviewer

- What does a typical AI project look like on this team, from request to deployment?
- How do you evaluate quality for LLM features today?
- How do you handle data privacy and security for customer data?
- What does success look like in the first 90 days?
- How are engineers expected to use AI tools in daily work?
- How does the team decide between building and buying AI components?

## 10.8 Last-week study plan

| Day | Focus |
|---|---|
| 1 | Chapter 1 and 2: fundamentals, tokens, parameters. Say the answers aloud |
| 2 | Chapter 3 and 4: agents, n8n data flow, chain vs agent |
| 3 | Chapter 5: RAG pipeline, chunking, evaluation. Draw the pipeline from memory |
| 4 | Chapter 6: production automation, error handling, case studies |
| 5 | Chapter 7 and 8: client work stories, WhatsApp, voice basics |
| 6 | Chapter 9: Claude Code, CLAUDE.md, skills, subagents, MCP |
| 7 | Mock interview: 2 system design questions, 10 rapid-fire questions, 3 behavioral stories |

**Make it real:** an interview answer is strongest when it comes from something you built. Choose one project (for example a small RAG bot over a menu or a set of documents), build it end to end, write a short README with an architecture diagram and your evaluation results, and prepare to discuss every decision.

## 10.9 One-page cheat sheet

### Core definitions

- **LLM:** predicts the next token.
- **Token:** unit of text, used for cost, speed and limits.
- **Context window:** maximum tokens per call.
- **Embedding:** vector of meaning.
- **RAG:** retrieve, then generate from retrieved text.
- **Agent:** model plus tools in a loop.
- **MCP:** open standard to connect AI apps to tools and data.

### Defaults to remember

- Temperature **low** for extraction and code, **medium** for writing.
- Chunks about **300 to 600 tokens**, **10 to 20 percent** overlap.
- Retrieve **10 to 20**, rerank, keep **3 to 5**.
- Always validate structured output in code.
- Read-only tools by default, approval for writes.
- Chain first, agent only when needed.
- Start with prompting, then RAG, then fine-tuning.

### Production checklist

Validate input, idempotency, retries, alerts, logs, least privilege, human review, evaluation set, cost tracking, handover document.

### Phrases that show maturity

- "I would start with the simplest approach and measure."
- "I would test on real edge cases before trusting it."
- "The LLM understands, code verifies."
- "For risky actions I keep a human in the loop."
- "I would check the current documentation, since this changes quickly."
