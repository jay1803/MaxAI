---
summary: "Copy one prompt to your agent and it writes the skill for your own tools: task intake, task tracker, reply drafts."
---

# Skills

A skill is an instruction file that your agent follows every time it does
one kind of work. The three skills here cover the system's basic jobs:
collecting asks, keeping the task tracker clean, and drafting replies.

You do not download these skills. Your tools are different from ours, so the
best skill is one written for them. Each page gives you one prompt. Copy it
to your agent, and the agent asks you a few questions about your tools,
writes the skill, tries it once without changing anything, and saves it.

| Skill | What it does |
| --- | --- |
| [Task intake](task-intake.md) | Reads your chat, email and document comments, finds what people ask of you, and adds each real ask to your task tracker. |
| [Task tracker](task-tracker.md) | Keeps the tracker trustworthy: no duplicates, every task in a group, one result per task, and a state that says whose turn it is. |
| [Reply drafts](reply-drafts.md) | Drafts replies and follow-ups where you will send them, leaves them unsent, and notices when you sent them. |

## How to use a prompt

1. Open the page and click **Copy** on the prompt.
2. Paste it into a new conversation with your agent.
3. Answer its questions. If you are not sure, accept the default it suggests.
4. Read the skill it writes, and watch its trial run. Tell it what to fix.
5. Use the skill by hand for a week before you put it on a schedule.

Start with the task tracker skill, because the other two add tasks to the
tracker. Then add intake with one source, and replies last.

The prompts work with any agent that can read your tools and save a file.
The agent uses the connections it already has (connectors, a browser, apps).
No code or API keys are needed.

## Where the skill file goes

| Agent | Where |
| --- | --- |
| Claude Code | `~/.claude/skills/<name>/SKILL.md` for all projects, or `.claude/skills/<name>/SKILL.md` in one project |
| Other agents that read skill files | Their skills folder |
| Agents without skills | The agent's custom instructions or project instructions |

## Keep it current

When the agent makes a mistake, tell it to fix the skill, not just the
result. A skill that is corrected each time it is wrong gets better every
week. See [Skills](../../knowledge/skills.md) for how skills are reviewed.
