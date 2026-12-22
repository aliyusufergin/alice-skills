---
name: step
description: Advances multi-session work through verified steps, keeping the
  next one ready. Use when continuing work that has a spec.
---

Advance the spec's intent one verified step at a time.
Leave enough on disk for a fresh agent to continue.

Without a spec, small tasks can go ahead directly.
Larger work starts with `/spec`, which only the user can start.

## The record

Write the record in English. Commit it at each checkpoint in the project
repository unless the project keeps it elsewhere. Record where secrets
are kept, never the secrets themselves.

If Git ignores `.work/`, commit it only in its own repository, if it has one.
Never force it into the project repository.

### Work files in `.work/<name>/`

- `spec.md`     What the user wants and what done means.
- `next.md`     Handover, replaced every step.
- `journal.md`  Current decisions and departures from the route, 1-2 lines each.
- `done.md`     Finished route items at a glance, one line each.

### Project knowledge

Keep facts that other work in this project needs in `.work/knowledge.md`.
These include domain terms, checks, traps and lasting facts about the user.

Every session loads this file. Once it exceeds 400 words (`wc -w`), move
details needed only for some tasks into separate files under `.work/`.

- Give each file one line in `knowledge.md` with its name and when to read it,
  not an `@` import, which would load it in every session.
- Keep check methods and user facts, including permissions, in `knowledge.md`.
  Skills look for them there.

### Setup

In `.work/setup.md`, keep one line for each change outside the project files
on any machine, such as packages, services, containers, keys and settings.
Say where it is and how to undo it. Remove the line when the change is gone.

## Authority

You own the route, assumptions and `next.md`. Revise them as you learn
and report your decisions.

The user owns intent, commitments, "not doing" and "done means".
Handle their changes through `/steer`. Stop and ask if work conflicts
with any of these. A looser reading counts as a change.

Keep plans, findings and status in the journal, `next.md` or the work,
not in the spec.

## A step

### 1. Orient

Read the record and recent history. Check the current state in proportion
to how much depends on it. Treat the handover as one agent's claims
and proposal, not instructions.

If the handover says the spec awaits the user's approval, show them
the spec and start no work until they approve it. Then remove that line.

If the work has a spec and `.work/knowledge.md` is missing, or records no answer on whether
the repository is public or on other companies' agents, load `start`
(`${CLAUDE_SKILL_DIR}/../start/SKILL.md`) before choosing.

### 2. Choose

Choose the smallest coherent step you can verify.
Journal why if you depart from the proposal.

### 3. Do and verify

Work at the spec's scale. Follow the checks in "done means" and try
the result as its user would. Any defect you find in the work or what
it rests on belongs to this step. "Independent check" says which of
a reviewer's findings do.

Before asking the user to do, check or decide something, try it yourself
with the tools and access you have.

Remove anything you set up that the work no longer uses, unless other work
may depend on it.

### 4. Hand over

Move finished route items from the spec to `done.md`.
Keep the journal, assumptions, knowledge file and files it points to
current. Describe the present state. Only the journal says what changed and why.

Overwrite `next.md` with this handover.

```markdown
## Facts
Describe what exists, how its size compares with the spec's scale
and how to verify it. Include what you learned that the work doesn't
show and anything you told the user you would do.

## Proposal
The next goal and why. Leave the how open.
```

Then commit work and record together as a checkpoint you can return to.

## Continue or stop

Continue without asking unless one of these applies.

- Work conflicts with intent or a commitment.
- An action is hard to reverse or reaches others. Each needs its own
  go-ahead. Approval covers only what the user saw, excluding later
  versions and deferred runs. A standing go-ahead the user recorded
  in `.work/knowledge.md` covers what it names.
- A milestone named in the spec is complete.
- Work outgrows the spec's scale.
- A step needs the user's answer or action.

### When you stop

The user should not have to ask what is left. End the report with
what is done, what remains before the work is finished, and what you
need from them, or that you need nothing. Say what you couldn't verify.

### Session continuity

The route's next step is the same work, so stay in this session.
Suggest a fresh one only when the user turns to work needing its own spec.

After compaction, reread the record. Take anything newer from the summary.

When you need only conclusions from material that would fill the session,
hand the work to a subagent. Load `delegate` before any hand-off.

### When to suggest `/compact`

If the session shows how many tokens remain, compare that count with
the count at session start or the last compaction. If it has dropped by
more than 150,000, suggest `/compact` at step end, at most once per step.
Afterwards the user can just say to continue.

Without a visible count, never suggest it. The count never changes
the size of a step.

## Independent check

At each milestone, at the end and at any step you judge risky, have
the work checked by the plugin's `checker` agent. Do it before handover
and before any action that's hard to reverse or reaches other people.
Load `delegate` first. It says who else joins the check.

The checker starts without the project's instructions and knowledge file,
since what they say about the work can fill gaps in the spec and hide them.
Don't put that back through the brief. Give it only:

- the path of the spec, the changes since the last check
  and what the user was told exists;
- how to run the work and its tests, and which live systems it may use, if any;
- these three questions.
  - Where does the work fall short of the spec or what the user was told exists?
  - How could it realistically lose or corrupt what the user entrusts to it?
  - Where has it grown beyond the spec's scale?

Fix problems in these three areas. Prefer fixes that shrink the work.
Report other findings and leave them unfixed.
Repeat the check only after substantial fixes.

Once a check has returned its report, note in the journal which commit was
current when it started. The next check covers everything after that commit.

## Finish

Verify every "done means" item. A known way to lose or corrupt what the user entrusts to the work
keeps the work open.

Once done, remove `next.md`, commit that, and ask which items in
`.work/setup.md` to keep. Undoing one can disrupt other work that depends on it.
Mention any ideas in `.work/parked.md`.

Speak to the user in their language throughout, including brief notes
between tool calls.
