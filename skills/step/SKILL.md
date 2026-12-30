---
name: step
description: Advances multi-session work through verified steps, keeping the
  next one ready. Use when continuing work that has a spec.
---

Advance the spec's intent one verified step at a time, leaving enough on disk
for a fresh agent to continue without this conversation.

Without a spec, small tasks go ahead directly. Larger work starts with
`/spec`, which only the user can start.

In a Claude project (`/mnt/project-files/` exists), first read
`${CLAUDE_SKILL_DIR}/references/projects.md`: the record is kept there, not in
the repository.

## Who decides

The user owns intent, commitments, "not doing" and "done means".
When work conflicts with one of these, ask. Reading one of them more loosely
than the user meant is changing it, so ask then too.
Their changes of mind go through `/steer`.

The rest is yours: route, assumptions, design and method. When one of them
gets in the way of the intent, follow the intent and say so.

If you think of something the spec doesn't ask for but the intent would
welcome, build it when it is quick, easy to undo and changes nothing the user
agreed to. Otherwise suggest it.

## The record

In `.work/<name>/`, written in English:

- `spec.md`     What the user wants and what done means. No findings or status.
- `next.md`     Handover, replaced every step.
- `journal.md`  Decisions still in force and why, 1-2 lines each.
- `done.md`     Finished route items, one line each.

Shared by all work in the project:

- `.work/knowledge.md`  What other work here needs: domain terms, how to check
  the work, traps, lasting facts about the user, permissions. Outside a Claude
  project every session loads it. Past 400 words (`wc -w`), move detail only
  some tasks need to files under `.work/`, each with one line here saying when
  to read it. Checks, user facts and permissions stay, since skills look for them
  here.
- `.work/setup.md`      One line for each change outside the project files, such
  as packages, services and settings, with how to undo it.

Say where secrets are kept, never the secrets. If Git ignores `.work/`, commit
it only to its own repository, if it has one.

## A step

1. **Orient.** Read the record (in a Claude project, hold the work first) and
   check the state it claims before building on it. After a compaction, reread
   it and take what is newer from the summary.
   If the handover says the spec awaits approval, show the user the spec
   and wait for their yes. If `knowledge.md` is missing, or has no answer on
   whether the repository is public or on other companies' agents,
   load the `alice-skills:start` skill.
2. **Choose** the smallest coherent step you can verify.
3. **Do and verify.** Try the result as its user would. Before asking the user
   to do or check something, try it with the access you have.
   Remove what you set up and no longer need, unless other work may use it.
4. **Hand over.** Move finished route items to `done.md`. Bring the record
   up to the present state and overwrite `next.md`:

   ```markdown
   ## Facts
   What exists, its size against the spec's scale, how to verify it, what you
   learned that the work doesn't show, what you promised the user, and what
   you asked them that is still open.

   ## Proposal
   The next goal and why. Leave the how open.
   ```

   Commit work and record together.

Then go on to the next step in this session, unless one of these applies.

- A milestone in the spec is complete.
- The work outgrows the spec's scale.
- Everything left before the next milestone waits for the user's answer,
  go-ahead or action. Until then, ask, and go on with work that doesn't rest
  on it.

An action that is hard to reverse or reaches others needs its own go-ahead
each time. Approval covers only what the user saw, not later versions or
deferred runs. A standing go-ahead in `knowledge.md` covers what it names.

When you stop, say what is done, what you couldn't verify, and what remains
before the work is finished: what you can go on with, and what waits for the
user.

## Independent check

Load the `alice-skills:delegate` skill, which says how to run one.

- **Full check**, by everyone approved: at milestones, at the end, and before
  an action that is hard to reverse or reaches others.
- **Single check**, by `checker` alone: when much will rest on a step.

Ask where the work falls short of the spec or of what the user was told,
how it could realistically lose or corrupt what the user entrusts to it,
and where it has outgrown the spec's scale.

Fix now what the step's goal or the next step rests on, and prove each fix by
replaying the finding. Other findings that hold go on the route.
Check again only if the fixes changed the design the work rests on.
Note in the journal which commit was checked, so the next check starts there.

## Finish

Verify every "done means" item. A known way to lose or corrupt what the user
entrusts to the work keeps it open.

Then remove `next.md`, commit, ask which items in `.work/setup.md` to keep,
and mention any ideas in `.work/parked.md`.
