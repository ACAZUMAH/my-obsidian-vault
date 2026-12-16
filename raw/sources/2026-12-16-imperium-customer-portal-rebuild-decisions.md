# Imperium Customer Portal Rebuild: Planning Decisions

- Date: 2026-12-16
- Source: The user's answers to four planning questions in a Claude Code session, after the agent surveyed `Imperium-customer-portal` and `Foundry-Backend` read-only
- Workspace: `/Users/acazumah/Documents/Foundry`
- Follows: `raw/sources/2026-12-12-foundry-hosting-storage-company-info.md` (sequencing: tenants portal first, then the customer portal)

## Context

The user said "Start planning" the customer portal rebuild. The agent drafted a phased plan (local file `/Users/acazumah/Documents/Foundry/customer-portal-rebuild-plan.md`): P0 foundations, P1 account and what staff already manage, P2 buying, P3 holdings and deposits, P4 agreements, billing and withdrawals, P5 notifications and support. It then asked four questions.

## The User's Answers (Verbatim Option Labels)

1. "Customer portal first release: which scope should go live first?" — "Account + what staff manage (Recommended)": sign-up and sign-in, profile, KYC uploads, the customer's appointments, storage requests and deliveries, and the collection with "book to buy"; buying, holdings and billing follow as their backend modules are built.
2. "The old prototype stored customers, vault numbers, holdings and invoices in Supabase. Is any of it real customer data?" — "Test data, start fresh": nothing is migrated.
3. "Which address should the customer portal live on?" — "account.imperiumvaultguard.com".
4. "Is the old prototype's payment screen ... still reachable anywhere live?" — "Already taken down": nothing live collects card details, and the stored card fields were purged.

## Survey Facts Behind The Plan (Agent Findings, 2026-12-16)

- Backend: customer auth exists (`signupWithEmail`, `loginWithEmail` with an emailed code, `completeLoginWithToken`, `refreshSession`, password reset, `logout`, `me`, `updateUser`). No operation is scoped to a signed-in customer of an organization: KYC, appointments, storage requests and deliveries are staff-only. Cart, orders, payments, vaults, assets, custody, agreements, billing, withdrawals, notifications, support and MFA are not built.
- "Add as customer" creates a User with no password; a later `signupWithEmail` with that email returns 409, and password reset is the working path to a usable account. Self sign-up creates no Customer.
- Prototype: React 18, Mantine 7, Supabase from the browser, no tests; its data access is not reused.
