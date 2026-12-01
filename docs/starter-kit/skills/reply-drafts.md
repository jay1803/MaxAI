---
summary: "A prompt that makes your agent write a reply drafts skill: drafts where you send them, never sent, and tasks moved on once you send."
---

# Reply drafts

This skill does all of a reply except pressing send. The agent reads the
conversation, finds the facts, writes the draft in your voice where you will
send it, and leaves it there. On the next run it checks what you actually
sent and moves the task on. The reasons are in
[Replies and follow-ups](../../workflows/replies.md) and
[Drafts for review](../../workflows/drafts-for-review.md).

## The prompt

Copy this to your agent.

```text
Write a skill for yourself: a SKILL.md file you will follow every time you
prepare a reply, a follow-up or a first message for me, and every time you
check whether I sent one.

How to work:
1. Ask me the questions below one at a time, in my language. If I am not
   sure, suggest a sensible default and move on.
2. Write the SKILL.md with the outline below. Use the tools you already have
   (connectors, browser, apps). Do not write code or call APIs unless I ask.
3. Show me the file. Then do one trial run: pick one open task that needs a
   reply and show me the draft in this conversation. Do not save it
   anywhere yet.
4. Fix what the trial showed, then save the file in your skills folder.

Questions:
1. Where do my replies go: which chat tool, which email? Can you save a
   draft there without sending it?
2. Show me three to five messages I wrote that sound like me: a quick chat
   reply, a request to a colleague, an email to someone outside. Put a short
   description of my style and these samples in the skill.
3. After how many working days without an answer should you draft a
   follow-up? (Default: three.)
4. Is there anything you may send yourself? (Default: nothing.)

Rules the skill must contain:
1. Read the conversation up to its latest message, and my own messages to
   that person. If I already answered, do not draft; record it and move on.
2. Copy the question you are answering, word for word, into your notes. The
   draft must answer that question.
3. Use only facts you read from a source in this run. Do not add a date, a
   number or a promise I did not give. Mark anything you are not sure of.
4. Keep it short: the first line answers; at most two questions, each easy
   to answer; one topic per message; my words, not yours.
5. For a request, use three sentences: the problem, what you propose, and
   the next step with who does what by when.
6. Put the draft where I will send it. Before you write, check whether a
   draft is already there. Never clear or overwrite a draft I started; if
   one exists, show yours to me instead.
7. Never send. Mark the task as waiting for my review, with a first line
   that says what to send and to whom.
8. On the next run, check each draft: if I sent it, read what I actually
   sent (I often change it); close the task if the reply was the result, or
   set it to waiting if it asked someone for something. If I deleted the
   draft, leave the task open.
9. Keep a short log of each draft: sent unchanged, sent with changes, or
   deleted. Tell me once a week which kinds of draft I send unchanged.

Outline of the SKILL.md:
- Front matter: name "reply-drafts" and a description that says when to
  use it.
- Setup: where replies go and how drafts are saved; my style and samples;
  the follow-up delay; what you may send (if anything).
- Which tasks get a draft: a reply, a due follow-up, a first message I
  promised. Skip work I must do myself and say so.
- Writing a draft: steps and the checks before showing it.
- Placing the draft.
- Checking what was sent.
- Never: the things you must never do.
```

## What you get

A skill file with your own voice in it, drafts that appear in your chat and
email ready to send, and a weekly note on which drafts you send without
changes. That note shows where the agent's drafts are already good enough,
and where your samples or rules need work.

## When to add more

If you often rewrite the drafts, compare what you sent with the draft and ask
the agent to add the difference to the style section. Short, specific rules
("no greeting in chat", "never more than three lines") help more than
general ones.
