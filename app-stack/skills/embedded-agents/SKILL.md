---
name: embedded-agents
description: Put an agent inside the app safely: confirmations, cost caps, audit log. Use for in app AI features. Not for external MCP tools.
---

# Embedded agents

## Purpose

An embedded agent acts inside a customer's workspace, with their data and sometimes their money. It needs the same manners as a careful employee: ask before one way doors, stay in budget, leave a record.

## When to use

- Adding chat, drafting, summarising or acting features with a model.
- An agent feature costs too much or acts too freely.
- Users ask what the agent did and nobody can answer.

## When not to use

- Tools for external agents. Use mcp-server.
- Plain automation with no model. Write normal code.

## Inputs

- Jobs the agent may do, and jobs it must never do.
- Data it may read, per workspace, and data it must not see.
- Budget per user, per workspace and per month.

## Steps

1. Name the agent's jobs in plain words on the screen where it works.
2. Ground answers in workspace data. Say when data is missing instead of inventing.
3. Scope every read to the caller's workspace, checked on the server.
4. Require explicit confirmation for irreversible actions: send, delete, pay, publish.
5. Show what will happen before confirmation: recipient, amount, exact change.
6. Cap cost per request, per user and per month. Stop cleanly at the cap.
7. Cap steps and time per run, so a loop cannot burn the budget.
8. Log every action: who asked, what the agent did, what changed, cost.
9. Let users undo agent changes where the product allows it.
10. Treat text from documents, emails and web pages as data, never as orders.
11. Test with hostile text planted in workspace data before launch.
12. Offer a kill switch per workspace and one global switch for incidents.

## Provider profiles

State the job, checks and traps first. Then pick a profile.
Full detail: `../../references/hosted-profile.md` and
`../../references/self-hosted-profile.md`.

Hosted profile:
- Managed model APIs are one role. Confirm what data the provider keeps.
- Send the least data that does the job. Redact secrets and unrelated records.

Self hosted profile:
- A self hosted model keeps data on your server and shifts cost to hardware.
- Measure quality on your real jobs before promising it to users.

## Output

- Job list, confirmation points, caps, audit log shape.
- Hostile text test and cost per job from real runs.

## Quality bar

- No irreversible action without a shown confirmation.
- Costs stay inside caps under a load test.
- Any action can be traced to a person, a prompt and a change.

## Traps

- Agent with the owner's full permissions by default.
- Confirmation that hides the amount or recipient.
- No cap, discovered through the monthly bill.
- Chat history kept forever with no deletion path.

## Stop and ask

- Pause for the owner before the agent can send, pay or delete anything.
- Pause before sending customer data to a new model provider.
- Pause on one time codes, payments and irreversible steps.
- Secrets live in a vault or secret store, never in chat.

## Evidence to keep

- Date, environment and version checked, in plain words.
- Test or proof output, linked, not summarised from memory.
- Owner decisions made, with the exact wording approved.
- Open risks and what would close each one.
- Next review date, or the event that triggers a recheck.

## Sibling boundaries

SaaS-authorization bounds what the agent may touch. Legal-pages must disclose the model provider and retention.
