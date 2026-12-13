# Hi, I'm Soph

**I build AI systems that know when to speak and when to stay silent.**

I work end to end. I frame the research question, design the architecture and its contracts, direct AI agents to build it, review the code, and hold the result to evidence.

<p align="left">
  <img src="assets/logos/xkg-rounded.svg" alt="xkg logo" width="48" height="48" />
</p>

## xkg: a knowledge engine for people working with AI

> *How can humans and AI keep drawing on what people have learned, and apply it when it becomes relevant?*

We acquire far more knowledge than we ever apply. A second brain stores what you read. It still waits for you to remember that it exists and to search for it at the right moment, and that's the part people are bad at.

xkg goes after that part. It brings back what you learned when the work in front of you calls for it, without anyone having to search. That includes a principle from an entirely different field that fits today's problem.

[Try it](https://xkg.xmu.sh) · [Code](https://github.com/xmu-labs/xkg) · [How it works](https://github.com/xmu-labs/xkg/blob/main/docs/how-it-works.md) · [npm](https://www.npmjs.com/package/@xmu-labs/xkg)

### The loop

```mermaid
flowchart LR
    C["<b>Capture</b><br/>source-checked quote<br/>+ 'Use it when' line"] --> Q["<b>Cue</b><br/>a task or decision<br/>comes up"]
    Q --> E["<b>Evaluate</b><br/>structural fit,<br/>not word overlap"]
    E --> R{"Anything<br/>truly useful?"}
    R -- "yes" --> S["<b>Surface</b> up to 3,<br/>with source and why"]
    R -- "no" --> Z["<b>Stay silent</b>"]
    S --> U["<b>Use</b><br/>you and your agent decide"]
    U -. "learn from use" .-> C
```

**Live today:** capture from the web app or any MCP agent, with every takeaway backed by a quote that xkg checks is really in the source. Captures go to a private GitHub repo you own. It sets up five coding agents with one command (`npx @xmu-labs/xkg init`): Claude Code, Codex, Cursor, Gemini CLI and Copilot. It also has briefing and search.

**What I'm researching now:** recall triggered by context. The system recognizes the moment by itself and decides whether anything you know is worth an interruption.

### Design choices I'd defend

- **xkg has to earn the right to interrupt.** Silence is a feature. A weak reminder costs attention and can bias a decision. So I measure abstention model by model, and automatic recall stays off until a model reliably stays quiet when nothing fits.
- **Relevance isn't value.** Finding a matching capture, knowing when to stay quiet and actually improving a decision are three different outcomes, and I measure them separately. The north star is decisions that got better because of recall, compared with working without it. Opening a capture doesn't count.
- **Structure over surface.** The "Use it when" line describes the *situation* a capture helps with, never its topic. That way an idea can come back in a different field, and look-alikes that share only words get rejected.
- **Every claim carries its receipt.** Quotes are checked at capture time, sources are kept, and fabricated evidence has zero tolerance.
- **Your knowledge, your keys, your code stays home.** The captures live in your repo. You pick the model provider and pay it directly. xkg never sees your code, only file and function names at most.
- **Grounded in cognitive science.** Encoding specificity, analogical transfer (Gentner; Gick and Holyoak) and the cost of retrieval shape the hypotheses. Experiments decide what ships.

## Also building: xmu

The other half of my work is about how humans and agents share engineering work safely. It's in development, at [xmu.sh](https://xmu.sh).

### xmu harness: make any coding agent work the way you do

One coding agent is a developer. xmu gives it a team: product manager, architect, engineer, developer, QA, tech lead, technical writer and more. That's 12 agents and 76 skills, all plain Markdown you can read and adapt. You talk to one of them, Lio, and Lio hands the work to the others. One command packs the team into the host coding agent (OpenCode today).

Work moves through 11 stages, from intake to "watch and learn". Each stage closes at a gate that needs evidence: a PM sign-off, a red test suite before the build, a QA report that names the head commit.

Design choices I'd defend:

- **Agents declare needs, never models.** An agent says it needs deep, moderate or light reasoning. You bind the model, so the team outlives any single model.
- **Least privilege by default.** Each agent is its own GitHub app. A token lasts one hour, covers one repository and only the rights that call needs, and the model never sees it.
- **Humans keep the irreversible steps.** No agent can merge, push to `main` or force-push. Approving stays yours.

### xmu runtime: governed, multiplayer execution

The runtime is where agent work runs. It is designed from its first contract so that several people and agents can watch one live run and, with permission, redirect it.

Design choices I'd defend:

- **Two planes, one contract.** A Rust execution core and a TypeScript control plane meet only at a frozen, language-neutral JSON Schema contract. Any piece can move between Rust and TypeScript without breaking what's around it.
- **One append-only event log** is the audit trail, the run record and the live feed for whoever joins. It records behavior, never raw content or secrets.
- **Budgets fail closed.** When a ceiling on turns, tool calls or spend is reached, the run stops with a reason from a closed set.
- **No join by link.** A participant joins only with an explicit, revocable grant (`observe` or `steer`), and granting is itself an event in the log.
- **Sandboxed by the OS** (bubblewrap on Linux, `sandbox-exec` on macOS), with 2,000+ Rust tests behind it.

## Founded before: HoliPet

<p align="left">
  <img src="assets/logos/holipet-rounded.svg" alt="HoliPet logo" width="48" height="48" />
</p>

An AI assistant that helps people care for their pets. I founded and built it. Forbes Centroamérica mentioned it and quoted me in an article on pet care businesses in Latin America.

[Demo](https://app.holipet.io/demo) · [Forbes article](https://forbescentroamerica.com/2025/07/17/pettech-una-industria-que-crece-y-representa-nuevas-oportunidades-de-negocio-en-latinoamerica/)

## How I approach problems

1. **Start with the hardest assumption.** I test it against a simpler approach before building anything around it.
2. **Design the seams first.** Contracts, permissions and failure modes come before features, because they are the expensive parts to change later.
3. **Make tradeoffs explicit.** Each decision gets written down with the options I rejected and why.
4. **Require evidence.** "Done" means tests, a check or a measured outcome, never a claim.
5. **Adapt the tool to the person.** You own the workflow, your data stays yours, and you choose the models.

## Get in touch

I like talking about when AI should stay silent, how to evaluate whether an agent made the work better, and how humans and agents should share work.

[LinkedIn](https://linkedin.com/in/sofia-padron-valdez) · [Email](mailto:sofia@spvtechnology.com)

I speak Spanish, English and French.
