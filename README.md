# Prep for AI interviews

Notes for AI Engineer and AI Forward Deployed Engineer interviews.
Ten chapters, about 65 pages, in simple English. Every chapter ends with
interview questions and sample answers.

Interviewers often ask you to design an AI assistant on a whiteboard.
This is the design the notes build toward. Each box names the chapter that
explains it.

```mermaid
flowchart TB
  T["Message arrives<br/>web, WhatsApp, email<br/>Trigger: Ch 3"] --> G["Input checks<br/>validate, mask data,<br/>block injection<br/>Ch 10"]
  G --> R["Router<br/>a small model picks the path<br/>Ch 2, 4"]
  R --> K
  R --> A

  subgraph KP["Knowledge path, Ch 5"]
    K["Rewrite the query"] --> V[("Vector DB<br/>hybrid search")] --> RR["Rerank<br/>keep 3 to 5"]
  end

  subgraph AP["Action path, Ch 4"]
    A["Agent loop"] --> TL["Tools<br/>read freely,<br/>approve writes"]
  end

  RR --> L["LLM answer<br/>prompt, context, memory<br/>Ch 1, 2"]
  TL --> L
  L --> O["Output checks<br/>schema, grounding, confidence<br/>Ch 6, 10"]
  O -->|"passes"| S["Reply to user"]
  O -->|"risky or unsure"| H["Human review<br/>Ch 6, 7"]
  H --> S
  S -.-> M["Logs, cost, evaluation<br/>Ch 10"]

  classDef core fill:#EEF2FF,stroke:#4338CA,color:#1E293B
  classDef know fill:#ECFEFF,stroke:#0E7490,color:#1E293B
  classDef act fill:#FFFBEB,stroke:#B45309,color:#1E293B
  classDef safe fill:#FFF1F2,stroke:#BE123C,color:#1E293B
  classDef quiet fill:#F1F5F9,stroke:#475569,color:#1E293B
  class T,R,L,S core
  class K,V,RR know
  class A,TL act
  class G,O,H safe
  class M quiet
  style KP fill:none,stroke:#0E7490,stroke-width:1.5px
  style AP fill:none,stroke:#B45309,stroke-width:1.5px
```

Indigo is the main flow. Teal is knowledge. Amber is actions. Rose is safety
and people.

**Start here:** read [chapter 5, vector databases and RAG](05-vector-databases-and-rag.md)
first. Almost every AI Engineer interview asks about it.

[Download the full PDF](AI-Engineer-Interview-Prep-Notes.pdf)

## How much time do you have?

| Time left | What to read |
|---|---|
| One day | Chapter 5, section 4.2 (agent vs chain), then the rapid-fire list and cheat sheet in chapter 10 |
| One week | The day-by-day plan at the end of chapter 10 |
| Several weeks | All chapters in order, then build a small RAG bot over your own documents |

## Chapters

Read a chapter on GitHub, or jump to its pages in the PDF.

| Chapter | What you will learn | PDF pages |
|---|---|---|
| [1. AI basics and prompting](01-ai-basics.md) | How LLMs work, prompt structure, safety basics | 5-9 |
| [2. LLM parameters](02-llm-parameters.md) | Tokens, context window, temperature, tool calling | 10-14 |
| [3. Agents and n8n](03-agents-and-n8n.md) | Agent loop, triggers, data flow, self-hosting | 15-22 |
| [4. Chatbots, agents and memory](04-chatbots-agents-memory.md) | Agent vs chain, memory, writing tool descriptions | 23-27 |
| [5. Vector databases and RAG](05-vector-databases-and-rag.md) | Embeddings, chunking, reranking, evaluation | 28-34 |
| [6. Production automations](06-production-automations.md) | Error handling, email support, invoice processing | 35-40 |
| [7. Client work and FDE](07-client-work-and-fde.md) | Discovery, delivery, finding clients, LinkedIn | 41-45 |
| [8. WhatsApp, voice and media](08-whatsapp-voice-media.md) | WhatsApp API rules, voice agent pipeline, media tools | 46-51 |
| [9. Claude Code and MCP](09-claude-code-and-mcp.md) | CLAUDE.md, skills, subagents, hooks, MCP security | 52-60 |
| [10. System design and cheat sheet](10-system-design-and-cheatsheet.md) | Design framework, rapid-fire questions, 7-day plan | 61-65 |

## Study order

Chapters 1 to 6 build on each other. After chapter 6, choose by the role you
want. Chapter 10 pulls everything together.

```mermaid
flowchart TB
  C1["1 Basics"] --> C2["2 Parameters"] --> C3["3 Agents and n8n"] --> C4["4 Chatbots"] --> C5["5 RAG"] --> C6["6 Production"]
  C3 --> C8["8 WhatsApp and voice"]
  C6 --> C7["7 Client work"]
  C5 --> C9["9 Claude Code and MCP"]
  C6 --> C10["10 System design"]
  C9 --> C10

  classDef core fill:#EEF2FF,stroke:#4338CA,color:#1E293B
  classDef know fill:#ECFEFF,stroke:#0E7490,color:#1E293B
  classDef role fill:#FFFBEB,stroke:#B45309,color:#1E293B
  classDef final fill:#FFF1F2,stroke:#BE123C,color:#1E293B
  class C1,C2,C3,C4,C6 core
  class C5 know
  class C7,C8,C9 role
  class C10 final
```

Chapters 7 and 8 matter most for Forward Deployed Engineer roles.
Chapter 9 matters most if you will use AI coding tools on the job.

## The two ideas to learn first

### How RAG answers a question

The assistant looks up your documents before it answers, so it does not guess.
Indexing happens ahead of time. The query path runs for every question.

```mermaid
flowchart TB
  subgraph IDX["Indexing: once, then again when documents change"]
    direction LR
    D["Documents"] --> C["Clean and chunk<br/>300 to 600 tokens"] --> E["Embed"] --> VS[("Vector DB<br/>text and metadata")]
  end

  subgraph QRY["Query: for every question"]
    direction LR
    Q["Question<br/>embed with the<br/>same model"] --> SR["Hybrid search<br/>top 10 to 20<br/>permission filter"] --> RK["Rerank<br/>keep 3 to 5"] --> P["Prompt with<br/>context and sources"] --> ANS["Answer, or<br/>say I don't know"]
  end

  classDef know fill:#ECFEFF,stroke:#0E7490,color:#1E293B
  classDef core fill:#EEF2FF,stroke:#4338CA,color:#1E293B
  class D,C,E,VS know
  class Q,SR,RK,P,ANS core
  style IDX fill:none,stroke:#0E7490,stroke-width:1.5px
  style QRY fill:none,stroke:#4338CA,stroke-width:1.5px
```

Details and interview answers: [chapter 5](05-vector-databases-and-rag.md).

### How an agent works

An agent is a model that picks its own next step and uses tools. Always give
it a step limit and a way to hand off to a person.

```mermaid
flowchart TB
  G["Goal"] --> TH["Think: pick the next step"]
  TH --> AC["Act: call a tool"]
  AC --> OB["Observe: read the result"]
  OB --> DN{"Goal met?"}
  DN -->|"no, steps left"| TH
  DN -->|"yes"| FA["Final answer"]
  DN -->|"step limit hit"| HU["Hand off to a human"]

  classDef core fill:#EEF2FF,stroke:#4338CA,color:#1E293B
  classDef act fill:#FFFBEB,stroke:#B45309,color:#1E293B
  classDef safe fill:#FFF1F2,stroke:#BE123C,color:#1E293B
  class G,TH,OB,FA core
  class AC act
  class DN,HU safe
```

Details and interview answers: [chapter 3](03-agents-and-n8n.md) and
[chapter 4](04-chatbots-agents-memory.md).

## How to use these notes

1. Read one chapter, then close it and answer its questions out loud.
2. Draw the three diagrams above from memory.
3. Rewrite the sample answers in your own words.
4. Replace the story questions with your own projects.
5. In the last week, follow the plan at the end of chapter 10.

## Where the content comes from

The chapter order follows the video
[Learn AI From Zero in 2027](https://youtu.be/e5ExoaAJtxc) by Kamran AI
Insights, using its published chapter list.

The explanations come from general AI engineering knowledge. They are not a
transcript of the video, so they may differ from what the video teaches.
Tool names, menus and prices change fast. Check the official docs before you
rely on a detail in an interview.

Two parts are generic on purpose. The case studies in chapter 6 and the client
project in chapter 7 describe the usual shape of such projects, not the exact
projects in the video.

## Rebuild the PDF

The PDF is generated from the chapter Markdown files in this folder.

```bash
pip install reportlab
python build_pdf.py . AI-Engineer-Interview-Prep-Notes.pdf
```

## Contributing

Found a mistake or an outdated tool name? Open an issue or a pull request.
Keep the same style: short sentences, plain words, one idea per paragraph.
