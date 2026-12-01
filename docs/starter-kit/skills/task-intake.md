---
summary: "Read every source in full with fixed scripts, judge only what they list, and give each real ask one outcome."
---

# Task intake

Use it for the daily sweep and short windows during the day. The skill expects one small reader script per source, which you write for your own tools; the file format it expects is in the skill. The reasons behind each step are in [Intake](../../workflows/intake.md).

## What you change

1. The sources to read and the owner's identity in each.
2. A reader script per source that writes the JSON file described in the skill, with an honest `complete` flag.
3. Where the per-source covered-through times are stored.
4. The rules file that lists what the agent may do without asking.

## Get it

- Download: [task-intake.zip](https://work.maxoxo.me/skills/task-intake.zip)
- Plain URL for your agent: `https://work.maxoxo.me/skills/task-intake/SKILL.md`
- Or copy the file below. See [Skills](index.md) for where to put it.

## The file

````markdown
--8<-- "skills/task-intake/SKILL.md"
````
