---
type: project
status: active
created: 2026-12-01
updated: 2026-12-16
tags: [project, imperium-vault-guard, customer-portal, frontend, react]
sources:
  - ../sources/imperium-vault-guard-platform-brief.md
  - ../sources/imperium-website-redesign-directive.md
  - ../sources/foundry-hosting-storage-company-info.md
  - ../sources/imperium-customer-portal-rebuild-decisions.md
  - ../sources/imperium-customer-portal-design-direction.md
confidence: medium
---

# Imperium Customer Portal

## Summary

The signed-in customer application of [[imperium-vault-guard|Imperium Vault Guard]]. Today it is the prototype behind the live imperiumvaultguard.com; it is to be rebuilt in place on the family web stack against [[foundry-backend|Foundry Backend]].

## Purpose

After the rebuild: sign-up and sign-in, KYC, cart and checkout, purchases, stored assets, deposit requests, storage agreements, billing and invoices, payments, withdrawals, notifications and support.

## Stack

Current (2026-12-01): Vite 6, React 18, TypeScript 5.6, Mantine 7, Redux Toolkit with redux-persist, React Router 7, Supabase client; Apollo Client and Sanity installed but unused. Yarn. Build output goes to `../live`. Package name is still `findjobs`.

## Architecture

Current: feature folders directly under `src` (`home`, `buy`, `cart`, `deposit`, `payment`, `billing`, `tracking`, `contacts`, `about`, `user`, `login`), with hooks calling Supabase tables from the browser and client-side route protection.

## Folder Ownership

To be re-established by the rebuild following the family web baseline.

## Commands

Current: `yarn dev`, `yarn build`, `yarn lint`, `yarn preview`.

## Runtime/Deployment

Current site serves imperiumvaultguard.com; hosting details not inspected.

## Durable Conventions

- Rebuild in place on a branch in the same repository (user decision, 2026-12-01); drop the Supabase data code. The crest logo and the old look are no longer kept: the brand is replaced with a new identity and logo (user, 2026-12-05, [[../sources/imperium-website-redesign-directive|Imperium Website Redesign Directive]]).
- The public marketing site moves to a separate website application.
- Rebuild decisions (user, 2026-12-16): the first release is account plus what staff already manage (sign-up and sign-in, profile, KYC uploads, the customer's appointments, storage requests and deliveries, the collection with "book to buy"); the prototype's Supabase data is test data and is not migrated; the portal lives at `account.imperiumvaultguard.com`; the prototype's payment screen is already taken down. First backend work: a customer realm (signed-in user on the organization's `CUSTOMER_PORTAL` app, scoped "my" operations). Source: [[../sources/imperium-customer-portal-rebuild-decisions|Imperium Customer Portal Rebuild Decisions]].
- Design direction (user, 2026-12-16, chosen from a board of real reference screenshots): the ivory private-bank ledger (warm ivory, ink-brown text, serif headings and totals, ruled tables with right-aligned figures, almost no colour) with object cards for items (photo plus weight, purity, serial number and insured value, grouped by category, money secondary). Anchors: Goldmoney's Holding sign-in, the C. Hoare & Co. app, the Cult Wines portal and Chrono24's watch collection. Not the dark trading-style console. Source: [[../sources/imperium-customer-portal-design-direction|Imperium Customer Portal Design Direction]].

## Constraints

- The current browser-side data access and payment handling are unsafe and must not be reused. Specifics were reported to the user directly and are withheld from this public vault until remediated.
- Products and prices are hardcoded test data; site statistics and testimonials are unverified.

## Decisions And Rationale

See [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]].

Sequencing (user, 2026-12-12): the rebuild starts after everything on the [[foundry-tenants-portal|Foundry Tenants Portal]] is finished; then the portal is built and linked (the user did not say what it links to). Source: [[../sources/foundry-hosting-storage-company-info|Foundry Hosting, Storage And Imperium Company Details]].

## Verification Expectations

After the rebuild: generation, type check, lint, tests, build, and real-browser checks of each flow against the backend.

## Evidence

- Repository inspection on 2026-12-01 (remote `vault`, first commit 2025-09-06) and [[../sources/imperium-vault-guard-platform-brief|Imperium Vault Guard Platform Brief]].

## Contradictions

- None recorded.

## Confidence

High for the current-state inventory; medium for the rebuild plan.

## Open Questions

- Rebuild branch name; the portal's client key and its registration per environment.
- Which of the reference board's motion references to adopt.
