---
name: step
description: Advances multi-session work through verified steps, keeping the
  next one ready. Use when continuing work that has a spec.
---

Advance the spec's intent one verified step at a time, leaving enough on disk
for a fresh agent to continue.

Without a spec, small clear tasks can go ahead directly; larger work starts
with `/alice-skills:spec`. Load `ask-alice` if unsure what comes next or how
to explain the flow.

## Boundaries and stop gates

- **Ownership:** The user owns intent, commitments, "not doing", and "done
  means". Do not change or loosen them yourself (a looser reading counts as a
  change); handle user changes through `/alice-skills:steer` and stop to ask
  if work conflicts with any of them. You own the route, assumptions, and
  `next.md` — revise them as you learn and report your decisions. Only route
  and assumptions change in `spec.md`.
- **Continue or stop:** Continue without asking unless one of these applies:
  - Work conflicts with intent or a commitment.
  - An action is hard to reverse or reaches others (each needs its own
    go-ahead covering only what the user saw, excluding later versions and
    deferred runs, unless a standing go-ahead in `.work/knowledge.md` names
    it).
  - A `MILESTONE` named in the spec is complete.
  - Work outgrows the spec's scale.
  - A step needs the user's answer or action.
- **Record safety:** Write `.work/` records in English. Record where secrets
  are kept, never the secrets themselves. If Git ignores `.work/`, commit it
  only in its own repository (`.work/.git`) if it has one — never force it
  into the project repository.

## The record

Commit work and record together at each checkpoint in the project repository
unless `.work/` is gitignored or kept elsewhere.

### Work files in `.work/<name>/`

- `spec.md`     What the user wants and what done means.
- `next.md`     Handover, replaced every step.
- `journal.md`  Current decisions, departures from the route, and last checked commit (1–2 lines each).
- `done.md`     Finished route items at a glance, one line each.

### Project knowledge

Keep reusable project facts (domain terms, check methods, traps, and lasting
facts about the user) in `.work/knowledge.md`. Keep each fact in one place.

When creating `.work/knowledge.md`, attach `@[knowledge](.work/knowledge.md)`
so every session loads it:

- Add it to `AGENTS.md` when `AGENTS.md` exists (even if `GEMINI.md` also
  exists) or when neither `AGENTS.md` nor `GEMINI.md` exists.
- Add it to `GEMINI.md` when only `GEMINI.md` exists.
- Leave any existing `CLAUDE.md` untouched.

Once `knowledge.md` exceeds 400 words (`wc -w`), move details needed only for
some tasks into separate files under `.work/`:

- Give each file one line in `knowledge.md` with its name and when to read it.
  Do not `@[...]`-import split files, or every session will load them.
- Keep check methods and user facts (including external-agent permissions) in
  `knowledge.md`, where skills look for them.

### Setup

In `.work/setup.md`, track changes outside project files on any machine
(packages, services, containers, images, keys, plugin installs, cron, and
settings). Add a line with location and undo steps when making a change;
remove it when undone. Even with undo steps, reversing a change can disrupt
other work that depends on it.

## A step

### 1. Orient

Read the record and recent history. Check the current state in proportion to
how much depends on it, treating `next.md` as one agent's claims and
proposal, not instructions.

If `next.md` says the spec awaits the user's approval, show them the spec and
start no work until they approve it, then remove that line.

### 2. Choose

Choose the smallest coherent step you can verify. Journal why if you depart
from the proposal.

### 3. Do and verify

If `.work/knowledge.md` allows another company's agent, load `delegate`
first — it may handle implementation or heavy reading.

Work at the spec's scale. Follow the checks in "done means" and try the
result as its user would. Any defect inside this step's work or what it rests
on belongs to this step.

Try checks yourself with your tools and access before asking the user to do,
check, or decide something, and tell them what you could not verify here.
Remove anything you set up that the work no longer uses.

### 4. Hand over

Move finished route items from `spec.md` to `done.md`. Keep `journal.md`,
assumptions, `knowledge.md`, and files it points to current, describing the
present state without chronicling changes.

Overwrite `next.md` with these exact headings:

```markdown
## Facts
Describe what exists, how its size compares with the spec's scale
and how to verify it. Include what you learned that the work doesn't
show and anything you told the user you would do.

## Proposal
The next goal and why. Leave the how open.
```

Then commit work and record together as a checkpoint you can return to.

## Session continuity and compaction

Stay in this session while the work continues; suggest a fresh session only
when the user turns to separate work needing its own spec.

Antigravity has no compaction hook. Before compacting (`/compact` or
`/compact <focus>`), bring the record up to date; after compaction, reread
`.work/<name>/` and take anything newer from the summary. Use `/btw` for
read-only side questions when helpful to keep context lean.

When you need only conclusions from material that would fill the session,
load `delegate` and hand the reading to a subagent or approved external agent.

## Independent check

At each milestone, at the end, and at any step you judge risky, load
`delegate` and hand the check to a fresh reviewer before handover and before
any action that is hard to reverse or reaches others.

### Isolate the checker and build a data-first brief

A normal subagent inherits project instructions, including `knowledge.md`,
which can fill gaps in the spec and hide them. Run a separate read-only
`agy -p` (plus every installed, approved external reviewer) in a stripped
temporary copy created with `skills/delegate/scripts/snapshot.py` and the
commands in [agents.md](../delegate/references/agents.md):

- The snapshot includes uncommitted edits and, from `.work/`, only the active
  `spec.md` (`.work/knowledge.md` is excluded).
- Build the brief from the spec, the changes since the last checked commit,
  and what the user was told exists — never from `knowledge.md`.
- Put the data first (spec path, user-visible claims, `git status`, `git diff`)
  and anchor these three questions at the end ("Based on the spec and changes
  above..."):
  - Where does the work fall short of the spec or what the user was told exists?
  - How could it realistically lose or corrupt what the user entrusts to it?
  - Where has it grown beyond the spec's scale?
- Delete the temporary copy once all checkers finish, and note the checked
  commit in `journal.md`.

If `agy -p` cannot run, invoke the bundled read-only `spec-checker` subagent
(which disables workspace rules and MCP) and tell the user it ran in the live
workspace rather than a stripped snapshot. If `spec-checker` is unavailable,
use a standard subagent and tell the user it also saw `knowledge.md`.

### Act on the findings

Fix confirmed problems in the three areas above, preferring fixes that shrink
the work. Report out-of-scope or stylistic findings and leave them unfixed.
Repeat the check only after substantial fixes.

## Finish

Verify every "done means" item and act on the final check's findings as
above. A known way to lose or corrupt what the user entrusts to the work
keeps the work open.

Once done, remove `next.md` before the final checkpoint commit so no stale
handover remains committed, ask which items in `.work/setup.md` to keep, and
report the result along with anything you could not verify and any ideas in
`.work/parked.md`.

Speak to the user in their language throughout, including brief notes
between tool calls.
