---
type: project
status: active
created: 2026-12-01
updated: 2026-12-01
tags: [project, foundry, backend, graphql, node]
sources:
  - ../sources/foundry-backend-bootstrap-directive.md
  - ../sources/imperium-vault-guard-platform-brief.md
confidence: medium
---

# Foundry Backend

## Summary

Multi-tenant TypeScript backend modelled on the LivelyCura backend. Its first tenant is [[imperium-vault-guard|Imperium Vault Guard]], whose website, customer portal and admin portal are its first clients. Foundation only as of 2026-12-01.

## Purpose

Provide one API and domain runtime for several organizations and their client applications. Target design: [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]].

## Stack

- Node `>=26.12.1 <27`, Yarn 1, TypeScript 6 (TypeScript 7 lacks the compiler API that `ts-node` and codegen use).
- Express 5, Apollo Server 5 via `@as-integrations/express5` (Apollo Server 4 is end-of-life), GraphQL 16 (Shield and graphql-middleware do not support 17), graphql-ws on `/graphql`.
- MongoDB/Mongoose 8 (kept on the LivelyCura major for model-pattern compatibility), GraphQL Shield, zod environment and input validation, Winston, JWT (HS256 pinned).
- Vitest 4 unit and integration suites; integration uses an in-memory MongoDB replica set.
- GraphQL Codegen CLI 5.0.5 with typescript 4.1.5 and typescript-resolvers 4.4.4 (pinned, see Decisions).

## Architecture

`src/main.ts` loads dotenv, validates the whole environment with `loadEnv()`, starts the app, and on SIGINT/SIGTERM logs and exits, as LivelyCura does. `src/app.ts` connects MongoDB before anything listens, then mounts middlewares, REST routes, GraphQL over HTTP and WebSocket, the 404 handler and the error handler, and returns the listening HTTP server. There is no app-level stop function (user correction, 2026-12-01). Express, Apollo, graphql-ws, subscription context and GraphQL error formatting have separate factories in `src/servers`.

## Folder Ownership

Mirrors [[livelycura-backend|LivelyCura Backend]]: `src/graphql/<domain>` thin typeDefs/resolvers, `src/services/<domain>` one action per file, `src/models/<domain>`, `src/dataloaders`, `src/routes`, `src/middlewares`, `src/logger`, types in `src/common/interfaces`, enums in `src/common/enums`, generated types in `src/common/interfaces/graphql/graphql.ts`. Repository rules live in its `AGENTS.md`.

## Commands

- `yarn dev` (runs `yarn migrate:dev` first), `yarn build`, `yarn start` (runs `yarn migrate` first), `yarn generate`, `yarn typecheck`, `yarn lint`, `yarn format:check`, `yarn test:unit`, `yarn test:integration`.

## Runtime/Deployment

Local development only. No Dockerfile, CI or deployment target yet.

## Durable Conventions

- Multi-tenant: every business record carries `organizationId`; client apps identify themselves with the `client` header and resolve to an organization (user decision, 2026-12-01). Source: [[../sources/imperium-vault-guard-platform-brief|Imperium Vault Guard Platform Brief]].
- Codegen reads `src/graphql/typeDefs.ts`, a resolver-free SDL module; domains add their `typeDefs.ts` there directly, never through an index that loads resolvers.
- Shield is deny-by-default on Query, Mutation and Subscription through `"*": deny`, with `fallbackRule: allow` for object fields reachable only through permitted roots. Refusals return 401 signed out and 403 signed in.
- `GET /health` and the `health` query share one service: `OK` only while MongoDB is connected, otherwise `DEGRADED` with HTTP 503.
- The environment contract is Foundry's own `.env.default` (`NODE_ENV`, `PORT`, `MONGO_URL`, `JWT_SECRET_KEY`, `CORS_ALLOWED_ORIGINS`), validated in `src/common/config/env.ts` (moved there by the user, 2026-12-01) and read through `getEnv`. Never copy LivelyCura's variables; add a variable only with the Foundry feature that reads it. Source: [[../sources/foundry-backend-bootstrap-directive|Foundry Backend Bootstrap Directive]].
- Migrations live in `scripts/migrations`, are registered with immutable versioned ids, record a marker only after success, and run before the server in `yarn dev` and `yarn start` (LivelyCura runner). The first, `2026-12-01-imperium-organization-v1`, creates the Imperium organization (GB, GBP, Europe/London) and its client apps with insert-only upserts.
- Customer authentication (user decisions, 2026-12-01): one global `User` per email with an Argon2id hash and a `CustomerProfile` per organization; email verification and password reset by emailed 6-digit code (HMAC-hashed, 15 minutes, 5 attempts) because no per-tenant portal URL exists; sessions are a 15-minute access JWT carrying user, session, organization and realm plus a refresh token stored hashed and rotated on every refresh, where reuse revokes the session and a password reset revokes all of the user's sessions. Customer operations require a customer-facing client, are rate-limited in memory by IP and email, and a token only works at the organization that issued it. Email goes through Resend under the organization's name; until `RESEND_API_KEY` and `EMAIL_FROM_ADDRESS` are set, email flows return 503 `SERVICE_UNAVAILABLE`. Source: [[../sources/imperium-vault-guard-platform-brief|Imperium Vault Guard Platform Brief]].
- Client resolution is one aggregation (`$lookup`) per request: about 290 ms against the remote development cluster, a few milliseconds when co-located; no cache, so suspensions apply immediately.
- Client identification: apps send `client: IMPERIUM_WEBSITE`, `IMPERIUM_CUSTOMER_PORTAL` or `IMPERIUM_ADMIN_PORTAL`. `verifyClient` resolves the key to an active app of an active organization and puts `clientApp` and `organization` on the request and the GraphQL HTTP and WebSocket contexts. No header is anonymous; an unknown or inactive client is a 401.
- Shutdown mirrors LivelyCura: the signal handler logs and exits. Do not add an app-level stop or drain function. Source: [[../sources/foundry-backend-bootstrap-directive|Foundry Backend Bootstrap Directive]].
- Logging redacts sensitive keys, bearer tokens and JWTs on a copy, never mutating caller objects, and request logs omit query strings.

## Constraints

- Phase 1 slices 1 and 2 (2026-12-01) added organizations, the client-app registry, migrations and customer authentication. Staff accounts, roles, MFA and business domains do not exist yet. Access tokens are not checked against the session store per request, so a revoked session's access token works until it expires (at most 15 minutes).
- `MONGO_URL` must be a replica set for transactions. Development uses the user's hosted cluster (`foundry` database), set by the user on 2026-12-01; `docker-compose.db.yml` is standalone and cannot run transactions.

## Decisions And Rationale

- Built from the bootstrap manual and the live LivelyCura backend, using current majors only where the reference's are end-of-life and reference majors where the next major breaks family code or tooling.
- Codegen pinned to CLI 5.0.5 because CLI 8 bypassed path aliases on Node 26 and reported a false success. See [[../sources/foundry-backend-bootstrap-directive|Foundry Backend Bootstrap Directive]].
- Deny-by-default Shield chosen because a new project has no compatibility constraint, per the bootstrap manual.

## Verification Expectations

Verified 2026-12-01 (slice 2): 35 unit and 42 integration tests covering registration, unverified sign-in refusal, wrong and reused codes, sign-in message parity, admin-client refusal, cross-organization token refusal (mutation-checked), refresh rotation and reuse revocation, sign-out, password reset revoking sessions, 503 without email configuration and rate limiting; live checks against the development server without sending email.

Verified 2026-12-01 (slice 1): 25 unit and 24 integration tests (migration runner once-only and failure retry, idempotent seed that never overwrites edits, resolver for unknown/disabled/suspended cases, middleware and WebSocket context), live `yarn dev` against the hosted cluster (migration applied, three keys accepted over HTTP and WebSocket, unknown key 401), compiled `yarn migrate` rerun reports already applied. Client resolution costs two database round trips per request (about 600 ms against the remote development cluster); LivelyCura has no cache because its first-party apps are code constants.

Verified 2026-12-01 (foundation): codegen, type check, ESLint, Prettier, 25 unit tests, 7 integration tests (REST and GraphQL health, Shield 401/403, invalid token, 404, graphql-ws execution), production build, live `yarn dev` against a real local MongoDB, built-server SIGTERM log-and-exit (exit 0), invalid environment and unreachable database fail-fast (exit 1, never listens).

## Evidence

- [[../sources/foundry-backend-bootstrap-directive|Foundry Backend Bootstrap Directive]] and the repository at `/Users/acazumah/Documents/Foundry/Foundry-Backend` (no commits yet).

## Contradictions

- None recorded.

## Confidence

High for the verified foundation; medium overall because the product scope and client list are not yet defined.

## Open Questions

- Deployment target and hosting region.
- When a second tenant arrives: how an existing user from another organization joins (registration currently refuses any existing email).
