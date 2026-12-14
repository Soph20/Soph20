# Hi, I'm Soph

**I build AI that draws on what people have learned, and knows when to stay silent.**

Most AI tools are judged by what they say. I'm more interested in what they choose *not* to say, and in whether the things they do say actually make your work better.

I work end to end: I frame the question, design the system, direct AI agents to build it, and hold the result to evidence.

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

Today you can save knowledge to a private GitHub repo you own, search it, and get a briefing for the task at hand. It works with Claude Code, Codex, Cursor, Gemini CLI and Copilot. You choose the model, and xkg never sees your code. The goal: knowledge that compounds through application, not accumulation.

[Try it](https://xkg.xmu.sh) · [Code](https://github.com/xmu-labs/xkg) · [How it works](https://github.com/xmu-labs/xkg/blob/main/docs/how-it-works.md)

## Also building: xmu

**AI models will come and go. The engineering knowledge you build with them should stay with you.**

xmu turns your engineering workflow into an agentic team that learns how you build. You bring a problem, your way of doing things and a spending limit, and you talk to one agent, Lio. Lio challenges weak assumptions, recommends a model for each job and coordinates the specialists. You decide which models can run, what good work looks like and which decisions stay with you.

Switch providers and the team comes with you: its roles, skills, workflow, quality standards and the lessons you approved.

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
