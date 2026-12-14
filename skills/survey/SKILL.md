---
name: survey
description: Surveys how others have solved this problem and its neighbours
  before committing to an approach. Use when the intent is clear but the
  approach is open or the territory unfamiliar, including an approach reopened
  mid-work.
---

Find what could change the plan before committing, including whether
anything needs building.

## Frame the questions

Before reading, identify the decisions still open, likely failures and
what the user, project and environment already have.

Start with what's at hand. It changes which questions remain.
Check how the makers currently recommend using the tools and platforms,
and how skilled practitioners structure similar work.
Then ask what a domain expert would add to your questions.

## Weigh the evidence

Look beyond exact matches to existing tools, solutions to related problems,
known failures and current practice.

Prefer current primary sources. Note dates and favour the newest sources
in fast-moving fields. Verify what you remember.
Distinguish what sources show from what you infer.

Delegate reading that would fill this session to keep it light.
Load `delegate` before any hand-off. Give each subagent its questions
and enough context to answer them.

Stop when more reading would no longer change your recommendation.

## Report

If the work fits in one session, report in chat only. Write no file.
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
checks and traps, in `.work/knowledge.md` instead. Follow "The record"
in `step` (`${CLAUDE_SKILL_DIR}/../step/SKILL.md`) to create and maintain it,
including the `CLAUDE.md` import.

Tell the user the bottom line and the open decisions.

Speak to the user in their language throughout, including brief notes
between tool calls.
