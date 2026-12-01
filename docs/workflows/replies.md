---
summary: "How an ask becomes a reply draft the owner can send in one step, and how the agent notices that it was sent."
---

# Replies and follow-ups

This is the "automatic reply" part of the system. The agent does all of the
work of a reply except pressing send: it reads the context, finds the facts,
writes the draft where it will be sent, and later checks whether it went out.
The rules for the draft itself are in [Drafts for review](drafts-for-review.md).

## Which issues get a draft

The follow-up pass reads open issues and sorts each one into one bucket
before it does anything:

| Bucket | What it means | What the agent does |
| --- | --- | --- |
| Reply | The only remaining action is one message back in the same conversation. | Draft the reply. |
| Due follow-up | The owner asked someone for something, the follow-up date has passed, and it has not arrived. | Check the source first. If it arrived, close the issue. If not, draft a short nudge. |
| Due first message | The owner promised to start a conversation and has not yet. | Check that it was not already sent elsewhere, then draft the first message to the real recipient. |
| Owner's own work | The owner must personally review, write or decide something. | Do not draft. List it with a rough effort and any deadline. |
| Out of scope | A system change, a meeting, a payment, a ticket to file. | Skip, with one line why. |

If the bucket is unclear, skip the issue and say so in the report. Do not ask
the owner to classify it.

## Writing the draft

1. **Read the source to its latest message.** Read the whole thread and the
   owner's own sent messages to that person. If the owner already answered,
   do not draft; record it and move on.
2. **Copy the literal question into notes.** The draft must answer that
   sentence, with its scope words intact.
3. **Find the facts.** Look in memory first to learn where to look, then read
   the live sources (chat history, the ticket, the document, the data).
   Memory and earlier agent comments are pointers, not proof. A claim that
   something is live, fixed or decided needs a source read in this run.
4. **Write in the owner's voice.** Keep a short style file with real samples
   of how the owner writes in each register (quick chat reply, request to a
   colleague, message to a manager, email to an outside party). For a request,
   use three sentences: the problem, the proposed solution, and the next step
   with the exact ask, owner and date.
5. **Run the pre-show checklist** in [Drafts for review](drafts-for-review.md#before-showing-a-draft).
6. **Place the draft where it will be sent.** Chat: the composer of the right
   conversation or thread, confirmed through the chat tool's draft list.
   Email: a saved draft in the right thread. A comment in a tool the agent
   cannot draft in: the text in the issue comment, with the link.
7. **Set the issue to In Review.** The first line says what to send, to whom,
   and what happens after.
8. **Log the work the reply leaves behind.** If the reply commits the owner to
   something with its own deadline or counterpart, that is a new deliverable
   and gets its own issue in the same turn.

## Noticing that it was sent

The owner should not have to report "sent". The agent checks the place where
the message lives:

- **Chat**: a new message from the owner in that conversation after the draft
  was written. Read the sent message, not the draft: the owner often rewrites
  it.
- **Email**: the draft is gone and a matching message is in Sent.
- **Comment**: a new comment by the owner on that ticket or page.

When the reply was the whole deliverable, the issue is Done. When it asked
someone for something, the issue moves to Waiting with the next follow-up
date. When the draft was dropped (deleted, no message sent), the issue stays
open and the next pass looks at it again.

## Waiting on someone else

A reply that asks another person or another agent for something creates a
wait. Two things watch for the answer, so the owner never has to:

- the issue's Waiting state and follow-up date, which the stalled-issue check
  reads;
- for waits on a chat thread, a registered wait that the
  [wait watch](reply-watch.md#wait-watch) reads every ten minutes. When the
  counterpart posts something new, the watch starts a session on the issue.

The counterpart decides how often to look. Another AI agent answers in
minutes, so an hourly check wastes most of its speed. A person may take days,
so a ten-minute check costs nothing when it runs as code.

## Measuring it

For each draft, record whether it was sent unchanged and how similar the sent
text is to the draft. A rising unchanged share is the signal that a category
could later be sent by the agent directly, which only the owner can approve.
