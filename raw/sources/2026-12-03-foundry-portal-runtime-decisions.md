# Foundry Portal Runtime Decisions

- Date: 2026-12-03
- Source: Direct user answer in Claude Code, to the agent's runtime audit and its four recommendations
- Workspace: `/Users/acazumah/Documents/Foundry`
- Follows: `raw/sources/2026-12-03-foundry-portal-runtime-reference-correction.md`

## Question Asked

After the read-only audit, the agent asked: "Adopt the recommended runtime decisions?" The recommendations it put to the user were:

1. Runtime reference. Both portals use the LivelyCura pharmacy portal's runtime shape: `src/providers/system/SystemProvider`, the `useAuthentication` hook with `updateAuthentication`, slices at `src/redux/<slice>/index.ts` with only `update` and `reset`, and session types in `src/interfaces/redux` built from generated types. Admin's screens and feature folders still follow the LivelyCura admin portal. One backend contract, one implementation.
2. Renewal. Refresh the access token when a request gets HTTP 401, inside the errorLink in `services/apolloClient.ts`, where the reference portals already handle an invalid token. No renewal before expiry, so the server-clock offset (`clockOffset.ts`) and `accessToken.ts` go away.
3. Multiple tabs. Backend: accept a just-retired refresh token for a few seconds after rotation (a reuse grace window, as Auth0 and Okta offer), so two tabs refreshing together do not revoke the session; this is a backend change. Frontend: one small `SystemProvider` hook follows what another tab writes to storage (new token, logout, a different user). Web Locks, `persisted.ts`, `crossTab.ts` and per-request user pinning are removed. An httpOnly refresh cookie was named as a stronger later option, not now.
4. Lost organization (tenants). Use the pharmacy portal's `lostOrganization` state and workspace check, which tell the user, instead of silently opening the first remaining organization.

The agent also stated that the approved visual designs stay; router and layout changes only move code. Error boundary and date localization land later in the remediation order.

## User Answer

> Adopt all

## Evidence Boundary

Establishes the user's adoption of the four runtime decisions above for both Foundry portals and the backend reuse grace window as the multi-tab design. It does not authorize any individual code change: the user's standing rule is one issue at a time, each explained and verified before the next, with an explicit go-ahead.
