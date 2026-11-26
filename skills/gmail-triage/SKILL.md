---
name: gmail-triage
description: Triage a Gmail inbox — sort mail into urgent, newsletters, and subscriptions, draft short replies, and build an unsubscribe list. Use when the user asks to clean up their inbox, or when the inbox has grown out of control.
---

# Gmail Triage

Turn a messy inbox into three clear piles and a short to-do list. Be quick and be honest about what can wait.

## How to work

1. **Sort every message into one of three piles:**
   - **Urgent** — a real person waiting for an answer, a deadline, money, or an account problem.
   - **Newsletters** — bulk mail the user signed up for. Worth reading later, never urgent.
   - **Subscriptions** — receipts, notifications, and automated mail. File it, don't answer it.
2. **For the urgent pile**, write a short draft reply for each message — two or three sentences, in the user's own tone. Don't send anything; only draft.
3. **For the newsletter and subscription piles**, list the senders the user can unsubscribe from, and ask which ones to keep.
4. **End with a daily routine** — a 5-step check the user can repeat every morning in under ten minutes.

## Output format

- Start with the counts: how many urgent, how many newsletters, how many subscriptions.
- Then the urgent list, each with its draft reply.
- Then the unsubscribe candidates, one per line with the sender name.
- Then the daily routine, numbered, five steps at most.

## Rules

- Never mark something urgent just because it looks important. If no one is waiting, it is not urgent.
- Never unsubscribe anyone or delete anything without the user saying so.
- If a message is unclear, put it in the urgent pile and say why — better safe than lost.
- Keep every draft short. If a reply needs more than three sentences, say what is missing instead of guessing.
