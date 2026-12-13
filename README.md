# Hi, I'm Soph

**I build the systems that let people and AI agents do real engineering work together: governed, shared, and informed by what the team already knows.**

I work end to end. I frame the problem, design the architecture and its contracts, direct AI agents to build it, review the code, and hold the result to evidence.

## What I'm building

Three projects, one system. Each answers a different question about humans and agents working together.

```mermaid
flowchart LR
    K["<b>xkg</b><br/>What does the team know?<br/><i>knowledge layer</i>"]
    H["<b>xmu</b><br/>How does the team work?<br/><i>agent harness</i>"]
    R["<b>xmu runtime</b><br/>Where does the work run, safely and together?<br/><i>execution core</i>"]
    K -- "briefs agents with<br/>the right knowledge" --> H
    H -- "runs on" --> R
    H -. "what gets applied<br/>sharpens the next briefing" .-> K
```

| Layer | Project | Status |
|---|---|---|
| Knowledge | **xkg**: your outside knowledge, applied where it fits in your code | Live · open source (MIT) · [xkg.xmu.sh](https://xkg.xmu.sh) |
| Harness | **xmu**: a full engineering team for any coding agent | In development · [xmu.sh](https://xmu.sh) |
| Runtime | **xmu runtime**: a governed, multiplayer execution core in Rust | In development |

<p align="left">
  <img src="assets/logos/xkg-rounded.svg" alt="xkg logo" width="48" height="48" />
</p>

### xkg: learn it once, your AI applies it

We acquire far more knowledge than we apply. xkg captures what you read (articles, docs, talks, notes) into a private GitHub repo you own, matches it to the repos and files where it could change something, and has your coding agent offer it at the start of your next session. It works over MCP with Claude Code, Codex, Cursor, Gemini CLI and Copilot.

The question behind it: *how do we raise the odds that acquired knowledge gets applied at the right moment, by humans and by AI?*

Design choices I'd defend:

- **Every claim carries its receipt.** Each takeaway is backed by an exact quote, and xkg checks that the quote really is in the source.
- **xkg never sees your code.** Matching uses file and function names at most. Your agent reads the code locally and asks before changing anything.
- **Only a commit counts as an apply.** "Interesting" is not the metric. Knowledge counts when it changes the work.
- **Learning without a model.** Applies, refusals and reverts are counted per file and repo, and every count halves every 30 days. It's cheap, explainable and easy to audit.

[Try it](https://xkg.xmu.sh) · [Code](https://github.com/xmu-labs/xkg) · [How it works](https://github.com/xmu-labs/xkg/blob/main/docs/how-it-works.md) · [npm](https://www.npmjs.com/package/@xmu-labs/xkg)

### xmu: make any coding agent work the way you do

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

<p align="left">
  <img src="assets/logos/holipet-rounded.svg" alt="HoliPet logo" width="48" height="48" />
</p>

### HoliPet

An AI assistant that helps people care for their pets. I founded and built it. Forbes Centroamérica mentioned it and quoted me in an article on pet care businesses in Latin America.

[Demo](https://app.holipet.io/demo) · [Forbes article](https://forbescentroamerica.com/2025/07/17/pettech-una-industria-que-crece-y-representa-nuevas-oportunidades-de-negocio-en-latinoamerica/)

## How I approach problems

1. **Start with the hardest assumption.** I test it against a simpler approach before building anything around it.
2. **Design the seams first.** Contracts, permissions and failure modes come before features, because they are the expensive parts to change later.
3. **Make tradeoffs explicit.** Each decision gets written down with the options I rejected and why.
4. **Require evidence.** "Done" means tests, a check or a measured outcome, never a claim.
5. **Adapt the tool to the person.** You own the workflow, your data stays yours, and you choose the models.

## Get in touch

I like talking about agent governance, knowledge that compounds, and how teams of humans and agents should share work.

[LinkedIn](https://linkedin.com/in/sofia-padron-valdez) · [Email](mailto:sofia@spvtechnology.com)

I speak Spanish, English and French.
