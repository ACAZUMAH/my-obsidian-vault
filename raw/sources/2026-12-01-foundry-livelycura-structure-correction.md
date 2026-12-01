# Foundry LivelyCura Structure Correction

- Date: 2026-12-01
- Source: Direct user correction in Claude Code, after Foundry Phase 1 slice 2 (customer authentication)
- Project root: `/Users/acazumah/Documents/Foundry/Foundry-Backend`

## User Correction

> you are doing it wrong, and the folder and file naming is wrong, we supposed to fucking have users and crm for the vault guard customer, can't you fucking see what we did in livelycura, wtf it emails, is fucking notifications with the emails folder inside there, the auth follow is entirely wrong. we fucking building a general backend for multi tenant why are making it look like it's for imperium vault

## What Was Corrected

- The agent had created a new `customers` domain (`src/services/customers`, `src/models/customers`, `CustomerProfile`) and an `auth` GraphQL domain named around customers. LivelyCura places the account in the `users` domain and the tenant's customer record in `crm/customers`.
- The agent had created `src/services/email`. LivelyCura keeps email under `src/services/notifications/emails` (with `templates` inside).
- The agent's auth flow (register, verify by code, sign in, refresh, reset) did not follow LivelyCura's auth services and operations.
- The agent had put tenant-specific names into the general platform: a migration seeding the Imperium organization and `IMPERIUM_*` client keys, and Imperium wording in `AGENTS.md`.

## Evidence Boundary

Establishes the user's rule that Foundry mirrors LivelyCura's domain layout, file naming and auth flow, and that platform code stays tenant-neutral. The concrete target structure is recorded in the project page after it was verified against the LivelyCura source.

## Follow-Up Answers (same session, after the agent mapped LivelyCura)

- Sign-in: "LivelyCura flow + password (Recommended)": loginWithEmail(email, password) checks the password and emails a code; completeLoginWithToken(email, token) returns Authenticated.
- Sessions: "Keep revocable (Recommended)": 15-minute token plus rotating refresh token inside LivelyCura's Authenticated shape, with refreshSession and logout.
- CRM customer: "First business action (LivelyCura)": signup creates only the global user; upsertCustomer runs on the first business action at an organization.
- Tenant apps, in the user's words:

> I didn't mean copy everything from livelycura damn, we have the main backend that multi tenant, we have the marketing site for imperium, the customer portal for imperium and the admin portal which will be multi tenant to for the imperium guard to use it to manage their customers for the portal and the marketing site

