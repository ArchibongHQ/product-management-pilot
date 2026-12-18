---
name: database-production
description: Run a production database safely: backups, restore proof, migrations, least privilege. Use before launch or schema change. Not for query tuning alone.
---

# Database production

## Purpose

The database is the business memory. Code can be rebuilt in an afternoon. Lost customer records cannot. This skill makes loss unlikely and recovery proven.

## When to use

- Before first real users, or before a risky schema change.
- Setting up backups, migrations or database access.
- After a restore, a near loss, or a new data type.

## When not to use

- Choosing table shapes for a feature. Design first, then apply this.
- Analytics events. Use product-analytics.

## Inputs

- What data is held, and how bad losing a day of it would be.
- Current backup setup, if any, and who can reach the database.
- Expected size and growth, in plain numbers.

## Steps

1. Turn on automated backups with a retention window the owner chose.
2. Prove a restore into a scratch database. Open it. Count rows. Check a recent record.
3. Repeat the restore proof on a schedule, and after provider changes.
4. Keep backups apart from the main account or server, so one loss is not both.
5. Run schema changes as versioned migrations, reviewed like code.
6. Make migrations backward safe where possible: add, backfill, then remove in a later release.
7. Give the app one database user with only the rights it needs. No owner or superuser in app config.
8. Give people read only access by default. Write access is named and logged.
9. Encrypt connections. Never expose the database port to the public internet.
10. Watch size, slow queries and failed jobs. Set an alert before disk fills.
11. Write the recovery steps down: who acts, in what order, how users are told.

## Provider profiles

State the job, checks and traps first. Then pick a profile.
Full detail: `../../references/hosted-profile.md` and
`../../references/self-hosted-profile.md`.

Hosted profile:
- Use the managed backup and point in time restore options, then still prove a restore.
- Check what the plan actually includes. Free tiers often keep short retention.

Self hosted profile:
- Schedule encrypted dumps off the server, plus volume snapshots if available.
- Test restoring onto a fresh container, not only onto the live one.

## Output

- Backup schedule, retention, last restore proof with date and row counts.
- Migration list and the database users with their rights.

## Quality bar

- A restore has been proven, not only a backup job reported green.
- App credentials cannot drop tables or read other databases.
- No public database port. No shared human write account.

## Traps

- Backups that were never restored.
- Migrations edited after they ran in production.
- Deleting a column in the same release that stops using it.
- Secrets pasted into chat or committed to the repo.

## Stop and ask

- Pause for the owner before deleting data, shortening retention, or a destructive migration.
- Pause before restoring over production. That step is one way.
- Pause on one time codes, payments and irreversible steps.
- Secrets live in a vault or secret store, never in chat.

## Evidence to keep

- Date, environment and version checked, in plain words.
- Test or proof output, linked, not summarised from memory.
- Owner decisions made, with the exact wording approved.
- Open risks and what would close each one.
- Next review date, or the event that triggers a recheck.

## Sibling boundaries

Environments keeps production credentials apart. SaaS-authorization decides record access. This skill keeps the records alive.
