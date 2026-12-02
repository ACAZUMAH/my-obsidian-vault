---
type: project
status: active
created: 2026-12-01
updated: 2026-12-01
tags: [project, foundry, backend, graphql, node]
sources:
  - ../sources/foundry-backend-bootstrap-directive.md
  - ../sources/imperium-vault-guard-platform-brief.md
  - ../sources/foundry-livelycura-structure-correction.md
  - ../sources/foundry-admin-and-tenants-portal-directive.md
confidence: medium
---

# Foundry Backend

## Summary

General multi-tenant TypeScript backend that mirrors the LivelyCura backend's structure, naming and flows without copying every LivelyCura feature. Organizations are tenants. Platform code never names a tenant; [[imperium-vault-guard|Imperium Vault Guard]] is the first organization that uses it.

## Purpose

One API and domain runtime for many organizations. Each organization registers its own customer-facing apps (website, customer portal). Two built-in apps serve the platform:

- Foundry admin (`ADMIN_PORTAL`, `Foundry-admin-portal`) is the platform owner's console for users, organizations, platform roles and permissions.
- The tenants portal (`TENANTS_PORTAL`, `Foundry-tenants-portal`) is the one management system every organization's staff share.

App pages: [[foundry-admin-portal|Foundry Admin Portal]] and [[foundry-tenants-portal|Foundry Tenants Portal]].

Source: user directive, 2026-12-01, in [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]].

## Stack

- Node `>=26.12.1 <27`, Yarn 1, TypeScript 6 (TypeScript 7 lacks the compiler API that `ts-node` and codegen use).
- Express 5, Apollo Server 5 via `@as-integrations/express5` (Apollo Server 4 is end-of-life), GraphQL 16 (Shield and graphql-middleware do not support 17), graphql-ws on `/graphql` (subscriptions only).
- MongoDB/Mongoose 8, GraphQL Shield, graphql-rate-limit, zod, Winston, Resend, `@node-rs/argon2`, JWT (HS256 pinned).
- Vitest 4 unit and integration suites; integration uses an in-memory MongoDB replica set and creates its own test organizations.
- GraphQL Codegen CLI 5.0.5 with typescript 4.1.5 and typescript-resolvers 4.4.4 (pinned, see Decisions).

## Architecture

`src/main.ts` loads dotenv, validates the environment with `loadEnv()`, starts the app, and on SIGINT/SIGTERM logs and exits as LivelyCura does. `src/app.ts` connects MongoDB before anything listens, then mounts `logResponseTime`, `verifyToken` and `verifyClient`, REST routes, GraphQL over HTTP and WebSocket, the 404 handler and the error handler. Request context carries `user` (loaded by `loadSignedInUser`), `sessionId`, `clientApp` and, for an organization's app, `organization`.

## Folder Ownership

Mirrors [[livelycura-backend|LivelyCura Backend]]:

- `src/graphql/<domain>/{index,typeDefs,resolvers}.ts` exporting `<domain>TypeDefs`/`<domain>Resolvers`; root types only in `general/typeDefs.ts`, domains use `extend type`.
- `src/services/<domain>` one action per file with an `index.ts` barrel; `src/models/<domain>/index.ts` holds the main model.
- `src/common/interfaces/<domain>/` folders with an `index.ts`, all re-exported by `src/common/interfaces/index.ts`; generated types through `src/common/interfaces/graphql`.
- Shield in `src/graphql/shield/{general,auth,users,health,hrm,organizations,permission}`; shared rules `isAuthenticated`, `platformAdminOnly`, `hasClientApp`, `rateLimitRule`, `accountRateLimitRule`; permission rules `requirePlatformPermission` and `requirePermission` in `shield/permission`.
- Domains now: `users`, `auth`, `crm/customers`, `notifications/emails` (with `templates`), `clientApps`, `organizations`, `hrm/roles`, `hrm/employees`, `hrm/assignments`, `health`. Request-scoped dataloaders in `src/dataloaders/{organizations,hrm}`. Repository rules live in its `AGENTS.md`.

## Commands

- `yarn dev` (runs `yarn migrate:dev` first), `yarn build`, `yarn start` (runs `yarn migrate` first), `yarn generate`, `yarn typecheck`, `yarn lint`, `yarn format:check`, `yarn test:unit`, `yarn test:integration`.

## Runtime/Deployment

Local development against the user's hosted cluster (`foundry` database). No Dockerfile, CI or deployment target yet.

## Durable Conventions

- Mirror LivelyCura's domain layout, file naming and flows, not every feature; never invent a parallel domain (`customers`, `email`) where LivelyCura has one (`users` + `crm/customers`, `notifications/emails`). Platform code, constants, migrations, docs and tests never name a tenant; tests create their own organizations. Source: [[../sources/foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]].
- Users: one global `User` per email (Argon2id `passwordHash`, `emailVerifiedAt`, names, `disabled`); `getUserByEmail`, `getUserById`, `getUserPasswordHash`, atomic `upsertUser` keyed on email that never overwrites email, password or existing names; `me`. Phone numbers are not on users (shared phones are normal); they live on CRM customers.
- Auth (LivelyCura names, user choices on password and sessions): `signupWithEmail` (customer apps only) and `loginWithEmail(email, password)` email a code from `createAuthToken`; `completeLoginWithToken(email, token)` consumes it with `consumeAuthToken`, verifies the email and returns `Authenticated { user, token, refreshToken, tokenExpiresAt }`; `refreshSession` rotates the refresh token (reuse revokes the session; it works only in the app that opened it); `logout`; `requestPasswordReset` then `completePasswordResetWithToken` (ends every session). Access tokens last 15 minutes and carry `{ id, sessionId }`. Codes: 6 digits, HMAC-hashed, one per user and purpose, 15 minutes, 5 guesses counted atomically before comparison. In `NODE_ENV=development` only, `LoginResponse.code` returns the code; `NODE_ENV` is required with no default so this can never switch on by accident. Codes are delivered after the response; a failed delivery is logged by `reportAuthDeliveryError`. Source: [[../sources/foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]].
- CRM: `upsertCustomer` creates an organization's customer (and links or creates the user for its email) on the first business action at that organization, never at signup (LivelyCura lazy pattern). A customer created by staff has no password; signup says so and password reset sets one.
- CORS (as LivelyCura, user instruction 2026-12-01): no Origin passes; development and staging accept every origin; production accepts a built-in app's `domain` or an active registered app's `webBaseUrl`. Allowed origins never go in env. Source: [[../sources/foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]].
- Apps: organizations register `WEBSITE` and `CUSTOMER_PORTAL` apps (with `webBaseUrl`) in `clientapps`. The built-in `ADMIN_PORTAL` and `TENANTS_PORTAL` are code constants found by `getApp`. `resolveClientAppRequestContext` resolves an organization's key together with its organization in one aggregation, and ignores retired kinds.
- Login access per app (`validateUserLoginAccess`, mirroring LivelyCura's app classification):
  - Customer apps need an enabled user.
  - Foundry admin needs an active platform role.
  - The tenants portal needs an active employee with an active organization role at an `ACTIVE` organization (`getUserPortalAccess`).
  - Disabled users are refused at login and at every access-token check.
- Separation (user choice "Keep separate", 2026-12-01):
  - Platform roles work only in Foundry admin. They never grant anything inside an organization and never open the tenants portal.
  - Organization roles never grant platform permissions.
  - Permissions resolve only through `getUserPermissions` and `hasPermission`.
- HRM, from LivelyCura's model:
  - Roles carry `scope` (`PLATFORM` or `ORGANIZATION`), `permissions`, `isSystem` and `disabled`.
  - Role names are unique per organization, case-insensitively (collation `en`, strength 2). Platform roles share `organizationId: null`.
  - An employee links a user to an organization. An assignment gives an employee organization roles.
  - The system roles are locked: `Platform Super Admin` and each organization's `Owner`. Only they may hold `*`.
- Permission catalog: a code-owned tree in `services/hrm/roles/permissions/permissionTree`.
  - Platform keys: `staffAccess.manage`, `organizations.read/create/update`, `roles.read/create/update`.
  - Workforce keys: `organization.read`.
  - Shield refuses unregistered keys at startup.
  - `requirePlatformPermission` reads only active platform roles; its rule objects are memoized by key because Shield rejects duplicate rule names.
  - `requirePermission` resolves the organization from the targeted record or from `organizationId` in the arguments. No organization means no access.
- Organizations and users admin:
  - `createOrganization` creates, in one transaction, the organization, its `Owner` role, the owner's user, the owner's employee record and a locked assignment. Slug, country and currency are fixed at creation.
  - A non-`ACTIVE` organization grants its staff nothing.
  - `createUser` and `updateUser` manage platform roles. Every platform-role change runs `assertStaffAccessManagerRemains` in the same transaction, so the last active holder of `staffAccess.manage` cannot be removed.
- Bootstrap:
  - Migration `2026-12-01-create-platform-super-admin-role-v1` creates the role indexes, then upserts `Platform Super Admin` with the role-name collation.
  - `scripts/grantPlatformSuperAdmin.ts` (`yarn grant:platform-admin:dev --email … --first-name … --last-name …`) grants the role. It is a one-off script, not a migration (user choice). It takes no password and does not log the email.
  - The user then sets a password through password reset in Foundry admin.
- Notifications: `sendEmail` (Resend) and `getEmailFrom` (organization or platform name with `EMAIL_FROM_ADDRESS`) in `notifications/emails`; plain TypeScript templates in `notifications/emails/templates` (no React).
- Rate limits: each credential step is limited per IP and email, per IP overall and per email across IPs; the `EmailAddress` scalar trims and lower-cases first so letter-case variants share a limit. Limits are in memory per process.
- WebSocket accepts subscriptions only, with the HTTP depth limit, introspection rule, `formatError` and proxy-aware IP. Shield checks subscriptions only when events resolve, so every subscription guards its own `subscribe`.
- `formatError` never logs input-validation messages (they quote passwords); user-facing 5xx errors need `expose: true`.
- Codegen reads the resolver-free `src/graphql/typeDefs.ts`. Shield is deny-by-default on root operations. Migrations live in `scripts/migrations`, are tenant-neutral, registered with versioned ids, and run before the server. Shutdown logs and exits. Environment contract is Foundry's own `.env.default` (`NODE_ENV`, `PORT`, `MONGO_URL`, `JWT_SECRET_KEY`, `RESEND_API_KEY`, `EMAIL_FROM_ADDRESS`), validated in `src/common/config/env.ts`.

## Constraints

- No client-app creation API, staff invitation emails, employee management beyond each organization's owner, or business domains yet. Production domains for the two built-in apps are unset, so production CORS refuses them. Access tokens are not checked against the session store per request, so a revoked session's token works until it expires (at most 15 minutes).
- `MONGO_URL` must be a replica set for transactions; `docker-compose.db.yml` is standalone.
- The development database still holds the retired seed's records (the Imperium organization, its website and portal apps, a retired admin-portal app record that no longer resolves, and the old migration marker); they are data, not code.

## Decisions And Rationale

- Built from the bootstrap manual and the live LivelyCura backend, using current majors only where the reference's are end-of-life and reference majors where the next major breaks family code or tooling.
- Codegen pinned to CLI 5.0.5 because CLI 8 bypassed path aliases on Node 26 and reported a false success. See [[../sources/foundry-backend-bootstrap-directive|Foundry Backend Bootstrap Directive]].
- Deny-by-default Shield chosen because a new project has no compatibility constraint, per the bootstrap manual.
- The first customer-auth design (a `customers` domain, `CustomerProfile` at signup, tokens bound to an organization) was replaced the same day after the user's correction.

## Verification Expectations

Verified 2026-12-01 (LivelyCura restructure): a read-only workflow mapped LivelyCura with file-level evidence (59 of 72 plan claims verified, the rest corrected); an adversarial review confirmed 22 findings and refuted 8, all fixed. 39 unit and 66 integration tests pass (after the CORS change), including concurrent code guessing, letter-case and cross-IP rate limits, disabled users, password-less CRM accounts, WebSocket token handling, phone sharing and the index-drop migration. Five security tests were mutation-checked (each mutant compiled and failed its test). Live: signup, code completion, `me`, wrong password, refresh rotation, reuse revocation, admin-portal refusal and logout against the development server; delivery failures logged without codes or addresses.

Verified 2026-12-01 (Foundry admin and tenants portal backend):

- Codegen, type check, lint, format and build pass. 45 unit and 80 integration tests pass. The 14 new integration tests cover:
  - bootstrap idempotence;
  - admin login;
  - role creation and system-role locks;
  - limited admins;
  - the last-manager guard;
  - organization creation with owner, and duplicate slugs;
  - owner login to the tenants portal;
  - separation in both directions;
  - org-scoped reads;
  - suspension;
  - disabled tokens.
- Four mutants each compiled and failed their tests: separation, suspension, last-manager guard and the platform rule.
- Live on the dev server:
  - the bootstrap migration applied;
  - every new operation refuses anonymous callers;
  - both portals return the generic login error for unknown users;
  - unknown clients get 401.

Verified 2026-12-01 (foundation): codegen, type check, lint, build, startup, health, Shield, graphql-ws, fail-fast startup and signal exit.

## Evidence

- [[../sources/foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]], [[../sources/foundry-backend-bootstrap-directive|Foundry Backend Bootstrap Directive]], [[../sources/imperium-vault-guard-platform-brief|Imperium Vault Guard Platform Brief]] and the repository at `/Users/acazumah/Documents/Foundry/Foundry-Backend` (no commits yet).

## Contradictions

- None recorded.

## Confidence

High for the verified foundation, auth and platform/tenant access model; medium overall because business domains are not built.

## Open Questions

- Staff management inside the tenants portal (inviting employees, organization roles beyond `Owner`) and client-app registration from Foundry admin.
- Whether to add a per-request session check for sensitive operations, or keep the 15-minute access-token window.
