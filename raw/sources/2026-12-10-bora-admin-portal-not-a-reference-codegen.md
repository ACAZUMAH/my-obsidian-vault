# Bora admin portal is not a reference; codegen reads the local API

Date: 2026-12-10
Source: direct user corrections in a Claude Code session (quoted), plus the agent's inspection of the user's projects.

Trigger: the Ghana Card verification app had a root `schema/schema.graphql`, a `scripts/syncSchema.mjs` that printed the schema from a backend checkout, and a `codegen:check` CI step. The agent had copied all three from `bora-admin-portal`.

User statements:

- "all my fucking projects you see clearly I graphql codegen to generate types so why the fuck am I see a schema folder in the root".
- "the admin portal was build by me so don't fucking reference that". The agent reads this as "wasn't built by me". The admin portal's first commit is authored by an agent, and its schema folder and sync script came from agent work.

The user's own pattern, seen in `LivelyCura/livelycura-admin-portal` and `Portfolio/admin-portal`:

- `codegen.ts` sets `schema` to the running local API, for example `http://localhost:4000/graphql`.
- It generates into `src/interfaces/graphql/`.
- There is no schema folder, no sync script, and no schema snapshot check.

For Bora the local API is `http://localhost:8080/graphql`. Introspection is on in development.

Rule: never use `bora-admin-portal` as a reference for the user's conventions. The backend's `adminPortalApp` constant is a different thing: it is the user's own code, and they pointed to it for app domains.

State when recorded (uncommitted): the verification app's `codegen.ts` points at `http://localhost:8080/graphql`. `schema/`, `scripts/syncSchema.mjs`, `schema:sync`, `codegen:check` and the CI step are removed. Regenerating from the local API changed only doc comments on scalars (109 lines removed). Paused at the user's instruction before running the checks.
