# The record in a Claude project

Each cloud thread of a project works in its own fresh clone, on its own branch,
in a container that can vanish with whatever was not pushed. The threads share
`/mnt/project-files/`, so the record lives there: read `.work/` in the skills as
`/mnt/project-files/work/`.

## Setup

- No repository holds the record. Write that in `knowledge.md`, which answers
  whether the repository is public, and don't ask that or offer a local one.
- Instead of an import, put one line in the repository's instruction file: the
  work's record is in the Claude project's shared folder, and a session without
  `/mnt/project-files/` tells the user so instead of starting another.
- An older record may exist. If the clone or an unmerged branch has works in
  `.work/` that the folder lacks, copy the newest of each there and correct what
  they say about their own place. `git ls-remote --heads origin` lists the
  branches; the clone may show only the default one. If Git ignores `.work/`
  and the clone has none, it may be on the user's computer: ask before starting
  a new one. An uploaded folder loses its hidden folders, so they need to give
  it another name.
- Tell the user which copy now counts, and offer to remove the old one and its
  import, saying that the history still holds it. If they also work there outside
  the project, let them choose one place for each work.
- Add one line to the project's memory (`MEMORY.md`): where the record is, that
  a session continuing a work reads `knowledge.md` there first while a subagent
  reads only what its brief names, and that one thread at a time carries a work.
- Don't repeat in `knowledge.md` what project memory already says. Where the two
  disagree, the user's latest words decide; correct the other.

## Each step

1. Read `knowledge.md` in the shared folder first, since nothing loads it for
   you. If the repository still imports an older copy, ignore that one.
2. **Hold the work** before you read the rest of the record or change anything.
   The folder keeps only the last write, so two threads on one work would erase
   each other's record.

   If `next.md` starts with another thread's hold, look that thread up in the
   project's list of threads. `status_bucket` tells whether it has stopped
   (`completed` or `failed`); `status` stays active after that. If it has not
   stopped, or you can't tell, leave the work alone and ask the user. If it has,
   or the user says so, take the work over.

   Before you hold a work, free or taken over, make a backup, since the folder has
   no history. Only a work that doesn't exist yet needs none: its hold comes
   first, as a `next.md` with nothing else in it.

   ```sh
   cd /mnt/project-files/work &&
   backup="history/<name>-$(date -u +%Y%m%dT%H%M%SZ)" &&
   mkdir -p "$backup" && cp -r "<name>" *.md "$backup"/
   ```

   Then look at `next.md` once more and, in the same command, if nobody has taken
   it since you first looked, put your hold at its top in place of any old one.
   Use your `$CLAUDE_CODE_REMOTE_SESSION_ID` and the step the handover proposes:

   ```markdown
   Held by cse_01AbCdEf on branch claude/report-tests since 2026-12-30T09:43:54Z:
   route step 2. Thread: Report tests
   ```

   Read it back after ten seconds, as writes take a moment to show. If another
   thread's hold is there, that thread has the work. When you take a work over,
   keep the old hold's branch under Facts until yours is pushed.

   The files beside the works, such as `knowledge.md`, have no hold: read them
   again right before a change and keep it small.
3. **Start from the work so far.** Your clone has the default branch, perhaps
   without its older commits, so fetch what you need by name. If `next.md` names
   a branch that is not merged yet, build on it. Its pull request, if it has one,
   says whether it was merged; a shallow clone or a squash merge hides that.
4. **Push, then record,** instead of committing both together. The record must
   not name work that a lost container took with it. Under Facts, name the
   branch, commit and pull request.

   Right before you write the record, or files of work without Git, look at the
   hold. If it is no longer yours, write nothing there and tell the user what you
   have and where, so they can pass it on to the thread that holds the work.

If you go on to another step, write the handover with your hold already on top.

Before you stop, also to wait for the user, push what you have and write the
handover without a hold. When they answer, start again from 1, since another
thread may have moved the work on, maybe to another branch.

Work without a Git repository lives in a folder of its own in
`/mnt/project-files/`, outside `work/`, or it is lost with the container. Name
that folder wherever a branch is asked for. Before each step that changes files
there, make a new backup and copy those files to `files/` in it, with their
subfolders. An independent check gets a copy of that folder and the spec, nothing
else.

List in `setup.md` only what outlives the container. How to prepare a new one
goes to `knowledge.md`.

At the end, if the work is on a branch, ask the user to merge it, and remove
`next.md` only once it is merged. Without it, the next thread would not know
that the work is on a branch.
