# Chapter 8: WhatsApp, Voice Agents and AI Media Generation

> **Video chapters covered:** WhatsApp Automation, Voice Agent Masterclass, Send Email by Voice, Basics of Video and Image Generation, Veo 3 Reel Automation, Nano Banana Post Carousel Automation, UGC Ads, plus the tools in the first part (AI avatars, Manus, Muse). **Interview weight:** medium. Voice and messaging come up in customer-facing roles. Media generation comes up mostly for marketing-focused roles.

## 8.1 WhatsApp automation

WhatsApp is the main customer channel in many countries, including India, so automating it is a common request.

### How WhatsApp automation works

There are two broad ways:

| Approach | Description | Notes |
|---|---|---|
| **Official WhatsApp Business Platform (Cloud API)** from Meta | You register a business number, and your system sends and receives messages through the official API | Stable and allowed. Has rules and fees |
| Unofficial libraries or personal-account bots | Control a normal WhatsApp account through unofficial tools | Risk of the number being banned, and against the terms. Avoid for real clients |

Use the official route for any client work.

### Message flow (inbound and outbound)

1. A customer sends a WhatsApp message.
2. Meta sends an event to your **webhook** (for example an n8n Webhook node or a WhatsApp trigger node).
3. Your workflow reads the message (text, image, voice note).
4. It processes it (AI, RAG, tools, human handover).
5. It sends a reply through the API (Send Message node or HTTP request).

### Rules you must know

- **Customer service window:** after a customer messages you, you can reply with free-form messages for a limited window (commonly 24 hours). Outside this window you can only send **pre-approved message templates**.
- **Templates:** pre-written messages (with variables) that Meta must approve. Used for notifications, reminders and first contact.
- **Opt-in:** businesses must have permission before sending messages. Respect opt-outs.
- **Quality and limits:** sending many unwanted messages can reduce your number's quality rating and sending limits.
- **Pricing:** the platform charges by conversation or message category. Check current pricing.
- **Webhook verification:** Meta checks your webhook with a verify token, and signs requests so you can verify they are real.

> These platform rules change over time. Always check the current official documentation before you promise something to a client.

### Design tips for a WhatsApp AI assistant

- Keep replies **short** (people read on phones).
- Handle **voice notes**: transcribe with speech-to-text, then process the text.
- Handle **images**: for receipts or product photos use a vision-capable model.
- Use the phone number as the **session ID** for memory.
- Offer **quick replies and buttons** where available.
- Always give a **human handover**: "Type AGENT to talk to a person."
- Log the conversation for review, with privacy care.
- Avoid sending long paragraphs or too many messages in a row.

### Example use cases

- Appointment booking for clinics and salons.
- Order status and delivery updates.
- Lead qualification: ask 3 questions, score, notify the owner.
- Payment reminders.
- FAQ bot using RAG.

## 8.2 Voice agents

A **voice agent** is an AI that talks with a person over a phone call or a microphone, in real time.

### The classic pipeline

1. **Speech to text (STT / ASR):** turns the caller's speech into text.
2. **LLM (brain):** decides what to say, may call tools.
3. **Text to speech (TTS):** turns the reply into natural speech.
4. **Telephony or web audio:** carries the call (phone network, SIP, WebRTC).

A newer approach uses **speech-to-speech** models that take audio in and give audio out directly, which can reduce delay and keep tone and emotion. Both approaches exist, and the choice depends on quality, control, cost and language support.

### Why voice is harder than chat

| Challenge | Why it matters | Typical solution |
|---|---|---|
| **Latency** | People expect a reply in about a second. Long pauses feel broken | Streaming STT, short LLM prompts, fast models, streaming TTS |
| **Interruptions (barge-in)** | People cut in while the agent speaks | Detect speech and stop the audio immediately |
| **Turn-taking** | When has the caller finished? | Voice activity detection and end-of-turn models |
| **Accents and noise** | Recognition errors | Good STT, confirmation of key details |
| **Numbers and names** | Easy to mishear | Repeat back and confirm ("Your number is 9-8-7...?") |
| **No visual interface** | Cannot show lists or links | Keep replies short, offer to send details by SMS or WhatsApp |
| **Languages and code-switching** | Mixed language speech (for example Hinglish, Tenglish) | Test with real callers |
| **Cost** | Per-minute charges for STT, LLM, TTS and telephony | Track cost per call minute |

### Designing a voice agent prompt

- Say it is a **voice** conversation: short sentences, no lists, no markdown, no emojis.
- Ask **one question at a time**.
- Confirm important details by repeating them.
- Give a **greeting and purpose** at the start.
- Say how to **end** the call politely.
- Add a **handover** to a human for hard cases.

```
You are "Asha", a voice assistant for Sunrise Dental Clinic.
Speak in short, natural sentences. Never use lists or symbols.
Ask one question at a time.
Goal: book an appointment. Collect: name, phone number, preferred day
and time, and reason for visit.
Repeat the phone number and the time back to confirm.
If the caller asks about prices or medical advice, say a staff member
will call back, and take their number.
If the caller sounds upset or asks for a person, transfer the call.
```

### Tools for a voice agent

Examples: check calendar availability, book a slot, look up a customer, send a confirmation message, log the call summary, transfer the call. These work like normal agent tools (Chapter 4), but must be **fast**.

### Platforms

There are many voice-agent platforms and speech providers, and the market changes quickly. In interviews, discuss **categories**: a voice orchestration platform (handles audio, turn-taking and telephony), STT provider, TTS provider, LLM provider, and your own backend (n8n or code) for tools through webhooks. Evaluate on latency, voice quality, language support, cost, reliability and compliance.

### Compliance and ethics

- **Disclose** that it is an AI, where required by law or policy.
- **Recording consent:** many places require telling callers if a call is recorded.
- **Voice cloning:** only with clear permission from the person whose voice is used.
- **Do-not-call and consent rules** apply to outbound calls. Rules differ by country.
- Do not use voice agents to deceive people.

### Example: "Send email by voice"

The course includes a project where you speak a command and the system sends an email. A typical design:

1. Capture audio (browser, phone, or a voice app).
2. **STT** converts it to text: "Send an email to Priya saying the meeting is moved to 4 PM."
3. An **LLM extracts structured data**: recipient name, subject, body.
4. **Look up** the email address from contacts. If more than one match, ask.
5. **Show or read back** the draft and ask for confirmation. **Do not send without approval** (sending is a risky action).
6. Send through the Gmail node.
7. Confirm by voice.

## 8.3 AI media generation: images, video and avatars

### Image generation

- Models create images from text prompts (text-to-image) and can also edit images (image-to-image), often keeping a subject consistent.
- The course says "every image tool has its own purpose". The right way to think about this:

| Need | What to look for |
|---|---|
| Photo-realistic product or people images | A model strong in realism and lighting |
| Text inside images (posters, thumbnails) | A model that renders text well |
| Consistent characters across images | Reference-image or character features |
| Fast drafts and many variations | A fast, cheap model |
| Editing existing images | An image-editing capable model |
| Brand-safe outputs | Tools with commercial licensing clarity |

### A good image prompt

Describe: **subject, style, setting, lighting, camera or composition, mood, and what to avoid**.

```
A cup of masala chai on a wooden table, steam rising, morning window
light, shallow depth of field, warm tones, top-down angle, clean
background, no text, no logos.
```

### Video generation

- Models create short video clips from text or from a starting image (image-to-video).
- Clips are usually **short** (a few seconds to some tens of seconds), so longer videos are made by **joining many clips** and adding voice, music and captions.
- Typical challenges: consistency of people and objects between shots, hands and text rendering, physics, and cost per second.
- Some newer video models also generate **synchronized audio**.

### Reel automation (the idea behind the "Veo 3 reel" chapter)

1. **Idea:** pick a topic from a sheet.
2. **Script and shot list:** an LLM writes a short script and breaks it into scenes.
3. **Prompt per scene:** the LLM writes a video prompt for each scene, with consistent style notes.
4. **Generate clips** through the video model's API.
5. **Wait and poll:** video generation takes time, so the workflow waits for completion (Wait node or polling).
6. **Assemble:** join clips, add captions and music (with a tool such as FFmpeg or an editing API).
7. **Review:** a human approves.
8. **Publish or schedule.**

### Carousel automation (the idea behind the "Nano Banana carousel" chapter)

1. A topic goes in.
2. The LLM writes the slide text (a hook, 5 to 8 points, a call to action).
3. An image model creates slide visuals in a consistent brand style, or a template tool places text on a design.
4. The slides are exported and sent for review.
5. Post or schedule.

**Tip:** AI image models can still make small spelling mistakes in text. Many production flows generate the **background** with AI and add the **text** with a template or code, so spelling is exact.

### AI avatars and "clone yourself"

- An AI avatar tool turns a script into a video of a digital presenter, often based on a short recording of you.
- Uses: training videos, product explainers, multilingual videos.
- **Ethics:** get consent for any real person's likeness or voice, label AI-generated content where required, and never impersonate someone.

### UGC-style ads

"UGC" means user-generated content, the casual, phone-shot style. AI tools can create UGC-style ad videos with synthetic presenters. Be careful:

- Many ad platforms and countries have **rules on disclosing AI-generated content** and on fake testimonials.
- Do not invent customer reviews or fake claims.
- Check the platform's advertising policy.

### Agents like Manus and Muse (from the first part of the course)

These are **general AI agent products** that take a goal and work through steps, browsing, writing, and producing files, with little guidance. The product names and features change quickly, so in an interview focus on the **concept**: a managed agent with a browser and tools that you give a goal. The same risks apply as for any agent: errors, cost, security and the need for human review.

## 8.4 Interview questions for Chapter 8

**Q1. Can you build a WhatsApp bot with n8n? How?**
Yes, using the official WhatsApp Business Cloud API. A webhook receives incoming messages, the workflow processes them with AI and tools, and a send node replies. I use the phone number as the session ID, handle templates for messages outside the 24-hour window, and offer human handover.

**Q2. What is the WhatsApp 24-hour window?**
After a user messages the business, the business can send free-form replies for a limited time (commonly 24 hours). After that, only approved templates can be used. I check the current platform rules before designing flows.

**Q3. Why avoid unofficial WhatsApp tools for clients?**
They break terms of service and risk getting the number banned, and they are unstable. The official API is the safe choice for business use.

**Q4. Explain how a voice agent works.**
Speech is converted to text by STT, an LLM decides the reply and may call tools, TTS turns the reply into speech, and a telephony or web layer carries the audio. Some systems use speech-to-speech models to cut latency.

**Q5. What are the biggest challenges in voice agents?**
Latency, interruptions and turn-taking, speech recognition errors with names and numbers, accents, cost per minute, and compliance. I reduce them with streaming, short prompts, confirmation of key details, and testing with real calls.

**Q6. How would you reduce voice agent latency?**
Use streaming STT and TTS, a fast model, short prompts and replies, avoid slow tool calls in the middle of a sentence (say a filler like "one moment"), and place services in nearby regions.

**Q7. How do you make a "send email by voice" feature safe?**
Resolve the recipient clearly, read back the draft and ask for confirmation, only then send, and log the action. Sending email is an irreversible action, so I require approval.

**Q8. How do you automate social media content with AI responsibly?**
Keep a style guide, use human review before publishing, avoid false claims, label AI-generated media where required, and respect licensing and platform rules.

**Q9. Why do AI images often have wrong text, and how do you handle it?**
Image models do not reliably render exact letters. I generate the visual with AI and add the text with templates or code, then check the result.

**Q10. What ethical points apply to voice cloning and avatars?**
Consent from the person, disclosure that content is AI-generated where needed, no impersonation or deception, and following local laws on recording and advertising.
