# Hi, I'm Soph

**I'm a builder who thinks in systems.** When I look at a problem, I look for the loop behind it: what goes in, what comes out, what feeds back, and where it quietly breaks. I design the seams first (contracts, permissions, failure modes), then direct AI agents to build the rest, and I hold the result to evidence.

Right now I'm pointing that lens at one question: **how should people and AI actually work together?** Two projects came out of it.

<p align="left">
  <img src="assets/logos/xkg-rounded.svg" alt="xkg logo" width="48" height="48" />
</p>

## xkg: give your AI the moment of "wait, this reminds me of something"

A detail in today's work brings back something you learned years ago, and you change course before you make a mistake. That moment of recognition is one of the most valuable things a person brings to their work. AI doesn't have it for *your* experience.

The model brings what it learned in training. You bring the articles, conversations, observations and experiences you choose to share. **xkg is a personal knowledge engine designed to recognize when one of them matters, bring it into the conversation with its source, and stay quiet when it adds nothing.**

> The work itself should trigger the connection. Neither you nor your agent should have to remember what to look for.

```mermaid
flowchart LR
    C["You learn something"] --> Q["Later, a detail<br/>in your work"]
    Q --> E{"Does anything you<br/>learned change<br/>this decision?"}
    E -- "yes" --> S["Bring it back,<br/>with its source and why"]
    E -- "no" --> Z["Stay silent"]
```

The questions I'm working on:

- **Can a cue in ordinary work trigger recall, the way it does for people?** Nobody should have to ask.
- **How do you recognize an analogy, not just a keyword?** A lesson from an animal shelter can fit an agent workflow that shares none of its words.
- **When has an AI earned the right to interrupt you?** A weak reminder costs attention and can nudge a decision the wrong way.
- **How do you prove a reminder made the work better,** beyond what the same agent would have done anyway?

**What it does today**
- Save articles, docs, notes and transcripts from the web app or your coding agent. Every takeaway is backed by a quote that xkg checks is really in the source.
- Your knowledge lives as plain Markdown in a private GitHub repo you own. You choose the AI model, and xkg never sees your code.
- Your agent can search it and ask for a briefing on the task at hand. One command sets it up for Claude Code, Codex, Cursor, Gemini CLI and Copilot.

**Where it's going**
- Recall triggered by the work itself: a detail in an ordinary message brings back the right experience before your agent settles on a plan, and nothing at all when it adds nothing.
- Knowledge that compounds through application, not accumulation. What you used, rejected or corrected sharpens the next recall.
- The long game: a future where AI can keep drawing on the experience of the humans it works with. Human intelligence, augmented rather than replaced.

[Try it](https://xkg.xmu.sh) · [Code](https://github.com/xmu-labs/xkg) · [How it works](https://github.com/xmu-labs/xkg/blob/main/docs/how-it-works.md)

## Also building: xmu

**AI models will come and go. The engineering knowledge you build with them should stay with you.**

xmu turns your engineering workflow into a team of AI agents that works the way you do.

**What it does today**
- One command installs a full team into your coding agent (OpenCode first): product manager, architect, engineer, developer, QA, tech lead, technical writer and more. Every agent and skill is plain Markdown you can read and adapt.
- You talk to one agent, Lio. Lio challenges weak assumptions and hands the work to the specialists.
- You pick the model for each agent. The work moves through stages that each need evidence before the next one starts.
- The irreversible steps stay with a human: no agent can merge or push to `main`, and each agent acts on GitHub under its own identity with narrowly scoped access.

**Where it's going**
- **A team you can take across models.** Switch providers and keep your roles, skills, quality standards and the lessons you approved. Lio recommends a model for each job within your budget and tells you what passed, what it cost and what still needs your judgment.
- **A team that learns.** When a ticket misses, the team works out which decision caused it, and a later run tests whether the lesson helped.
- **Multiplayer.** Today every AI coding agent works in its own isolated session. The goal is one shared, governed workspace where people and agents, using different tools, join the same live work. They follow it, redirect it and hand it off, with clear permissions and full visibility.

It's in development, at [xmu.sh](https://xmu.sh).

## Before this: HoliPet

<p align="left">
  <img src="assets/logos/holipet-rounded.svg" alt="HoliPet logo" width="48" height="48" />
</p>

HoliPet is an AI assistant that helps people care for their pets. I founded and built it, and Forbes Centroamérica quoted me in a piece on pet care businesses in Latin America.

[Demo](https://app.holipet.io/demo) · [Forbes article](https://forbescentroamerica.com/2025/07/17/pettech-una-industria-que-crece-y-representa-nuevas-oportunidades-de-negocio-en-latinoamerica/)

## How I think

- **Start with the hardest assumption.** Test it against something simpler before building anything around it.
- **Design the seams first.** Contracts, permissions and failure modes are the expensive parts to change later.
- **Evidence over claims.** "Done" means something was checked.
- **The tool adapts to the person.** You own the workflow and the data, and you choose the models.

## Let's talk

If any of these questions keep you up at night too, I'd love to hear from you. Maybe you're building agents, studying how people and AI decide together, or hiring for that work. Or maybe you just think I'm asking the wrong question.

**[LinkedIn](https://linkedin.com/in/sofia-padron-valdez) · [Email](mailto:sofia@spvtechnology.com)**

I speak Spanish, English and French. 🇲🇽 🇺🇸 🇫🇷
