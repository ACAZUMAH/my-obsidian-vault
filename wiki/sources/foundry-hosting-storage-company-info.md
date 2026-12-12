---
type: source
status: active
created: 2026-12-12
updated: 2026-12-12
tags: [foundry, imperium-vault-guard, hosting, digitalocean, netlify, storage, cors, roadmap]
sources:
  - ../../raw/sources/2026-12-12-foundry-hosting-storage-company-info.md
confidence: high
---

# Foundry Hosting, Storage And Imperium Company Details

## Source

- Raw file: [2026-12-12-foundry-hosting-storage-company-info.md](../../raw/sources/2026-12-12-foundry-hosting-storage-company-info.md)
- Date: 2026-12-12
- Author: User (statements relayed by the main agent, paraphrased) and the agent's live and code checks the same day
- Ingested: 2026-12-12

## Core Claims

- Foundry is live (user, 2026-12-12). The backend API runs on DigitalOcean App Platform (staging `api-staging-foundary-pr4w9.ondigitalocean.app`, production `api-production-foundry-g6uh8.ondigitalocean.app`); both portals run on Netlify, which is now the user's live hosting rather than the agent's default. `foundary` and `tenats` are the real hostname spellings.
- The portals' `ci/github-actions` work is merged into `develop` and `main` (admin PRs #1 and #2, tenants PRs #2 and #3).
- Live checks (2026-12-12): both APIs answer `GET /` with 200 `Hello world!`; all four portals return 200; each portal's bundle calls the matching environment's API `/graphql`; staging CORS preflight from the staging admin origin returns 204 with `Access-Control-Allow-Origin`; production CORS preflight from both production portal origins returns 400 without it, because the built-in `ADMIN_PORTAL` and `TENANTS_PORTAL` `domain` constants are unset in deployed code. A fix was prepared, not committed.
- Storage (user decision): one DigitalOcean Spaces bucket, `imperium-storage`, serves staging and production to save resources. Marketing-site images are identical in both environments and stored once. Per-environment separation of product files is decided when the products work starts.
- Imperium Vault Guard's public contact details, shown on the marketing site: 7th floor, 3 Shortlands, London W6 8DA, United Kingdom; +447888673156; the public contact mailbox (address withheld by the publish gate's email rule); 10am to 5pm.
- Roadmap (user): finish the tenants portal, then build and link the customer portal; the mostly hardcoded marketing site is to be connected to the backend.

## Useful Details

- Organizations are created in Foundry admin (`createOrganization`, Shield `requirePlatformPermission("organizations.create")`), never in the tenants portal, which platform roles never open.
- First production platform admin: `node dist/scripts/grantPlatformSuperAdmin.js --email … --first-name … --last-name …` in the production backend container (App Platform console), then "Set or reset password" in Foundry admin, which depends on email delivery.
- Storage variable names (no values recorded): `SPACES_BUCKET_NAME`, `SPACES_REGION`, `SPACES_ENDPOINT`, `SPACES_ACCESS_KEY_ID`, `SPACES_SECRET_ACCESS_KEY`, `UPLOAD_BASE_URL`. None is in the backend env schema yet; the backend will own uploads.
- The Resend account connected to the agent has no verified `imperiumvaultguard.com` domain; the account behind the production `RESEND_API_KEY` is unknown.

## Connections

- [[../projects/foundry-backend|Foundry Backend]]
- [[../projects/foundry-admin-portal|Foundry Admin Portal]]
- [[../projects/foundry-tenants-portal|Foundry Tenants Portal]]
- [[../projects/imperium-vault-guard|Imperium Vault Guard]]
- [[../projects/imperium-customer-portal|Imperium Customer Portal]]
- [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]]

## Contradictions Or Tensions

- Supersedes the portal pages' "Not deployed", "not yet merged" and "Netlify is the agent's default" statements.
- Inference, not a user statement: the architecture page proposes a private S3-compatible bucket with KYC documents and asset photographs never public. Spaces fits that, but one bucket for both environments means staging credentials can reach production objects unless prefixes or keys separate them; that belongs to the open separation question.

## Open Questions

- How product files (and later private customer files) are separated per environment inside the shared bucket.
- Whether production email delivery from `no-reply@imperiumvaultguard.com` works, given the unknown Resend account.
- When the production CORS domain fix ships.
