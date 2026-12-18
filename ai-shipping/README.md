# ai-shipping

ai-shipping is a skill pack to help product managers and founders who
ship with coding agents release an app they can sign, with fresh-agent
review, tests and docs that land with each change, and a release gate
the owner signs on evidence.

## Who it is for

You direct a coding agent. You do not read every line of code. You
still answer for what reaches paying users. This pack gives you checks
you can run, read and sign without pretending a green tick is proof.

## The idea in one page

The agent that built a change never grades its own work. A fresh
reviewer, one that never saw the build, checks the change against what
was intended. Rounds repeat until a round finds nothing new above low
severity and no high or critical finding remains open.

Only a wording, label or link change may skip a review round, and only
when the owner agrees to the skip in plain words. Tests and docs land
in the same change as the code they cover. Every fix lands with a test
that failed before the fix and passes after it.

Release is a go or no-go call the owner signs. Each precondition
carries evidence, not a claim. After promotion, someone proves the
reviewed build is the build now serving users.

Secrets never travel in chat. Production keys stay apart from places
where development code runs. A one-time code, a payment, or an
irreversible step pauses for the owner, every time.

## Skills in this pack

| Skill | Job | Who starts it |
|---|---|---|
| ship-check | Run the full pre-release check in order | You, by hand |
| code-review | Review a change for defects and risk | Agent, when a change is ready |
| independent-review | Fresh reviewer rounds until clean | Agent, before merge or release |
| intended-vs-implemented | Compare intent against what was built | Agent, after a build |
| shipping-artifacts | Produce the records a release needs | Agent, at release time |
| release-gate | Owner go or no-go on evidence | Agent, at release time |
| test-harness | Build a test setup that can fail | Agent, when tests are missing or weak |
| document-app | Write docs from the running app | Agent, when docs lag the app |
| derive-tests | Turn intent and defects into tests | Agent, before or after a fix |
| static-audit | Audit code without running it | Agent, on a codebase or a change |

ship-check is manual only. You start it when you want the whole
sequence. The other nine start when the work matches their trigger.

## A normal run

1. A change is built, with its tests and docs in the same change.
2. intended-vs-implemented checks the build against the brief.
3. code-review and static-audit look for defects and risk.
4. independent-review runs fresh rounds until the bar is met.
5. shipping-artifacts gathers the release records.
6. release-gate puts the evidence in front of the owner.
7. The owner signs go or no-go. Promotion follows a go.
8. The serving build is checked against the reviewed build.

Small work uses the same shape in less time. A label fix with owner
agreement skips a round. It does not skip the record that it skipped.

## What this pack will not do

- It will not mark work done on a claim. Done needs evidence.
- It will not let a builder review its own change and call it checked.
- It will not weaken a test, a gate or a severity to get a pass.
- It will not ask for a secret, a code or a payment in chat.
- It will not promise that a clean review means no defect exists.
  A clean round means this method found nothing new above low.

## Limits, stated plainly

Review quality depends on the brief, the tests and the access the
reviewer gets. A reviewer with no way to run the app can only read.
Say so in the report. Static audit reads code. It does not prove live
behaviour, access control in production, or a backup restore. Name
the live checks still owed.

## Install

Copy the pack folder into your agent setup, or install it through
your agent plugin route where one exists. Then start ship-check by
hand on your next release, or let a matching task trigger a skill.
