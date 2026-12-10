# Ghana Card verification stays in the Bora backend; only the frontend moves out

Date: 2026-12-10
Source: direct user correction in a `bora-capital-backend` Claude Code session (quoted), plus the agent's read of the backend's permission tree.

User statement: "the same bora capital backend project and database can handle all this why the fuck do you wanna build a new backend and it's own database and the frontend should be a react project on it's own, but the backend stays the same".

Correction: "moving it out from the backend" meant the page only. The API, data and logic stay in `bora-capital-backend` and its database; the agent's plan for a second backend and database is withdrawn. The staff-facing and customer-facing pages become a React project of their own (replacing `public/verify`).

Defaults the agent then set: staff sign in with their existing Bora staff accounts (admin access channel) through the new frontend, registered as its own known client; access is a new `ghanaCardVerification.*` group in the role permission tree (`src/services/roles/permissions/permissionTree/`); the NIA checks become GraphQL operations behind staff auth and Shield, replacing the secret-key REST routes and `NIA_VERIFY_ACCESS_KEY`; out-of-branch requests, records and photos live in new collections in Bora's database, with photos encrypted in Spaces; existing audit events, rate limits, Hubtel SMS and the NIA client are reused. No branch scoping, because Bora's staff roles have none.
