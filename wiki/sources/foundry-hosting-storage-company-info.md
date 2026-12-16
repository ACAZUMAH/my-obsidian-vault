---
type: source
status: active
created: 2026-12-12
updated: 2026-12-16
tags: [foundry, imperium-vault-guard, hosting, digitalocean, netlify, storage, cors, roadmap, correction]
sources:
  - ../../raw/sources/2026-12-12-foundry-hosting-storage-company-info.md
  - ../../raw/sources/2026-12-13-foundry-production-admin-grant-correction.md
  - ../../raw/sources/2026-12-13-foundry-production-admin-local-script-correction.md
  - ../../raw/sources/2026-12-13-foundry-grant-script-removal-decision.md
  - ../../raw/sources/2026-12-13-never-commit-access-grant-scripts-rule.md
  - ../../raw/sources/2026-12-13-client-key-code-constant-correction.md
  - ../../raw/sources/2026-12-13-site-providers-apollo-structure-correction.md
  - ../../raw/sources/2026-12-16-imperium-company-details-decision.md
confidence: high
---

# Foundry Hosting, Storage And Imperium Company Details

## Source

- Raw file: [2026-12-12-foundry-hosting-storage-company-info.md](../../raw/sources/2026-12-12-foundry-hosting-storage-company-info.md)
- Raw file: [2026-12-13-foundry-production-admin-grant-correction.md](../../raw/sources/2026-12-13-foundry-production-admin-grant-correction.md) (its "Fix" section is superseded)
- Raw file: [2026-12-13-foundry-production-admin-local-script-correction.md](../../raw/sources/2026-12-13-foundry-production-admin-local-script-correction.md) (its last line, the grant script "unchanged", is superseded)
- Raw file: [2026-12-13-foundry-grant-script-removal-decision.md](../../raw/sources/2026-12-13-foundry-grant-script-removal-decision.md)
- Raw file: [2026-12-13-never-commit-access-grant-scripts-rule.md](../../raw/sources/2026-12-13-never-commit-access-grant-scripts-rule.md) (the user's verbatim rule)
- Raw file: [2026-12-13-client-key-code-constant-correction.md](../../raw/sources/2026-12-13-client-key-code-constant-correction.md) (the user's verbatim correction on client keys)
- Raw file: [2026-12-13-site-providers-apollo-structure-correction.md](../../raw/sources/2026-12-13-site-providers-apollo-structure-correction.md) (the user's correction on the website's providers and Apollo folders, expletives omitted)
- Raw file: [2026-12-16-imperium-company-details-decision.md](../../raw/sources/2026-12-16-imperium-company-details-decision.md) (the website's company details, expletives omitted)
- Date: 2026-12-12
- Author: User (statements relayed by the main agent, paraphrased) and the agent's live and code checks the same day
- Ingested: 2026-12-12

## Core Claims

- Foundry is live (user, 2026-12-12). The backend API runs on DigitalOcean App Platform (staging `api-staging-foundary-pr4w9.ondigitalocean.app`, production `api-production-foundry-g6uh8.ondigitalocean.app`); both portals run on Netlify, which is now the user's live hosting rather than the agent's default. `foundary` and `tenats` are the real hostname spellings.
- The portals' `ci/github-actions` work is merged into `develop` and `main` (admin PRs #1 and #2, tenants PRs #2 and #3).
- Live checks (2026-12-12): both APIs answer `GET /` with 200 `Hello world!`; all four portals return 200; each portal's bundle calls the matching environment's API `/graphql`; staging CORS preflight from the staging admin origin returns 204 with `Access-Control-Allow-Origin`; production CORS preflight from both production portal origins returns 400 without it, because the built-in `ADMIN_PORTAL` and `TENANTS_PORTAL` `domain` constants are unset in deployed code. A fix was prepared, not committed.
- Storage (user decision): one DigitalOcean Spaces bucket, `imperium-storage`, serves staging and production to save resources. Marketing-site images are identical in both environments and stored once. Per-environment separation of product files is decided when the products work starts.
- Imperium Vault Guard's public contact details, shown on the marketing site: 7th floor, 3 Shortlands, London W6 8DA, United Kingdom; +447888673156; the public contact mailbox (address withheld by the publish gate's email rule); 10am to 5pm.
- Company details (user, 2026-12-16): the company name is Imperium Vault Guard, and the only company data are what the user keeps in the company's Foundry profile and what the old live site (imperiumvaultguard.netlify.app) shows. The website shows no VAT number, HMRC anti-money laundering registration or FCA safe custody registration (user decision: other sites do not). Its company details are the name and the profile's address; no company number or registered office is shown. The user equated the profile's phone number with the company number; a UK company number is the Companies House registration number, so it was not used. A Companies House name search the same day listed no company named Imperium Vault Guard on its first page.
- Roadmap (user): finish the tenants portal, then build and link the customer portal; the mostly hardcoded marketing site is to be connected to the backend.
- Production work needs a production-targeted path (user correction, 2026-12-13, paraphrased): asked for a production Foundry admin with `Platform Super Admin`, the agent first pointed to `scripts/grantPlatformSuperAdmin.ts`, which writes only to `MONGO_URL` (development and staging). When the user asks for something in production and keeps separate per-environment variables (`PROD_MONGO_URL` for production), the agent builds a path that writes to production, never a generic tool that silently writes to the default environment.
- Nothing that grants access is ever committed, in any environment. User rule, 2026-12-13, verbatim: "nothing about the granting the access should commit, can't you see how I write production scripts in the bora backend". The earlier paraphrase limited it to production access. The agent's committed-command design (`yarn grant:platform-admin:production`, `PROD_MONGO_URL` in `env.ts` and `.env.default`) was rejected and reverted before any commit. Production setup scripts follow how the user wrote them in their own projects, here the Bora Capital backend's gitignored `scripts/admin_production/`: a local folder run by hand, never committed.
- The committed grant script goes too (user decision, 2026-12-13, "Yes, remove it"): the one-off `scripts/grantPlatformSuperAdmin.ts`, its yarn commands `grant:platform-admin` and `grant:platform-admin:dev`, its repository `AGENTS.md` line and the migration comment that named it are removed, so no committed code grants access. Reason as relayed: nothing about granting access is ever committed; production admin setup is only the local, gitignored `scripts/admin_production/`. The `createPlatformSuperAdminRole` migration (its comment now says it never grants the role to anyone) and the `findOrCreatePlatformSuperAdminRole` service stay.
- Client keys (user correction, 2026-12-13): an organization's app sends a fixed key written in its code, as the CheckCity app does with `CLIENT_NAME = "CHECK_CITY_STOREFRONT"`; the backend resolves the organization from it. The Imperium website's `VITE_CLIENT_KEY` environment variable (slice 3, unpushed) is replaced by a constant, and the key is registered for Imperium in Foundry admin in each environment.
- Runtime structure (user correction, 2026-12-13): the website's first profile connection used a `fetch` client in `src/helpers/api.ts` and a provider in `src/app`; the user requires a `src/providers` folder (the Mantine theme provider and the organization provider) and a `src/apollo` folder configuring the Apollo client, as the manual and the reference repos show. The site was restructured that way (Apollo Client 3, GraphQL Codegen, `OrganizationProvider` with a query hook and reader hooks), and `VITE_API_BASE_URL` returned to meaning the backend's origin, as in the Foundry portals.

## Useful Details

- Organizations are created in Foundry admin (`createOrganization`, Shield `requirePlatformPermission("organizations.create")`), never in the tenants portal, which platform roles never open.
- First production platform admin (since 2026-12-13): the local, gitignored `scripts/admin_production/` (`createAdministrator.ts`, `README.md`, `constants` with the administrator's details, `helpers` with `requiredEnvironmentValue` and `assertNotLocalDatabase`, `interfaces`), run by hand with `yarn ts-node -r tsconfig-paths/register scripts/admin_production/createAdministrator.ts`. It reads `PROD_MONGO_URL` straight from `process.env` (not in `env.ts` or `.env.default`, no package.json entry), refuses one equal to `MONGO_URL`, creates or promotes the account to `Platform Super Admin`, sets the password from `constants` only when the account has none, keeps an existing one, refuses a disabled account and changes nothing on any validation failure. The only tracked change is the `.gitignore` line `scripts/admin_production`. Sign-in still emails a code, so production email must work.
- The container route (`node dist/scripts/grantPlatformSuperAdmin.js`, `yarn grant:platform-admin`, in the production backend container from the App Platform console, then "Set or reset password" in Foundry admin) is removed with the script. Checked with git 2026-12-13 on branch `feat/client-apps`: the script deletion is staged, the `package.json`, `AGENTS.md` and migration-comment edits are unstaged, nothing is committed or pushed, and the working tree also holds unrelated uncommitted slice 2 work. The script stays in history (commit `8bbe125`, on `origin/main` and `origin/develop`) until the removal is merged. After the removal, 45 unit and 120 integration tests, typecheck, lint, format check and build pass (main agent's report).
- Storage variable names (no values recorded): `SPACES_BUCKET_NAME`, `SPACES_REGION`, `SPACES_ENDPOINT`, `SPACES_ACCESS_KEY_ID`, `SPACES_SECRET_ACCESS_KEY`, `UPLOAD_BASE_URL`. None is in the backend env schema yet; the backend will own uploads.
- The Resend account connected to the agent has no verified `imperiumvaultguard.com` domain; the account behind the production `RESEND_API_KEY` is unknown.

## Connections

- [[../projects/foundry-backend|Foundry Backend]]
- [[../projects/foundry-admin-portal|Foundry Admin Portal]]
- [[../projects/foundry-tenants-portal|Foundry Tenants Portal]]
- [[../projects/imperium-vault-guard|Imperium Vault Guard]]
- [[../projects/imperium-customer-portal|Imperium Customer Portal]]
- [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]]
- [[bora-local-only-scripts|Bora Local-Only Scripts]] (the reference pattern for the production admin script)

## Contradictions Or Tensions

- Supersedes the portal pages' "Not deployed", "not yet merged" and "Netlify is the agent's default" statements.
- Superseded the same day: the first 2026-12-13 capture recorded a committed `yarn grant:platform-admin:production` command (`--production --set-password`, `PROD_MONGO_URL` in `env.ts` and `.env.default`, `connectToDb` taking a URL). The user rejected it and it was reverted before any commit; that raw file's "Fix" section describes the uncommitted state at capture and is kept as evidence. The local `scripts/admin_production/` script replaces the container-console grant as the documented first step; the container route stays valid but depends on unverified production email for the password.
- Superseded later on 2026-12-13: the container route and the "grant script unchanged" state above no longer hold. The user decided to remove the committed `scripts/grantPlatformSuperAdmin.ts` and its yarn commands, which also retires the 2026-12-01 one-off-script choice in [[foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]]. Evidence: [removal decision](../../raw/sources/2026-12-13-foundry-grant-script-removal-decision.md). The removal was later committed as `374691a` on `chore/remove-grant-script` and pushed on 2026-12-13, not merged at capture.
- Inference, not a user statement: the architecture page proposes a private S3-compatible bucket with KYC documents and asset photographs never public. Spaces fits that, but one bucket for both environments means staging credentials can reach production objects unless prefixes or keys separate them; that belongs to the open separation question.

## Open Questions

- How product files (and later private customer files) are separated per environment inside the shared bucket.
- Whether production email delivery from `no-reply@imperiumvaultguard.com` works, given the unknown Resend account.
- When the production CORS domain fix ships.
- Whether Imperium Vault Guard is a UK limited company. If it is, its website must show its registered number and registered office, and its VAT number if VAT-registered (agent's reading of the 2015 trading-disclosure regulations and the Electronic Commerce Regulations 2002, not re-checked).
