---
name: auth-production
description: Ship sign in that survives real users: sessions, organizations, recovery, billing hooks. Use for login, signup, invites. Not for permission rules.
---

# Auth production

## Purpose

Auth proves who someone is and keeps that proof safe. Weak recovery or loose sessions undo every other protection in the app.

## When to use

- Adding signup, sign in, invites or password reset.
- Adding organizations or workspaces to accounts.
- Connecting billing identity to the signed in user.

## When not to use

- What a signed in user may do. Use saas-authorization.
- Marketing pages with no accounts.

## Inputs

- Who signs up: individuals, teams, or both.
- Sign in methods offered, and regions served.
- What billing needs: payer, workspace, receipts.

## Steps

1. Offer few sign in methods and make each one work fully, including recovery.
2. Hash passwords with a modern slow hash if you store them at all. Prefer a proven auth service or library.
3. Set session cookies http only, secure, same site, with a sensible expiry.
4. Rotate sessions after sign in and after privilege changes.
5. Rate limit sign in, reset and code attempts. Lock gently, tell the user plainly.
6. Make reset links single use and short lived. Invalidate old sessions on reset.
7. Model organizations separately from users. A user can belong to several.
8. Invites expire, name the workspace, and can be revoked by an admin.
9. Hook billing to the workspace, not the person, so staff changes do not break payment.
10. Log sign in, reset, invite and role events for later questions.
11. Test the unhappy paths: expired link, reused code, removed member, second device.

## Provider profiles

State the job, checks and traps first. Then pick a profile.
Full detail: `../../references/hosted-profile.md` and
`../../references/self-hosted-profile.md`.

Hosted profile:
- A managed auth service gives sessions, recovery and social sign in as one role.
- Confirm data export and what happens if you leave the provider.

Self hosted profile:
- Run a proven auth library or service in your stack. Do not invent password storage.
- Keep session secrets in the vault, rotated on suspicion.

## Output

- Sign in methods, session rules, recovery flow, organization model.
- Test results for expired, reused and revoked cases.

## Quality bar

- Recovery is as strong as sign in.
- Removed members cannot sign back into the workspace.
- Billing survives the payer leaving the team.

## Traps

- Rolling your own password hashing or reset tokens.
- Long lived sessions with no revoke path.
- Email change without re proving identity.
- One time codes with no attempt limit.

## Stop and ask

- Pause for the owner on any one time code step. The owner supplies the code.
- Pause before changing sign in methods for existing users.
- Pause on one time codes, payments and irreversible steps.
- Secrets live in a vault or secret store, never in chat.

## Evidence to keep

- Date, environment and version checked, in plain words.
- Test or proof output, linked, not summarised from memory.
- Owner decisions made, with the exact wording approved.
- Open risks and what would close each one.
- Next review date, or the event that triggers a recheck.

## Sibling boundaries

SaaS-authorization starts where this ends. Transactional-email sends the codes and links this skill defines.
