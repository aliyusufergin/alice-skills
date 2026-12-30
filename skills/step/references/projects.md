# The record in a Claude project

Each cloud thread of a project works in its own fresh clone, on its own branch,
in a container that can vanish with whatever was not pushed. The threads share
`/mnt/project-files/`, so the record lives there: read `.work/` in the skills as
`/mnt/project-files/work/`.

## Setup

- The repository holds no record, so don't ask whether it is public. Record in
  `knowledge.md` where the record is; `step` takes that as the answer.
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
2. **Hold the work.** The folder keeps only the last write, so two threads on one
   work would erase each other's record. If `next.md` starts with another
   thread's hold, find out whether that thread still works on it, with the
   project's list of threads if you have a tool for that. If it does, or you
   can't tell, leave the work alone and ask the user; take it over if they say so.

   Otherwise copy `work/<name>/` and the files beside it to
   `work/.history/<name>-<UTC time>/`, since the folder has no history, and put
   your hold at the top of `next.md`:

   ```markdown
   Held by <$CLAUDE_CODE_REMOTE_SESSION_ID> on branch <branch> since <UTC time>:
   <the step>. Thread: <its title, or what it was started for>
   ```

   Read it back after ten seconds, as writes take a moment to show. If another
   thread's hold is there, that thread has the work. The files beside the works,
   such as `knowledge.md`, have no hold: read them again right before a change
   and keep it small.
3. **Start from the work so far.** Your clone has the default branch. If
   `next.md` names a branch that is not merged yet, fetch it by name and build on
   it. Ask its pull request whether it was merged, since a shallow clone or
   a squash merge hides that.
4. **Push, then record,** instead of committing both together. The record must
   not name work that a lost container took with it. Under Facts, name the
   branch, commit and pull request.

If you go on to another step, put the hold back above the handover.

Before you stop, also to wait for the user, push what you have and write the
handover without a hold. When they answer, reread the record and hold the work
again, since another thread may have moved it on, maybe to another branch. If the hold is no longer
yours, write nothing to the record and tell the user what you have and where.

List in `setup.md` only what outlives the container. How to prepare a new one
goes to `knowledge.md`.

At the end, ask the user to merge the work, and remove `next.md` only once it is
merged. Without it, the next thread would not know that the work is on a branch.
