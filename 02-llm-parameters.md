# Chapter 2: LLM Parameters, Tokens and Context

> **Video chapters covered:** LLM Parameters Explained, plus background needed for Agentic Concepts. **Interview weight:** high. These are very common "tell me how it works" questions.

## 2.1 Tokens

A **token** is the unit the model reads and writes. In English, one token is roughly four characters, or about three quarters of a word. Other languages, code and numbers often use more tokens per word.

- "Hello" is usually 1 token.
- "internationalization" may be 3 to 5 tokens.
- A Telugu or Hindi sentence usually costs **more tokens** than the same English sentence.

Why tokens matter:

- **Cost:** APIs charge per input token and per output token. Output tokens usually cost more.
- **Speed:** more output tokens means a longer wait, since tokens are produced one by one.
- **Limits:** the context window is counted in tokens.

> **Interview tip:** If asked to estimate cost, say: "Cost is about (input tokens times input price) plus (output tokens times output price), times the number of calls. I check the provider's current price list because prices change."

## 2.2 Context window

The **context window** is the maximum number of tokens the model can handle in one call. It includes **everything**: the system prompt, the chat history, retrieved documents, tool results, and the answer being written.

Important points:

- A bigger window lets you send more text, but it is **slower and more expensive**.
- Models can lose focus in very long contexts. Information in the middle may be used less well than information at the start or the end. This is sometimes called "lost in the middle".
- You still need to be selective. Sending everything is lazy design. Retrieval (RAG) exists to send only what is relevant.

### What to do when context is too long

| Method | How it works |
|---|---|
| Summarize old messages | Replace a long history with a short summary |
| Sliding window | Keep only the last N messages |
| RAG | Fetch only the relevant chunks per question |
| Trim tool outputs | Return only needed fields, not whole API responses |
| Split the task | Use several smaller calls instead of one huge call |

## 2.3 Sampling parameters

When the model has the probabilities for the next token, **sampling parameters** decide how it picks.

### Temperature

Temperature controls randomness.

- **Low (0 to 0.3):** the model picks the most likely tokens. Output is steady and focused. Use for extraction, classification, SQL, code, and anything that must be consistent.
- **Medium (0.5 to 0.8):** a balance. Good for general chat and writing.
- **High (above 1):** more random and creative, but also more mistakes. Use for brainstorming and creative writing.

Even at temperature 0, outputs may not be perfectly identical every time. Do not promise exact repeatability.

### Top-p (nucleus sampling)

The model only considers the smallest group of tokens whose combined probability is at least `p`. With top-p 0.9, it ignores the unlikely tail. Lower top-p gives safer output.

### Top-k

The model only picks from the `k` most likely tokens. Top-k 40 means the choice is limited to 40 candidates.

> Common advice: change **temperature or top-p, not both** at the same time. They affect the same thing in different ways. Some newer models also fix or hide some of these settings, so check the provider docs.

### Max tokens (max output tokens)

This is the upper limit for the length of the answer. If the limit is too low, the answer is **cut off mid-sentence**. If you ask for JSON and it is cut off, the JSON is broken. Always leave room.

### Stop sequences

Text that tells the model to stop. For example, stopping at `"\n\n"` or `"END"`. Useful for controlled output.

### Frequency and presence penalties

- **Frequency penalty:** reduces repeating the same tokens many times.
- **Presence penalty:** encourages talking about new topics.
These are mostly used to reduce repetition in long creative text.

### Seed

Some APIs accept a seed to make results more repeatable. It helps testing but is not a guarantee.

### Quick table

| Parameter | Effect | Typical use |
|---|---|---|
| Temperature | Randomness | 0 for extraction, 0.7 for writing |
| Top-p | Cuts unlikely tokens | Keep default, or 0.9 |
| Top-k | Limits to k candidates | Rarely changed |
| Max tokens | Limits answer length | Set high enough for the task |
| Stop sequences | Ends the answer at a marker | Structured output |
| Frequency penalty | Reduces repetition | Long text |
| Seed | Repeatability | Testing |

## 2.4 Structured output

Programs need predictable output. There are three levels of control:

1. **Ask nicely:** "Return only JSON." Works often, fails sometimes.
2. **JSON mode or schema-based output:** the API forces valid JSON, or even a specific schema. Much more reliable.
3. **Tool or function calling:** you define a function with named, typed arguments, and the model fills them in.

Always **validate** the result in your own code, even with these features. If it fails, retry once with the error message, or send it to a fallback path.

```
Return JSON that matches this schema exactly:
{
  "category": "billing" | "technical" | "other",
  "urgency": 1-5,
  "summary": string (max 20 words)
}
```

## 2.5 Function (tool) calling

Tool calling lets the model **ask your system to run something**. The model does not run the tool. It returns a request like "call `get_order_status` with `order_id = 1042`". Your code runs it and sends the result back. Then the model writes the final answer.

Steps:

1. You describe the available tools (name, purpose, parameters).
2. The user asks a question.
3. The model decides if a tool is needed and outputs the tool name and arguments.
4. Your system runs the tool.
5. You send the tool result back to the model.
6. The model gives the final answer, or asks for another tool.

This loop is the heart of every AI agent.

## 2.6 Model choice: how to pick a model

Instead of memorizing model names (they change every few months), remember the **trade-offs**:

| Factor | Question to ask |
|---|---|
| Quality | Is it smart enough for this task? Test on your own examples |
| Speed | Does a user wait for this? Smaller models are faster |
| Cost | How many calls per day times the price per call? |
| Context size | Can it hold what I need to send? |
| Tool use | Does it handle tool calling and structured output well? |
| Privacy | Where is the data sent? Is there a data-handling agreement? |
| Multimodal | Do I need images, audio or PDFs as input? |

A common pattern is **model routing**: use a small, cheap model for easy steps (classify, extract) and a stronger model only for hard reasoning. This can cut cost a lot.

### Open-source vs closed models

| | Closed (API) | Open weights (self-hosted) |
|---|---|---|
| Setup | Easy, just an API key | You run the model on your own GPUs |
| Quality | Often the best | Getting close for many tasks |
| Cost | Pay per token | Pay for hardware, cheaper at large scale |
| Privacy | Data goes to a provider | Data stays with you |
| Control | Less | Full (fine-tune, modify) |

## 2.7 Fine-tuning vs RAG vs prompting

A very common interview question.

| Need | Best choice | Why |
|---|---|---|
| Change tone, format or behavior | Prompting first | Fast and cheap |
| Add private or changing knowledge | RAG | Data can be updated without training |
| Teach a very specific style or task at scale | Fine-tuning | Bakes behavior into the model |
| Reduce cost or latency on a narrow task | Fine-tune a small model | Smaller model, same quality for that task |

Rule of thumb: **start with prompting, add RAG for knowledge, fine-tune last.** Fine-tuning does not reliably add new facts and it is slow to update.

## 2.8 Latency and cost control

- Use **streaming** so users see words as they are generated.
- Keep prompts short. Do not repeat long instructions if you can avoid it.
- **Cache** repeated prompts or repeated answers. Some providers offer prompt caching for long, fixed prefixes.
- Use smaller models for simple steps.
- Limit `max_tokens`.
- Batch non-urgent jobs.
- Parallelize independent calls.

## 2.9 Interview questions for Chapter 2

**Q1. What does temperature do?**
It controls how random the next token choice is. Low temperature gives focused, repeatable-looking output, good for extraction and code. High temperature gives more varied output, good for creative work but with more risk of errors.

**Q2. Temperature vs top-p?**
Both change how tokens are picked. Temperature reshapes the probabilities. Top-p keeps only the most likely tokens up to a total probability. I usually adjust one and leave the other at its default.

**Q3. What is a context window and what happens if you go over it?**
It is the maximum tokens the model can process in one call, including input and output. If you go over, the API returns an error or older content is cut. I manage it by summarizing, trimming, and using retrieval.

**Q4. Why can an answer end mid-sentence?**
The `max_tokens` limit was reached. For structured output this breaks the format, so I set the limit high enough and check the finish reason.

**Q5. How do you get reliable JSON from an LLM?**
Use schema-based or JSON mode if available, show the exact shape, set low temperature, validate in code, and retry or fall back when validation fails.

**Q6. Explain tool calling.**
The model returns a request to call a named function with arguments. My system runs the function and sends the result back, and the model uses it to answer. The model never runs code by itself.

**Q7. RAG vs fine-tuning?**
RAG gives the model fresh or private facts at question time. Fine-tuning changes the model's behavior or style through training. For knowledge that changes, RAG is better. For consistent style or a narrow task, fine-tuning can help.

**Q8. How would you reduce LLM cost in a high-volume app?**
Route easy tasks to smaller models, shorten prompts, cache results and prompt prefixes, limit output length, filter obvious cases with plain code before calling a model, and batch where possible.

**Q9. Why are outputs sometimes different for the same prompt?**
Sampling adds randomness, and some systems also change under the hood. Low temperature and a seed reduce but do not remove it. So I never build logic that depends on exact repeated text.

**Q10. What is "lost in the middle"?**
Models can use information at the start and end of a long context better than information in the middle. So I put key facts and instructions where they will be noticed and keep the context short.
