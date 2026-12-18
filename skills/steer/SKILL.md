---
name: steer
description: Absorbs a new idea or change of mind into work already underway
  while keeping its thread. Use when the user changes the goal, scope, or plan
  of work already underway, not for small edits within the current step.
---

Fold the change into the existing work so a fresh agent can follow the new
direction from the record.

## Boundaries

- Write the record in English.
- Before changing the record, leave any edit in progress in a clean, runnable
  state (or save a diff and revert only your own half-finished edits) so no
  file is left broken.
- If a change touches intent, scale, commitments, "not doing", or "done
  means", treat it as a change to agreed terms even if it stays near the
  original goal.
- If `next.md` says the spec still awaits the user's approval, preserve that
  line until the user approves the updated spec.

## Classify and update

Read the spec and record if they exist. Ask only what you need to classify
each change, and tell the user which case fits so they can overrule it.
Resume after any required confirmation.

### Within agreed intent, scale, and commitments

Add the change to the route and, if it should come soon, to `next.md`.
Carry on.

### Changes to what the user agreed to

Applies to intent, scale, commitments, "not doing", or "done means".

Show the user what would change and which finished work it affects. Ask for
explicit confirmation before changing agreed terms or writing code.

Update the spec in their words, rewrite the remaining route (including any
rework), record why in `journal.md`, and rewrite `next.md`.

### Separate work

Add one line to `.work/parked.md` and continue the current work.

Speak to the user in their language throughout, including brief notes
between tool calls.
