---
name: ui-design
description: Design app screens from user jobs: journeys, accessibility, phone and desktop, themes, motion. Use for screens and flows. Not for brand campaigns.
---

# UI design

## Purpose

A screen earns its place by helping one person finish one job. This skill starts from that job, makes the journey clickable early, and checks the result on the devices people actually hold.

## When to use

- Designing or redesigning app screens or a key journey.
- Before building a flow that users must complete unaided.
- A screen feels confusing, crowded or broken on a phone.

## When not to use

- Marketing pages and campaigns. Those persuade, these operate.
- Logo and brand identity work.

## Inputs

- The user, the job, and what done looks like for them.
- Real content shapes: longest names, empty states, error cases.
- Devices, themes and languages the app must serve.

## Steps

1. Write the job in one sentence per screen. One primary action per screen.
2. Map the journey end to end, including empty, loading, error and success states.
3. Make key journeys clickable on labelled sample data before building them for real.
4. Walk the clickable journey with the owner. Fix order and words before pixels.
5. Use plain labels: verb plus object, such as Save invoice. No clever names for core actions.
6. Design phone first, then desktop. Check 320px and 390px widths with no sideways scroll.
7. Support light and dark themes with computed contrast. Body text at least 4.5 to 1.
8. Meet accessibility basics: keyboard path, visible focus, real labels, targets at least 44px, one heading order that makes sense.
9. Keep content visible by default. Motion enhances, it never gates reading.
10. Motion rules: transform and opacity only, pause control for moving content, respect reduced motion settings.
11. Run a newcomer pass: a reader who never saw the app predicts each screen before seeing the next.
12. Test worst case content: long names, huge numbers, zero items, missing fields.

## Provider profiles

State the job, checks and traps first. Then pick a profile.
Full detail: `../../references/hosted-profile.md` and
`../../references/self-hosted-profile.md`.

Hosted profile:
- Hosted design tools are fine for mockups. The shipped screens still pass the same checks.
- Keep design tokens in the repo so screens stay consistent across releases.

Self hosted profile:
- Serve the same screens from your server. Check speed on a slow connection.
- Cache static assets at the proxy, never personal pages.

## Output

- Journey map, clickable screens, state list per screen.
- Check results: widths, themes, contrast, keyboard, newcomer notes.

## Quality bar

- A newcomer finishes the core job without help or hints.
- No overflow, no hidden primary action, on phone or desktop.
- Both themes pass contrast, and reduced motion is honoured.

## Traps

- Designing from a feature list instead of a user job.
- Pretty empty states, broken error states.
- Motion that hides content until it plays.
- Desktop first layouts squeezed onto phones.

## Stop and ask

- Pause for the owner on the clickable journey before real build starts.
- Pause before removing a feature users rely on, however ugly it is.
- Pause on one time codes, payments and irreversible steps.
- Secrets live in a vault or secret store, never in chat.

## Evidence to keep

- Date, environment and version checked, in plain words.
- Test or proof output, linked, not summarised from memory.
- Owner decisions made, with the exact wording approved.
- Open risks and what would close each one.
- Next review date, or the event that triggers a recheck.

## Sibling boundaries

App-lifecycle decides which journey matters now. Product-analytics later shows whether people finish it.
