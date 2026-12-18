---
name: product-analytics
description: Measure what users do without spying: cookieless events, funnels, read back. Use for usage questions. Not for ad tracking.
---

# Product analytics

## Purpose

Analytics should answer product questions: do people finish the core job, where do they drop, what brings them back. It does not need names, emails or cross site tracking to do that.

## When to use

- Deciding what to measure before or after launch.
- A funnel, retention or feature use question needs evidence.
- Replacing a tracker that collects too much.

## When not to use

- Advertising pixels and cross site profiles.
- Billing records. Those live in the payment system.

## Inputs

- The three questions the owner wants answered weekly.
- Core job steps, from start to done.
- Privacy promises already made on the legal pages.

## Steps

1. Write the questions first. Events exist to answer them.
2. Name events as plain actions: signup completed, invoice sent, export downloaded.
3. Send no personal data by default: no names, emails, free text or record contents.
4. Prefer cookieless counting. If cookies are used, consent comes first.
5. Use a workspace or anonymous id, never an email, as the actor key.
6. Track the core funnel end to end, plus errors that block it.
7. Read the numbers back weekly with the owner. Unread dashboards get deleted.
8. Check counts against a known truth, such as paid workspaces, before trusting trends.
9. Set retention for raw events and delete on schedule.
10. Show users what is measured, in the privacy page, in plain words.

## Provider profiles

State the job, checks and traps first. Then pick a profile.
Full detail: `../../references/hosted-profile.md` and
`../../references/self-hosted-profile.md`.

Hosted profile:
- A managed cookieless analytics service is one role. Confirm data region and export.
- Self hosted counting beside a hosted app is also fine. Keep the split clean.

Self hosted profile:
- Run a small cookieless counter on the same server or a second small one.
- Keep analytics storage apart from customer records.

## Output

- Question list, event list, and what is deliberately not collected.
- First read back with real numbers and one decision it changed.

## Quality bar

- Every event answers a named question.
- No personal data in events, checked in the payload.
- Numbers reconcile with a known count.

## Traps

- Collecting everything in case it helps later.
- Emails as user ids in a third party tool.
- Dashboards nobody opens, cited as evidence.
- Session replay of real customer screens by default.

## Stop and ask

- Pause for the owner before adding any personal data or replay tool.
- Pause before sharing analytics access outside the team.
- Pause on one time codes, payments and irreversible steps.
- Secrets live in a vault or secret store, never in chat.

## Evidence to keep

- Date, environment and version checked, in plain words.
- Test or proof output, linked, not summarised from memory.
- Owner decisions made, with the exact wording approved.
- Open risks and what would close each one.
- Next review date, or the event that triggers a recheck.

## Sibling boundaries

Legal-pages must list this measurement. Uptime-monitoring watches the service, this watches whether it helps.
