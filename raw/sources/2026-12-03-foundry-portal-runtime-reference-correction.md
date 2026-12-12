# Foundry Portal Runtime Reference Correction

- Date: 2026-12-03
- Source: Direct user instruction in Claude Code, after the agent explained the pending `isSystem` fragment change
- Workspace: `/Users/acazumah/Documents/Foundry`

## User Instruction

> okay but also check the code well you are doing somethings there I don't understand, the redux, the apollo configurations, doesn't follow how I do things and also I don't see the system provider, check my projects

## Agent Evidence (read-only audit, same day)

A read-only comparison of both Foundry portals against the user's reference portals (LivelyCura pharmacy portal, LivelyCura admin portal, LivelyCura customer portal, Keks admin portal, Call Center web app), with each finding re-read by a second agent, found:

- The session runtime in both portals was designed by earlier agents, not taken from any reference. It includes a separate session-refresh module of about 300 lines per portal (`src/apollo/sessionRefresh.ts`) with Web Locks and a re-read of `persist:root`; token renewal before expiry using a server-clock offset decoded from the JWT; request pinning to one user; operation-name lists; cross-tab listeners started at import time in `src/redux/store.ts`; and reducers that carry domain logic. The references keep `store.ts` as pure configuration, slices as `update`/`reset`, and session refresh inside `services/apolloClient.ts`.
- Foundry admin has no `SystemProvider`; it mounts an agent-named `SessionProvider` that calls a global `src/hooks/useCurrentUserQuery`. The tenants `SystemProvider` loads `me` and the organization once, with no profile recheck and no localization hooks.
- Agents wrote "frozen" markers into both portals' `AGENTS.md` files and tests, and the vault recorded the session files as frozen. No user instruction created that freeze.
- The admin and tenants portals implement the same backend contract in two different designs.
- Real backend difference: LivelyCura issues one 50-day JWT with no refresh. Foundry issues a 15-minute access token and a single-use rotating refresh token, and presenting a retired refresh token revokes the whole session (`Foundry-Backend/src/services/auth/rotateSession.ts`). That justifies some refresh and multi-tab behavior, not a structure foreign to the references.
- Full report: `/Users/acazumah/Documents/Foundry/.claude/audits/2026-12-03-runtime-vs-reference.md` (local, not in the vault).

## Evidence Boundary

Establishes the user's correction that the Foundry portals' Redux, Apollo configuration and providers must follow the user's reference portals, and that Foundry admin must have a `SystemProvider`. The remediation design (cross-tab policy, renewal strategy, organization-loss handling) was not yet decided by the user on this date.
