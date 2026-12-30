# The record in a Claude project

Each cloud thread of a project works in its own fresh clone, on its own branch,
in a container that can vanish with whatever was not pushed. The threads share
`/mnt/project-files/`, so the record lives there: read `.work/` in the skills as
`/mnt/project-files/work/`.

A thread without that folder, such as one on the user's own computer, keeps
`.work/` in the repository. It can't see the project's record, so if the work
began in the project, tell the user instead of starting a second record.

## Setup

- The repository holds no record, so don't ask whether it is public. Record in
  `knowledge.md` where the record is; `step` takes that as the answer. Import
  nothing into the repository's instruction file: an import would not reach the
  folder.
- If the folder has no `work/` and the clone or an unmerged branch has a
  `.work/`, copy the newest there, correct what it says about its own place, and
  tell the user which copy now counts. Offer to remove the old one and its import
  from the repository, unless they also work there outside the project. Until
  then ignore what that import loads.
- Add one line to the project's memory (`MEMORY.md`), which every cloud thread
  and the project conversation read: where the record is, that `knowledge.md`
  there comes before any work, and that one thread at a time carries a work.
- Keep each fact in one place. What the skills look for and what the work learned
  go to `knowledge.md`; what project memory already says, leave there. Where the
  two disagree, the user's latest words decide; correct the other.

## Each step

1. Read `knowledge.md` first, since nothing loads it for you.
2. **Hold the work.** The folder keeps only the last write, so two threads on one
   work would erase each other's record. If `next.md` starts with another
   thread's hold, find out whether that thread still works on it, with the
   project's list of threads if you have a tool for that. If it does, or you
   can't tell, change nothing and ask the user; take the work over if they say
   so. Otherwise copy
   `work/<name>/` to `work/.history/<name>-<UTC time>/`, since the folder has no
   history, and put your own hold at the top of `next.md`:

   ```markdown
   Held by <$CLAUDE_CODE_REMOTE_SESSION_ID> since <UTC time>: <the step>.
   Started by the user with: <their first words, so they can tell which thread>
   ```

   Read it back after ten seconds, as writes take a moment to show. If another
   thread's hold is there, that thread has the work. `knowledge.md` and
   `setup.md` have no hold, since every work writes there: read them again right
   before a change and keep it small.
3. **Start from the work so far.** Your clone has the default branch. If
   `next.md` names a branch that is not merged yet, fetch it by name and build on
   it.
4. **Push, then record,** instead of committing both together. The record must
   not name work that a lost container took with it. Under Facts, name the
   branch, commit and pull request.

Your handover replaces the hold, if it is still yours. If you go on to another
step, put the hold back above it. Leave none behind when you stop, also when you
stop to wait for the user.

At the end, ask the user to merge the work and keep `next.md` until it is.
Without it, the next thread would not know that the work is on a branch.
