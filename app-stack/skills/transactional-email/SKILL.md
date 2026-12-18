---
name: transactional-email
description: Send app email that arrives: receipts, codes, alerts, unsubscribe, deliverability. Use for any app sent mail. Not for marketing campaigns.
---

# Transactional email

## Purpose

Transactional email is the mail the app must send for the product to work: codes, receipts, invites, alerts. If it lands in spam, sign in and billing break with it.

## When to use

- Adding receipts, codes, invites, alerts or digests.
- Mail is landing in spam or not arriving.
- Adding a newsletter or product updates list.

## When not to use

- Cold outreach or bought lists. Never send those from app domains.
- In app notifications with no email copy.

## Inputs

- List of messages the app sends, and what triggers each.
- Sending domain, and who owns its DNS records.
- Which messages are essential, and which are optional.

## Steps

1. List every message type. Mark each essential or optional.
2. Send from a subdomain set aside for app mail, so reputation stays separate.
3. Set up SPF, DKIM and DMARC, and check them with a real send.
4. Write plain subject lines that name the thing: Your receipt, Sign in code.
5. Include a text version beside the HTML version.
6. Receipts show amount, date, what was bought, and how to get help.
7. Optional mail carries one click unsubscribe that works without sign in.
8. Never unsubscribe someone from essential mail by accident. Explain the split.
9. Handle bounces and complaints: stop sending to bad addresses.
10. Watch delivery, bounce and complaint rates. Alert on a sudden change.
11. Test in real inboxes, including a strict corporate mailbox if users have them.
12. Keep codes short lived and never put passwords or full card details in mail.

## Provider profiles

State the job, checks and traps first. Then pick a profile.
Full detail: `../../references/hosted-profile.md` and
`../../references/self-hosted-profile.md`.

Hosted profile:
- A managed sending service handles queues, bounces and reputation as one role.
- Confirm webhook events for bounces and complaints reach your app.

Self hosted profile:
- Self sending is possible and usually a trap. If you must, warm the IP slowly and monitor lists.
- A relay service beside a self hosted app is still the safer default.

## Output

- Message inventory with essential or optional marked.
- DNS check results and a delivered test in real inboxes.

## Quality bar

- Codes and receipts arrive in the inbox, not spam, in tests.
- Unsubscribe works in one click and is honoured at once.
- Bounced addresses stop receiving mail.

## Traps

- Sending app mail from the main domain with no authentication records.
- No text version, image only mail.
- Unsubscribe that demands sign in.
- Digests with no frequency choice and no off switch.

## Stop and ask

- Pause for the owner before first send to real users, and before any bulk send.
- Pause before changing sending domain or DNS records.
- Pause on one time codes, payments and irreversible steps.
- Secrets live in a vault or secret store, never in chat.

## Evidence to keep

- Date, environment and version checked, in plain words.
- Test or proof output, linked, not summarised from memory.
- Owner decisions made, with the exact wording approved.
- Open risks and what would close each one.
- Next review date, or the event that triggers a recheck.

## Sibling boundaries

Auth-production defines codes and links. Legal-pages covers consent wording. This skill makes the mail arrive and stop on request.
