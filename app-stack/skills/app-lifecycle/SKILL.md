---
name: app-lifecycle
description: Guide a web app from idea to paying users in stages with done checks. Use for launch planning, stage reviews, or what comes next. Not for one feature build.
---

# App lifecycle

## Purpose

Keep the whole journey in view so no stage gets skipped in excitement. Each stage ends with proof a stranger could check, not a feeling that things look ready.

## When to use

- Starting a new app or taking stock of one that exists.
- Deciding what to build next, or whether to charge yet.
- A launch date is being promised and needs honest stages.

## When not to use

- Building one named feature. Use the skill for that surface.
- Choosing a vendor. Use the two profile references first.

## Inputs

- The idea in one sentence, and who it helps.
- What exists today: code, users, payments, support load.
- Owner limits: budget, time, regions served, data held.

## Steps

1. Name the current stage from evidence, not hope.
2. Stage 1, idea: one audience, one painful job, one sentence promise. Done when five target users describe the problem unprompted.
3. Stage 2, clickable screens: key journeys on sample data. Done when the owner clicks through and signs the flow.
4. Stage 3, working core: the one job works end to end for one user. Done when a fresh account completes it without help.
5. Stage 4, safe for strangers: auth, authorization, legal pages, backups, uptime checks. Done when each check in this pack passes.
6. Stage 5, first users: invite a small group, watch, fix. Done when users return without being chased.
7. Stage 6, charging: prices, payment, receipts, refunds or credits, support path. Done when a real payment and a real cancellation both work.
8. Stage 7, paying users: onboarding, analytics, alerts, weekly review. Done when churn, cost and support time are known numbers.
9. Write the next stage goal, its done check, and what is out of scope.
10. Revisit the stage after each release. A stage can move backwards after an incident.

## Provider profiles

State the job, checks and traps first. Then pick a profile.
Full detail: `../../references/hosted-profile.md` and
`../../references/self-hosted-profile.md`.

Hosted profile:
- Managed hosting, auth, database and email shorten stages 3 and 4.
- Record which managed role fills each job, and its export path.

Self hosted profile:
- One server with Docker can carry stages 3 to 7 for a small app.
- Budget owner time for updates, backups and monitoring.

## Output

- Current stage, evidence for it, next stage, done check, out of scope list.
- One owner decision needed now, with a recommendation.

## Quality bar

- Every stage claim points at proof: a link, a test, a payment record.
- No stage is marked done while its safety checks are open.
- Costs per user are stated before charging starts.

## Traps

- Building billing before anyone wants the core job.
- Calling a demo a launch because it looks finished.
- Skipping legal pages and backups to save a week.
- Promising dates from stage 2 effort. Later stages hide the work.

## Stop and ask

- Pause for the owner on pricing, refunds policy and launch date.
- Pause before any payment goes live or any user data is deleted.
- Pause on one time codes, payments and irreversible steps.
- Secrets live in a vault or secret store, never in chat.

## Evidence to keep

- Date, environment and version checked, in plain words.
- Test or proof output, linked, not summarised from memory.
- Owner decisions made, with the exact wording approved.
- Open risks and what would close each one.
- Next review date, or the event that triggers a recheck.

## Sibling boundaries

Auth, database, legal and uptime skills own their stage 4 checks. This skill sequences them, it does not replace them.
