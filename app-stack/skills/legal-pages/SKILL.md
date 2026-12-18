---
name: legal-pages
description: Draft privacy, terms and consent pages from what the code actually does. Use before strangers sign up. Not legal advice.
---

# Legal pages

## Purpose

Legal pages must describe the real app, not a template's app. This skill reads the code and data flows, drafts pages that match, and leaves approval and legal judgement to the owner and a lawyer.

## When to use

- Before the first stranger is asked to sign up or pay.
- Adding a data type, a processor, cookies or payments.
- Entering a new region or a new user type.

## When not to use

- Legal advice, contracts or dispute handling. Get a lawyer.
- Marketing claims. Keep those truthful separately.

## Inputs

- What the code collects, stores, sends and deletes, with evidence.
- Processors used: hosting, auth, email, analytics, payments.
- Regions served, ages served, and the refund or credit policy.

## Steps

1. Inventory data from the code: fields collected, logs kept, third parties called.
2. For each item write why it is held, how long, and how a user deletes it.
3. Draft the privacy page from that inventory. No item in code missing from the page.
4. Draft terms: what the service is, price, renewal, cancellation, limits, contact.
5. State the refund or credit policy exactly as billing behaves.
6. Add consent where the law or the feature needs it: cookies, marketing mail, recording.
7. Make consent a real choice. Pre ticked boxes and dark patterns fail this skill.
8. Link pages from signup, footer and checkout. Keep version history with dates.
9. When code changes data handling, update the pages in the same release.
10. Label drafts as drafts until the owner approves. This is not legal advice.
11. Have a lawyer review before real money or sensitive data, and record that review.

## Provider profiles

State the job, checks and traps first. Then pick a profile.
Full detail: `../../references/hosted-profile.md` and
`../../references/self-hosted-profile.md`.

Hosted profile:
- List every managed processor and what data it receives.
- Check each processor's data region against your promises.

Self hosted profile:
- Self hosting removes some processors and adds your own server duties.
- Name who patches, who holds backups, and where they sit.

## Output

- Data inventory tied to code, draft pages, open questions for a lawyer.
- Consent points listed with the exact wording shown.

## Quality bar

- Every collected field appears on the privacy page.
- Terms match billing behaviour, including cancellation.
- Owner has approved the final text in writing.

## Traps

- Copying another product's pages.
- Promising deletion the code cannot do.
- Hiding processors because the list is long.
- Launching to strangers with pages still marked draft.

## Stop and ask

- Pause for the owner to approve every legal page before it goes live.
- Pause before collecting a new sensitive data type.
- Pause on one time codes, payments and irreversible steps.
- Secrets live in a vault or secret store, never in chat.

## Evidence to keep

- Date, environment and version checked, in plain words.
- Test or proof output, linked, not summarised from memory.
- Owner decisions made, with the exact wording approved.
- Open risks and what would close each one.
- Next review date, or the event that triggers a recheck.

## Sibling boundaries

Product-analytics and transactional-email feed this inventory. App-lifecycle puts these pages before first strangers.
