# Loop engineering — design the system that prompts the agent

> "You shouldn't be prompting coding agents anymore. You should be designing
> loops that prompt your agents." — Peter Steinberger, via
> [Addy Osmani, *Loop Engineering*](https://addyosmani.com/blog/loop-engineering/)

This repo is a loop, not a prompt collection. The master prompt is one turn;
the loop is what finds work, hands it out, checks it, remembers, and decides
what's next — while you stay the engineer. Osmani's five pieces + state map
onto this setup like this:

| Loop primitive | Job | In this repo |
|---|---|---|
| **Automations** | Discovery + triage on a schedule | Weekly research sweep, human-approved (`docs/research/`); your project's CI/issue triage automation |
| **Worktrees** | Parallel agents don't collide | One slice = one branch = one worktree (master prompt Step 3) |
| **Skills** | Project knowledge, written once | Matt Pocock skills + pstack routed per phase (`docs/skills-stacks.md`) |
| **Plugins / connectors** | Loop touches real tools (MCP) | Issue tracker, CI, chat — so the loop opens the PR and links the ticket, not just says "here's a fix" |
| **Sub-agents** | Maker ≠ checker | Orchestrator / worker / verifier / **reviewer** / judge / memory (`templates/.claude/agents/`) |
| **State** | What's done, what's next, on disk | AGENTS.md learned rules, task ledger, research notes. The agent forgets; the repo doesn't |

## Rules that keep a loop honest

1. **Verifiable stop condition.** Every loop run gets a `/goal`-style
   condition a *separate* checker can grade ("tests in X pass and lint is
   clean"), never "looks done". Maker/checker split applies to stopping too.
2. **Triage inbox, not noise.** Automations that find nothing archive
   themselves; findings worth doing become slices; anything the loop can't
   handle lands in front of a human with evidence. (Our weekly sweep: ranked
   proposals, human approves before anything changes.)
3. **Review bandwidth is the ceiling.** Worktrees remove mechanical
   collisions; *your* review capacity decides how many parallel agents you
   can actually run. Fan out past it and quality, not speed, is what scales.
4. **Token costs are real.** Loops and sub-agents burn multiples of a single
   session. Spend independence where a second opinion pays: verification,
   code review, judging. Cap fan-out and repair rounds (here: ≤2, then
   escalate).
5. **Comprehension debt is the failure mode.** The faster the loop ships
   code you didn't write, the faster your understanding rots — unless you
   read what it made. The human packet + code-review step exist so you do.
6. **No cognitive surrender.** Designing the loop is the cure when done
   with judgment, the accelerant when done to avoid thinking. Same loop,
   opposite outcomes; the difference is the engineer. Direct prompting is
   still effective — balance, not dogma.
7. **State on disk, intent in skills.** Conventions and "we don't do it
   like this because of that incident" written once where every run reads
   them, so the loop compounds instead of re-deriving your project cold.

## One loop, concretely
Morning automation triages yesterday's CI failures + open issues into a
state file → each worthwhile finding gets an isolated worktree and a worker
→ verifier runs the gate → reviewer does Standards + Spec → judge scores →
connectors open the PR and update the ticket → human reviews the packet and
merges → memory step writes the lesson back. You designed it once; you
prompted none of the steps. Same shape in Claude Code, Codex, Cursor, Grok —
the primitives converged, so design the loop, not the tool incantation.

Source: Addy Osmani, *Loop Engineering*,
https://addyosmani.com/blog/loop-engineering/ (summarized in our own words;
quotes attributed). Related: his agent harness engineering, factory model,
comprehension debt, and cognitive surrender essays.
