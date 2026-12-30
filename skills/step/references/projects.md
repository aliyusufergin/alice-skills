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

1. Read `knowledge.md` first, since nothing loads it for you.
2. **Hold the work** before you read the rest of the record or change anything.
   The folder keeps only the last write, so two threads on one work would erase
   each other's record.

   If `next.md` starts with another thread's hold, look that thread up in the
   project's list of threads. `status_bucket` tells whether it has stopped
   (`completed` or `failed`); `status` stays active after that. If it has not
   stopped, or you can't tell, leave the work alone and ask the user. Take it
   over if they say so.

   Otherwise make a backup, since the folder has no history:

   ```sh
   cd /mnt/project-files/work
   backup=history/<name>-$(date -u +%Y%m%dT%H%M%SZ)
   mkdir -p "$backup" && cp -r <name> *.md "$backup"/
   ```

   Then read `next.md` once more, and if it is still free, put your hold at its
   top at once, with your `$CLAUDE_CODE_REMOTE_SESSION_ID` and the step that the
   handover proposes:

   ```markdown
   Held by cse_01AbCdEf on branch claude/report-tests since 2026-12-30T09:43:54Z:
   route step 2. Thread: Report tests
   ```

   Read it back after ten seconds, as writes take a moment to show. If another
   thread's hold is there, that thread has the work. A new work gets its hold
   first too, as a `next.md` with nothing else in it.

   The files beside the works, such as `knowledge.md`, have no hold: read them
   again right before a change and keep it small.
3. **Start from the work so far.** Your clone has the default branch. If
   `next.md` names a branch that is not merged yet, fetch it by name and build on
   it. Ask its pull request whether it was merged, since a shallow clone or
   a squash merge hides that.
4. **Push, then record,** instead of committing both together. The record must
   not name work that a lost container took with it. Under Facts, name the
   branch, commit and pull request.

Work without a Git repository lives in the shared folder too, or it is lost with
the container. Name its folder wherever a branch is asked for, and copy the files
you are about to change into the backup.

If you go on to another step, put the hold back above the handover.

Before you stop, also to wait for the user, push what you have and write the
handover without a hold. When they answer, start again from 1, since another
thread may have moved the work on, maybe to another branch. If the hold is no
longer yours, write nothing to the record and tell the user what you have and
where.

List in `setup.md` only what outlives the container. How to prepare a new one
goes to `knowledge.md`.

At the end, ask the user to merge the branch, and remove `next.md` only once it
is merged. Without it, the next thread would not know that the work is on
a branch.
