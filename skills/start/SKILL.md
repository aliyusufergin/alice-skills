---
name: start
description: Sets up a project once for multi-session work, in one round of
  questions - the knowledge file, keeping the record out of a public
  repository's history, and the user's answer on other companies' coding
  agents. Use when multi-session work begins, when another skill finds that
  setup missing, and when the user gives or changes such an answer.
---

Settle a project's one-time setup when multi-session work begins, so its
questions don't interrupt the work later, where they are easily skipped.
Work that fits one session needs none of it.

Do only what is missing. Answers already recorded stand.
Write the record in English.

## The knowledge file

If `.work/knowledge.md` is missing, create it. `step` describes what it holds
(`${CLAUDE_SKILL_DIR}/../step/SKILL.md`).

Every session should load it, so import it with `@.work/knowledge.md` in
the project's `CLAUDE.md`. If the project has an `AGENTS.md` and no
`CLAUDE.md`, put the import there instead. Claude Code reads `AGENTS.md`
only while there is no `CLAUDE.md`, so adding one would silence it.
With neither, create `CLAUDE.md`.

## A public repository

`.work/` holds what the work learns, including facts about the user.
A push to a public repository would publish it.

In a Git project, ask whether the repository is or will be public,
and if so, whether `.work/` should get a Git repository of its own for
its history. Until they answer, commit nothing in `.work/` to it.
If it is public, gitignore `.work/` before anything in it is committed.
Create the separate repository only if the user agrees, with no remote.
Outside Git, record that there is no repository to ask about.

If a public repository already tracks `.work/`, ignoring it is not enough.
Offer to stop tracking it with `git rm -r --cached .work`, which keeps
the files. Its history still holds it. Rewriting history is theirs
to decide.

## Other companies' agents

`${CLAUDE_SKILL_DIR}/../delegate/references/agents.md` lists the agents
with tested commands. Ask about each one installed here (its command is on
PATH) that has no recorded answer.

- Name the company that would receive the code.
- Say what the agent would do: check the work and read for Claude,
  without changing project files.
- Propose one model per agent for checks, ranked as "Independent checks"
  in `delegate` describes (`${CLAUDE_SKILL_DIR}/../delegate/SKILL.md`),
  so the user can choose another.

If none is installed, don't raise the subject. Record that none was,
with the date, so later skills know the question was considered.

## One round

Ask everything in one message, recommending an answer where you have one.

Record each answer, yes or no, in the knowledge file so later sessions
needn't ask again. A new answer replaces the old one. For agents, include
only those you asked about and the uses and models agreed on.

Wait for the answers before going on with the work that brought you here.
Its first hand-off may be one they decide.

Speak to the user in their language throughout, including brief notes
between tool calls.
