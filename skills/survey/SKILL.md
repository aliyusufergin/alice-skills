---
name: survey
description: Surveys how others have solved this problem and its neighbours
  before committing to an approach. Use when the intent is clear but the
  approach is open or the territory unfamiliar, including an approach reopened
  mid-work.
---

Before committing to a plan, find out what could change it and whether
anything needs making at all.

## Boundaries

- Distinguish what primary sources show from what you infer, and verify what
  you remember rather than relying on stale knowledge.
- Stop reading once more reading would no longer change your recommendation.
- If reading would fill this session's context, load `delegate` before handing
  it to subagents or an approved external agent, and give each its questions
  and needed context.

## What to investigate

Focus on the decisions the plan depends on, what is most likely to fail, and
what the user, project, and environment already have — checking what is at
hand changes which questions remain.

Look beyond exact matches: read makers' current guidance on the tools and
platforms involved, see how skilled practitioners handle similar or adjacent
problems, check known failures, and ask what a domain expert would add.
Prefer current primary sources, note when each was written, and favour the
newest sources in fast-moving fields.

## Report

If the work fits in one session, report in chat and skip `survey.md`.
Otherwise write `.work/<name>/survey.md` in English, keeping these headings
(omit sections with no bearing on a decision):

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

Put reusable project facts (such as domain terms, check methods, and traps)
in `.work/knowledge.md` instead, following "Project knowledge" in `step`
([step](../step/SKILL.md)).

Tell the user the bottom line and the open decisions.

Speak to the user in their language throughout, including brief notes
between tool calls.
