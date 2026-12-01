---
summary: "Three skills you can install in your own agent: collect asks, keep the tracker clean, and draft replies."
---

# Skills

The rest of this site describes the system. These three skills are working
versions of its three basic jobs, written for any agent that can read a
`SKILL.md` file. They are generic: placeholders in angle brackets mark what
you fill in for your own tools.

| Skill | Job | Needs |
| --- | --- | --- |
| [Issue hygiene](issue-hygiene.md) | Create issues without duplicates, give each a parent, split issues that hold several results, end every turn with whose turn it is | A tracker API key (the script is written for Linear) |
| [Task intake](task-intake.md) | Read chat, email, doc notifications and stalled issues, and give every real ask one outcome | A reader per source, the agent rules file |
| [Reply drafts](reply-drafts.md) | Draft replies and nudges where they will be sent, then notice when they were sent | Chat and email access with drafts, a style file |

## Install in this order

1. The [agent rules file](../agents-md.md). The skills refer to its
   authority tiers and whitelist.
2. **Issue hygiene.** The other two create issues through its guard.
3. **Task intake**, starting with one source.
4. **Reply drafts**, once intake is creating issues you trust.

## Three ways to get a skill

Each skill page shows the full file. Then:

1. **Copy it.** Use the copy button on the code block and save it as
   `SKILL.md` in a folder named after the skill.
2. **Download it.** The zip holds the whole folder, including scripts and
   tests.
3. **Let your agent fetch it.** Every file has a plain URL. Tell your agent,
   for example: "Install the skill at https://work.maxoxo.me/skills/issue-hygiene/SKILL.md
   and its scripts, then ask me for each placeholder."

## Where the folder goes

| Agent | Folder |
| --- | --- |
| Claude Code | `~/.claude/skills/<name>/` for all projects, or `.claude/skills/<name>/` in one project |
| Other agents that read `SKILL.md` files | Their skills folder |
| Agents without skills | Paste the file into the agent's instructions or rules file |

## Before the first run

- Fill every placeholder. Run each skill once by hand and watch what it does
  before you schedule it.
- Keep API keys in environment variables. Nothing in these skills needs a key
  written into a file.
- Change the skill when your process changes. Each skill should describe what
  your agents actually do today.
