---
name: saas-authorization
description: Design and test who can see and change what in a multi workspace app. Use for roles, permissions, tenant isolation. Not for sign in itself.
---

# SaaS authorization

## Purpose

Authorization answers one question on every request: may this person do this to this record. In a shared app, one missed check shows one customer another customer's data.

## When to use

- Adding workspaces, teams, roles or sharing.
- Any endpoint that reads or writes a customer record.
- A report that a user saw data that was not theirs.

## When not to use

- Sign in, passwords and sessions. Use auth-production.
- Public pages with no customer data.

## Inputs

- The workspace model: who owns records, who joins, who leaves.
- Roles in plain words, and what each role may do.
- A list of record types and the actions on each.

## Steps

1. Put every customer record inside a workspace. No orphan records.
2. Deny by default. A new record type or action starts closed.
3. Check permission on the server for every read and write. Hiding a button is not a check.
4. Check the record belongs to the caller's workspace, not only that the caller is signed in.
5. Keep roles few. Owner, admin, member and viewer cover most apps.
6. Make role changes owner or admin only, and log them.
7. When a member leaves, revoke access at once and keep their past work attributed.
8. Write cross tenant tests: user in workspace A tries to read, edit and delete workspace B records by id.
9. Test the admin path too. Support access is named, logged and time boxed.
10. Return not found, not forbidden, for records outside the workspace where that avoids leaking existence.

## Provider profiles

State the job, checks and traps first. Then pick a profile.
Full detail: `../../references/hosted-profile.md` and
`../../references/self-hosted-profile.md`.

Hosted profile:
- Use database row policies or the framework equivalent as a second wall.
- Never trust a workspace id sent by the browser without a membership check.

Self hosted profile:
- Same server checks, plus database policies if the database supports them.
- Keep the app and database on a private network. Only the proxy is public.

## Output

- A permission table: role, record, action, allowed or denied.
- Cross tenant test results with the cases named.

## Quality bar

- Every endpoint has a server side check and a test.
- Cross tenant tests pass for read, write and delete.
- Removed members lose access in the same request cycle.

## Traps

- Checking only in the browser.
- Trusting ids from the client because the screen hid them.
- One shared admin account for support.
- Roles added per customer until nobody can reason about them.

## Stop and ask

- Pause for the owner before granting support access to real data.
- Pause before any change that widens who can see existing records.
- Pause on one time codes, payments and irreversible steps.
- Secrets live in a vault or secret store, never in chat.

## Evidence to keep

- Date, environment and version checked, in plain words.
- Test or proof output, linked, not summarised from memory.
- Owner decisions made, with the exact wording approved.
- Open risks and what would close each one.
- Next review date, or the event that triggers a recheck.

## Sibling boundaries

Auth-production proves who someone is. This skill proves what they may touch. Database-production sets the storage walls underneath.
