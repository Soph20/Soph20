# Hi, I'm Soph

**I build AI that knows when to speak and when to stay silent.**

Most AI tools are judged by what they say. I'm more interested in what they choose *not* to say, and in whether the things they do say actually make your work better.

I work end to end: I frame the question, design the system, direct AI agents to build it, and hold the result to evidence.

<p align="left">
  <img src="assets/logos/xkg-rounded.svg" alt="xkg logo" width="48" height="48" />
</p>

## xkg: what if everything you've learned showed up exactly when you need it?

You read a paper, a post or a talk that changes how you think. Three months later you hit the problem it would have solved, and you've forgotten it ever existed.

A second brain stores what you read. **xkg tries to recognize the moment it matters.** That includes the idea from a completely different field that happens to fit today's problem. Then it hands that knowledge to you and your AI agent, with the source to prove it.

```mermaid
flowchart LR
    C["You learn something"] --> Q["Later, a problem<br/>comes up"]
    Q --> E{"Is anything you<br/>learned worth<br/>interrupting for?"}
    E -- "yes" --> S["Bring it back,<br/>with its source and why"]
    E -- "no" --> Z["Stay silent"]
```

The questions I'm working on:

- **When has an AI earned the right to interrupt you?** A weak reminder isn't harmless. It costs attention and can nudge a decision the wrong way.
- **How do you recognize an analogy, not just a keyword?** The most useful knowledge often comes from a field that shares no words with your problem.
- **How do you prove a reminder made the work better?** Finding a relevant note is easy. Changing a decision for the better is the real test.

Your captures live in a GitHub repo you own. You choose the AI model, and xkg never sees your code. It's live and open source, and it works with Claude Code, Codex, Cursor, Gemini CLI and Copilot.

[Try it](https://xkg.xmu.sh) · [Code](https://github.com/xmu-labs/xkg) · [How it works](https://github.com/xmu-labs/xkg/blob/main/docs/how-it-works.md)

## Also building: xmu

**What would it take to trust a team of AI agents with real engineering work?**

xmu gives a coding agent a whole team: product manager, architect, engineer, QA, reviewer and more. Each stage of the work has to show evidence before the next one starts. Underneath is a runtime where several people and agents can share one live session. Every action is recorded, budgets stop a run when they're reached, and the steps that can't be undone stay with a human.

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
