# Hi, I'm Soph

**I'm a builder who thinks in systems.** When I look at a problem, I look for the loop behind it: what goes in, what comes out, what feeds back, and where it quietly breaks. I design the seams first (contracts, permissions, failure modes), then direct AI agents to build the rest, and I hold the result to evidence.

Right now I'm pointing that lens at one question: **how should people and AI actually work together?** Two projects came out of it. I'm taking both from research question to architecture to product: **xkg**, a knowledge engine for people working with AI, and **xmu**, an engineering team of AI agents.

## Where I go deep

| | What it looks like in my work |
|---|---|
| **Agent orchestration** | A lead agent frames the work and delegates to specialists. Each specialist has its own tools, skills and model, and all of them share one budget and hand work over through explicit contracts. |
| **Evaluation** | Evals that ask harder questions than "was it relevant?": does the system stay silent when nothing fits, and did it beat what the same agent would have done without it? |
| **Retrieval and memory** | Matching on the *situation* and its structure, not on keywords. Every claim is tied to a quote that's checked against its source. |
| **Governance and safety** | Evidence gates before merge, a separate GitHub identity per agent with short-lived scoped tokens, OS-level sandboxing, and budgets that fail closed. |
| **Architecture** | A Rust execution core and a TypeScript product plane behind one language-neutral contract. Agents are defined as data, independent of any model. MCP servers and CLIs that plug into the tools developers already use. |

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

**What it does today**
- Save articles, docs, notes and transcripts from the web app or your coding agent. Every takeaway is backed by a quote that xkg checks is really in the source, plus a "Use it when" line that describes the situation it fits, never its topic.
- Your knowledge lives as plain Markdown in a private GitHub repo you own. You bring your own model key, and xkg never sees your code.
- An MCP server and a one-command CLI connect it to Claude Code, Codex, Cursor, Gemini CLI and Copilot, so your agent can search your knowledge and get a briefing for the task at hand.

**Where it's going**
- **Recall triggered by the work itself.** A detail in an ordinary message brings back the right experience before your agent settles on a plan, and nothing at all when it adds nothing.
- **Knowledge that compounds through application, not accumulation.** What you used, rejected or corrected sharpens the next recall.
- **The long game:** AI that keeps drawing on the experience of the humans it works with. Human intelligence, augmented rather than replaced.

**The research questions underneath**
- Can a cue in ordinary work trigger recall, the way it does for people? This draws on research on involuntary retrieval and pattern completion.
- How do you recognize an analogy and not just a keyword match? This draws on analogical transfer, from Gick and Holyoak.
- When has an AI earned the right to interrupt you? A weak reminder costs attention and can nudge a decision the wrong way.
- How do you prove a reminder made the work better, beyond what the same agent would have done anyway?

[Try it](https://xkg.xmu.sh) · [Code](https://github.com/xmu-labs/xkg) · [How it works](https://github.com/xmu-labs/xkg/blob/main/docs/how-it-works.md)

## xmu: an engineering team you can take across models

**AI models will come and go. The engineering knowledge you build with them should stay with you.**

xmu turns your engineering workflow into a team of AI agents that works the way you do.

**What it does today**
- One command installs a full team into your coding agent (OpenCode first): product manager, architect, engineer, developer, QA, tech lead, technical writer and more.
- You talk to one agent, Lio. Lio challenges weak assumptions, plays back the objective and hands the work to the specialists.
- The work runs through stages from intake to "watch and learn". Each stage closes at a gate that needs evidence: a PM sign-off, a failing test suite *before* the build, a QA report tied to the exact commit.
- The irreversible steps stay human. No agent can merge or push to `main`. Each agent acts on GitHub as its own app, with a one-hour token scoped to one repository and the rights that call needs.

**Under the hood**
- Agents and skills are versioned data, plain Markdown with a closed schema. An agent declares the *reasoning it needs*, never a model, so you bind the model and the team outlives any one provider.
- The workflow itself is data. The same definition drives the agents and the check at merge, so the process can't drift from what's enforced.

**Where it's going**
- **Portable across models.** Switch providers and keep your roles, skills, standards and the lessons you approved. Each replacement model has to pass the same role criteria first.
- **A team that learns.** When a ticket misses, the team traces which decision caused it, and a later run tests whether the lesson helped.
- **Multiplayer.** Today every AI coding agent works in its own isolated session. The goal is one shared, governed workspace where people and agents, using different tools, join the same live work. They follow it, redirect it and hand it off, with clear permissions and full visibility.

In development, at [xmu.sh](https://xmu.sh).

## Before this: HoliPet

<p align="left">
  <img src="assets/logos/holipet-rounded.svg" alt="HoliPet logo" width="48" height="48" />
</p>

I founded and built HoliPet, an AI assistant that helps people care for their pets. Forbes Centroamérica quoted me in a piece on pet care businesses in Latin America.

[Demo](https://app.holipet.io/demo) · [Forbes article](https://forbescentroamerica.com/2025/07/17/pettech-una-industria-que-crece-y-representa-nuevas-oportunidades-de-negocio-en-latinoamerica/)

## How I build

- **Start with the hardest assumption.** Test it against something simpler before building anything around it.
- **Decide what would change my mind, before I build.** Every release has a gate and the evidence that would pass it.
- **Kill my own features when the evidence says so.** Shipping less beats shipping noise.
- **Write the decision down.** Each decision gets a record of the options I rejected and why.
- **The tool adapts to the person.** You own the workflow, the data and the choice of model.

## Let's talk

I'd love to talk if you're building agents, designing evals for them, studying how people and AI decide together, or hiring for that work. The same goes if you think I'm asking the wrong question.

**[LinkedIn](https://linkedin.com/in/sofia-padron-valdez) · [Email](mailto:sofia@spvtechnology.com)**

I speak Spanish, English and French. 🇲🇽 🇺🇸 🇫🇷
