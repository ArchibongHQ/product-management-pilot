# Walkthrough: one invented idea, start to next round

This is an invented example. The clinic, the people, the numbers and the screens below do not exist. Nothing here is a result, a user story or proof. It shows the shape of the work so you can picture your own product in the same steps. Sample data in a real proposal is labelled the same way.

The example: a product manager at a small company in Toronto, Canada, wants appointment booking for independent dental clinics. Clinics take bookings by phone. Patients miss appointments. The idea is online booking with reminders, priced per clinic per month in Canadian dollars. A designer and one contract developer are on the team. The product manager ships with a coding agent and does not review code line by line.

## Step 1. Start

You type:

```text
Use start-here. I have an idea: online booking with reminders for
independent dental clinics in Ontario. Here is what I know so far:
two clinic owners told me phone booking eats front-desk time.
I have no usage numbers and no signed clinic yet.
```

The agent reads your repo, or starts one, and states where things stand: idea stage, thin evidence, no code, no users. It names the next step instead of asking twenty questions.

You check: is that summary true? Correct anything wrong now. Every later step builds on it.

## Step 2. Proposal

You type:

```text
Use propose. Research before you ask me questions. Show me clickable
screens on labelled sample data, and list open decisions with your
recommendation for each.
```

The agent researches booking tools clinics already use, reminder rules, and privacy duties for health-adjacent data in Ontario. Every claim is marked: observed fact with source and date, your call, inference, or unsupported assumption. One proposal artifact holds the research, a jobs map for clinic staff and patients, clickable screens for booking, reminder setup and the clinic day view on sample data, and open decisions. For example: reminders by text message, email, or both, with a recommendation and the cost trade-off. The weakest assumption is named: that clinics will pay per month before reminders prove fewer missed appointments.

You check: click every screen as a patient and as front-desk staff. Decide the open questions. Push back where the evidence is thin. You are deciding on what you can see, not on a chat summary.

## Step 3. Plan, because this change is complex

You type:

```text
This touches patient data and payments. Plan it in phases with
checks and a rollback note for each phase before building.
```

The agent breaks the work into phases: accounts and clinic setup, booking flow, reminders, payments, legal pages, release. Each phase names its check. Small fixes later will skip this step.

You check: is the phase order right? Is anything in scope that should wait? Cut now, while cutting is cheap.

## Step 4. Build

You type:

```text
Build phase 1. Stop and ask me only where an answer changes meaning.
Pause for any code, payment or step that cannot be undone.
```

The agent builds phase by phase. Tests and docs land with every change. Every fix lands with a test that failed before it. The app-stack skills state each job first, then provider steps: auth, database, environments, transactional email, legal pages drafted from what the code collects. You bring your own accounts and keys, entered where the skill says, never in chat. The hosted profile is the starting point in this example because the team is small.

You check: answer meaning questions, approve account and payment steps, and read the phase summaries. You do not read diffs.

## Step 5. Fresh-agent review

You type:

```text
Run independent review on this phase. The reviewer must not have
seen the build.
```

A fresh reviewer in a second agent family checks the phase against the proposal: intended against implemented, security and data handling, tests that prove the risky paths. Findings come back by severity. The builder fixes, the reviewer checks again, round after round, until nothing new is above low severity and nothing high or critical remains. If no reviewer can run, the wrapper fails loudly. It never silently skips the check.

You check: read the verdicts. Decide what is fixed now and what is accepted with a written reason.

## Step 6. Your click-through

You type:

```text
Use ship-check. Walk me through the real screens as a patient
booking a first visit and as staff moving an appointment.
```

You click the real product, not sample data. Book, reschedule, cancel, get the reminder. A newcomer pass shows one screen per turn to a blind reader and saves where they hesitate.

You check: wording, empty states, error messages, and the moments a patient would give up. File what you find. The agent fixes and re-checks.

## Step 7. Release

You type:

```text
Prepare the release gate. Show evidence for every precondition.
I sign go or no-go.
```

The agent assembles evidence: review verdicts clean, tests green, legal pages approved by you, production keys apart from development, backups and uptime checks in place, rollback path named. You sign go, or no-go with the blocker named. After promotion, the agent proves the reviewed build is the one serving users.

You check: the evidence, not the promise. No evidence, no go.

## Step 8. Real users, then the next round

You type:

```text
Use product-writing. Draft a stakeholder update from these facts.
Keep every number and commitment exact, in my plain profile.
```

Clinics use the product. Analytics read back what people did, without cookies: bookings started, bookings finished, reminders sent. Uptime is watched. The update states done, running, pending and blocked, with numbers from the fact ledger. A retro turns the round into setup changes. The next proposal starts from evidence, not memory.

You check: numbers against their sources, commitments at the strength you approved, and what the next round should prove.

## What a different user would do differently

- A freight coordinator in Rotterdam building a dock scheduling tool for warehouses would research Dutch working-time rules and port systems instead, price in euros, and click screens for drivers and planners. The steps stay the same. The evidence, screens and decisions change.
- A founder on Windows with a different agent installs by copied folders or the skills CLI, and the windows-agent-shell skill handles quoting and path traps. The flow does not change.
- A team that self-hosts picks the self-hosted profile: Docker on a single server they control, their own database and email provider. Stack skills keep the same jobs, checks and traps. Only the adapter steps change.
- An engineer-led team may skip clickable screens for an internal tool and lean harder on code review. A designer-led team may spend longer in step 2 and step 6. Both are supported. The gate that does not move is independent review before release and your signed go or no-go.
- A product with no payments skips payment setup. A product with no personal data carries lighter legal pages. Where a skill assumes something your product does not have, it says so and offers the other path.

## What this walkthrough does not show

It does not show real users, real revenue or a real result, because the example is invented. Real proof comes from the evidence run and the labelled proof build described in the README. Until then, treat this page as a map of the work, not a claim about outcomes.
