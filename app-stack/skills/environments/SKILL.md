---
name: environments
description: Keep development and production apart: config, secrets, data, deploys. Use for setup, keys, staging. Not for feature design.
---

# Environments

## Purpose

Most production accidents are environment accidents: a test script with live keys, a debug flag left on, a copy of real data on a laptop. Separation makes those hard to do by mistake.

## When to use

- Setting up a new app, a staging copy, or a new teammate.
- Adding a key, a webhook, or a third party service.
- After any incident involving the wrong environment.

## When not to use

- Writing feature code against a settled setup.
- Choosing hosting. Use the profile references.

## Inputs

- List of services used, and which keys each one issues.
- Who deploys, and how a release reaches users.
- What data may never leave production.

## Steps

1. Keep development, staging and production as separate accounts or projects where the provider allows it.
2. Give each environment its own database, storage bucket and keys.
3. Store secrets in a vault or the platform secret store. Never in chat, code, tickets or screenshots.
4. Production keys must never be readable by development runs, test scripts or agent sessions.
5. Use test mode keys for payments and email in development. Label them clearly.
6. Seed development with made up data. Never copy production personal data down.
7. Show the environment name in the app chrome for staging, so nobody mistakes it for live.
8. Deploy the same built artifact from staging to production. Do not rebuild between them.
9. Log which version is live, when it shipped, and how to roll back.
10. Rotate any secret that was pasted somewhere it should not be. Treat pasted as leaked.

## Provider profiles

State the job, checks and traps first. Then pick a profile.
Full detail: `../../references/hosted-profile.md` and
`../../references/self-hosted-profile.md`.

Hosted profile:
- Use separate provider projects per environment, with billing alerts on each.
- Restrict who can read production secrets in the provider console.

Self hosted profile:
- Separate compose files or servers per environment. Production secrets live only on the production host.
- Back up config shape, never secret values, in the repo.

## Output

- Environment map: name, purpose, data, keys, who can deploy.
- Secret inventory by name and owner, with no values shown.

## Quality bar

- A development run cannot reach production data or keys.
- Rollback steps are written and have been tried once.
- No secret value appears in chat, code or logs.

## Traps

- One shared database for staging and production.
- Production keys in a local env file for convenience.
- Debug endpoints or test users left live.
- Copying a production dump to debug a bug.

## Stop and ask

- Pause for the owner before any production data copy, key rotation, or deploy.
- Pause before granting a person or tool production access.
- Pause on one time codes, payments and irreversible steps.
- Secrets live in a vault or secret store, never in chat.

## Evidence to keep

- Date, environment and version checked, in plain words.
- Test or proof output, linked, not summarised from memory.
- Owner decisions made, with the exact wording approved.
- Open risks and what would close each one.
- Next review date, or the event that triggers a recheck.

## Sibling boundaries

Database-production guards the data itself. This skill guards the doors and keys around every copy of the app.
