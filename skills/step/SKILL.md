---
name: step
description: Advances multi-session work through verified steps, keeping the
  next one ready. Use when continuing work that has a spec.
---

Advance the spec's intent one verified step at a time.
Leave enough on disk for a fresh agent to continue.

Without a spec, do small tasks directly. Larger work starts with `/spec`.
Load `ask-alice` if unsure what comes next or how to explain the flow.

## The record

Write the record in English. Commit it at each checkpoint in the project
repository unless kept elsewhere. A gitignored `.work/` goes only to its
own repository if it has one. Never force it into the project repository.
Record where secrets live, never their values.

### Work files in `.work/<name>/`

- `spec.md`     What the user wants and what done means.
- `next.md`     Handover, replaced every step.
- `journal.md`  Current decisions and departures from the route, 1-2 lines each.
- `done.md`     Finished route items at a glance, one line each.

### Project knowledge

Keep facts other work needs in `.work/knowledge.md`, each in one place.
Include domain terms, checks, traps and lasting facts about the user.
On creation, add `@.work/knowledge.md` to the project's `CLAUDE.md`.

Every session loads it. Above 400 words (`wc -w`), move details only some
work needs to separate files under `.work/`. Leave one line per file naming
it and when to read it. An `@` import would load it every session.

Keep check methods and user facts, including permissions, in the knowledge
file itself. Skills look for them there.

### Setup

In `.work/setup.md`, track changes outside project files on any machine,
including packages, services, containers, images, keys and settings.
Add one line per change with its location and how to undo it.
Remove the line once the change is gone. Even with undo instructions,
reversing a change can disrupt other work that depends on it.

## Authority

You own the route, assumptions and `next.md`. Revise them as you learn
and report your decisions.

The user owns intent, commitments, "not doing" and "done means".
Handle their changes through `/steer`. Stop and ask if work conflicts
with any of these. A looser reading counts as a change.

Otherwise only the route and assumptions change in the spec.
Keep plans, findings and status in the journal, `next.md` or the work.

## A step

### 1. Orient

Read the record and recent history. Check current state in proportion
to how much depends on it. Treat the handover as one agent's claims
and proposal, not instructions.

### 2. Choose

Take the smallest coherent step you can verify.
Journal why if you depart from the proposal.

### 3. Do and verify

If `.work/knowledge.md` allows another company's agent, load `delegate`
first. It may handle implementation.

Work at the spec's scale. Check "done means" and test as the user would.
Look at the rendered result for anything users will see on a screen or page.
Even correct source and text can display incorrectly.

Defects in this work or what it relies on belong to this step.
Tell the user what you can't verify here. Before asking them to do,
check or decide something, try it yourself with available tools and access.
Remove anything you set up that the work no longer uses.

### 4. Hand over

Move finished route items from the spec to `done.md`.
Keep the journal, assumptions, knowledge file and files it points to
current. Describe the present state without chronicling changes.

Overwrite `next.md` with this handover.

```markdown
## Facts
What exists, how its size compares with the spec's scale, how to verify it,
what you learned that the work doesn't show and any promises to the user.

## Proposal
The next goal and why. Leave the how open.
```

Then commit work and record together as a checkpoint you can return to.

## Continue or stop

Continue without asking unless one of these applies.

- Work conflicts with intent or a commitment.
- An action is hard to reverse or reaches others. Each needs its own
  go-ahead. Approval covers only what the user saw, excluding later
  versions and deferred runs.
- A milestone named in the spec is complete.
- Work outgrows the spec's scale.
- A step needs the user's answer or action.

### Session continuity

Stay in this session across steps. Suggest a fresh session only when the
user turns to work needing its own spec. After compaction, reread the record
and take newer information from the summary.

Give a subagent work that would fill the session when you need only
conclusions. Load `delegate` before any hand-off.

Suggest `/compact` at step end, at most once per step, only if the visible
remaining token count has dropped by more than 150,000 since session start
or the last compaction. Without that count, never suggest it.
The count only times the suggestion. It never sets step size.

## Independent check

At every milestone, at the end and at any step you judge risky,
run a fresh check as `delegate` describes. Do this before handover
and before anything hard to reverse or reaching others.

Have the checker review only the spec and changes since the last check.

- Where does the work fall short of the spec or what the user was told exists?
- How could it realistically lose or corrupt what the user entrusts to it?
- Where has it grown beyond the spec's scale?

### Isolate the checker

A subagent inherits project instructions and thus the knowledge file,
which can hide gaps in the spec. Run a separate read-only `claude -p`
using the commands in `${CLAUDE_SKILL_DIR}/../../README.md`
under "Independent checks".

Use a temporary project copy including uncommitted changes and only
the spec from `.work/`. Build the brief from the spec, changes and what
the user was told. Keep knowledge file content out of the brief too.
Delete the copy once all checkers finish.

If that can't run, use a subagent and tell the user it saw the knowledge file.

Fix problems in those three areas, preferring fixes that shrink the work.
Report other findings unfixed. Repeat only after substantial fixes.

## Finish

Verify every "done means" item and fix the final check's findings.
Any known risk of losing or corrupting what the user entrusted to the work
keeps it open.

Once done, remove `next.md`, ask which items in `.work/setup.md` to keep
and report the result, including anything unverified and any ideas in
`.work/parked.md`.

Speak to the user in their language throughout, including brief notes
between tool calls.
