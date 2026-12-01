---
name: reply-drafts
description: Prepare replies, follow-up nudges and first messages for the owner as unsent drafts in the place they will be sent from, then notice when the owner sent them and move the issue on. Use for the daily follow-up pass over open issues, when an issue needs a reply to a colleague, when a follow-up date has passed, and when the owner asks to "draft replies", "nudge people" or "check what I sent".
---

# Reply drafts

Do every part of a reply except pressing send. Read the context, find the
facts, write the draft where it will be sent, and later check whether it went
out. The owner reviews and sends.

## Configure first

| Placeholder | Meaning |
| --- | --- |
| `<STYLE_FILE>` | A page with real samples of how the owner writes: quick chat reply, request to a colleague, message to a manager, email to an outside party |
| `<CHAT>`, `<MAIL>` | The chat and email tools, with API access to drafts and history |

## 1. Sort each open issue into one bucket

| Bucket | Means | Do |
| --- | --- | --- |
| Reply | The only remaining action is one message back in the same conversation | Draft it (step 2) |
| Due follow-up | The owner asked someone for something, the follow-up date has passed, and it has not arrived | Read the source. If it arrived, close the issue. If not, draft a short nudge |
| Due first message | The owner promised to start a conversation and has not | Check it was not already sent elsewhere, then draft the first message to the real recipient |
| Owner's own work | The owner must personally review, write or decide something | Do not draft. List it with a rough effort and any deadline |
| Out of scope | A system change, a meeting, a payment, a ticket to file | Skip, with one line why |

If the bucket is unclear, skip the issue and say so in the report. Do not
ask the owner to classify it.

## 2. Write the draft

1. **Read the source to its latest message**, and the owner's own sent
   messages to that person. If the owner already answered, do not draft;
   record it and move on.
2. **Copy the literal question into your notes.** The draft answers that
   sentence with its scope words intact.
3. **Find the facts.** Memory and earlier agent comments only tell you where
   to look. Read the live source (chat history, the ticket, the document,
   the data) in this run. A claim that something is live, fixed or decided
   needs a source read in this run; otherwise leave it out or mark it as
   unverified.
4. **Write in the owner's voice** from `<STYLE_FILE>`. For a request, use
   three sentences: the problem, the proposed solution, the next step with
   the exact ask, owner and date.
5. **Check it before showing it:**
    - the first line answers the ask;
    - every sentence the reader does not need is gone, including background
      they already have and your own process;
    - at most two questions, each answerable in one word or as an either-or;
    - no commitment, date or number the owner did not give;
    - one topic per message; short lines; no headings or bold in chat;
    - the team's own terms, not yours; inference is marked;
    - about 60% of your first version's length.

## 3. Place it where it will be sent

1. **Look for an existing draft first** in that conversation (the chat tool's
   draft list, the mail thread's drafts). Never clear or overwrite a draft
   the owner started. If one exists, leave yours in the issue comment instead.
2. **Chat:** write into the composer of the exact conversation or thread.
   Mentions must be real mention elements chosen through the tool's
   autocomplete, not typed text. Confirm the draft appears in the draft list.
3. **Email:** save a draft in the existing thread. Never send.
4. **A tool without drafts** (a ticket comment): put the text in the issue
   comment, with the link where it goes.
5. Set the issue to **In Review**. First line: what to send, to whom, and
   what happens after.
6. If the reply commits the owner to new work with its own deadline or
   counterpart, create a separate issue for it now (`issue-hygiene`).

A draft written through an API or a web session may not appear in the
owner's already open desktop app. Say so if you did not check.

## 4. Notice that it was sent

On each pass, for every issue In Review with a draft:

| Where | Sent when | Dropped when |
| --- | --- | --- |
| Chat | A new message from the owner in that conversation after the draft time | The draft is gone and no message followed |
| Email | The draft is gone and a matching message is in Sent | The draft is gone and nothing was sent |
| Comment | A new comment by the owner on that ticket | No new comment |

Read the sent message, not your draft: the owner often rewrites it. Then:

- the reply was the whole result: Done, with a link to the sent message;
- it asked someone for something: Waiting, with the next follow-up date;
- dropped: leave the issue open for the next pass; do not draft again the
  same day.

## 5. Waiting on a chat thread

When a sent message waits for an answer in a chat thread, register the wait
(issue, thread, counterpart, what to do next) in a small registry that a
scheduled script reads every ten minutes. "New" means a message from the
counterpart newer than the last one handled, never "who posted last". When
the counterpart answers, the script starts a session on the issue. When the
wait expires, it starts one session to nudge, re-register or drop it.

## 6. Measure

For each sent draft, record whether it went out unchanged and how similar
the sent text is to the draft. Report both weekly. A category that is often
sent unchanged may later be proposed for direct sending; only the owner can
approve that.

## Never

- Never send, post or publish. The owner sends.
- Never add a fact, date or promise the owner did not give.
- Never prepare a second nudge when a recent one is already visible in the
  source.
