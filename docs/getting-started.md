---
summary: "The smallest version you can run this week, and the order to add the rest over a month."
---

# Getting started

You do not need the whole system on day one. This order gives value early and
adds each part only after the previous one works.

## Week 1: one ledger and one rules file

1. Pick one task tracker with an API and per-issue comments (this site uses
   Linear). Create one team for your own work.
2. Set up the workflow states from [Task tracker](system/task-tracker.md):
   Backlog, Todo, In Progress, Waiting, In Review, Done, Canceled, Duplicate.
3. Write a rules file for your agents, starting from the
   [agent rules template](starter-kit/agents-md.md). Fill in your authority
   tiers and your whitelist. Keep it short.
4. Do your work through issues: every ask you get becomes an issue, every
   agent turn ends in a "whose turn" state.

## Week 2: intake

5. Add a daily collector run that reads your chat and email for asks and
   creates or updates issues (see [Intake](workflows/intake.md)). Start with
   one source. The [task intake](starter-kit/skills/task-intake.md) prompt
   makes your agent write this skill for your tools.
6. Make the duplicate check and the parent rule part of every issue creation,
   with the [task tracker](starter-kit/skills/task-tracker.md) prompt.
   Duplicates are the first thing that makes people stop trusting the ledger.
   See [Organizing projects](workflows/projects.md) for parents and splitting.

Start without code. Move a step into a script only when the agent keeps
getting it wrong: reading a source that it misses messages in, or a
duplicate check it skips.

## Week 3: drafts and decisions

7. Turn on the drafts rule and the daily follow-up pass: agents prepare
   replies in place, never send, and close the issue once they see the reply
   was sent (see [Replies and follow-ups](workflows/replies.md) and the
   [reply drafts](starter-kit/skills/reply-drafts.md) skill prompt). Track how much
   you edit each draft.
8. Introduce [decision cards](workflows/decision-cards.md) for choices that
   need you, with a default and a deadline.

## Week 4: checks and the loop

9. Add the [independent Done check](workflows/done-check.md).
10. Add the [reply watch](workflows/reply-watch.md) so agents pick up your
    answers without being mentioned.
11. Start the weekly [improvement loop](workflows/improvement-loop.md) and a
    change log for agent-made rule changes.

## What you need

- An agent that can run unattended on a schedule, read your chat and email,
  and call your tracker's API. A browser-based agent with your logged-in
  sessions is the simplest option.
- A coding agent for anything that changes code.
- A Git repository for the agents' rules, skills and memory, so every change
  is reviewable and reversible.

See [Tools](tools.md) for the specific stack and alternatives.

## Without a relay

The relay (a service that turns tracker comments into agent sessions) is the
hardest part to build, and you can start without it. Weeks 1 to 3 work with
scheduled runs only: the collector creates issues, the follow-up pass drafts
replies, and an hourly scheduled run plays the reply watch by reading your
new comments on open issues and acting on them. What you lose is speed: an
answer waits for the next scheduled run instead of starting a session at
once.

When you add a relay, it needs four things:

1. Start a session for an issue when the owner comments on it, reacts to an
   agent comment, or delegates it to the agent.
2. Ignore events that the agent's own identity caused, or the agent will
   trigger itself in a loop.
3. Let an agent start a session on another issue on purpose.
4. Record each dispatch and its outcome, so that a failed or dropped run can
   be found and resumed.

Useful later: one-click options in a session, a cap on parallel sessions,
and a gate that rejects issue creates that skipped the duplicate check.
