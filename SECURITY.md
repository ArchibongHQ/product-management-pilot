# Security

## Reporting a problem

Report a security problem privately through the repository security
advisories page, or by opening an issue that says only that you have
a security report and how to reach you. Do not post exploit detail,
credentials or personal data in a public issue.

Say what you found, which version and pack it affects, and the steps
that show it. You get an acknowledgement, a fix or a plain reason
why not, and credit in the release notes if you want it.

## What this collection does with your data

- Nothing phones home. There is no telemetry and no account.
- Scripts run only when you or your agent runs them. The one network
  exception is `tools/check_sources.py --online`, and only for the
  urls you list.
- Config lives in your own repository. Secrets never go in chat, in
  a file in this repo, or in code. Skills tell you to enter keys
  where the provider asks for them, and to keep production keys
  apart from development.
- Guardrail hooks in `tools/hooks/` are examples you review and
  enable yourself. Read any hook before you turn it on, the same as
  any code that can block or allow a command.

## Supported versions

The latest release gets security fixes. Older releases get a note in
the changelog saying what changed and what to update.
