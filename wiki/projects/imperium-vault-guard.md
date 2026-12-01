---
type: project
status: active
created: 2026-12-01
updated: 2026-12-01
tags: [project, imperium-vault-guard, foundry, gold-trading, custody, hub]
sources:
  - ../sources/imperium-vault-guard-platform-brief.md
  - ../sources/foundry-livelycura-structure-correction.md
  - ../sources/foundry-admin-and-tenants-portal-directive.md
confidence: medium
---

# Imperium Vault Guard

## Summary

Hub for the Imperium Vault Guard platform rebuild: a gold and precious-valuables trading business plus secure vault and safe-deposit custody with recurring storage billing, built on the multi-tenant [[foundry-backend|Foundry Backend]]. Started 2026-12-01 from the user's draft brief.

## Purpose

Run the whole customer lifecycle in one system: registration and KYC, gold purchases, deposit requests, physical receipt and verification, vault allocation, custody history, monthly storage billing, payments and withdrawals, plus the company's internal operations.

## Stack

Family baseline: Foundry Backend (Express 5, Apollo 5, MongoDB/Mongoose 8, GraphQL Shield, zod, Winston, Vitest) and Vite React web apps with Mantine, Apollo Client, Redux Toolkit and GraphQL Codegen. Payment, pricing, file storage and messaging providers are proposed in the architecture page and not yet chosen.

## Architecture

Independent applications in `/Users/acazumah/Documents/Foundry`:

- [[foundry-backend|Foundry Backend]] (`Foundry-Backend`): the general multi-tenant platform API; Imperium is one organization on it, and platform code never names it.
- Public website and marketplace (`Imperium-website`, proposed name, not yet created).
- [[imperium-customer-portal|Imperium Customer Portal]] (`Imperium-customer-portal`): rebuilt in place for signed-in customers; purchases happen here.
- Tenants portal (`Foundry-tenants-portal`, built-in `TENANTS_PORTAL`): the platform's shared management system. Imperium staff use it to manage their customers, customer portal and website. Other organizations use the same app, and each sees only its own organization.
- Foundry admin (`Foundry-admin-portal`, built-in `ADMIN_PORTAL`): the platform owner's console, where the Imperium organization and its owner are created. It is not an Imperium staff tool.

Source: [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]].

Design, domain model, module breakdown, build plan and open questions: [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]].

## Folder Ownership

Each application owns its own dependencies and Yarn lockfile; there is no root workspace.

## Commands

See each application's page.

## Runtime/Deployment

Not decided. Domains, hosting region and providers are open questions.

## Durable Conventions

- Foundry is multi-tenant: every business record carries `organizationId`, and requests identify their client app through the `client` header (user decision, 2026-12-01). The Imperium website and customer portal are Imperium's registered apps. Imperium staff work in the shared tenants portal (user topology, 2026-12-01). Sources: [[../sources/foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]] and [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]].
- The public website is a separate application from the customer portal (user decision, 2026-12-01).
- First market: United Kingdom, GBP (user decision, 2026-12-01).
- Never present unverified company statistics, testimonials or invented gold prices; the catalogue is filled by staff, never seeded with invented products.
- No automatic confiscation, release or disposal of assets for unpaid charges.

## Constraints

- The brief is a draft; business rules not confirmed by the company stay configurable or open.
- Public vault pages omit security-sensitive detail about the live site.

## Decisions And Rationale

- Build order: backend foundation and marketing website first, then catalogue and commerce, then KYC and custody, then billing and withdrawals, then administration depth, then quality and deployment.
- The existing customer portal is rebuilt in place rather than refactored, because its data access is browser-side and not safe to keep; brand assets and visual direction carry over.

## Verification Expectations

Each phase ends with its features verified end to end (backend tests and live checks, real pages in the browser) before the next phase starts.

## Evidence

- [[../sources/imperium-vault-guard-platform-brief|Imperium Vault Guard Platform Brief]]

## Contradictions

- None recorded.

## Confidence

Medium: scope comes from a draft brief and many business rules are unconfirmed.

## Open Questions

- See [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]].
