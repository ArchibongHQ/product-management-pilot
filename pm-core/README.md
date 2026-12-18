# PM Core

PM Core is a skill pack for product managers, founders, and
designers who must decide what to build, in what order, and how
they will know it worked. It helps any team, in any industry or
country, turn beliefs into evidence and evidence into decisions
the owner makes on the record.

Every skill follows the same discipline: state the decision,
mark claims by kind with source and date, name the weakest
assumption, and stop where the owner must decide. No skill
spends money, promises dates, or publishes claims on its own.

## Skills

| Skill | Job | Use it when |
| --- | --- | --- |
| discovery | Interview plans and an evidence log tied to one decision | A belief about users is untested and building would be expensive |
| prioritisation | Rank options against criteria the owner states | More good options than capacity, and something must wait |
| metrics | One north star, guardrails, exact definitions, baseline before target | The team cannot say in one number whether the product works |
| experiments | Smallest honest test, success and kill lines set before running | A costly build rests on a belief a small test could check |
| roadmap | Sequence outcomes now, next, and later by dependency and evidence | Chosen work needs an order others can repeat without overpromising |
| go-to-market | First audience, channel, message, and price test tied to evidence | A launch is near and first buyers are not yet defined |

All six skills can start on their own when the work matches.
None needs manual invocation.

## How they fit together

A common path: discovery tests whether the problem is real,
prioritisation ranks the options that survive, metrics defines
how success will be judged, experiments checks the riskiest
belief cheaply, roadmap sequences what earned its place, and
go-to-market plans first buyers. The path is a suggestion, not
a pipeline. Enter at the skill your current decision needs.

Boundaries with neighbouring packs: competitor research,
audience segments, value proposition, and growth loops live in
the product pack. Analytics implementation lives in app-stack
as product-analytics. This pack defines and decides. It does
not wire tooling, buy ads, or write campaign copy.

## The one script

skills/experiments/scripts/check_record.py validates a small
JSON experiment record: hypothesis, audience, smallest run,
metric definition with a measured baseline, guardrails, and
success and kill criteria. It earns its place because the most
common failure across this pack is a record written after the
fact, or with the kill line, baseline, or guardrail quietly
missing. That failure is mechanical, so a mechanical check
catches it before the run starts. The same shape checks a
metrics definition, since a metric with no baseline or
guardrail cannot judge anything. Tests beside the script cover
one clean record and seeded defects, each of which must be
caught. Python 3.9 or later, standard library only.

## Limits

- These skills improve decisions. They cannot create evidence
  where access to users or data does not exist. They say so
  plainly instead of filling gaps with confident prose.
- Scores, rankings, and roadmaps are arguments made visible.
  The owner decides, and the record shows the reason.
- No skill here implements analytics, runs ad campaigns, writes
  final copy, or manages tasks. Each names the neighbouring
  skill or the human step that does.
- Dates appear only where capacity and dependencies support
  them. Otherwise the output gives ranges or decision dates.
- Examples are generic on purpose. Swap in your industry,
  currency, and team size. Nothing assumes a country, a stack,
  or a company shape.

## Licence

MIT.
