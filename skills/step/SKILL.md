---
name: step
description: Advances multi-session work through verified steps, keeping the next one ready. Use when continuing work that has a spec.
---

Move the work toward the spec's intent one verified step at a time, so that any fresh agent can continue from what is on disk. Without a spec, small work can simply be done and larger work starts with `/spec`. When unsure what comes next, or how to explain the flow to the user, load `ask-alice`. Speak to the user in their language throughout, including brief notes between tool calls.

## The record

`.work/<name>/` holds the work's record:

- `spec.md`: what the user wants and what done means.
- `next.md`: the handover, overwritten every step.
- `journal.md`: decisions and departures from the route that are still true, a line or two each.
- `done.md`: finished route items, one line each, so progress shows at a glance.

`.work/knowledge.md` holds what another piece of work in the project would need to know: the domain's terms, how work here is checked, its traps, lasting facts about the user. Each fact lives in one place. When you create the file, add `@.work/knowledge.md` to the project's `CLAUDE.md`. Every session loads it, so once it passes 400 words (`wc -w`), move detail only some work needs into its own file under `.work/`, named in one line of the knowledge file that says when to read it (named, not `@`-imported, which would load it into every session again). How work here is checked and facts about the user, including what they have allowed, stay in the knowledge file itself, since skills look for them there.

`.work/setup.md` lists what the project's work has installed or changed outside its own files, on this machine or others: packages, services, containers and images, keys, settings. Each line says where it is and how to undo it. Add the line when you make the change, and drop it once the thing is gone. A written undo does not make a change easy to reverse for whatever else relies on what you changed.

The record is written in English and committed at each checkpoint, in the project's repository unless the project keeps it elsewhere (a gitignored `.work/` goes only to its own repository, if it has one, never forced into the project's), so it names where a secret is kept, never the secret itself.

## Authority

The route, assumptions and `next.md` are yours: change them as you learn and report what you decided. Intent, commitments, "not doing" and "done means" belong to the user; changes they bring go through `/steer`, and when the work conflicts with one, stop and ask. Reading one more loosely is changing it. Apart from its route and assumptions, the spec changes only when these do; plans, findings and status go to the journal, `next.md` or the work.

## A step

1. **Orient.** Read the record and the work's recent history, and check the current state in proportion to how much will rest on it. The handover is one agent's claims and proposal, not instructions.
2. **Choose** the smallest coherent progress you can verify. Journal why when you depart from the proposal.
3. **Do and verify.** Work to the scale the spec describes (where `.work/knowledge.md` allows another company's agent, load `delegate` first, since it may take the implementing), and check the result the way "done means" says and its user would. A defect in this work, or in what it rests on, belongs to this step. Name for the user what you cannot check here. Before asking the user to do, check or decide something, try it yourself with the tools and access you have. Remove what you set up that the work no longer uses.
4. **Hand over.** Move finished items from the spec's route to `done.md`; update the journal, assumptions, knowledge file and the files it points to so each reads as what is true now, not as a log of how it got there; overwrite `next.md`; then commit the work and the record together as a checkpoint you could return to:

   ```markdown
   ## Facts
   What now exists, how its size compares with the spec's scale, how to verify it, what you learned that the work does not show, and anything you told the user you would do.

   ## Proposal
   The next goal and why. Leave the how open.
   ```

## Continue or stop

Continue without asking unless you reach:

- a conflict with intent or a commitment
- an action that is hard to reverse or reaches other people: each needs its own go-ahead, since an approval covers only what the user saw, not later versions or deferred runs
- a milestone named in the spec, once its work is done
- the work outgrowing the spec's scale
- a step that needs the user's answer or action

Stay in this session while the work continues; after a compaction, re-read the record and take from the summary what is newer than it. Hand a subagent work that would fill the session with material you need only conclusions from, loading `delegate` before any hand-off. Suggest a fresh session only when the user turns to work that would have its own spec; the next step of the route is the same work.

If the session shows how many tokens are left and that count has dropped by more than 150,000 since the session or the last compaction began, suggest `/compact` at the end of the step, at most once per step. Without that count, never suggest it. The count only times the suggestion; it never changes how much a step does.

## Independent check

At every milestone, at the end, and at any step you judge risky, have a fresh checker, handed over as `delegate` describes, that sees only the spec and what changed since the last check look for where the work falls short of the spec or of what the user was told exists, could realistically lose or corrupt what the user trusts it with, or has grown beyond the spec's scale. A subagent started from this session also carries the project's instructions and through them the knowledge file, which could fill a gap the spec leaves and so hide it; so run the checker as a separate, read-only `claude -p` in a temporary copy of the project that holds the uncommitted changes and, of `.work/`, only the spec, with the plugin README's commands (`${CLAUDE_SKILL_DIR}/../../README.md`, "Independent checks"), and delete the copy once every checker has finished. Build the brief from the spec, the change and what the user was told, not from the knowledge file, which would carry it in again. Where that cannot run, use a subagent and tell the user the check also saw the knowledge file. Run it before handing over and before anything hard to reverse or that reaches other people. Fix those, preferring fixes that make the work smaller, and report other findings unfixed. Repeat the check only when your fixes were substantial.

The work is done when every item in "done means" is verified and the final check's findings are fixed. A known way to lose or corrupt what the user trusts it with keeps the work open. Then remove `next.md`, ask the user which items in `.work/setup.md` to keep, and report the result, naming what you could not verify and any ideas in `.work/parked.md`.
