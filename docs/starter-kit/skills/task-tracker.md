---
summary: "A prompt that makes your agent write a task tracker skill: no duplicates, every task in a group, one result per task, a clear whose-turn state."
---

# Task tracker

This skill keeps your task tracker worth trusting. Before the agent creates a
task it checks for an existing one. Every task has a group, holds one result,
and ends each turn in a state that says who acts next. The other two skills
add tasks through these rules. The reasons are in
[Task tracker](../../system/task-tracker.md) and
[Organizing projects](../../workflows/projects.md).

## The prompt

Copy this to your agent.

```text
Write a skill for yourself: a SKILL.md file you will follow every time you
create, update, split or close a task in my task tracker, and every time you
stop working on a task.

How to work:
1. Ask me the questions below one at a time, in my language. If I am not
   sure, suggest a sensible default and move on.
2. Write the SKILL.md with the outline below. Use the tools you already have
   (connectors, browser, apps). Do not write code or call APIs unless I ask.
3. Show me the file. Then do one trial run: look through my open tasks and
   tell me which tasks break the rules and what you would change. Change
   nothing yet.
4. Fix what the trial showed, then save the file in your skills folder.

Questions:
1. Which task tracker do I use?
2. Which states do I use? (Default: Todo, Waiting, In Review, Done.)
3. How do I group work: projects, parent tasks, lists or labels?
4. Who should tasks be assigned to? (Default: me.)
5. What does a due date mean to me? (Default: only a real deadline that
   someone else set.)

Rules the skill must contain:
1. No duplicates. Before you create a task, search open tasks and tasks
   closed in the last two weeks for the same source link and for a similar
   title. Same source: add a comment to that task. Similar title: read it,
   and create a new task only if it is a different result.
2. Every task has a home. Put it under the task it follows up; otherwise
   under the open parent task of the same piece of work; otherwise create
   that parent when the work gets its second task. A task that is truly a
   one-off says why in one line.
3. One task, one result. A task has one result, one person whose answer or
   approval ends it, and one next step. If a task would wait on two people
   at once, split it into one task per result and say which conversation
   moved where.
4. Whose turn. Every time you stop working on a task, set its state:
   Done when the result exists (add the link to it); In Review when I must
   review, send or decide (the first line says exactly what I must do);
   Waiting when someone else acts next (say who, and the date to check
   again); Todo when you have more work (write the next step). Never leave a
   task "in progress" when you stop.
5. Due dates mean only real deadlines. Never put your own estimate there.
6. If you leave part of a task for later, create a task for that part now
   and link it.
7. Once a week, list tasks with no home, possible duplicates, and tasks with
   no change for seven days, and fix or report each one.

Outline of the SKILL.md:
- Front matter: name "task-tracker" and a description that says when to
  use it.
- Setup: the tracker, my states and what each means, how work is grouped,
  who tasks are assigned to.
- Creating a task: the duplicate search, choosing the home, writing the
  title and the first lines.
- Splitting a task: when and how.
- Ending a turn: the state table.
- Weekly cleanup.
- Never: the things you must never do.
```

## What you get

A skill file of about one page, using your tracker's own states and
grouping, and a first report of the tasks that break the rules today. After
that, the agent checks for duplicates before every new task and leaves each
task in a state you can act on.

## When to add more

If duplicates still appear, the agent is skipping the search. Ask it to
search by the source link first, then by title, and to write in the task
which search it ran. If that still fails, a small script that refuses to
create a task without the search is the next step. That is what this system
does today: see [One deliverable, one issue](../../system/task-tracker.md#one-deliverable-one-issue).
