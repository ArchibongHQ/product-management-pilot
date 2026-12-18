# Self hosted profile

Run the app on one server you control, with Docker containers and a
reverse proxy in front. This fits small apps, tight budgets, data
that must stay in one place, and owners who accept operating work.

## Shape

- One server, hardened: key only SSH, root login off, firewall
  default deny, automatic security updates.
- Docker containers for app, database, cache and workers. Non root
  users, no privileged containers, no socket mounts.
- A reverse proxy terminates HTTPS, renews certificates, and is the
  only public door. Database and admin ports stay private.
- Object files on disk or in object storage, with signed links.
- Transactional email through a sending relay. Self sending mail
  from the server is a reputation trap for most apps.
- Analytics and uptime checks run outside or beside the server.
  Uptime checks must come from outside the box they watch.

## Backups

1. Encrypted database dumps on a schedule, copied off the server.
2. File storage backed up with the same schedule.
3. Restore proven onto a fresh container, on a schedule.
4. Retention and deletion rules written down and followed.

## Updates

1. Pin image versions. Update on a schedule, not in a panic.
2. Test the new version against a staging copy or a snapshot first.
3. Keep the previous image ready for a fast rollback.
4. Patch the host operating system on the same rhythm.

## Monitoring

- Outside uptime checks on sign in and the core job.
- Disk, memory, certificate expiry and backup success alerts.
- Logs shipped off the box, with personal data scrubbed.
- A named owner and a backup owner for every alert.

## Secrets and access

- Secrets in a vault or a root only file on the host. Never in chat,
  code or container images.
- Production secrets unreadable by development runs.
- Admin surfaces behind private access, never bare on the internet.

## When self hosted fits

- Predictable load, one region, cost control matters.
- Data must stay on infrastructure the owner controls.
- The owner accepts patching, backup proof and incident duty.

## Watch outs

- One server is one failure point. Plan the rebuild before you need it.
- Backups on the same disk as the database.
- Updates skipped until they become a forced migration.
- No second person who can recover the box.
