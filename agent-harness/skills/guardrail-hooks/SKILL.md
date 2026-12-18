---
name: guardrail-hooks
description: Turn hard rules into guardrail hooks that block one-way doors, production writes, and wrong-identity actions, fail closed, and are tested. Not for writing instruction text alone.
---

# Guardrail hooks

## Purpose

Turn a hard rule into a hook: a check that runs by itself
at the moment of action and blocks what must not happen.
Instructions rely on memory. Hooks do not.
Use hooks for the small set of rules where one slip does real harm.

## When to use it

- A command could delete, overwrite, or publish irreversibly.
- Production data, money, or live users sit behind one action.
- Acting under the wrong account or identity would cause harm.
- A gate must clear before a deploy, send, or release.
- The same dangerous slip has happened, or nearly happened.

## When not to use it

- The rule is judgement, taste, or style. Hooks cannot judge.
- The action is cheap to undo and easy to spot.
- You have not written the rule plainly yet. Write it first,
  in the instruction file, then decide if it needs teeth.
- The hook would fire so often that people learn to bypass it.

## What a hook guards

Name the one-way doors in your setup. Common ones:

- Destructive commands: recursive deletes, force pushes, drops.
- Production writes: migrations, data edits, config changes.
- Deploys and releases without a cleared gate.
- Sends: email, messages, posts, and anything public.
- Payments, purchases, and billing changes.
- Secret handling: printing, copying, or committing a secret.
- Wrong identity: the right action under the wrong account,
  workspace, branch, or environment.

For each door, state the allowed path: who may open it,
with what approval, and what evidence must exist first.

## Fail closed

A guardrail that cannot check must block, not wave through:

- Missing config, unreadable state, or a crashed check means stop.
- A timeout is a block, not a pass.
- The block message says what was stopped, why, and the allowed path.
- Bypasses, if any exist, are owner-only, logged, and rare.
- Never weaken a hook to make a run pass. Fix the cause,
  or ask the owner to change the rule itself.

Failing closed costs a pause. Failing open can cost the data.

## Inputs

- The rule, written plainly, with its owner and date.
- The exact actions, commands, or surfaces to guard.
- How approval is shown: a flag, a file, a cleared gate record.
- Identity checks: account, environment, branch, target.
- Where blocks are logged, and who reads the log.

Secrets never appear in hook code, config, or logs.
A hook checks that a secret exists in secure storage.
It never prints, copies, or compares the secret value in the open.

## Steps

1. Write the rule in the instruction file first, in plain words.
2. Pick the narrowest trigger that catches the dangerous action.
3. Check identity before action: account, environment, target.
4. Check approval evidence: gate cleared, owner said go, scope matches.
5. Block by default. Allow only when every check passes.
6. Write the block message for a cold reader: what, why, allowed path.
7. Log blocks and allows with time, actor, action, and target.
8. Test the hook, as below, before trusting it.
9. Watch the log after launch. Tune false blocks, never by widening blindly.

## Test the hooks

An untested hook is a hope. Test all four cases:

- Dangerous action without approval: must block.
- Dangerous action with valid approval: must allow, and log.
- Safe action that looks similar: must allow, or the hook cries wolf.
- Broken check: missing config or state must block, not pass.

Keep the tests with the hook, and rerun them on every change.
Test in a sandbox or dry-run mode. Never test a delete guard
by deleting real work.

## Output shape

- The hook, installed where the tool actually runs it.
- The rule text it enforces, in the instruction file.
- Test results for the four cases, with evidence.
- The log location, and how blocks read to a cold session.
- Known limits: actions the hook cannot see, named plainly.

## Quality bar

- Every guarded door blocks without approval and allows with it.
- Identity is checked, not assumed from context.
- Failure of the check itself blocks the action.
- Block messages teach the allowed path in one reading.
- Tests exist, pass, and cover the broken-check case.

## Traps

- Guarding the command name while aliases and scripts slip past.
- Checking the branch but not the account, or the reverse.
- Approval evidence anyone can forge with one empty file.
  Tie approval to the owner action, not to a filename alone.
- Logging secret values while logging the blocked action.
- Hooks installed in a config the tool does not read.
  Prove the hook fires. A file in place is not proof.
- So many hooks that sessions route around all of them.

## Stop and ask

Stop and ask the owner when:

- The rule itself is unclear or contested.
- A bypass is requested, for any reason.
- The hook blocks owner-approved work and the cause is not obvious.
- Guarding needs a secret, a payment, or a one-time code.
- The dangerous action is about to run for real. Pause first.
