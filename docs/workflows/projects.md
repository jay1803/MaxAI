---
summary: "How issues are grouped into projects, when one issue is split, how a parent coordinates its children, and the one page each project keeps current."
---

# Organizing projects

Intake produces many small issues. This page is how they stay organized: every
issue has a home, one issue tracks one result, big pieces of work have one
coordinating parent, and each project keeps one entry page that anyone can
read.

## Every issue has a home

Each new issue gets a parent, chosen in this order:

1. the issue it follows up;
2. otherwise the open umbrella issue of the same workstream;
3. otherwise a new umbrella, created when this is the workstream's second
   step (one step does not need an umbrella).

A reply or a single ask is never an umbrella. A "related" link does not
replace the parent. Only a real one-off (an invoice, a system notice, a
recurring instance) stays without a parent, with one line saying why. The
creation command offers parent candidates, and an hourly sweep lists new
parentless issues so that they get a parent or a reason within the hour.

## One issue, one result

An issue tracks one result with one done criterion, one counterpart and one
"whose turn" state. When a turn would leave an issue waiting on two or more
different people or actions at once, split it in that same turn:

1. Make the original issue, or a new umbrella, the parent.
2. Create one child per result, each with its own counterpart and next step.
3. Narrow the original issue to the result it still owns.
4. Move each conversation to its child, so replies land in the right place.
5. Read the tree back.

The steps of one result with one counterpart stay on one issue. So does a
one-time FYI message. Splitting is for parallel waits, not for sequence.

## Coordinated trees

When a piece of work has three or more open children, the parent becomes the
coordinator (mark it with a label such as `orchestrated`):

- **The owner talks only to the parent.** Its description holds the state of
  the whole tree: on the first line, everything the owner must do across all
  children; then one row per child with its state, next step and owner.
- **Children are work orders.** Each runs as a worker session, in parallel,
  with a cap on how many run at once (for example three). A worker never asks
  the owner anything directly and never leaves its child in In Review.
- **A child that needs the owner** goes to Blocked with the first line
  "waiting for the owner: see the parent". The parent then asks for all
  pending items in one message.
- **The parent goes In Review only when the owner must decide, send or act.**
  Progress is a comment with the parent in another state, so the owner can
  skip it.
- When a worker ends, the relay tells the parent. The parent batches these
  events, decides which children start next, and is the only one that writes
  to the owner.

This keeps the owner's queue to one item per piece of work, however many
issues sit under it.

## The project entry page

Each project keeps one entry page: the page anyone opens to learn what the
project is, where it stands, what to read and whom to ask. A copyable outline:

```text
TL;DR: what it is and its status, in three lines
Start here, by role: what each role (sales, support, engineering, leadership)
  should read first
What it is: the product explanation in plain words
Status and milestones: dated, with the next checkpoint
Current rules: decided facts (eligibility, terms, behavior), each linked to
  its rule record
Resources: every document with an owner and a status; missing documents are
  listed as missing
People and channels
Decisions: dated, with who decided
Glossary
Update log
```

The tracker's copy is for the owner. A copy that colleagues can open lives in
the shared docs tool, written for them, with no links into the owner's
tracker.

## Rules and changes

A project rule is a decided fact that other people rely on: who is eligible,
what a plan includes, how a feature behaves, a partner term. Each rule has one
home, a rules database in the shared docs tool, and every change gets a row in
a change table (rule, before, after, effective date, who decided, source).

A rule-change collector reads chat, comments and email for decisions that
change a rule. Each candidate is checked against the whole source thread,
because a later message can reverse the first reply, and against the existing
rule rows, so that a known rule is not recorded as new. The change issue is
Done when the decided rule is written to its home. Notifying people and
updating dependent documents become follow-up issues.

## Keeping it current

- **Weekly project sync**: a recurring issue per project. The agent reads
  what happened since the last update (tracker activity, chat, meetings) and
  posts a short status update: a dated list of what happened and what comes
  next, plus a metrics snapshot when relevant, and a health value.
- **Gap review on request**: compare the project's stage with a checklist for
  that stage (for example: is there a support guide before launch?) and list
  the gaps in priority order.
- **Planning** uses the project order the owner sets for the quarter. See
  [Planning](planning.md).
