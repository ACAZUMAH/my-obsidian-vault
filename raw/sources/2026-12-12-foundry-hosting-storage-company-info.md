# Foundry hosting live, shared Spaces bucket, Imperium company details and roadmap

Date: 2026-12-12
Source: the user's message in a Claude Code session on 2026-12-12 (relayed by the main agent, paraphrased rather than quoted), plus checks the agent ran the same day against the live hosts and the Foundry-Backend code. Credentials, database URLs, storage keys and other configuration values the user shared are deliberately left out.

## User statements

Hosting is live. Hostnames are exact; `foundary` and `tenats` are the real spellings.

- Foundry backend API, DigitalOcean App Platform:
  - staging: https://api-staging-foundary-pr4w9.ondigitalocean.app
  - production: https://api-production-foundry-g6uh8.ondigitalocean.app
- Foundry tenants portal, Netlify:
  - production: https://foundry-tenats-portal.netlify.app
  - staging: https://staging-foundry-tenants-portal.netlify.app
- Foundry admin portal, Netlify:
  - production: https://foundary-admin-portal.netlify.app
  - staging: https://staging-foundry-admin-portal.netlify.app

The portals' `ci/github-actions` work is merged: admin portal PR #1 into `develop` and PR #2 into `main`; tenants portal PR #2 into `develop` and PR #3 into `main`. Netlify is the user's live hosting for the portals.

Storage: one DigitalOcean Spaces bucket, `imperium-storage`, serves both staging and production to save resources. Marketing-site images are the same in both environments, so they are stored once. How product files are kept apart per environment will be decided when the products work starts. Variable names the user listed: `SPACES_BUCKET_NAME`, `SPACES_REGION`, `SPACES_ENDPOINT`, `SPACES_ACCESS_KEY_ID`, `SPACES_SECRET_ACCESS_KEY`, `UPLOAD_BASE_URL`.

Imperium Vault Guard public company contact details, to be shown on the marketing site:

- Address: 7th floor, 3 Shortlands, London W6 8DA, United Kingdom
- Phone: +447888673156
- Email: the company's public contact mailbox (address given by the user; withheld here because the vault's publish gate refuses email addresses)
- Working hours: 10am to 5pm

Roadmap: finish everything on the tenants portal; then build the customer portal (`imperium-customer-portal`) and link it; the marketing site (`imperium-vault-guard`) is mostly hardcoded and will be connected to the backend.

## Agent checks, 2026-12-12

- Both APIs answer `GET /` with HTTP 200 `Hello world!`.
- All four portal URLs return HTTP 200.
- Each portal's built bundle calls its matching API's `/graphql`: the production portals call the production API, the staging portals the staging API.
- CORS preflight to the staging API from the staging admin origin returns 204 with `Access-Control-Allow-Origin`.
- CORS preflight to the production API from both production portal origins returns 400 with no `Access-Control-Allow-Origin`. The cause is that the built-in `ADMIN_PORTAL` and `TENANTS_PORTAL` `domain` constants are unset in the deployed code. A fix was prepared but not committed at the time of capture.
- Foundry-Backend code: `createOrganization` is guarded by the Shield rule `requirePlatformPermission("organizations.create")`, so organizations are created in Foundry admin, not in the tenants portal; platform roles never open the tenants portal.
- Production bootstrap of the first platform admin: run `node dist/scripts/grantPlatformSuperAdmin.js --email <email> --first-name <name> --last-name <name>` (package script `grant:platform-admin`) inside the production backend container from the DigitalOcean App Platform console. The person then sets a password with "Set or reset password" in Foundry admin, which needs working email delivery.
- None of the `SPACES_*` or `UPLOAD_BASE_URL` variables is in the backend environment schema (`src/common/config/env.ts`, `.env.default`).
- The Resend account connected to the agent has no verified `imperiumvaultguard.com` domain. Which Resend account the production `RESEND_API_KEY` belongs to is unknown, so production email delivery from `no-reply@imperiumvaultguard.com` is unverified.
