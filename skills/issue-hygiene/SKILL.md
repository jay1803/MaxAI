---
name: issue-hygiene
description: Create, place, split and close issues in the owner's task tracker so that one issue tracks one result, nothing is tracked twice, every issue has a parent, and every agent turn ends in a state that says whose turn it is. Use before creating any issue, when an issue starts to hold several results, when ending a turn on an issue, and for the hourly duplicate and orphan sweep.
---

# Issue hygiene

The tracker is the only ledger of work. It stays trustworthy only if four
rules hold: nothing is tracked twice, every issue has a home, one issue
tracks one result, and every issue says whose turn it is.

## Configure first

Replace these placeholders before use:

| Placeholder | Meaning |
| --- | --- |
| `<TEAM>` | The tracker team key for the owner's work, for example `PROJ` |
| `<OWNER_ID>` | The owner's user id; every issue is assigned to the owner |
| `<AGENT>` | The agent identity issues are delegated to, if your tracker supports delegation |
| `LINEAR_API_KEY` | Environment variable with an API key. Never write the key into a file |

The script `scripts/issue_guard.py` works with Linear. For another tracker,
keep the same three commands and outcomes and rewrite the API calls.

## 1. Create only through the guard

Never call the tracker's create API directly. Run:

```bash
python3 scripts/issue_guard.py create --team <TEAM> \
    --title "<one result, in plain words>" \
    --description-file body.md \
    --url <each source link> --term "<1-3 object terms>" \
    --parent <PARENT-KEY> --assignee-id <OWNER_ID>
```

Read the exit code:

| Exit | Meaning | Do |
| --- | --- | --- |
| 0 | Created | Use the printed key. |
| 3 | An issue already tracks this source | Comment there with the new signal. Create nothing. If it is closed, reopen or link it. |
| 4 | Similar issues exist | Read each one. Create only if yours is a different result, with `--distinct-from KEY --reason "<why>"`. |
| 5 | No parent and no standalone reason | Pick a parent (step 2), or pass `--standalone "<reason>"`. |

`check` runs the same search without creating. Use it when you only need to
know whether something is tracked.

For an issue created by someone else (the owner, another assistant, a quick
capture), run `check --exclude <ITS-KEY>` with its source links when you first
pick it up. If an older issue tracks the same source, merge: mark the newer
one as a duplicate of the older one and leave one comment saying why. Never
merge an issue the owner wrote without that comment.

## 2. Give every issue a home

Choose the parent in this order:

1. The issue this one follows up.
2. Otherwise the open umbrella issue of the same workstream.
3. Otherwise create an umbrella, but only when this is the workstream's second
   step. One step does not need an umbrella.

A reply or a single ask is never an umbrella. A "related" link does not
replace the parent. Only a real one-off (an invoice, a system notice, a
recurring instance) stands alone, with the reason in `--standalone`.

## 3. One issue, one result

An issue tracks one result with one done criterion, one counterpart (the
person whose answer or acceptance ends it) and one whose-turn state.

Before ending any turn, check: after this turn, will the issue wait on two or
more different people or actions at once? Did this turn add work with its own
done criterion and counterpart? If yes, split now:

1. List the open results: for each, the counterpart, the done criterion,
   whose turn it is, live drafts, and the source links.
2. Make the original issue the parent, or put the new issues under the
   original's existing umbrella.
3. Create one child per result through the guard, with
   `--distinct-from <ORIGINAL> --reason "split from <ORIGINAL>"`. Copy the
   facts each child needs into it, so nobody has to read the old thread.
4. Narrow the original to the result it still owns, and list what moved where.
5. Say in your answer which topic now lives in which child.
6. Read every child and the original back.

Not a split: the steps of one result with one counterpart (draft, the owner
sends, wait for the reply, follow up). Those stay on one issue.

### Coordinated trees

When an umbrella has three or more open children, make it the coordinator
(for example with a label `orchestrated`):

- The owner talks only to the parent. Its description holds the tree's state:
  first line, everything the owner must do across all children; then one row
  per child with state, next step and owner.
- A child never asks the owner directly and never sits in In Review. A child
  that needs the owner goes to Blocked with the first line
  "Waiting for the owner: see <PARENT>". The parent asks for all pending items
  in one message.
- The parent goes to In Review only when the owner must decide, send or act.
  Progress is a comment with the parent in another state.

## 4. End every turn with whose turn

| State | Use when | Write |
| --- | --- | --- |
| Done | Delivered and verifiable; nothing needed from the owner | Evidence: a link or id for every output, and which acceptance item each meets |
| In Review | The owner must review, send or decide | First line: the exact action, to whom, and how the issue completes |
| Waiting | Sent to someone else | The next follow-up date |
| Todo | More agent work is queued | The next step |
| Blocked | Something named blocks it | What blocks it |

In Progress is never a resting state.

Due dates mean only three things: a hard external deadline (label it, for
example `external ETA`), a Waiting follow-up date (if your team does not keep
it in a separate field), or a decision card's deadline. Never write your own
estimated completion date into the due date. Clear it when the result closes.

### Deferred scope

If you leave part of the issue for later, create an issue for that part in the
same turn, link it and name it in your comment. An issue with an untracked
deferred part cannot be Done. A next step of the same result (send a draft,
wait for an answer, check later) is not deferred scope; it stays on the issue.

### Decision cards

When the next step needs the owner's judgment, create a card through the
guard, state In Review, label `decision`, due date = deadline:

```text
Question: what the owner must decide, in one sentence
Level: L1-L2 (internal, reversible) or L3 (external or irreversible); unsure = L3
Evidence: source links and the key facts
Recommendation: what you recommend and why
Default: the exact writes that happen if there is no reply by the deadline
         (L3: "none, not carried out by silence")
Undo: how to reverse the default
Deadline: YYYY-MM-DD (three working days)
```

## 5. Hourly sweep

Run on a schedule, as code first:

1. `issue_guard.py orphans --team <TEAM> --hours 2`: give each listed issue a
   parent or a standalone line.
2. For issues created in the last two hours, run `check --exclude <KEY>` with
   their source links; merge confirmed duplicates (newer into older) with one
   comment.
3. Start a model session only if step 1 or 2 found something.

## Never

- Never create an issue to hold a step of an existing result.
- Never leave an agent-created issue in Todo or Backlog without a next step.
- Never close an issue only because its checkboxes are ticked; check the
  result itself.
- Never retry a write whose outcome is unclear. Read the issue back first.
