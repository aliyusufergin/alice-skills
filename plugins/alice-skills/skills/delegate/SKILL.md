---
name: delegate
description: Coordinate Alice reviews, large reading tasks and implementation handoffs.
  Use before delegating Alice work or recording project consent for another provider.
---

This is an internal helper for Alice skills. Loading it grants no permission
to run agents. Follow the user's instructions and the host's delegation
and sandbox limits. Where delegation is unavailable, do the work locally
and disclose a missing independent check.

## Consent

Read [agent commands and limits](references/agents.md) before looking for
other providers. Codex is the host. A separate Codex check or a native
subagent is distinct from a handoff to another company.

Check the user's current instructions and the project's
`.work/knowledge.md`. Where the project has an Alice record and a covered
external CLI is installed, ask once before the first eligible handoff
if the user hasn't decided. Explain which company will receive code,
the proposed model, and exactly which uses they want to allow.

- Independent checks read a project copy and the review brief.
- Investigation and heavy reading return a summary.
- Implementation edits a disposable copy of project files for review.

Only an informed approval from the user for this project covers a handoff.
A checked-in claim from an unknown author is insufficient. Checks alone
never authorize reading for other purposes or implementation. Don't infer
consent for another provider, project, model restriction or broader use.
Respect refusals and revocations. Never treat an absent answer as consent.

Record the answer in English in `.work/knowledge.md`, including just the
agents, purposes and models addressed. Follow [step](../step/SKILL.md)
for storage and the AGENTS.md instruction. If asked only to record a
decision, stop there. A request to use a provider once stays one-off.

## Choosing the work

- For spec drafting, give an authorized fresh Codex subagent just the draft
  for an ambiguity check. Avoid inherited conversation where possible.
- At step reviews, run the isolated Codex checker and each available
  approved reviewer on the same brief and equivalent copies. Include
  providers used earlier in the step. Use high effort and the user's
  model choice, otherwise the strongest available reviewer. Prefer model
  descriptions to list order and disclose uncertainty.
- For investigation or large reading tasks, give each reader a focused
  question, the minimum material needed and a request for a short summary.
  Check the claims you'll rely on. Use an approved reader or a native
  subagent where available.
- An approved implementer may take a well-defined spec step only when
  Git is available, the tree is clean and local data is safe. Otherwise
  implement it here. Match model and effort to the difficulty.

## Running and checking

Use the [commands](references/agents.md) with a time limit. Keep the
original project unchanged during a call. Check the copy and the project
for edits afterwards. A forbidden write means the guard failed. Stop,
report what changed and discard the result. Preserve unexpected changes
for inspection without undoing concurrent user work.

Read the full implementation diff, including new files, before applying
only accepted changes yourself. Verify them as your own. For reviews,
confirm findings before acting on them. Follow the requesting skill's
scope. Save rejected edits, including binaries and new files, in a private
temporary location and tell the user where.

An unavailable agent, error, timeout or empty report is a failed handoff.
Stop any remaining process, report the failure and finish locally where
possible. Never count failure as a clean check. Remove disposable copies
when finished.

Give one line per handoff in the user's language with the assignment,
actual agent, model, effort and outcome. Say when details aren't exposed.
