# Foundry committed platform-admin grant script removed

Date: 2026-12-13
Source: user decision in a Claude Code session on Foundry-Backend, relayed by the main agent to the capture agent. The user's words: "Yes, remove it". The rest is paraphrased. The capture agent checked the Foundry-Backend working tree with git the same day. No email address, password, connection string or other secret is recorded here.

Follows [2026-12-13-foundry-production-admin-local-script-correction.md](2026-12-13-foundry-production-admin-local-script-correction.md), whose last line records the committed `scripts/grantPlatformSuperAdmin.ts` as unchanged at that capture. That line describes the state at that capture and is superseded by this decision.

## Decision

The user approved removing the previously committed one-off bootstrap `scripts/grantPlatformSuperAdmin.ts` from the repository, together with:

- its package scripts `grant:platform-admin` (`node dist/scripts/grantPlatformSuperAdmin.js`) and `grant:platform-admin:dev` (`ts-node -r tsconfig-paths/register scripts/grantPlatformSuperAdmin.ts`);
- its line in the repository `AGENTS.md`;
- the doc comment in `scripts/migrations/createPlatformSuperAdminRole.ts` that named the `grant:platform-admin` script. The comment now says the migration is tenant- and person-neutral and never grants the role to anyone.

Reason, as relayed: the user's rule that nothing about granting access is ever committed. The only production admin setup is the local, gitignored `scripts/admin_production/` folder (the Bora pattern).

What stays: the `createPlatformSuperAdminRole` migration and the `findOrCreatePlatformSuperAdminRole` service (`src/services/hrm/roles`), which the migration and integration tests use.

## Foundry-Backend state (checked 2026-12-13, branch `feat/client-apps`)

- `scripts/grantPlatformSuperAdmin.ts` deletion is staged. The `package.json`, `AGENTS.md` and migration-comment edits are unstaged working-tree changes. Nothing is committed, and the branch has no upstream. The same working tree holds unrelated, uncommitted slice 2 client-apps work and the uncommitted `.gitignore` line `scripts/admin_production`.
- `git grep` over the working tree finds no `grantPlatformSuperAdmin` or `grant:platform-admin`.
- The script remains in git history: it was added in commit `8bbe125`, which `origin/main`, `origin/develop` and other remote branches contain. The removal takes effect on those branches only once it is committed and merged.

## Checks (reported by the main agent, not rerun by the capture agent)

After the removal: 45 unit and 120 integration tests, typecheck, lint, format check and build all pass.
