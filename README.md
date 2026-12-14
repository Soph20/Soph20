# Hi, I'm Soph 👋

**I design the systems around AI that you can trust, and make agents real teammates.** That's also how I build: I design the system, direct AI agents to write the code, and put checks, evals and guardrails around every step so it has to prove itself before it ships.

I'm a product builder. I've rolled out a logistics platform to stores across Mexico, run enterprise messaging APIs in France, and founded an AI startup for pet care.

👉 **[Try xkg](https://xkg.xmu.sh)** · [LinkedIn](https://linkedin.com/in/sofia-padron-valdez) · [Email](mailto:sofia@spvtechnology.com)

### Start here

| Project | The question I'm working on |
| --- | --- |
| [**xkg**](https://xkg.xmu.sh) | How can AI use what *you* learned, and know when to stay quiet? |
| [**xmu**](https://xmu.sh) | How do you get a team of AI agents to show proof before they hand off work? |

<details>
<summary><strong>What I can do</strong></summary>
<br>

- **Agent orchestration and harness design.** I design how a team of agents splits the work and hands it off, for example a workflow kept as data, so the process can change without rewriting the agents.
- **Evals and agent reliability.** I make "done" something you can check. An agent's report that it finished never counts: a separate check compares the claim against the actual change.
- **Safety and governance for agents.** I set the limits agents can't talk their way around: sandboxed commands, hard spending caps, and a separate identity for every agent.
- **Knowledge and retrieval for AI.** I design how AI finds and uses what people know, for example xkg's quote-checked captures, served to coding agents through MCP.
- **Product strategy, from zero to one.** I take an idea from problem to a shipped product, and I pause my own work when the evidence points somewhere else, like moving xmu from its runtime to the tools people already use.
- **AI-native delivery.** I write the spec and the rules, AI agents write the code, and every step has to prove itself before it ships. Each decision gets written down with the reasons behind it.

</details>

<br>

### How I got here

A while back, one of my AI engineer agents kept doing something strange. It would spot a security risk, an API key stored in plain text, warn me about it, and then build it anyway. I rewrote its instructions three times and got the same result every time.

The problem wasn't the prompt. My architect agent had already approved that design, and the engineer was told to follow the architect. Its safety rules lost to the org chart.

That's when it clicked for me: a model's answers can be unpredictable, but the rules, checks and handoffs around it don't have to be. Making agents work well together is a systems problem, not a prompt problem.

AI agents are becoming our teammates, but the tools around them were never built for teammates who aren't human. They don't know what you know, and they don't work the way you work. I'm building one answer for each.

<br>

<img src="assets/logos/xkg-rounded.svg" alt="xkg logo" width="44" height="44" />

### xkg

You know that moment when something at work reminds you of an article you read years ago, and it changes what you do next? AI doesn't get that moment with *your* experience. And if you have to say "remember that article I saved?", you've already done the hard part yourself.

**Today:** you save what you read and learn to a private GitHub repo you own. Every takeaway is tied to a quote that xkg checks against the source. Your coding agent can then search it and get briefed on the task at hand.

**Where it's going:** the work itself triggers the reminder, so nobody has to go looking. And when nothing useful fits, it stays quiet. Teaching AI when *not* to speak turns out to be the hard part.

<details>
<summary><strong>How it works</strong></summary>
<br>

<img src="https://raw.githubusercontent.com/xmu-labs/xkg/main/public/flow-workflow.svg" width="720" alt="Docs and notes, capture, GitHub Markdown, brief, plan, execute, mark applied" />

- **Checked, not guessed.** A takeaway only counts if the quote behind it really appears in the source. That's how it avoids making up what you "learned".
- **Every capture says when to use it.** Each one carries a short "use it when" line, so an agent can tell whether it fits the task in front of it.
- **Your knowledge stays yours.** It lives as plain Markdown in your own GitHub repo, and it works with the coding agents you already use.

</details>

[Try it](https://xkg.xmu.sh) · [Code](https://github.com/xmu-labs/xkg)

<br>

### xmu

AI models come and go. The way you build software shouldn't have to start over every time you switch. Today you end up carrying the whole process in your head: turning your standards into prompts, picking the right model for each job, double-checking every handoff.

**Today:** xmu gives your coding agent a whole team: a PM, an architect, QA, a reviewer and more. You talk to one of them, and it hands the work off. Each step has to show proof before the next one starts, like failing tests *before* any code gets written. Merging stays with you.

**Where it's going:** a team you can take to any model, one that learns from its mistakes. Later, a shared space where people and agents work on the same thing at the same time.

<details>
<summary><strong>How it works</strong></summary>
<br>

- **Agents ask for the kind of thinking they need, not a model.** That's what lets the same team move to a new model without starting over.
- **Every agent has its own identity.** Each one acts under its own name with short-lived, narrow access, so you can always see who did what.
- **Some doors only open for people.** No agent can merge or push to the main branch, however it's asked.
- **It started as a runtime.** I first designed xmu as an agent runtime in Rust. I paused it to bring the same team to the coding agents people already use, because shipping where people already are beats owning the engine. I'll pick it back up once the portable version feels great.

</details>

In the works at [xmu.sh](https://xmu.sh).

<br>

### Before this

I founded and built [HoliPet](https://app.holipet.io/demo), an AI assistant for pet care. [Forbes Centroamérica](https://forbescentroamerica.com/2025/07/17/pettech-una-industria-que-crece-y-representa-nuevas-oportunidades-de-negocio-en-latinoamerica/) quoted me in a piece about the pet tech scene in Latin America.

<br>

### Let's talk

I'd love to hear from you if you're building with agents, figuring out how to tell whether AI actually helped, or just have a strong opinion about when AI should keep quiet. I also want to hear if you think I'm asking the wrong question.

[LinkedIn](https://linkedin.com/in/sofia-padron-valdez) · [Email](mailto:sofia@spvtechnology.com)

I speak Spanish, English and French. 🇲🇽 🇺🇸 🇫🇷
