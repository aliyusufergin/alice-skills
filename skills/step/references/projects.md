# The record in a Claude project

Each cloud thread of a project works in its own fresh clone, on its own branch,
in a container that can vanish with whatever was not pushed. The threads share
`/mnt/project-files/`, so the record lives there: read `.work/` in the skills as
`/mnt/project-files/work/`.

A thread without that folder, such as one on the user's own computer, keeps
`.work/` in the repository. It can't see the project's record, so if the work
began in the project, tell the user instead of starting a second record.

## Setup

- The repository holds no record, so don't ask whether it is public, and import
  nothing into its instruction file. The import would not reach the folder.
- If the clone has a `.work/` and the folder has no `work/`, copy it there and
  tell the user which copy now counts. Offer to remove the old one and its
  import from the repository, unless they also work there outside the project.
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
   thread's hold, find out whether that thread still works on it. If it does, or
   you can't tell, change nothing and ask the user. Otherwise copy
   `work/<name>/` to `work/.history/<name>-<UTC time>/`, since the folder has no
   history, and put your own hold at the top of `next.md`:

   ```markdown
   Held by <$CLAUDE_CODE_REMOTE_SESSION_ID> since <UTC time>: <the step>
   ```

   Read it back after ten seconds, as writes take a moment to show. If another
   thread's hold is there, that thread has the work.
3. **Start from the work so far.** Your clone has the default branch. If
   `next.md` names a branch that is not merged yet, build on that one.
4. **Push, then record.** Commit and push the work before the record says it
   exists. Under Facts, name the branch, commit and pull request.

Your handover replaces the hold. Leave none behind when you stop, also when you
stop to wait for the user.
