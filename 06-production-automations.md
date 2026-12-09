# Chapter 6: Production-Ready Automations

> **Video chapters covered:** Gmail Customer Support (Production-Ready), Invoice AI Automation, the $3,000 Content System and $1,500 AI Accountant case studies, Live Build: Client Project Lead System. **Interview weight:** very high for Forward Deployed Engineer roles, because these are real delivery skills.

## 6.1 What "production-ready" means

A demo works once, on good data, while you watch. A **production** system works every day, on messy data, when nobody is watching. The difference is in the extras:

| Demo | Production |
|---|---|
| Works on 3 test emails | Handles thousands, including weird ones |
| Fails silently | Fails loudly with an alert |
| Runs once | Safe to run twice (no duplicates) |
| No logs | Logs every decision |
| Anyone can edit | Access control and version history |
| Cost is unknown | Cost per run is tracked |
| AI is trusted | AI is checked, with human review where needed |

### The production checklist

1. **Input validation:** check required fields, size, file type, language.
2. **Idempotency:** running the same input twice must not cause two actions (two invoices, two emails).
3. **Error handling and retries:** retry temporary errors, alert on permanent ones.
4. **Human in the loop:** approvals for risky actions, review for low-confidence cases.
5. **Logging and audit trail:** what came in, what the AI decided, what was done.
6. **Monitoring and alerts:** failures, slow runs, rising cost.
7. **Security:** least privilege, secrets in credentials, no personal data in logs.
8. **Rate limits and quotas:** respect them.
9. **Fallbacks:** a safe path when the AI or API is down.
10. **Documentation and handover:** how it works, how to fix common problems.
11. **Testing:** a test set, and a staging copy before changing production.

## 6.2 Case: Gmail customer support automation

**Goal:** read incoming support emails, understand them, and reply or route them, so the team spends time only on hard cases.

### Workflow design

1. **Gmail Trigger** (polling) picks up new emails in a support label or inbox.
2. **Filter:** ignore auto-replies, newsletters, and your own sent mail (check headers and sender).
3. **Clean the text:** remove quoted history and signatures, so the model sees only the new message. Limit the length.
4. **Classify (LLM chain):** output JSON: category, urgency, language, sentiment, needs_human.
5. **Switch** on category.
6. For FAQ-type questions: **RAG** over the help center to draft an answer.
7. For order questions: an **agent with tools** (`lookup_order`, `check_policy`).
8. **Draft the reply.** Save as a **Gmail draft** or send to a review channel first, not straight to the customer, at least in the first weeks.
9. **Confidence rule:** if confidence is low, the topic is sensitive (legal, refund above a limit, angry customer), or retrieval found nothing, route to a human with a summary.
10. **Log** the email ID, classification, reply, and a link to the draft in a Sheet or database.
11. **Label** the thread as processed (this prevents handling it twice).

### Things that go wrong, and fixes

| Problem | Fix |
|---|---|
| The bot replies to its own replies, creating a loop | Ignore messages from your own address, and mark threads as processed |
| Duplicates after a restart | Store the message ID and skip IDs already handled |
| Customers write in different languages | Detect the language, reply in the same one |
| Hallucinated policy | Use RAG with the real policy, require citations, "I don't know" rule |
| Angry customer gets a robotic reply | Detect sentiment, escalate to a human |
| Long email threads confuse the model | Process only the latest message plus a short summary |
| Attachments | Extract text from PDFs or images only when needed, and with limits |
| Prompt injection inside the email | Treat the email body as data, restrict tools, require approval for actions |

### Measuring success

- **Automation rate:** percent resolved without a human.
- **Accuracy:** percent of drafts accepted without edits.
- **Response time:** before vs after.
- **Escalation rate** and **customer satisfaction**.
- **Cost per email.**

## 6.3 Case: Invoice processing automation

**Goal:** receive invoices (PDF, image, email attachment), extract the data, check it, and save it into a sheet or accounting system.

### Workflow design

1. **Trigger:** new email attachment, a Drive folder upload, or a form.
2. **File check:** type and size. Reject unsupported files politely.
3. **Extract text:** direct PDF text extraction, or **OCR** for scanned images, or a multimodal model that reads the document image.
4. **LLM extraction with a schema** (structured output):

```
{
  "vendor_name": string,
  "invoice_number": string,
  "invoice_date": "YYYY-MM-DD",
  "due_date": "YYYY-MM-DD" | null,
  "currency": string,
  "line_items": [ { "description": string, "qty": number, "unit_price": number, "amount": number } ],
  "subtotal": number,
  "tax": number,
  "total": number
}
```

5. **Validate with code** (do not trust the AI for math):
   - `sum(line_items.amount)` equals `subtotal`
   - `subtotal + tax` equals `total` (allow a tiny rounding gap)
   - date formats are valid, invoice number is not empty
   - **duplicate check:** same vendor and invoice number already stored?
6. **Decision:** if all checks pass, write to Sheets or the accounting system. If not, send to a **review queue** with the reason.
7. **Notify** the finance person for review items.
8. **Archive** the original file with a stable name and link.

> **Key lesson:** use the LLM for **understanding and extraction**, and use **normal code for calculations and rules**. This pattern appears in almost every serious AI automation.

### Handling the hard cases

- Different layouts per vendor (that is why LLM extraction beats fixed templates).
- Multiple currencies and date formats.
- Multi-page invoices.
- Low-quality scans. Use a confidence rule and flag for review.
- Tax rules vary by country. Do not let the model "guess" tax.

## 6.4 Case: Content system (the "$3,000" project)

The video includes a client case study for a **content system**. The usual shape of this kind of project:

**Problem:** a business posts irregularly, has no time to create content, and wants consistent posts on several platforms.

**System parts:**

1. **Idea intake:** a sheet or form where the team drops topics, news, customer questions.
2. **Research step:** an agent gathers facts from given sources.
3. **Drafting:** an LLM writes drafts in the brand voice, using a **style guide** and a few good example posts (few-shot).
4. **Review:** a human approves or edits in a simple interface (Sheet status column, Slack buttons, or email).
5. **Formatting:** adapt per platform (LinkedIn, Instagram, X, newsletter).
6. **Visuals:** generate or pick images.
7. **Scheduling and publishing:** via the platform API or a scheduler.
8. **Reporting:** weekly performance sheet.

**Why this is "worth" a price to a client:** it replaces hours of weekly work and gives consistency. When you present such a project, talk in **business results** (hours saved, posts per week, response rates), not tools.

> A price number such as $3,000 is the creator's example from his own work. Pricing depends on your market, scope and region. Do not quote it as a fixed rate in an interview.

## 6.5 Case: AI accountant (the "$1,500" project)

Typical shape: a small business sends receipts, bank statements and invoices. The system:

1. Collects documents from email, WhatsApp or a shared folder.
2. Extracts fields (date, vendor, amount, tax).
3. **Categorizes** expenses (rent, travel, software) using the LLM with a fixed list of categories and examples.
4. Matches records to bank lines.
5. Flags anomalies (duplicates, unusual amounts).
6. Updates a ledger sheet and produces a monthly summary.
7. Sends questions to a human when unsure.

**Risk points to mention:** financial data is sensitive, so use least-privilege access, encrypt data, keep an audit trail, and always have an accountant review. The system **assists**, it does not replace professional responsibility. Do not claim legal or tax correctness.

## 6.6 Live build: a lead and project system for a client

The course includes a long live build of a lead and project management system for a client. A common architecture for such a project:

1. **Capture:** a web form or WhatsApp message creates a lead.
2. **Enrich and score:** an LLM reads the message and scores the lead (budget, urgency, fit) using clear rules.
3. **Store:** lead data goes into a CRM or a database/sheet.
4. **Notify:** the owner gets an alert for hot leads.
5. **Follow-up:** automated, personalized replies and reminders, stopping when the lead answers.
6. **Convert:** when a lead becomes a client, create a project record, a task list and a kickoff message.
7. **Report:** weekly pipeline numbers.

**Delivery lessons:**

- Start with a **small first version** that solves one pain point and show it quickly.
- Get **real sample data** from the client early.
- Define "done" and success metrics at the start.
- Show the client the **error handling and logs**. It builds trust.
- Write a short **handover document** and record a short walkthrough video.

## 6.7 Cost, reliability and scaling

### Cost control

- Count tokens per run. Multiply by volume. Add API and hosting costs.
- Use small models for easy steps (classification, extraction) and bigger ones only where needed.
- Cache repeated work.
- Put cheap code filters first so the LLM only runs when needed.

### Reliability

- **Retries with backoff** for temporary failures.
- **Dead-letter queue:** failed items are saved to a place a human can review and replay.
- **Timeouts** on every external call.
- **Circuit breaker:** stop calling a failing service for a while.
- **Idempotency keys:** safe repeats.

### Scaling

- Move from the default database to PostgreSQL.
- Use queue mode with workers for high volume.
- Break large workflows into sub-workflows.
- Process in batches and respect rate limits.

## 6.8 Security checklist for automations

- Store keys in the credential manager, never in plain text in workflows.
- Use **separate credentials** for test and production.
- Give each integration **only the scopes it needs**.
- Protect webhooks with authentication and, where possible, signature verification.
- Do not log personal or secret data.
- Rotate keys, and revoke access when a client project ends.
- Follow the client's rules on where data may be processed.

## 6.9 Interview questions for Chapter 6

**Q1. What does "production-ready" mean for an AI automation?**
It handles messy real input, fails safely with alerts, is idempotent, has logging and monitoring, uses least-privilege access, includes human review for risky or low-confidence cases, and has documentation and tests.

**Q2. How do you prevent duplicate actions in an automation?**
Use unique IDs (like the email message ID or invoice number), store processed IDs, check before acting, and use idempotency keys for APIs. I also mark source items as processed.

**Q3. Walk me through an AI email support system.**
Trigger on new email, filter noise, clean text, classify with an LLM into structured JSON, route by category, use RAG or tools to draft a reply, apply confidence and sensitivity rules, save as a draft or send to review first, log everything, and mark the thread as processed.

**Q4. Why not let the LLM do the math in invoice processing?**
LLMs can make arithmetic mistakes. I use the LLM to extract fields, then check totals, taxes and duplicates in code. Anything that fails goes to a human review queue.

**Q5. How do you decide when to involve a human?**
By risk and confidence: sensitive topics, high-value amounts, low retrieval scores, failed validation, angry sentiment, or actions that cannot be undone. Early in a project I start with review for everything, then reduce it as accuracy is proven.

**Q6. How do you measure whether an automation is worth it?**
I compare time and cost before and after: hours saved, error rate, response time, volume handled, and cost per item including AI and hosting. I report these in business terms to the client.

**Q7. A client's automation suddenly stops working. How do you investigate?**
Check the alerts and execution history, find the first failing node, read its input and output, check credentials and expired tokens, API changes and rate limits, then reproduce with the same data in staging. After the fix I add a test or alert so it is caught earlier next time.

**Q8. How do you handle sensitive data such as invoices or customer details?**
Minimize what is sent to the model, mask unneeded fields, use approved providers and regions, restrict access, avoid logging sensitive values, and keep an audit trail.

**Q9. How would you roll out an AI automation to a nervous client?**
Start with a pilot on one process, run in "draft only" mode with human approval, share accuracy numbers each week, then expand automation step by step once trust is built.

**Q10. What is a dead-letter queue and why use it?**
It is a place where failed items are stored for review and replay. Nothing is lost, and a human can fix the cause and retry.
