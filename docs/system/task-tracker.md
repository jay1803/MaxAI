---
summary: "States that mean whose turn it is, one issue per deliverable, and due dates that stay honest."
---

# Task tracker

The tracker is the single ledger. These conventions make its state mean the
same thing to the owner and to every agent. The examples use Linear; any
tracker with custom states, labels, parent issues, due dates, templates and an
API works.

## States mean "whose turn"

| State | Meaning | What the agent writes |
| --- | --- | --- |
| Backlog | Not planned. | Nothing required. |
| Todo | More agent work is queued. | The next step. |
| In Progress | An agent is working right now. Never a resting state. | Nothing; leave it before the turn ends. |
| Waiting | Sent to someone else; waiting for them. | The due date is the next follow-up date. |
| In Review | The owner must review, send or decide. | The first line of the comment says exactly what. |
| Done | Delivered and verifiable; nothing needed from the owner. | Evidence links for every output. |
| Canceled | Not doing it. | Why. |
| Duplicate | Same deliverable as another issue. | Link to the kept issue. |

Every agent turn on an issue ends in one of these states. An optional Blocked
state works too, but it must name what blocks it. In a
[coordinated tree](../workflows/projects.md#coordinated-trees), a child that
needs the owner uses Blocked and points to its parent, so that In Review keeps
one meaning: the owner must act.

## Assignment

- Every issue is assigned to the owner, so the owner's views show everything.
- Every issue is delegated to the executing agent, so the relay knows which
  agent responds to comments.
- Agents create issues through one creation command, under the agent's own
  identity. Because the relay ignores events the agent caused itself, a new
  issue does not start a session by itself. When it should start now, the
  command starts it explicitly through the relay after the create. This keeps
  "create" and "start" as two deliberate steps instead of a side effect of
  which identity was used.
- An issue that someone else created (the owner, the cloud assistant, a
  quick capture) gets an intake check when an agent first picks it up: is it
  a duplicate, does it have a parent, which skill does it need.

## Due dates

The owner reads a due date as a commitment. Use the due date only for:

- a hard external deadline (label it, for example `external ETA`);
- a Waiting issue's next follow-up date;
- a decision card's deadline.

Never write an agent's estimated completion date into the due date. Clear the
due date when the deliverable closes.

## One deliverable, one issue

Every create goes through one command that runs the duplicate check itself.
It searches open issues and issues closed in the last two weeks, including
their descriptions and comments, for the same source link and the same
objects, and then:

- **refuses** when an open issue already tracks the same source: comment
  there instead;
- **refuses until cleared** when a similar issue exists: read it, and create
  only for a different deliverable, with a one-line reason and a link;
- **creates** when nothing is similar, and also refuses a create with no
  parent and no reason to stand alone.

The relay enforces this: it rejects direct creates in the owner's team that
did not come through the command. Agents do not have to remember the rule,
because there is no other path.

Source links are compared in a canonical form (for example, the same email
thread can appear as several different URL and ID formats). A new ask on a
closed issue reopens or links that issue. A safety-net sweep runs hourly,
merges confirmed duplicates (the newer one becomes Duplicate of the older) and
lists new issues with no parent.

The opposite failure matters too: one issue that holds several results. See
[One issue, one result](../workflows/projects.md#one-issue-one-result).

## Every issue has a home

Set a parent on every new issue: the issue it follows up, or else the open
umbrella issue of the same workstream, or else create the umbrella when this is
the workstream's second step. "Related" links do not replace the parent. Only a
real one-off (an invoice, a system notice, a recurring instance) stays
standalone, with one line saying why. See
[Organizing projects](../workflows/projects.md).

## Deferred scope gets its own issue

When an agent leaves part of an issue for later, it creates an issue for that
part in the same turn, links it and names it in its comment. An issue with an
untracked deferred part cannot be Done. A next step of the same deliverable
(send a draft, wait for an owner, check later) is not deferred scope: it stays
on the same issue as its next state.

## Labels that drive automation

| Label | Use |
| --- | --- |
| `decision` | A decision card. |
| `needs-you` | A step only the owner can do (credential, consent, device). |
| `check-failed` | The independent check failed; an agent fixes it. |
| `silence-default` | A decision card was carried out by its silence default. |
| `rule-change` | A change to a project rule that must be recorded in its home doc. |
| `external ETA` | The due date is an external commitment. |
| `orchestrated` | The parent of a coordinated tree; the owner talks only to it. |
| `skill: <name>` | The one skill this issue needs (one label per issue, from a label group). The relay shows that skill's files in every session on the issue, including follow-ups. |

## Views

- **My turn**: In Review, plus anything labeled `decision` or `needs-you`.
  This is the owner's only queue.
- **Today / This week / This month**: by due date and cycle.
- **Weekly cycles**, Monday to Sunday. The weekly planner places issues in the
  cycle.
- **Auto-close**: Backlog and Todo issues untouched for three months are
  canceled automatically.

## Templates

Recurring work runs from issue templates (daily plan, weekly plan, daily agent
check, weekly review, skill review, monthly workflow review, research radar)
and one-off templates (decision card, chat task, project sync, correction
retro, workflow improvement). See [Issue templates](../starter-kit/issue-templates.md).

Recurring instances may be created days before they are due and may not start
an agent session by themselves. A watchdog routine runs each recurring
instance on its due date. See [Watching for replies](../workflows/reply-watch.md#recurring-issues).
