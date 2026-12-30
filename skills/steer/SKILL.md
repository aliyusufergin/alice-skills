---
name: steer
description: Absorbs a new idea or change of mind into work already underway
  while keeping its thread. Use when the user changes the goal, scope or plan of
  work already underway, not for small edits within the current step.
---

Fold the change into the work so a fresh agent can follow the new direction
from the record. Keep the record in English.

In a Claude project (`/mnt/project-files/` exists), first read
`${CLAUDE_SKILL_DIR}/../step/references/projects.md`: `.work/` is
`/mnt/project-files/work/` there, and another thread may hold the work.

Read the spec and record if they exist, and bring any step in progress to
a point a fresh agent could pick up. Tell the user which case each change is.

- **Within what they agreed to.** Add it to the route, and to `next.md`
  if it should come soon. Carry on.
- **A change to intent, scale, commitments, "not doing" or "done means".**
  Show what would change and which finished work it affects. If it touches
  nothing else they agreed to, their request approves it. If it does, or
  a consequence would surprise them, ask before changing any of the spec.
  Then update the spec, close to how they put it, and bring the remaining
  route and `next.md` in line. Record why in the journal.
- **Separate work.** Add one line to `.work/parked.md` and continue.
