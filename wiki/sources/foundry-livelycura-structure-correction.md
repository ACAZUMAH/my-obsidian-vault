---
type: source
status: active
created: 2026-12-01
updated: 2026-12-12
tags: [foundry, livelycura, correction, auth, multi-tenant]
sources:
  - ../../raw/sources/2026-12-01-foundry-livelycura-structure-correction.md
  - ../../raw/sources/2026-12-01-foundry-cors-not-in-env.md
  - ../../raw/sources/2026-12-12-foundry-backend-root-hello-world.md
  - ../../raw/sources/2026-12-12-foundry-email-sender-fixed.md
confidence: high
---

# Foundry LivelyCura Structure Correction

## Source

- Raw file: [2026-12-01-foundry-livelycura-structure-correction.md](../../raw/sources/2026-12-01-foundry-livelycura-structure-correction.md)
- Raw file: [2026-12-01-foundry-cors-not-in-env.md](../../raw/sources/2026-12-01-foundry-cors-not-in-env.md)
- Raw file: [2026-12-12-foundry-backend-root-hello-world.md](../../raw/sources/2026-12-12-foundry-backend-root-hello-world.md)
- Raw file: [2026-12-12-foundry-email-sender-fixed.md](../../raw/sources/2026-12-12-foundry-email-sender-fixed.md)
- Date: 2026-12-01
- Author: User (correction and answers)
- Ingested: 2026-12-01

## Core Claims

- Foundry mirrors LivelyCura's domain layout, file naming and auth flow: the account lives in `users`, a tenant's customer in `crm/customers`, email under `notifications/emails` with `templates` inside, and login follows `loginWithEmail` then `completeLoginWithToken`.
- Mirror structure and conventions, not every LivelyCura feature.
- Foundry is a general multi-tenant platform: no tenant name in platform code, constants, migrations, docs or tests.
- App topology: the marketing site and customer portal belong to the Imperium tenant; the admin portal is shared by every tenant, which uses it to manage its customers, portal and website.
- Allowed CORS origins are not environment configuration ("allowed cors shouldn't be in env"): production accepts built-in app domains and registered apps' `webBaseUrl`, as LivelyCura does; development and staging accept every origin.
- The Express app follows the existing backends' flow (user, 2026-12-12: "it should return hello world. why can't fucking follow existing projects flow"): `createExpressApp` ends with `GET /` answering `Hello world!`, as `livelycura-backend` does; `/health` stays the health check.
- Every email goes out from `no-reply@imperiumvaultguard.com` under the sending brand's name, whatever the brand (user decision 2026-12-12: "the email is always going to be no-reply@imperiumvaultguard.com no matter the brand"; "I don't see why I have to put that on an env"). `getEmailFrom` hardcodes it; there is no sender environment variable. This is the user's exception to the repository rule that platform code never names a tenant.
- Sign-in keeps the user's password choice inside LivelyCura's two-step flow (password, then emailed code); sessions stay revocable; CRM customers are created lazily on the first business action.

## Useful Details

- The agent had invented a `customers` domain with `CustomerProfile`, a `services/email` folder, customer-named auth operations, an Imperium seed migration and `IMPERIUM_*` keys; all were removed.
- A read-only mapping workflow documented LivelyCura's auth, users, CRM, notifications, tenancy and naming with file-level evidence before the rebuild; an adversarial review then confirmed 22 findings (8 refuted), all fixed.

## Connections

- [[../projects/foundry-backend|Foundry Backend]]
- [[../projects/livelycura-backend|LivelyCura Backend]]
- [[../projects/imperium-vault-guard|Imperium Vault Guard]]

## Contradictions Or Tensions

- Supersedes the earlier same-day customer-auth design (`registerCustomer`, `CustomerProfile`, tokens bound to an organization) recorded in [[imperium-vault-guard-platform-brief|Imperium Vault Guard Platform Brief]].

## Open Questions

- How staff sign in to the shared admin portal (employees, roles and permissions per organization) is the next slice.
