# Prep for AI interviews

Study notes for AI Engineer and AI Forward Deployed Engineer interviews.
Ten chapters, about 65 pages. Each chapter explains the idea in simple
English, then gives interview questions with sample answers.

**Start here:** read [Chapter 5, vector databases and RAG](05-vector-databases-and-rag.md)
first. Almost every AI Engineer interview asks about it.

[Download the full PDF](AI-Engineer-Interview-Prep-Notes.pdf)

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

## How to use these notes

1. Read one chapter, then close it and answer its questions out loud.
2. Draw the RAG pipeline and the agent loop from memory.
3. Rewrite the sample answers in your own words.
4. Replace the story questions with your own projects.
5. In the last week, follow the plan in chapter 10.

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
