---
type: source
status: active
created: 2026-12-16
updated: 2026-12-16
tags: [imperium-vault-guard, customer-portal, foundry, planning, decision]
sources:
  - ../../raw/sources/2026-12-16-imperium-customer-portal-rebuild-decisions.md
confidence: high
---

# Imperium Customer Portal Rebuild Decisions

## Source

- Raw file: [2026-12-16-imperium-customer-portal-rebuild-decisions.md](../../raw/sources/2026-12-16-imperium-customer-portal-rebuild-decisions.md)
- Date: 2026-12-16
- Author: User (answers to four planning questions) and the agent's read-only surveys of the portal and backend the same day
- Ingested: 2026-12-16

## Core Claims

- The first release of the rebuilt customer portal is account plus what staff already manage: sign-up and sign-in, profile, KYC document uploads, the customer's own appointments, storage requests and deliveries, and the collection with "book an appointment to buy" (user decision). Buying, holdings and deposits, agreements, billing and withdrawals follow as their backend modules are built.
- The prototype's Supabase data is test data: nothing is migrated, and customers create accounts or are invited by staff (user decision).
- The portal lives at `account.imperiumvaultguard.com` (user decision).
- The prototype's payment screen is no longer live and its stored card fields were purged (user statement).
- The backend has customer auth but no customer-scoped operations: a customer realm (a Shield rule for a signed-in user on the organization's `CUSTOMER_PORTAL` app, a current-customer helper, and "my" operations) is the first backend work (agent survey).

## Useful Details

- Accounts staff create through "Add as customer" have no password; the portal turns a 409 on sign-up into "set your password" through the reset flow, and the tenants portal gains "Invite to the portal" (plan).
- Phases: P0 foundations, P1 account and staff-managed records, P2 buying, P3 holdings and deposits, P4 agreements, billing and withdrawals, P5 notifications and support (plan, local file `/Users/acazumah/Documents/Foundry/customer-portal-rebuild-plan.md`).

## Connections

- [[../projects/imperium-customer-portal|Imperium Customer Portal]]
- [[../projects/foundry-backend|Foundry Backend]]
- [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]]

## Contradictions Or Tensions

- None recorded.

## Open Questions

- The portal's client key name and its registration in each environment. The design direction was chosen on 2026-12-16: [[imperium-customer-portal-design-direction|Imperium Customer Portal Design Direction]].
