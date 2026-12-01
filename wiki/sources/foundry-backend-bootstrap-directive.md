---
type: source
status: active
created: 2026-12-01
updated: 2026-12-01
tags: [foundry, backend, project-bootstrap, graphql-codegen]
sources:
  - ../../raw/sources/2026-12-01-foundry-backend-bootstrap-directive.md
  - ../../raw/sources/2026-12-01-foundry-backend-shutdown-correction.md
  - ../../raw/sources/2026-12-01-foundry-backend-env-contract-decision.md
confidence: high
---

# Foundry Backend Bootstrap Directive

## Source

- Raw file: [2026-12-01-foundry-backend-bootstrap-directive.md](../../raw/sources/2026-12-01-foundry-backend-bootstrap-directive.md)
- Raw file: [2026-12-01-foundry-backend-shutdown-correction.md](../../raw/sources/2026-12-01-foundry-backend-shutdown-correction.md)
- Raw file: [2026-12-01-foundry-backend-env-contract-decision.md](../../raw/sources/2026-12-01-foundry-backend-env-contract-decision.md)
- Date: 2026-12-01
- Author: User (request); agent (observed tooling behavior)
- Ingested: 2026-12-01

## Core Claims

- Foundry Backend is a general backend that will serve many client applications, in the manner of the LivelyCura backend.
- The backend must be started with the vault's established backend bootstrap procedure before any domain work; the user explains the product scope afterwards.
- GraphQL Codegen CLI 8 on Node 26 loads a TypeScript schema file through native ESM, bypassing `ts-node`/`tsconfig-paths`, and reports success while writing nothing.
- User correction: an app-level stop function is not necessary. Shutdown mirrors LivelyCura, where the signal handler logs and exits.
- User instruction: do not copy LivelyCura's environment variables; Foundry's own `.env.default` is the environment contract.
- Codegen that loads the runtime schema (resolvers and services) cannot run on a fresh clone when services import generated enums.

## Useful Details

- The closest reference is [[../projects/livelycura-backend|LivelyCura Backend]]; the procedure is [[../syntheses/new-project-bootstrap-operating-manual|New Project Bootstrap Operating Manual]].
- Without Docker or a local `mongod`, the MongoDB binary that `mongodb-memory-server` installs can serve as a real local development database.

## Connections

- [[../projects/foundry-backend|Foundry Backend]]
- [[../projects/livelycura-backend|LivelyCura Backend]]
- [[../syntheses/new-project-bootstrap-operating-manual|New Project Bootstrap Operating Manual]]

## Contradictions Or Tensions

- The bootstrap manual's reference tree places subscriptions at `/subscriptions`; the live LivelyCura reference, and Foundry, serve graphql-ws on `/graphql`.

## Open Questions

- Which client applications will Foundry serve first, and does it adopt LivelyCura's `client`-header app registry?
- Are the sibling Imperium portals Foundry clients?
