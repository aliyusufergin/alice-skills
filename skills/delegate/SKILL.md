---
name: delegate
user-invocable: false
description: Hands work to a subagent, or checks and reading to another
  company's coding agent where the project allows it, and tells the user about
  each hand-off. Use before handing any work to a subagent.
---

A subagent sees the work without this session's assumptions. Another company's
agent also has different blind spots and uses its own quota.

When you report findings, name each agent with its task, model and effort,
so the user knows where the work and quota went.

## Another company's agent

Using one sends project code to that company, so it needs the user's recorded
yes in `.work/knowledge.md` (`/mnt/project-files/work/knowledge.md` in a Claude
project), and only for the uses it names. It checks work and takes reading that
would fill this session. Claude implements, even where an older yes allows more.

If work with a record has no answer on this, load the `alice-skills:start`
skill before the first hand-off.

Run it with the commands in `${CLAUDE_SKILL_DIR}/references/agents.md`.
It runs outside Claude Code's sandbox, so the limits in the command
are the guard. A request in the brief cannot replace them. Point it at a copy
of the project, made as below, for reading too, in case those limits fail.
Use the model named in `knowledge.md`, or else the strongest installed.

## An independent check

Reviewers get a copy of a commit, so you can keep working while they read
and run it. For `checker` to check a spec before any work exists, its path is
enough.

1. **Make the copy.** Commit the work, then clone it into a new folder on
   disk. Without Git, copy the project's files.

   ```sh
   git clone -q <project> <copy> && git -C <copy> remote remove origin
   ```

2. **Keep only the spec in the copy's `.work/`.** The rest tells what the
   authors believe, which would hide the gaps the check is for, and holds facts
   about the user. Delete the rest from the copy, or copy the spec in if the
   repository doesn't hold it (Git ignores `.work/`, or the record is in a Claude
   project's `/mnt/project-files/work/`). A clone's history may still have it, so
   point reviewers at diffs that leave it out (`-- . ':!.work'`) and tell them
   not to open it there.
3. **Brief all reviewers alike,** and leave your own view of the work out.
   Give them:
   - the copy, the spec's path in it and the changes to look at
   - what the user was told exists and has decided
   - how to run the work and its tests
   - which live systems they may touch, if any
   - the questions
4. **Run them** at high effort, or what `knowledge.md` names for another
   company's agent, in the background, with a time limit.
   Claude's reviewer is the plugin's `checker` agent, already set to high.
   If it fails twice, use another subagent with the limits in
   `${CLAUDE_SKILL_DIR}/../../agents/checker.md` and tell the user it also
   saw the knowledge file.
5. **Meanwhile,** do work that does not rest on the result, and nothing that
   is hard to reverse.

## Results

Reviewers can be confidently wrong, so confirm what you act on. An empty
report, an error or a timeout is a failed check, not a clean one. Tell the user.
Work can finish without another company's agent, but not without Claude's check.

Delete the copy once every reviewer has finished or been stopped.
