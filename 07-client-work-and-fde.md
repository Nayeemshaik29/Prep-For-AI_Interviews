# Chapter 7: Client Work, Forward Deployed Engineering and Personal Branding

> **Video chapters covered:** How to Get Your First Client, How I Deliver n8n Automation, Complete Personal Branding and LinkedIn Growth, Be in the 0.04% in the AI Era. **Interview weight:** very high for AI Forward Deployed Engineer (FDE) roles, medium for pure engineering roles.

## 7.1 What is a Forward Deployed Engineer?

A **Forward Deployed Engineer (FDE)** is an engineer who works **directly with customers** to make an AI product or solution actually work in the customer's real environment. They are part software engineer, part consultant, part project manager.

| Typical FDE work | Example |
|---|---|
| Understand the customer's problem | Interview the support team, map their process |
| Build a working solution fast | An agent connected to the customer's CRM and email |
| Integrate with messy systems | Old databases, odd APIs, spreadsheets |
| Deploy and support | Hosting, monitoring, fixing issues |
| Feed back to the product team | "Three customers need feature X" |
| Train users and show value | Demos, documentation, handover |

### Skills interviewers look for

1. **Technical depth:** APIs, data, LLMs, RAG, agents, debugging.
2. **Communication:** explaining technical ideas simply to non-technical people.
3. **Problem discovery:** asking good questions before building.
4. **Speed with quality:** shipping a first version fast, then improving.
5. **Ownership:** staying with the problem until the customer sees results.
6. **Judgment:** knowing when AI is the wrong tool, and saying so.

> **Interview tip:** In FDE interviews, stories matter. Prepare 4 to 5 short stories (situation, action, result) about projects where you solved a real problem, handled a difficult stakeholder, or recovered from a failure.

## 7.2 The delivery process for an AI automation project

This follows the "How I deliver n8n automation" idea of the course, and is a general method you can describe in any interview.

### Step 1: Discovery

Ask questions before touching any tool.

- What is the process today, step by step? Who does it? How long does it take?
- Where does it hurt: delays, errors, cost, boredom?
- What does **success** look like, in numbers?
- What tools and systems are involved? Who owns access?
- What data is involved and how sensitive is it?
- What are the **exceptions** (the weird cases that happen 10 percent of the time)?
- What happens if the AI is wrong?
- Who approves actions? Who will maintain it?

### Step 2: Scope and agreement

- Write a **one-page scope**: goal, inputs, outputs, systems, what is **not** included, success measures, timeline, price, and who does what.
- Agree on a **small first phase** (a pilot).
- Define how changes are handled (change requests).

### Step 3: Build a thin slice

- Build the **simplest end-to-end version** first (trigger to output), with real sample data.
- Show it early. Feedback in week one is worth more than polish in week four.

### Step 4: Harden

Add validation, error handling, retries, alerts, logging, security, and human review. This is what separates a demo from a product (see Chapter 6).

### Step 5: Test with real users

- Run in shadow mode or "draft only" mode.
- Collect mistakes and fix the prompts, rules and data.
- Track accuracy and time saved.

### Step 6: Deploy and hand over

- Move credentials and hosting to the client's account where agreed.
- Write documentation: how it works, how to restart, common errors, who to call.
- Do a short training session and record a walkthrough.

### Step 7: Support and improve

- Monitor for the first weeks.
- Agree on a support plan (response times, what is covered).
- Review results monthly and suggest improvements.

## 7.3 Finding the right problems to automate

Good candidates:

- **Repetitive:** done many times a week.
- **Rule-based or text-heavy:** emails, forms, documents, data entry.
- **Clear input and output.**
- **Low or medium risk** if a mistake happens, or easy to review.
- **Measurable:** you can count time or money saved.

Bad candidates:

- Rare tasks that need deep judgment.
- Tasks with no clear definition of "correct".
- Processes the client cannot describe.
- High-risk decisions with no human review (medical, legal, large payments).

### A simple scoring method

Score each idea from 1 to 5 on **Frequency**, **Time cost**, **Clarity**, and **Risk (reverse)**. Multiply or add the scores. Start with the highest.

## 7.4 Getting your first client (the honest version)

The course has a chapter on getting your first client. Here are the practical principles that apply, whether you freelance or want to show initiative in a job interview.

1. **Pick a niche, not "AI for everyone".** "Automation for dental clinics" is easier to explain and sell than "I do AI".
2. **Sell outcomes, not tools.** "Reply to patient enquiries in under 2 minutes, 24 hours a day" beats "I build n8n workflows".
3. **Build proof first.** Create 2 or 3 small demos and case studies, even from practice or free projects. Show before and after.
4. **Start where people already are.** Your network, local businesses, communities, LinkedIn, and referrals.
5. **Offer a small paid pilot** with a clear result, instead of a large vague project.
6. **Follow up.** Many deals are lost because nobody followed up.
7. **Be honest about limits.** Overpromising "AI will do everything" ends relationships.
8. **Collect testimonials and numbers** after every project.

### A short cold message example

```
Hi Dr. Rao,
I noticed your clinic gets many appointment enquiries on WhatsApp.
I built a small assistant for a similar clinic that answers common
questions and books slots, and it cut their response time from hours
to under 2 minutes. Would you be open to a 15-minute call where I
show you a demo using your own FAQ?
```

Notice: specific, short, about **their** problem, with a low-pressure next step.

### Pricing basics (for discussion, not exact rates)

- **Fixed price per project:** good when scope is clear.
- **Monthly retainer:** for support and improvements.
- **Hourly:** for unclear scope, but clients dislike open-ended cost.
- **Value-based:** price linked to the value delivered (for example, time saved).
- Include costs for **API usage, hosting and tools**, and say who pays.

Prices vary by country and client size. Never present someone else's example price as a standard.

## 7.5 Communicating with non-technical people

- Start with the **result**, then the method.
- Replace jargon: say "the assistant looks up the answer in your documents", not "vector similarity search".
- Use a **demo** with their data whenever possible.
- Be clear about **risks and limits** ("It may be wrong about 5 in 100 emails, so those go to a person").
- Confirm understanding: "Is this how it works for you today?"
- Write short follow-up summaries after meetings: decisions, owners, deadlines.

## 7.6 Personal branding and LinkedIn growth

The course spends about an hour and a half on this. For a job seeker, the principles are:

### Why it matters

Recruiters and hiring managers check your online profile. A clear profile and public proof of work can bring interviews that never appear in job portals.

### A strong profile

- **Headline:** say what you do and for whom, in plain words, with your real current title if required by your situation.
- **About section:** 3 short paragraphs: what you do, what you have built, what you are looking for.
- **Featured section:** link your best 2 or 3 projects and posts.
- **Experience:** results and numbers, not just duties.
- **Skills:** the ones you can really talk about in an interview.

### Content that works

| Type | Example |
|---|---|
| Build in public | "This week I built a RAG bot for a menu. Here is what failed first." |
| Lessons learned | "5 mistakes I made with agents" |
| Short explainers | One concept, one diagram, one example |
| Project showcase | Problem, approach, result, repo link |
| Opinion with reasons | "Why I use a chain instead of an agent here" |

### Habits

- Post **consistently** (for example 2 or 3 times a week), not perfectly.
- Show **real work**, with screenshots, code or diagrams.
- Comment thoughtfully on others' posts. It builds relationships.
- Reply to everyone who comments.
- Keep claims honest and checkable. Do not copy others' work or inflate results.

> **Interview tip:** Only list a skill or project on a profile or resume if you can explain it in depth. Interviewers often pick the one thing you listed and dig into it.

## 7.7 "Be in the top few percent in the AI era": a practical reading

The course has a motivational chapter. A grounded version of its message:

1. **Fundamentals still win.** Programming, data structures, databases, networking, system design. AI tools make strong engineers faster, they do not replace the basics.
2. **Build real things.** A working project teaches more than ten tutorials.
3. **Learn to evaluate AI output.** The valuable skill is judging quality, not just generating text.
4. **Combine domains.** Backend plus AI, security plus AI, finance plus AI. Depth in one area plus AI skills is rare.
5. **Learn in public** and keep a portfolio.
6. **Stay adaptable.** Tools change monthly. Concepts (retrieval, tools, evaluation, safety) stay.

## 7.8 Interview questions for Chapter 7

**Q1. What does a Forward Deployed Engineer do?**
Works directly with customers to understand their problem and build and deploy a solution in their environment, then supports it and feeds learning back to the product team. It needs technical skill, communication and ownership.

**Q2. Tell me about a time you solved a customer's problem with technology.** *(Prepare your own story.)*
Structure: the situation and goal, what I did (discovery, build, test), how I handled obstacles, the measurable result, and what I learned.

**Q3. A customer asks for "an AI agent that does everything". What do you do?**
I ask discovery questions to find the real pain point and success measure, pick one narrow high-value process, propose a pilot with clear limits, and explain what AI can and cannot do reliably.

**Q4. How do you decide whether a process is a good fit for automation?**
Frequency, time cost, clarity of rules and data, risk of errors, and whether success is measurable. Repetitive, text-heavy, well-defined tasks with review options are the best fit.

**Q5. How would you explain RAG to a restaurant owner?**
"The assistant reads your menu and policies and looks up the answer before replying, so it does not guess. If it cannot find the answer, it says so and passes the question to your staff."

**Q6. How do you handle a customer who is unhappy with a delay or a bug?**
Acknowledge the issue, find the cause quickly, give a clear update and timeline, fix it, and add a prevention step. I keep communication honest and frequent.

**Q7. How do you handle unclear or changing requirements?**
Write down assumptions, confirm scope in writing, deliver in small phases, and handle new requests as change requests with time and cost impact.

**Q8. What would you do in your first week at a new customer site?**
Meet stakeholders and users, map the current process, collect sample data and access, define success metrics, build a thin demo, and agree on the next steps.

**Q9. Why do you want an FDE role instead of a pure backend role?**
*(Be honest and specific.)* For example: "I enjoy seeing my work solve a real problem for real users, and I like the mix of engineering and talking to customers."

**Q10. How do you keep up with fast-changing AI tools?**
I focus on the core concepts that stay stable, build small projects with new tools to test them, read official docs and release notes, and keep a personal evaluation set to compare new models fairly.
