# Never commit any script or command that grants access

Date: 2026-12-13
Source: the user's own words in a Claude Code session on Foundry-Backend, relayed verbatim by the main agent to the capture agent. The capture agent checked the Bora Capital backend's `.gitignore` the same day. No email address, password, connection string or other secret is recorded here.

## User's words (verbatim)

> tf, nothing about the granting the access should commit, can't you see how I write production scripts in the bora backend

## Rule (as stated by the user, relayed by the main agent)

- No script or command that grants access is committed, in any environment, not only production.
- Such scripts live in local, gitignored folders, the way the user writes them in the Bora Capital backend.

The same-day raw file [2026-12-13-foundry-production-admin-local-script-correction.md](2026-12-13-foundry-production-admin-local-script-correction.md) paraphrased this rule more narrowly ("granting production access"). This file records the user's wording, which is not limited to production.

## Reference check (2026-12-13)

In `bora-capital-backend`, `git check-ignore` shows that both `scripts/admin_production` (`.gitignore` line 10) and `scripts/bootstrap` (`.gitignore` line 5) are ignored.

## Application

Foundry-Backend's committed `scripts/grantPlatformSuperAdmin.ts` and its yarn commands, which granted access through `MONGO_URL` (development and staging), were removed under this rule. See [2026-12-13-foundry-grant-script-removal-decision.md](2026-12-13-foundry-grant-script-removal-decision.md).
