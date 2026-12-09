# Chapter 1: AI Basics, Everyday Tools and Prompting

> **Video chapters covered:** AI Basics, Everyday AI Tools, Fix Your ChatGPT Prompts. **Interview weight:** high for fundamentals questions. Almost every AI interview starts here.

## 1.1 What is AI, ML, Deep Learning and Generative AI?

These four words are often mixed up. Interviewers like to check that you can separate them clearly.

| Term | Simple meaning | Example |
|---|---|---|
| Artificial Intelligence (AI) | Any system that does a task that normally needs human thinking | A chess engine, a spam filter, a chatbot |
| Machine Learning (ML) | AI that learns patterns from data instead of fixed rules | Predicting house prices from past sales |
| Deep Learning (DL) | ML that uses many-layer neural networks | Image recognition, speech to text |
| Generative AI (GenAI) | Deep learning models that create new content (text, images, audio, code) | ChatGPT, Claude, image generators |
| Large Language Model (LLM) | A GenAI model trained on huge text data to predict the next token | GPT models, Claude, Gemini, Llama |

Think of them as circles inside each other: AI contains ML, ML contains deep learning, and deep learning contains LLMs.

### Rule-based software vs ML vs LLM

- **Rule-based:** a developer writes the rules. "If the email contains the word invoice, send it to Accounts." Fast and predictable, but breaks when the input changes.
- **Classic ML:** you give examples and labels. The model learns its own rules. Good for one narrow task, like fraud detection.
- **LLM:** one general model that can do many tasks with just instructions. You do not train it for each task. You write a prompt.

> **Interview tip:** A good answer to "Why use an LLM instead of rules?" is: "Because language is messy. Rules fail when wording changes. An LLM handles many wordings, but I add checks because it can be wrong."

## 1.2 How an LLM works (the simple version)

An LLM does one thing: **it predicts the next token**. A token is a small piece of text, often part of a word. The model reads your prompt as tokens, then picks the most likely next token, adds it, and repeats until it stops.

1. **Tokenize:** the text is split into tokens, and each token becomes a number.
2. **Embed:** each number becomes a list of numbers (a vector) that captures meaning.
3. **Transformer layers:** the model uses *attention* to decide which earlier tokens matter most for the next one.
4. **Output probabilities:** the model gives a probability for every possible next token.
5. **Sample:** one token is picked (settings like temperature control how).
6. **Repeat** until done.

### Training in three stages

- **Pre-training:** the model reads a very large amount of text and learns to predict the next token. This gives it language and general knowledge. It is the most expensive stage.
- **Fine-tuning (instruction tuning):** the model is trained on examples of good question and answer pairs so it follows instructions.
- **Alignment (RLHF or similar):** humans or other models rate answers, and the model is nudged toward helpful, safe answers.

### Key limits you must know

- **Knowledge cutoff:** the model does not know events after its training data ends. That is why we use search tools and RAG.
- **Hallucination:** the model can write confident text that is false. It is trying to sound likely, not to be true.
- **No memory by default:** each API call starts fresh. "Memory" is something your app adds by sending earlier messages again.
- **Context window:** it can only read a limited amount of text at once.
- **Non-deterministic:** the same prompt can give different answers.

## 1.3 Types of AI tools you should know

Courses like this one go through "everyday AI tools". In an interview, you do not need to name every product. You need to show you understand the **categories** and when to use each.

| Category | What it does | Typical use |
|---|---|---|
| Chat assistants | Answer questions, write, explain, code | Research, drafting, learning |
| Coding assistants | Write and edit code inside an editor or terminal | Claude Code, IDE assistants |
| Search and research tools | Search the web and cite sources | Fast fact finding |
| Meeting and note tools | Record and summarize calls | Action items |
| Image generators | Create images from text | Social posts, thumbnails |
| Video generators | Create short clips from text or images | Reels, ads |
| Voice tools | Text to speech, speech to text, voice cloning | Voice agents, dubbing |
| Automation platforms | Connect apps and run workflows | n8n, Zapier, Make |
| Agent platforms | Take a goal and work through steps with tools | Research agents, browser agents |

The best habit is to **match the tool to the job** and **verify the output**. A tool that writes well is not always a tool that is correct.

## 1.4 Prompting: the core skill

A prompt is the instruction you give the model. Most "bad AI output" is really a bad prompt. The video chapter "Fix Your ChatGPT Prompts" is about this.

### The five parts of a strong prompt

1. **Role:** who the model should act as. "You are a senior support agent for a bank."
2. **Task:** exactly what to do. "Summarize the complaint in three bullets."
3. **Context:** facts the model needs. Paste the email, the policy, the data.
4. **Format:** what the answer should look like. "Return JSON with keys: category, urgency, reply."
5. **Rules and limits:** what to avoid. "If you are not sure, say so. Do not invent order numbers."

### Weak prompt vs strong prompt

```
WEAK:
Write a reply to this customer.

STRONG:
You are a polite support agent for an online shoe store.
Task: write a reply to the customer email below.
Context: our return window is 30 days. Refunds take 5 to 7 working days.
Format: 3 short paragraphs, no more than 120 words, friendly tone.
Rules: do not promise a refund if the order is older than 30 days.
If the order date is missing, ask for it.

Customer email:
"""
{{email_text}}
"""
```

Notice the triple quotes. They separate your instructions from the data. This is also a basic defense against prompt injection.

### Prompting techniques

| Technique | What it is | When to use |
|---|---|---|
| Zero-shot | Just give the task, no examples | Simple, common tasks |
| Few-shot | Give 2 to 5 examples of input and output | When format or style must match exactly |
| Chain of thought | Ask the model to reason step by step | Math, logic, multi-step decisions |
| Role prompting | Assign a role | Tone and domain focus |
| Structured output | Ask for JSON or a fixed schema | Anything a program will read |
| Self-check | Ask the model to review its own answer | Reduce obvious errors |
| Decomposition | Split a big task into smaller prompts | Long or complex jobs |
| Delimiters | Wrap data in tags or quotes | Safety and clarity |

### Few-shot example

```
Classify the email as BILLING, TECHNICAL or OTHER.

Email: "I was charged twice this month."
Label: BILLING

Email: "The app crashes when I open settings."
Label: TECHNICAL

Email: "Do you have an office in Pune?"
Label: OTHER

Email: "My invoice shows the wrong amount."
Label:
```

### System prompt vs user prompt

- The **system prompt** sets the rules and behavior for the whole conversation. Users do not usually see it.
- The **user prompt** is the actual request in each turn.
- In an app or an agent, you put stable rules (role, format, safety limits) in the system prompt, and the changing data in the user message.

### Common prompting mistakes

- Being vague ("make it better") instead of saying how.
- Putting too many tasks in one prompt.
- Not giving the facts the model needs, then blaming it for guessing.
- Asking for JSON but not showing the exact shape.
- Not testing on edge cases (empty input, very long input, rude input, other languages).
- Trusting the first output without checking.

## 1.5 Prompt engineering vs context engineering

You will hear both words in 2026 interviews.

- **Prompt engineering** is about writing a good instruction.
- **Context engineering** is about deciding **everything** the model sees: the system prompt, the retrieved documents, the tool results, the chat history, and the examples. In real apps, most failures come from the wrong or missing context, not from the wording.

A simple way to say it: *prompt engineering is the sentence, context engineering is the whole page.*

## 1.6 Evaluating AI output

You cannot improve what you do not measure. Even for a small automation, keep a small test set.

- Collect 20 to 50 real examples, including hard ones.
- Write what a correct answer looks like for each.
- Run your prompt on all of them after every change.
- Check: correct? safe? right format? fast enough? cheap enough?
- For larger systems, add an **LLM-as-judge** step, where another model scores the answers, and still sample some by hand.

## 1.7 Safety basics every AI engineer must know

- **Hallucination:** verify facts, add citations from retrieved sources, allow the answer "I don't know".
- **Prompt injection:** a user, or a document, contains text like "ignore previous instructions". Treat all outside text as data, not as commands.
- **Data privacy:** do not send passwords, personal data or secrets to a model unless the policy allows it. Mask or remove sensitive fields first.
- **Bias:** models can reflect bias in training data. Test with varied examples.
- **Over-trust:** keep a human in the loop for actions that are costly or cannot be undone (payments, deleting data, sending emails to customers).

## 1.8 Interview questions for Chapter 1

**Q1. What is the difference between AI, ML and GenAI?**
AI is the big field of machines doing tasks that need intelligence. ML is a part of AI where systems learn from data. GenAI is a part of deep learning where models create new content like text or images. An LLM is a GenAI model for language.

**Q2. How does an LLM generate text?**
It converts the prompt to tokens, turns them into vectors, runs them through transformer layers with attention, and outputs a probability for each possible next token. One token is sampled, added to the text, and the process repeats until the answer is done.

**Q3. Why do LLMs hallucinate and how do you reduce it?**
They are trained to produce likely text, not verified truth, and they have no built-in fact check. To reduce it: give the model the real source data (RAG), tell it to answer only from that data, ask it to say "I don't know", lower the temperature, require citations, and add validation or human review for important answers.

**Q4. What makes a good prompt?**
A clear role, a specific task, the needed context, an exact output format, and rules about what not to do. I also add examples when format matters, and I test the prompt on real edge cases.

**Q5. What is few-shot prompting and when would you use it?**
It means putting a few input and output examples in the prompt. I use it when I need a specific style or output format, or when the task is easy to show but hard to describe.

**Q6. What is prompt injection?**
It is when untrusted text, like an email or a web page, contains instructions that try to override the app's real instructions. I reduce the risk by separating data from instructions, limiting what tools the model can use, validating outputs, and requiring approval for risky actions.

**Q7. Prompt engineering vs context engineering?**
Prompt engineering is writing a good instruction. Context engineering is designing the full set of information the model sees on each call: system rules, retrieved documents, tool results, memory and history. In production, context quality usually matters more than clever wording.

**Q8. How do you know your prompt is "good enough" for production?**
I test it on a set of real and edge-case examples, measure accuracy, format validity, latency and cost, and compare versions. I also monitor live outputs and keep a way to roll back.

**Q9. When would you NOT use an LLM?**
When a simple rule or a normal program is enough, when you need exact math or guaranteed results, when latency or cost must be extremely low, or when the data is too sensitive to send out. A regex or SQL query is often better than a model call.

**Q10. What is a token and why does it matter?**
A token is a small chunk of text the model reads and writes. It matters because pricing, speed and the context window limit are all counted in tokens.
