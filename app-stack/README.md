# app-stack

Provider neutral skills for taking a web app from idea to paying
users, and keeping it safe once strangers arrive. Each skill states
the job, the checks and the traps first, then adapter steps for two
profiles: hosted services, or self hosted on one server.

## Skills

| Skill | Job |
| --- | --- |
| app-lifecycle | Stages from idea to paying users, done check per stage |
| saas-authorization | Workspace permissions, deny by default, cross tenant tests |
| database-production | Backups, restore proof, migrations, least privilege |
| auth-production | Sessions, organizations, recovery, billing hooks |
| environments | Development and production apart, secrets in a vault |
| ui-design | Screens from user jobs, journeys, accessibility, motion |
| transactional-email | Receipts, codes, unsubscribe, deliverability |
| legal-pages | Privacy, terms and consent drafted from the code |
| product-analytics | Cookieless measurement, read back, no personal data |
| uptime-monitoring | Outside checks, alert owners, honest status |
| mcp-server | Remote MCP tools with auth, scopes and package checks |
| embedded-agents | In app agent with confirmations, caps and audit log |

## Profiles

Every skill in this pack carries both profiles in its own
`references/` folder, so a skill copied alone keeps working:

- `references/hosted-profile.md` inside each skill: managed roles
  for hosting, auth, database, email, analytics and uptime, with
  example provider classes and an exit check per role. Examples,
  not lock in.
- `references/self-hosted-profile.md` inside each skill: Docker on
  a single server, reverse proxy, backups, updates and monitoring.

Pick one profile per app, or mix by role. Email and payments stay
with specialist providers in both profiles for most apps.

## Standing rules in every skill

- Secrets live in a vault or secret store, never in chat.
- Production keys are never readable by development runs.
- Pause for the owner on one time codes, payments and irreversible
  steps.
- No default points at a product of the pack author.
- Legal pages are drafts until the owner approves. Not legal advice.

## Install

Copy the `skills/` folders into your agent skills directory, or
install the pack through your agent plugin marketplace where
available. A single skill folder copied alone also works, profiles
included. Keeping the whole pack together is still the better
default, so the sibling boundaries between skills work.
