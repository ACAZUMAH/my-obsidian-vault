---
type: source
status: active
created: 2026-12-01
updated: 2026-12-01
tags: [imperium-vault-guard, foundry, product-brief, gold-trading, custody]
sources:
  - ../../raw/sources/2026-12-01-imperium-vault-guard-platform-brief.md
  - ../../raw/sources/2026-12-01-foundry-auth-decisions.md
confidence: medium
---

# Imperium Vault Guard Platform Brief

## Source

- Raw file: [2026-12-01-imperium-vault-guard-platform-brief.md](../../raw/sources/2026-12-01-imperium-vault-guard-platform-brief.md)
- Raw file: [2026-12-01-foundry-auth-decisions.md](../../raw/sources/2026-12-01-foundry-auth-decisions.md)
- Date: 2026-12-01
- Author: User (draft brief and architecture answers)
- Ingested: 2026-12-01

## Core Claims

- The user was hired to rebuild Imperium Vault Guard's platform: gold and precious-valuables trading plus secure vault and safe-deposit custody with recurring monthly storage charges.
- The platform has three applications (public website and marketplace, customer portal, admin portal) on one shared backend, database and file storage.
- The brief lists required modules, statuses, workflows, roles, 15 business rules and a six-phase plan, and asks for an assessment, architecture, schema, module breakdown, roadmap and business questions before implementation.
- The brief is a draft. It forbids assuming business rules the company has not confirmed, fabricating gold prices, fake transactions, mock payment success and frontend-only permission checks.
- User answers: Foundry is multi-tenant; the website is a separate app from the customer portal; the customer portal is rebuilt in place; the first market is the United Kingdom in GBP.
- The user chose to start with the backend and the marketing website.
- Auth decisions: revocable sessions (15-minute access token, rotating hashed refresh token) instead of LivelyCura's 50-day JWT, Argon2id instead of bcrypt, Resend for email.

## Useful Details

- Design and functional references: goldvaulttrading.com (bars, coins, jewellery trade-in, live price lock), goldvaults.gold (international gold investment and storage), and the current imperiumvaultguard.com.
- The current site is the `Imperium-customer-portal` repository.

## Connections

- [[../projects/imperium-vault-guard|Imperium Vault Guard]]
- [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]]
- [[../projects/foundry-backend|Foundry Backend]]
- [[../projects/imperium-customer-portal|Imperium Customer Portal]]

## Contradictions Or Tensions

- The brief asks to preserve existing working functionality, but the existing portal's data access is not safe to keep; the user chose a rebuild in place that keeps only brand assets and visual direction.
- The brief's password-based authentication departs from the OTP-first sign-in used in several family projects; the brief governs here.

## Open Questions

- See the open business questions in [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]].
