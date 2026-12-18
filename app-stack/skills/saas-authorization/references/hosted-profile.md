# Hosted profile

Use managed services for the jobs that are hard to run well alone.
Each role below names the job first. Example provider classes are
examples, not lock in. Check current pricing, data region, export
path and limits before you commit. No default here points at a
product of the pack author.

## Roles

- Hosting: a managed app platform or container service with HTTPS,
  deploys from version control, rollbacks and logs.
- Auth: a managed identity service with sessions, recovery, social
  sign in and organization support.
- Database: a managed relational database with automated backups,
  point in time restore and private networking.
- Email: a managed transactional sending service with bounce and
  complaint webhooks.
- Analytics: a cookieless counting service, or a small self hosted
  counter beside the hosted app.
- Uptime: an outside checker with phone alerts, plus a status page
  hosted apart from the app.
- Payments: a regulated payment provider. Card data never touches
  your server.
- Storage: object storage with signed, expiring links for files.
- Errors: an error tracker that scrubs personal data before sending.

## Rules for every role

1. One account per environment where the provider allows it.
2. Secrets in the provider secret store or a vault. Never in chat.
3. Production keys unreadable by development runs and agent sessions.
4. Export path tested before real users depend on the role.
5. Billing alert on every account, set before launch.
6. Data region matches the promise on the legal pages.
7. A named owner can revoke access for people and tools in one step.

## When hosted fits

- Small team, first users, speed matters more than unit cost.
- The job is regulated or reputation based, such as payments and email.
- Nobody on the team wants to patch servers at night.

## Watch outs

- Free tiers with short backup retention or sleeping services.
- Per seat pricing that grows faster than revenue.
- Features that store your data in a shape you cannot export.
- One provider for everything, so one outage or ban stops the app.

## Exit check

For each role write: what data it holds, how you export it, how long
a move takes, and what breaks during the move. If you cannot write
that, you do not yet own the choice.
