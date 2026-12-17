---
type: project
status: active
created: 2026-12-01
updated: 2026-12-17
tags: [project, foundry, backend, graphql, node]
sources:
  - ../sources/foundry-backend-bootstrap-directive.md
  - ../sources/imperium-vault-guard-platform-brief.md
  - ../sources/foundry-livelycura-structure-correction.md
  - ../sources/foundry-admin-and-tenants-portal-directive.md
  - ../sources/foundry-portal-runtime-reference-correction.md
  - ../sources/foundry-hosting-storage-company-info.md
confidence: medium
---

# Foundry Backend

## Summary

General multi-tenant TypeScript backend that follows the LivelyCura backend's method (domain layout and flows) without copying its files, names, comments or features. Organizations are tenants. Platform code never names a tenant; [[imperium-vault-guard|Imperium Vault Guard]] is the first organization that uses it.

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

`src/main.ts` loads dotenv, validates the environment with `loadEnv()`, starts the app, and on SIGINT/SIGTERM logs and exits as LivelyCura does. `src/app.ts` connects MongoDB before anything listens, then mounts `logResponseTime`, `verifyToken` and `verifyClient`, REST routes, GraphQL over HTTP and WebSocket, the 404 handler and the error handler. `createExpressApp` answers `GET /` with `Hello world!`, as LivelyCura does (user correction 2026-12-12). Request context carries `user` (loaded by `loadSignedInUser`), `sessionId`, `clientApp` and, for an organization's app, `organization`.

## Folder Ownership

Follows the method of [[livelycura-backend|LivelyCura Backend]]:

- `src/graphql/<domain>/{index,typeDefs,resolvers}.ts` exporting `<domain>TypeDefs`/`<domain>Resolvers`; root types only in `general/typeDefs.ts`, domains use `extend type`.
- `src/services/<domain>` one action per file with an `index.ts` barrel; `src/models/<domain>/index.ts` holds the main model.
- `src/common/interfaces/<domain>/` folders with an `index.ts`, all re-exported by `src/common/interfaces/index.ts`; generated types through `src/common/interfaces/graphql`.
- Shield in `src/graphql/shield/{general,auth,users,health,hrm,organizations,permission}`; shared rules `isAuthenticated`, `platformAdminOnly`, `hasClientApp`, `rateLimitRule`, `accountRateLimitRule`; permission rules `requirePlatformPermission` and `requirePermission` in `shield/permission`.
- Domains now: `users`, `auth`, `crm/customers`, `notifications/emails` (with `templates`), `clientApps`, `organizations`, `hrm/roles`, `hrm/employees`, `hrm/assignments`, `health`. Request-scoped dataloaders in `src/dataloaders/{organizations,hrm}`. Repository rules live in its `AGENTS.md`.

## Commands

- `yarn dev` (runs `yarn migrate:dev` first), `yarn build`, `yarn start` (runs `yarn migrate` first), `yarn generate`, `yarn typecheck`, `yarn lint`, `yarn format:check`, `yarn test:unit`, `yarn test:integration`.
- Platform admin grants: no committed command. `yarn grant:platform-admin` and `yarn grant:platform-admin:dev` were removed with their script (user decision 2026-12-13; committed as `374691a` on `chore/remove-grant-script` and pushed the same day, not merged at capture; see Durable Conventions, Bootstrap). The only grant path is the local, gitignored production administrator script, run by hand with `yarn ts-node -r tsconfig-paths/register scripts/admin_production/createAdministrator.ts` (see Runtime/Deployment).

## Runtime/Deployment

Local development against the user's hosted cluster (`foundry` database). No Dockerfile.

Stale local server (seen 2026-12-16): `yarn dev` (nodemon, port 8080) left a `ts-node` child orphaned (parent PID 1) that kept serving 8080 with the code from when it started, while nodemon had no child and later edits never reloaded. The tenants portal then showed GraphQL validation errors for operations the current code has ("Unknown type \"CustomersFilters\" ... Cannot query field \"getCustomers\""). Check: introspect `localhost:8080/graphql` for the operation and `ps -o ppid -p <pid>` the listener; fix: stop the orphan, then `rs` in nodemon's terminal (or save a watched file). Why the restart orphaned it was not established (inference: nodemon's `exec` chain `yarn migrate:dev && ts-node ...` runs under a shell).

CI/CD (GitHub Actions, `.github/`, merged by the user into `develop` and `main` on 2026-12-12 through PRs #1 and #2): a reusable workflow runs `Install`, `Lint and Format`, `Build` (typecheck and build), `Unit Tests` and `Integration Tests` (in-memory MongoDB 8.2.6, cached) as separate jobs, gated by one `CI` job; `staging.yml` (push to `develop`) and `production.yml` (push to `main`) run CI, check that the commit is still the branch head, then `doctl apps create-deployment <app> --wait` on DigitalOcean App Platform (repository secrets `DIGITALOCEAN_ACCESS_TOKEN`, `DIGITALOCEAN_STAGING_BACKEND_ID`, `DIGITALOCEAN_PRODUCTION_BACKEND_ID`). App Platform builds with its Node.js buildpack (Build command left empty) and runs `yarn start` (migrations, then the server); `GET /` answers `Hello world!` and `/health` is the health route. The first deploy (2026-12-12) built and then failed with `DeployContainerExitNonZero`; the user found the cause, which is not recorded here. Setup steps live in the repository's `.github/CI.md`.

Hosting (live, user 2026-12-12): staging `https://api-staging-foundary-pr4w9.ondigitalocean.app`, production `https://api-production-foundry-g6uh8.ondigitalocean.app` (the `foundary` spelling is the real hostname). Checked 2026-12-12: both answer `GET /` with 200 `Hello world!`, and the staging and production portals on Netlify call the matching API's `/graphql`. Source: [[../sources/foundry-hosting-storage-company-info|Foundry Hosting, Storage And Imperium Company Details]].

Production bootstrap of the first platform admin (user rule 2026-12-13): a local, gitignored `scripts/admin_production/` that follows the user's Bora Capital backend pattern (see [[bora-capital-backend|Bora Capital Backend]] and [[../sources/bora-local-only-scripts|Bora Local-Only Scripts]]): `createAdministrator.ts`, `README.md`, `constants/index.ts` (the administrator's details), `helpers/index.ts` (`requiredEnvironmentValue`, `assertNotLocalDatabase`) and `interfaces/index.ts`, run by hand with `yarn ts-node -r tsconfig-paths/register scripts/admin_production/createAdministrator.ts`. It reads `PROD_MONGO_URL` straight from `process.env` (the developer's local `.env`; deliberately not in `env.ts` or `.env.default`, and no package.json entry), refuses a missing value or one equal to `MONGO_URL`, and connects with `mongoose.connect`. It creates the account or promotes it to `Platform Super Admin`, sets the password from `constants` only when the account has none (checked against the password rules before any write), keeps an existing password, refuses a disabled account and changes nothing on any validation failure. Sign-in still emails a code, so production email must work. Nothing that grants access, in any environment, is committed (user rule 2026-12-13, see Durable Conventions, Bootstrap); the only tracked change is the `.gitignore` line `scripts/admin_production`. The earlier container route (`node dist/scripts/grantPlatformSuperAdmin.js`, package script `grant:platform-admin`, from the DigitalOcean App Platform console, then "Set or reset password" in Foundry admin) is removed with the script (user decision 2026-12-13; see Durable Conventions, Bootstrap). Source: [[../sources/foundry-hosting-storage-company-info|Foundry Hosting, Storage And Imperium Company Details]].

File storage (user decision 2026-12-12): one DigitalOcean Spaces bucket, `imperium-storage`, serves staging and production to save resources; the backend will own uploads. Marketing-site images are identical in both environments and stored once. Variable names the user listed, none yet in `env.ts` or `.env.default`: `SPACES_BUCKET_NAME`, `SPACES_REGION`, `SPACES_ENDPOINT`, `SPACES_ACCESS_KEY_ID`, `SPACES_SECRET_ACCESS_KEY`, `UPLOAD_BASE_URL`.

## Durable Conventions

- Follow LivelyCura's domain layout and flows as method only (user correction 2026-12-04: its file names and wrappers are not copied); never invent a parallel domain (`customers`, `email`) where LivelyCura has one (`users` + `crm/customers`, `notifications/emails`). Platform code, constants, migrations, docs and tests never name a tenant; tests create their own organizations. Source: [[../sources/foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]].
- Service files (user correction 2026-12-04): a service gets its own file only when it has its own job and real callers; a step of one flow with one caller stays inside that flow's file, and pass-through wrappers are not written. Generic helpers (password hashing, JWT, codes, token hashing) live in `src/common/helpers/index.ts`, where the user is moving them. Add no defensive code nobody asked for: `verifyPasswordAgainstDummy` (timing equalisation for unknown emails) was removed by the user, since signup already says when an account exists. Source: [[../sources/foundry-portal-runtime-reference-correction|Foundry Portal Runtime Reference Correction]].
- Users: one global `User` per email (Argon2id `passwordHash`, `emailVerifiedAt`, names, `disabled`); `getUserByEmail`, `getUserById`, `getUserPasswordHash`, atomic `upsertUser` keyed on email that never overwrites email, password or existing names; `me`. Phone numbers are not on users (shared phones are normal); they live on CRM customers.
- Auth (user choices on password and sessions): `signupWithEmail` (customer apps only) and `loginWithEmail(email, password)` email a code from `createAuthToken`; `completeLoginWithToken(email, token)` consumes it with `consumeAuthToken`, verifies the email and returns `Authenticated { user, token, refreshToken, tokenExpiresAt }`; `refreshSession` rotates the refresh token (it works only in the app that opened it; reuse rules below); `logout`; `requestPasswordReset` then `completePasswordResetWithToken` (ends every session). Access tokens last 15 minutes and carry `{ id, sessionId }`. Codes: 6 digits, HMAC-hashed, one per user and purpose, 15 minutes, 5 guesses counted atomically before comparison. In `NODE_ENV=development` only, `LoginResponse.code` returns the code; `NODE_ENV` is required with no default so this can never switch on by accident. Codes are delivered after the response; each flow logs its own failed delivery (user id only), never thrown. `logout` refuses a request without a session (401). Since the 2026-12-04 cleanup the folder holds one file per service with its own job (16 files, no helpers subfolder): login, signup, code completion (which opens the session), refresh (which holds the private rotation), logout, reset request and completion (which ends every session), code create and consume, code email, per-app access (`validateUserLoginAccess`), tenants-portal organizations (`getUserPortalAccess`, returns organization ids), `loadSignedInUser` (calls hrm's `findActivePlatformRolesByIds` directly), `authenticateAccessToken`, `isPlatformAdmin`. Sessions keep no IP, user agent or last-used time. Source: [[../sources/foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]].
- Refresh rotation (user decision 2026-12-04): each refresh derives the next refresh token as an HMAC under `JWT_SECRET_KEY` of the presented token and a fresh random salt stored on the session (`refreshSalt`, replaced on every refresh); `rotatedAt` records when. A just-retired token sent again from the same app within `REFRESH_TOKEN_REUSE_GRACE_SECONDS` (30 s), before its replacement has been used, gets that same replacement and a freshly signed access token, with nothing rotated or revoked; later or from another app, reuse revokes the session; tokens two or more refreshes old are refused. A real refresh always returns a new pair. The database keeps only hashes; a changed key makes the recomputed replacement mismatch, which revokes and logs a key-or-build change rather than a leak. Lookups by `previousRefreshTokenHash` use a plain index; the earlier partial index (`$type: "string"`) was never chosen for equality lookups, and migration `2026-12-04-drop-sessions-partial-previous-refresh-token-index-v1` drops it. This lets two tabs, or a browser whose answer was lost, refresh with the same token without logging the user out, so the portals need no cross-tab lock. Source: [[../sources/foundry-portal-runtime-reference-correction|Foundry Portal Runtime Reference Correction]].
- CRM: `upsertCustomer` creates an organization's customer (and links or creates the user for its email) on the first business action at that organization, never at signup (LivelyCura lazy pattern). A customer created by staff has no password; signup says so and password reset sets one.
- CORS (as LivelyCura, user instruction 2026-12-01): no Origin passes; development and staging accept every origin; production accepts a built-in app's `domain` or an active registered app's `webBaseUrl`. Allowed origins never go in env. Source: [[../sources/foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]].
- Apps: organizations register `WEBSITE` and `CUSTOMER_PORTAL` apps (with `webBaseUrl`) in `clientapps`. The built-in `ADMIN_PORTAL` and `TENANTS_PORTAL` are code constants found by `getApp`. `resolveClientAppRequestContext` resolves an organization's key together with its organization in one aggregation, and ignores retired kinds.
- Customer realm (P0 of the customer portal rebuild, built and verified 2026-12-17 on `feat/customer-realm` from `develop` `67696c4`, uncommitted at capture): access tokens also carry `clientAppKey`, checked against the request's `client` header over HTTP and WebSocket (`verifyClient` now runs before `verifyToken`), so a token works only in the app whose session issued it; a token without the claim is refused once and the portals refresh silently on that 401. Shield's `isCustomerPortalUser` admits a signed-in user calling from an organization's `CUSTOMER_PORTAL` app (no client 401; the website and platform apps 403 with `CUSTOMER_PORTAL_REQUIRED_MESSAGE`; signed out 401). `getMyCustomerProfile` returns the customer-safe `CustomerProfile` (reference, names, email, phone, date of birth, address, KYC status; never notes, status or ids) through `getCurrentCustomer({ organizationId, userId })`, which finds only an active, not deleted record, so an archived customer gets null until restored. `ensureCurrentCustomer` waits for its first caller in P1. Verified: unit 141/141, integration 403/403, build. See [[imperium-customer-portal|Imperium Customer Portal]].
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
  - Organizations are created only in Foundry admin: `createOrganization` (Shield `requirePlatformPermission("organizations.create")`) is a platform operation, and the tenants portal never creates them.
  - `createOrganization` creates, in one transaction, the organization, its `Owner` role, the owner's user, the owner's employee record and a locked assignment. Slug, country and currency are fixed at creation.
  - A non-`ACTIVE` organization grants its staff nothing.
  - `createUser` and `updateUser` manage platform roles. Every platform-role change runs `assertStaffAccessManagerRemains` in the same transaction, so the last active holder of `staffAccess.manage` cannot be removed.
- Bootstrap:
  - Migration `2026-12-01-create-platform-super-admin-role-v1` creates the role indexes, then upserts `Platform Super Admin` with the role-name collation.
  - The migration never grants the role to anyone (its comment says so since 2026-12-13). `findOrCreatePlatformSuperAdminRole` in `services/hrm/roles` stays, used by the migration and integration tests.
  - No committed code grants access (user decision 2026-12-13, "Yes, remove it"): the one-off `scripts/grantPlatformSuperAdmin.ts` (the 2026-12-01 user choice; `MONGO_URL` only, no password, then password reset in Foundry admin), its yarn commands `grant:platform-admin` and `grant:platform-admin:dev`, its repository `AGENTS.md` line and the migration comment that named it are removed. Reason as relayed: nothing about granting access is ever committed, and production admin setup is only the local `scripts/admin_production/`. Committed 2026-12-13 as `374691a` on its own branch `chore/remove-grant-script` from `origin/develop`, apart from slice 2, and pushed (not merged at capture); the script stays in history (`8bbe125`, on `origin/main` and `origin/develop`) until that branch is merged. Evidence: [removal decision](../../raw/sources/2026-12-13-foundry-grant-script-removal-decision.md).
  - Production-targeted paths (user corrections 2026-12-13): when the user asks for something in production and keeps per-environment variables, build a path that writes to production (`PROD_MONGO_URL`), never hand back a generic tool that writes to `MONGO_URL` (development and staging). The mechanism is the Bora-style local, gitignored `scripts/admin_production/` described in Runtime/Deployment, never a committed command: no script or command that grants access, in any environment, is committed (user's words: "nothing about the granting the access should commit"; [raw evidence](../../raw/sources/2026-12-13-never-commit-access-grant-scripts-rule.md)), and `PROD_MONGO_URL` stays out of `env.ts` and `.env.default`. A committed `yarn grant:platform-admin:production` (`--production --set-password`, `connectToDb` taking a URL) was rejected and reverted before any commit. Source: [[../sources/foundry-hosting-storage-company-info|Foundry Hosting, Storage And Imperium Company Details]].
- Notifications: `sendEmail` (Resend) and `getEmailFrom` (organization or platform name with the fixed sender `no-reply@imperiumvaultguard.com`, whatever the brand; user decision 2026-12-12, no environment variable) in `notifications/emails`; plain TypeScript templates in `notifications/emails/templates` (no React).
- Rate limits: each credential step is limited per IP across every email (50 per 15 minutes) and per email across every IP (20 per 15 minutes); a reset request per IP (30 an hour) and per email (5 an hour). The per-IP-and-email limit was dropped on 2026-12-04 as redundant with the per-email one. Per-email limits stay because passwords can be guessed from many addresses; the `EmailAddress` scalar trims and lower-cases first so letter-case variants share a limit. Limits are in memory per process.
- Once-per-window throttles (lesson, enquiries build 2026-12-15): a check made only before the insert races, so in a measured burst 18 of 20 enquiries each sent an alert. `createWebsiteEnquiry` checks again after the insert and before the answer, so only the earliest alert in the window sends; a strictly exact limit would need a per-organization alert record. A concurrency test must call the service directly with `Promise.all`: over HTTP the in-memory database answers too fast for requests to overlap, so the HTTP version passed even before the fix.
- Rate-limit tests with GraphQL aliases on a non-null field (lesson, 2026-12-15): a refused alias of `createWebsiteEnquiry: Boolean!` nulls the whole `data` object, so assert the one `TOO_MANY_REQUESTS` error at its path and the stored count, never ten `true` values.
- WebSocket accepts subscriptions only, with the HTTP depth limit, introspection rule, `formatError` and proxy-aware IP. Shield checks subscriptions only when events resolve, so every subscription guards its own `subscribe`.
- `formatError` never logs input-validation messages (they quote passwords); user-facing 5xx errors need `expose: true`.
- Codegen reads the resolver-free `src/graphql/typeDefs.ts`. Shield is deny-by-default on root operations. Migrations live in `scripts/migrations`, are tenant-neutral, registered with versioned ids, and run before the server. Shutdown logs and exits. Environment contract is Foundry's own `.env.default` (`NODE_ENV`, `PORT`, `MONGO_URL`, `JWT_SECRET_KEY`, `RESEND_API_KEY`; `EMAIL_FROM_ADDRESS` was removed on 2026-12-12, commit `93e789d`, once the sender became fixed), validated in `src/common/config/env.ts`.
- Customer portal access (2026-12-17, on `feat/customer-realm`, uncommitted): `Customer.portalAccess { status invitedAt }` with `NO_EMAIL`, `NOT_INVITED`, `INVITED`, `ACTIVE`; `inviteCustomerToPortal` (`customers.update`) emails a link to the portal's `/set-password`, refused 409 for an archived customer, a password already set or no customer portal, 400 without an email, and rate-limited to 3 an hour per customer. `createDelivery` takes an optional `customerId`, and `getMyDeliveries` lists only deliveries carrying the signed-in customer's id. The customer realm creates the customer's record on the first request, document or saved change (`ensureCurrentCustomer`); KYC needs no separate start.

## Constraints

- `getPublicOrganizationProfile` (slice 3, committed as `b0b3d54` on `feat/public-organization-profile`, stacked on `feat/client-apps`, and pushed 2026-12-13; not merged at capture): an organization's own website or customer portal reads its name, time zone and business profile with no sign-in; no `client` header is a 401 and a platform app a 403 (rule `hasOrganizationApp`). It returns `ctx.organization`, so it costs no query beyond `verifyClient`.
- Client-app registration (`getClientApps`, `createClientApp`, `updateClientApp`) is committed as `1f82c61` on `feat/client-apps` and pushed 2026-12-13, not merged at capture. No staff invitation emails, employee management beyond each organization's owner, or business domains yet. Production domains for the two built-in apps are unset, so production CORS refuses them. Live evidence (2026-12-12): a CORS preflight to the production API from either production portal origin returns 400 with no `Access-Control-Allow-Origin`, while staging (every origin accepted) returns 204 with it. The fix (`6544067`, `fix/portal-cors-domains`) was merged to `develop` and `main` by 2026-12-13; production CORS was not rechecked after deploy. Access tokens are not checked against the session store per request, so a revoked session's token works until it expires (at most 15 minutes).
- Slice 4a media library (built and verified 2026-12-14 on `feat/media-library`, committed 2026-12-15 as `5b45f45`, not pushed at capture): the `uploads` domain (`getMedia`, `uploadMedia`, `updateMedia`, `deleteMedia`; `media.read`, `media.upload`, `media.update`, `media.delete`) and `services/storage` on DigitalOcean Spaces through `@aws-sdk/client-s3`. An image arrives as base64 in the mutation (5 MiB, JPEG, PNG or WebP detected from the bytes by `image-size`), is stored `public-read` and immutable under `organizations/<orgId>/media/<uuid>.<ext>`, and its URL is `UPLOAD_BASE_URL` plus the key. A missing `SPACES_*` or `UPLOAD_BASE_URL` setting is a 503 checked before anything is stored. Verified with unit, integration and API end-to-end runs against a fake path-style S3.
- Product categories (collections slice, built and verified 2026-12-14 on `feat/media-library` on top of slice 4a, committed 2026-12-15 as `281cf76`, not pushed at capture): the `catalog` domain (`getProductCategories`, `createProductCategory`, `updateProductCategory`, `updateProductCategoryStatus`, `reorderProductCategories`, `deleteProductCategory`; permissions `productCategories.read`, `.create`, `.update`, `.publish`, `.reorder`, `.delete`, which the Owner's `*` covers without a migration) and the public read `getPublicProductCategories` (rule `hasOrganizationApp`, published only, in order, with `PublicImage` `{url, alt, width, height}`). A category is a draft at the last position until published; its slug is derived from the name by `toSlug` (moved from organizations to common helpers) and unique per organization, as is its name ignoring case; its photo is an image of the organization's media library, read through the uploads `mediaLoader`, never a second upload. `deleteMedia` answers 409 for an image that is a category's photo. Known limit, left for the user: the check and the delete are separate steps, so a photo chosen at the same moment it is deleted leaves the category with no photo. `objectIdField` now lower-cases ids before checking them, so reorder accepts ids in either case. 86 unit and 181 integration tests pass; the built schema matched the contract with no breaking change either way; checked end to end in the browser against the harness.
- `MONGO_URL` must be a replica set for transactions; `docker-compose.db.yml` is standalone.
- The development database still holds the retired seed's records (the Imperium organization, its website and portal apps, a retired admin-portal app record that no longer resolves, and the old migration marker); they are data, not code.

## Decisions And Rationale

- Built from the bootstrap manual and the live LivelyCura backend, using current majors only where the reference's are end-of-life and reference majors where the next major breaks family code or tooling.
- Codegen pinned to CLI 5.0.5 because CLI 8 bypassed path aliases on Node 26 and reported a false success. See [[../sources/foundry-backend-bootstrap-directive|Foundry Backend Bootstrap Directive]].
- Deny-by-default Shield chosen because a new project has no compatibility constraint, per the bootstrap manual.
- The first customer-auth design (a `customers` domain, `CustomerProfile` at signup, tokens bound to an organization) was replaced the same day after the user's correction.
- Refresh-token reuse (2026-12-04): the user chose a 30-second window in which a repeat gets the same next refresh token, over refusing without revoking (a lost answer still logs out) and over a second new pair (forks the chain; with one current token per session the last tab to write storage decides whether the session survives) or a token family (two live refresh tokens). The first build derived the next token from the presented one and the key alone; review found that anyone holding the key and one old token could compute every later token, even across a key change, so a per-refresh random salt was added.

- Spaces checksums (2026-12-14): the S3 client sets `requestChecksumCalculation` and `responseChecksumValidation` to `WHEN_REQUIRED`. Since SDK 3.729 the client sends `x-amz-checksum-crc32` and `x-amz-sdk-checksum-algorithm` on every PUT by default; DigitalOcean Spaces does not document these headers, and a Spaces project fixed failing uploads the same way (Sunday-Binakin/DelightsBoutique_Backend PR 3). A unit test fails if any `x-amz-checksum-*` header comes back.
- Media library and product categories committed 2026-12-15 on `feat/media-library` as two commits, `5b45f45` (uploads, checked alone) and `281cf76` (catalog); not pushed at capture.
- Enquiries (user, 2026-12-15, "Adopt all"): website enquiries live in `crm/enquiries` (following LivelyCura's `crm/websiteLeads`, not a new `engagement` domain), one `Enquiry` with a kind (message, service request, appointment request) and staff statuses New, In progress and Closed. `createWebsiteEnquiry` takes the organization from the calling app's `client` key (`hasOrganizationApp`) and is limited per IP and per email, refused attempts not counted; a filled honeypot field is discarded behind a normal answer; no visitor IP is stored. An enquiry never creates a customer or user record: `upsertCustomer` would block the visitor's own later signup, and an enquiry is not a first business action. After the enquiry is stored, the organization's `contactEmail` gets at most one alert every 30 minutes (keyed on a stored `alertedAt`), carrying a link and no visitor text, because every organization's sign-in codes share the one Resend account; a failed send never loses the enquiry. Enquiries are kept until staff delete them, permanently. The per-IP limit assumes one trusted proxy hop, unverified on DigitalOcean App Platform.
- Operations slices (user, 2026-12-15: “everything should have be working, appointment, requesting storage, tracking delivery, customers, kyc, and each collections should have had test products and the ask availability removed”), built contract-first (one GraphQL contract for the backend and both frontends; the served schema checked identical to it) together with the enquiries work, committed 2026-12-15 as `d9992ae` on `feat/media-library`, not pushed at capture: products in `catalog` (`products.*`; the published ones read by `getPublicProducts`; a category with products, or an image a product uses, cannot be deleted); appointments and storage requests in `crm` on a shared website intake (`services/crm/websiteIntake`: the rate-limit bucket, honeypot and 30-minute alert shared with enquiries, whose kind and appointment fields were removed); deliveries in a new `deliveries` domain with `XXXX-XXXX` tracking references and a public `trackDelivery` that needs the reference and the postcode together, answers null for no match or malformed input without saying which half failed, never returns a name, address or phone, and has its own 20-an-hour bucket; customers extended (reference, status, KYC status, address, date of birth, notes, activity) and linked from appointments and storage requests; KYC in a new `kyc` domain, documents stored private in S3 and read through 5-minute signed URLs (new dependency `@aws-sdk/s3-request-presigner`; the body limit rose to 15 MB so 10 MB documents fit as data URLs). Checked end to end on an in-memory harness: the website's forms create records, staff work them in the tenants portal, and a delivery update shows on the site's tracking page.

## Verification Expectations

Reported 2026-12-13 (grant script removal, main agent's run): 45 unit and 120 integration tests, typecheck, lint, format check and build pass. The capture agent checked only the git state (`git status`, `git grep` finds no `grantPlatformSuperAdmin` or `grant:platform-admin` in the working tree).

Verified 2026-12-04 (auth cleanup after the user's "too many files" correction): `src/services/auth` went from 26 files to 16 with no helpers subfolder; behaviour kept except the intended changes (logout without a session is a 401, unused session fields gone, the per-IP-and-email rate limit dropped). Typecheck, lint, format check, 46 unit and 94 integration tests pass, `yarn generate` leaves the schema types unchanged, and a clean build holds none of the removed files. Three independent reviews (behaviour, security, owner conventions) found no behaviour drift; their three nits were fixed. 17 mutants of the changed code (refresh window, logout, reset, role narrowing, per-app access, portal organizations, session creation, rate limits, delivery logging) are all caught; three were caught only after new tests (logout ownership, switched-off platform role, no address or code in delivery logs).

Verified 2026-12-01 (LivelyCura restructure): a read-only workflow mapped LivelyCura with file-level evidence (59 of 72 plan claims verified, the rest corrected); an adversarial review confirmed 22 findings and refuted 8, all fixed. 39 unit and 66 integration tests pass (after the CORS change), including concurrent code guessing, letter-case and cross-IP rate limits, disabled users, password-less CRM accounts, WebSocket token handling, phone sharing and the index-drop migration. Five security tests were mutation-checked (each mutant compiled and failed its test). Live: signup, code completion, `me`, wrong password, refresh rotation, reuse revocation, admin-portal refusal and logout against the development server; delivery failures logged without codes or addresses.

Verified 2026-12-04 (refresh-token reuse window): type check, lint and build pass; 46 unit and 90 integration tests pass (11 files). Integration tests cover:
  - a repeat within the window (same next token, fresh access token, the session document left unchanged, salt replaced on the next refresh) and in its last second;
  - eight simultaneous refreshes of one token (one next token, nothing revoked);
  - a fresh salt per refresh (the same token rotated twice from the same state gives two tokens);
  - repeats after 31 s, from another app, after logout and after a key change (revoked, logged as a key change);
  - a token two refreshes old;
  - the drop migration and an explain check that a previous-token lookup reads one session among 200.
- 18 mutants each failed a test, including the window's length (30 ms, 20 s, 40 s), a repeat that moves the window, a non-atomic rotation, a salt derived from the token, the app check and an unkeyed derivation. An independent review and five probe-backed verifiers confirmed the index scan, the test gaps and the reuse-detection gap below. `format:check` flags only `.impeccable/hook.cache.json`, a design-tool cache outside this work.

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

- [[../sources/foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]], [[../sources/foundry-backend-bootstrap-directive|Foundry Backend Bootstrap Directive]], [[../sources/imperium-vault-guard-platform-brief|Imperium Vault Guard Platform Brief]], [[../sources/foundry-hosting-storage-company-info|Foundry Hosting, Storage And Imperium Company Details]] and the repository at `/Users/acazumah/Documents/Foundry/Foundry-Backend` (`Foundry-Ltd` on GitHub).

## Contradictions

- Superseded 2026-12-13: an earlier capture the same day (vault commits `d2b07f5`, `438c8fd`) recorded a committed `yarn grant:platform-admin:production` command with `PROD_MONGO_URL` in `env.ts` and `.env.default`. The user rejected it and it was reverted before any commit; the local, gitignored `scripts/admin_production/` replaces it. Evidence: [raw correction](../../raw/sources/2026-12-13-foundry-production-admin-local-script-correction.md).
- Superseded later on 2026-12-13: the committed one-off `scripts/grantPlatformSuperAdmin.ts` (the 2026-12-01 choice in [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]], recorded as unchanged by the local-script correction) and the container-console route built on it are removed by user decision. Evidence: [removal decision](../../raw/sources/2026-12-13-foundry-grant-script-removal-decision.md).

## Confidence

High for the verified foundation, auth and platform/tenant access model; medium overall because business domains are not built.

## Open Questions

- Open, for the user (2026-12-14): GraphQL aliases let one request repeat `uploadMedia` many times with one 5 MiB variable, and no rate limit exists outside auth. Review flagged it as platform-wide; it was left unfixed pending the user's decision on rate limiting.
- Open, from the operations slices (2026-12-15): a product carries only `categoryId`; enquiries stored before `message` became required break `getEnquiries` on a database that has them; any KYC status may follow any other; appointment and storage status changes take no staff note; a customer with an email is linked to that email's User, created when missing, so the customer portal's signup must accept an existing account; the `VALUATION` appointment purpose has no website path; a database that ran an earlier draft may need the old full unique index on customer `reference` dropped (a partial one replaces it).
- Staff management inside the tenants portal (inviting employees, organization roles beyond `Owner`) and merging client-app registration from Foundry admin (`feat/client-apps`).
- Whether to add a per-request session check for sensitive operations, or keep the 15-minute access-token window.
- Accepted risk, user decision 2026-12-04 ("can we focus on important things"): reuse detection matches only a token one refresh old. A thief who replays a token retired under 30 s earlier gets the live token and, after rotating twice, keeps the session silently until it expires (stealing a live token and rotating twice was already silent before the window). Declined fixes, if this is ever revisited: a session-bound signed refresh token (`<sessionId>.<nonce>.<mac>`, no storage) or a store of retired-token hashes. Neither catches a thief who stays within 30 s of every user refresh; only sender-constrained tokens do.
- Follow-up: the production CORS check scans every registered app for an unknown Origin. The unusable partial `clientApps.webBaseUrl` index is replaced by a plain one through migration `2026-12-13-drop-client-apps-partial-web-base-url-index-v1` in `1f82c61` (not merged at capture).
- Production email delivery is unverified (2026-12-12): the Resend account connected to the agent has no verified `imperiumvaultguard.com` domain, and which Resend account the production `RESEND_API_KEY` belongs to is unknown, so mail from `no-reply@imperiumvaultguard.com` (and so a "Set or reset password" email) may not arrive. Since 2026-12-13 the local `scripts/admin_production/` script gives a new production admin its password, so no reset email is needed for that, but every sign-in still emails a code, so signing in to production still depends on it.
- How product files are kept apart per environment in the shared `imperium-storage` bucket is decided when the products work starts (user, 2026-12-12). Inference: without separate prefixes or keys, staging credentials can reach production objects.
