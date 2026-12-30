---
name: start
description: Sets up a project once for multi-session work, in one round of
  questions - the knowledge file, keeping the record out of a public
  repository's history, and the user's answer on other companies' coding
  agents. Use when another skill finds that setup missing, and when the user
  gives or changes such an answer.
---

Settle a project's one-time setup when multi-session work begins, so its
questions don't interrupt the work later. Do only what is missing.
Answers already recorded stand until the user gives a new one.

In a Claude project (`/mnt/project-files/` exists), first read
`${CLAUDE_SKILL_DIR}/../step/references/projects.md`. Its "Setup" replaces the import and
the questions about the repository below.

## The knowledge file

If `.work/knowledge.md` is missing, create it in English. "The record" in
`step` says what it holds (`${CLAUDE_SKILL_DIR}/../step/SKILL.md`).

Import it with `@.work/knowledge.md` in the project's instruction file this
session loaded, `CLAUDE.md` or `AGENTS.md`, so every session has it. If there
is neither, create `CLAUDE.md`. Don't add one beside an `AGENTS.md`: Claude Code
would stop reading the `AGENTS.md`.

## A public repository

`.work/` holds facts about the user and what the work learns, and a push to
a public repository would publish it.

In a Git project, ask whether the repository is or will be public, and if so,
whether `.work/` should get its own Git repository, without a remote, for its
history. Commit nothing in `.work/` until they answer. If it is public,
gitignore `.work/`. If `.work/` is already tracked there, offer
`git rm -r --cached .work` and say that the history still holds it.

Outside Git, offer a local repository, since without history a bad change
can't be undone, and ask the question above with it. If they decline, record
that.

## Other companies' agents

`${CLAUDE_SKILL_DIR}/../delegate/references/agents.md` lists the agents
with tested commands. For each one installed here without a recorded answer,
ask whether it may check the work and read for Claude, without changing files.
Name the company that would receive the code and propose a model.

If none is installed, record that with the date and don't raise the subject.

## One round

Ask everything in one message, with a recommended answer to each, and wait
before going on, since the work's first hand-off may depend on it.

Record each yes or no in the knowledge file, for agents with the uses
and models agreed. Record nothing about an agent you didn't ask about.
