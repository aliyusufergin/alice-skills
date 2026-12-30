---
name: survey
description: Surveys how others have solved this problem and its neighbours
  before committing to an approach. Use when the intent is clear but the
  approach is open or the territory unfamiliar, including an approach
  reopened mid-work.
---

Find out what could change the plan, starting with whether anything needs
making at all.

If the work spans sessions, load the `alice-skills:start` skill before reading.
Its answers decide who may do the reading.

## Frame the questions

Before reading, name the decisions the plan depends on, what is most likely
to fail, and what the user, project and environment already have.
Then ask what a domain expert would add.

## Weigh the evidence

Look for finished products that already do what the user wants, recent ones
included, and for people who tried to build it and how it went for them, even
when the tools at hand seem to cover it.

Look beyond exact matches: existing tools, solutions that carry over from
related problems, known failures, the makers' current guidance, and how skilled
practitioners structure similar work.

Prefer current primary sources and note their dates. Verify what you remember,
and separate what sources show from what you infer.

If the reading would fill this session, hand it out with the questions
it should answer. Load the `alice-skills:delegate` skill first.
Check the claims you'll rely on.

Stop when more reading would no longer change your recommendation.

## Report

Tell the user the bottom line and the open decisions, each with your
recommendation. If the work fits in one session, that is the whole report.

Otherwise also write `.work/<name>/survey.md` (in a Claude project
`/mnt/project-files/work/<name>/survey.md`) in English, with the sections
that bear on a decision: Intent, Bottom line, Options, Pitfalls, Decisions this
opens, Sources. Facts other work in this project needs go to
`.work/knowledge.md`, as "The record" in `step` describes
(`${CLAUDE_SKILL_DIR}/../step/SKILL.md`).
