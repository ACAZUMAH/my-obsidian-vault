# Foundry Backend Bootstrap Directive

- Date: 2026-12-01
- Source: Direct user request in Claude Code
- Project root: `/Users/acazumah/Documents/Foundry/Foundry-Backend`

## User Request

> so the backend is going to be a general backend that will be used to serve plenty client softwares just like livelycura, kinda.
>
> load my obsidian vault follow how I start up backend projects and start the backend up before I explain what I want us to do

## Observed During The Bootstrap (agent evidence, 2026-12-01)

- `Foundry-Backend` existed and was empty. Sibling folders: `Imperium-customer-portal` (Vite React app with Apollo Client) and an empty `Imperium-admin-portal`.
- No local `mongod` or Docker was installed; the `mongodb-memory-server` postinstall had downloaded an official MongoDB 8.2.6 binary into the project's `node_modules/.cache`.
- `@graphql-codegen/cli` 8 loaded the `.ts` schema file through native ESM `import()`. On Node 26 this bypassed `ts-node` and `tsconfig-paths`, so `src/*` aliases failed, yet the CLI printed "Generate outputs" as successful and wrote no file. The reference project's CLI 5.0.5 (CommonJS loader) resolved the aliases.
- Pointing codegen at the runtime schema module created a bootstrap cycle: the module loaded resolvers and services that import the generated enums codegen had not yet written.

## Evidence Boundary

This source establishes the product intent (a general multi-client backend modelled on LivelyCura), the instruction to follow the vault's backend bootstrap procedure, and the tooling behavior observed while doing so. Domain scope was deliberately deferred: the user will explain it next. Current implementation details belong in the project page.
