---
name: allius-private-data
description: Use before sending text that contains people's private details (names, emails, phone numbers, addresses, card, bank or ID numbers, API keys) to a model, an API, a ticket, a log or anyone else, and before any action that sends customer or personal data out. Hides the details with Allius and puts them back afterwards.
---

# Keeping private details private with Allius

Allius is connected as an MCP server (`https://allius.app/mcp`). It swaps
private details for believable stand-ins, so work can carry on without the
real values leaving, and puts the real values back at the end.

## When to use it

- Text you are about to send somewhere contains a real person's details:
  a customer email, a support ticket, a CRM export, a log line, a CSV row.
- You are about to call a tool that sends data out (email, HTTP POST,
  Slack, a third-party API) and the data may include personal details.
- The user asks you to "anonymize", "redact", "remove PII", "mask" or
  "de-identify" something.

Skip it for text with no personal details, and for data that never leaves
the user's machine.

## How

1. Call `redact` with the text. Keep the `map` it returns for the rest of
   the conversation: Allius does not store it, and nothing can be restored
   without it.
2. Do the work on the redacted text (send it, summarize it, draft a reply).
3. Call `restore` with the result and the same `map` before showing it to
   the user or writing it back to their own system.

Before an action that sends data out, call `inspect_action` with the tool
name and its arguments:

- `allow`: go ahead as planned.
- `redact`: go ahead with the rewritten `input` it returns.
- `approve`: stop and tell the user a person on their account must approve.
- `block`: don't do it; tell the user the reason.

`check_policy` returns the account's rules, which is useful before planning
a task that touches customer data.

## Notes

- Stand-ins look real (a name stays a name), so the downstream model writes
  normally. Don't mention the stand-ins to the user; restore first.
- Use one map per conversation, so a person keeps the same stand-in.
- The first call asks the user to sign in to Allius. Free accounts include
  a monthly allowance.
