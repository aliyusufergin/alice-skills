---
name: survey
description: Surveys how others have solved this problem and its neighbours
  before committing to an approach. Use when the intent is clear but the
  approach is open or the territory unfamiliar, including an approach
  reopened mid-work.
---

Before committing to a plan, find out what could change it.
Find out whether anything needs making at all.

If the work spans sessions, it will have a record, so load `start`
(`${CLAUDE_SKILL_DIR}/../start/SKILL.md`) before reading. Its answers
decide who may do the reading.

## Frame the questions

Before reading, identify the decisions the plan depends on, what is most
likely to fail and what the user, project and environment already have.

Start with what's at hand. It changes which questions remain.
Read the makers' current guidance on using the tools and platforms
and how skilled practitioners structure similar work.

Then ask what a domain expert would add to your questions.

## Weigh the evidence

Look beyond exact matches. Consider existing tools, solutions that carry
over from related problems, known failures and current practice.

Prefer current primary sources. Note when each was written.
Favour the newest sources in fast-moving fields. Verify what you remember.
Distinguish what sources show from what you infer.

If the reading would fill this session, give it to subagents to keep
the session light. Load `delegate` before any hand-off.
Give each subagent its questions and enough context to answer them.

Stop when more reading would no longer change your recommendation.

## Report

If the work fits in one session, report in chat and skip `survey.md`.
Otherwise write `.work/<name>/survey.md` in English.
Omit sections that have no bearing on a decision.

```markdown
## Intent
The intent and assumptions agreed so far.

## Bottom line
What this changes about the plan.

## Options
The approaches worth considering and their trade-offs.

## Pitfalls
What has gone wrong for others.

## Decisions this opens
Each with your recommendation.

## Sources
```

Put facts other work in this project needs, such as domain terms,
checks and traps, in `.work/knowledge.md` instead. If it is missing,
load `start` to create it. "Project knowledge" in `step`
(`${CLAUDE_SKILL_DIR}/../step/SKILL.md`) says how to keep it.

Tell the user the bottom line and the open decisions.

Speak to the user in their language throughout, including brief notes
between tool calls.
