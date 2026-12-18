---
name: uptime-monitoring
description: Know the app is down before users do: checks, alerts, honest status. Use before launch and after incidents. Not for analytics.
---

# Uptime monitoring

## Purpose

An app nobody watches fails in silence. Monitoring turns an outage into a known event with an owner, a clock and an honest message to users.

## When to use

- Before first users, or after users reported an outage first.
- Adding a status page or alert routing.
- A dependency, such as payments or email, keeps failing.

## When not to use

- Product usage questions. Use product-analytics.
- Performance tuning with no availability risk.

## Inputs

- The journeys that must work: sign in, core job, payment.
- Who gets alerted, in what order, at what hours.
- What users are promised about availability, if anything.

## Steps

1. Check the real journeys, not only the home page. A green home page can hide broken sign in.
2. Check from outside your own network, at a short interval.
3. Watch dependencies too: database, email sending, payment webhooks.
4. Alert a named owner with a backup. An alert nobody owns is noise.
5. Tune alerts so they mean act now. Repeated false alarms get muted, then missed.
6. Keep a simple status page or message channel users can find.
7. Write status updates honestly: what broke, who is affected, next update time.
8. Record incidents: start, detection, fix, cause, follow up task.
9. Review response time monthly. Slow pages are a soft outage.
10. Test the alert path by breaking staging on purpose.

## Provider profiles

State the job, checks and traps first. Then pick a profile.
Full detail: `../../references/hosted-profile.md` and
`../../references/self-hosted-profile.md`.

Hosted profile:
- A managed uptime checker is one role. Any provider with outside checks and phone alerts fits.
- Keep the status page hosted apart from the app it reports on.

Self hosted profile:
- Check from outside the server, never only from the server itself.
- Monitor disk, memory and certificate expiry on the host.

## Output

- Check list with intervals, alert owners, status location.
- Last alert test result and incident log location.

## Quality bar

- A broken sign in triggers an alert in minutes.
- Every alert has a named owner and a backup.
- Status messages match what users experience.

## Traps

- Monitoring only the marketing page.
- Alerts to an inbox nobody reads at night.
- Status page on the same server that just died.
- Hiding an outage and hoping nobody noticed.

## Stop and ask

- Pause for the owner before promising an availability level in terms or pricing.
- Pause before silencing alerts during an incident.
- Pause on one time codes, payments and irreversible steps.
- Secrets live in a vault or secret store, never in chat.

## Evidence to keep

- Date, environment and version checked, in plain words.
- Test or proof output, linked, not summarised from memory.
- Owner decisions made, with the exact wording approved.
- Open risks and what would close each one.
- Next review date, or the event that triggers a recheck.

## Sibling boundaries

Environments separates staging so alert tests are safe. App-lifecycle treats monitoring as part of safe for strangers.
