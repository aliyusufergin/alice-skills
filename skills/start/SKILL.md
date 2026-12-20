---
name: start
description: Sets up a project once for multi-session work, in one round of
  questions - the knowledge file, keeping the record out of a public
  repository's history, and the user's answer on other companies' coding
  agents. Use when multi-session work begins, when another skill finds that
  setup missing, and when the user gives or changes such an answer.
---

Settle a project's one-time setup when multi-session work begins.
Its questions then come at a calm moment, not in the middle of the work,
where they are easily skipped. Work that fits one session needs none of it.

Do only what is missing. Answers already recorded stand.
Write the record in English.

## The knowledge file

If `.work/knowledge.md` is missing, create it. Make sure the project's
`CLAUDE.md` imports it with `@.work/knowledge.md`, creating that file
if needed, so every session loads it. `step` describes what it holds
(`${CLAUDE_SKILL_DIR}/../step/SKILL.md`).

## A public repository

`.work/` holds what the work learns, including facts about the user.
A push to a public repository would publish it.

In a Git project, ask whether the repository is or will be public,
and if so, whether `.work/` should get a Git repository of its own for
its history. Until they answer, commit nothing in `.work/` to it.
If it is public, gitignore `.work/` before anything in it is committed.
Create the separate repository only if the user agrees, with no remote.
Outside Git, record that there is no repository to ask about.

Ignoring does not untrack. If a public repository already tracks `.work/`,
offer to stop tracking it with `git rm -r --cached .work`, which keeps
the files. Its history still holds it. Rewriting history is theirs
to decide.

## Other companies' agents

Using another company's coding agent sends project code to that company,
so it needs the user's informed approval.

Read "Other agents" in the plugin README
(`${CLAUDE_SKILL_DIR}/../../README.md`). Only agents it covers have
tested commands. Ask about each one installed here (its command is on
PATH) that has no recorded answer.

- Name the company that would receive the code.
- Explain what the agent would do, including checks, reading and
  implementing steps by writing project files.
- Propose one model per agent for checks, ranked as "Independent checks"
  in `delegate` describes (`${CLAUDE_SKILL_DIR}/../delegate/SKILL.md`),
  so the user can choose another.

If none is installed, don't raise the subject. Record that none was,
with the date, so later skills know the question was considered.

## One round

Ask everything in one message, recommending an answer where you have one.

Record each answer, yes or no, in the knowledge file so later sessions
needn't ask again. A new answer replaces the old one. For agents, include only those you asked about and
the uses and models agreed on. The user can change any answer anytime.

Wait for the answers before going on with the work that brought you here.
Its first hand-off may be one they decide.

Speak to the user in their language throughout, including brief notes
between tool calls.
