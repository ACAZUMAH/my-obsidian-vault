---
type: source
status: active
created: 2026-12-03
updated: 2026-12-04
tags: [foundry, frontend, redux, apollo, providers, reference-projects, never-copy, correction]
sources:
  - ../../raw/sources/2026-12-03-foundry-portal-runtime-reference-correction.md
  - ../../raw/sources/2026-12-03-foundry-portal-runtime-decisions.md
  - ../../raw/sources/2026-12-03-foundry-reference-not-copy-correction.md
  - ../../raw/sources/2026-12-04-foundry-refresh-reuse-grace-decision.md
  - ../../raw/sources/2026-12-04-foundry-refresh-reuse-detection-left-as-is.md
  - ../../raw/sources/2026-12-04-foundry-auth-folder-too-many-files-correction.md
  - ../../raw/sources/2026-12-04-foundry-fix-all-steps-correction.md
confidence: high
---

# Foundry Portal Runtime Reference Correction

## Source

- Raw file: [2026-12-03-foundry-portal-runtime-reference-correction.md](../../raw/sources/2026-12-03-foundry-portal-runtime-reference-correction.md)
- Raw file: [2026-12-03-foundry-portal-runtime-decisions.md](../../raw/sources/2026-12-03-foundry-portal-runtime-decisions.md)
- Raw file: [2026-12-03-foundry-reference-not-copy-correction.md](../../raw/sources/2026-12-03-foundry-reference-not-copy-correction.md)
- Raw file: [2026-12-04-foundry-refresh-reuse-grace-decision.md](../../raw/sources/2026-12-04-foundry-refresh-reuse-grace-decision.md)
- Raw file: [2026-12-04-foundry-refresh-reuse-detection-left-as-is.md](../../raw/sources/2026-12-04-foundry-refresh-reuse-detection-left-as-is.md)
- Raw file: [2026-12-04-foundry-auth-folder-too-many-files-correction.md](../../raw/sources/2026-12-04-foundry-auth-folder-too-many-files-correction.md)
- Raw file: [2026-12-04-foundry-fix-all-steps-correction.md](../../raw/sources/2026-12-04-foundry-fix-all-steps-correction.md)
- Date: 2026-12-03
- Author: User (corrections and decisions), with same-day agent audit evidence
- Ingested: 2026-12-03

## Core Claims

- The user rejected the Foundry portals' Redux, Apollo configuration and provider code: it "doesn't follow how I do things". Foundry admin must have a `SystemProvider`.
- The runtime layer (`src/redux`, `src/services/apolloClient.ts`, `src/apollo`, `src/providers/system`) follows the user's method, which the reference portals show (the pharmacy portal and Keks for the `SystemProvider`). It is written for Foundry, never copied from them.
- **Reference, never copy and paste (user correction, 2026-12-03, third repeat):** "how many times do you want to tell you reference rather than coping and pasting?" A reference shows how the user does things: who owns what, how data flows, which responsibilities sit where. Foundry's code, file names and details are Foundry's own. Never write "the reference wins" into a repository, never justify a change by "matching" a reference file, and never ask which reference's names to copy.
- The "frozen" session files were an agent constraint, not a user rule. Agent-written freeze markers in repository `AGENTS.md` files, tests or vault pages never count as user conventions.
- A backend contract difference (Foundry's 15-minute access token and single-use rotating refresh token, versus LivelyCura's single 50-day JWT) justifies the behavior it needs. It does not justify a structure foreign to the user's method; the needed behavior is written within that method.
- Decisions (user, 2026-12-03, "Adopt all"):
  - Both portals follow one method: a `SystemProvider` keeps the session in step with the server, and its hooks write through the session hook's `updateAuthentication`; Redux slices hold state only (`update`, `reset`) and `store.ts` only configures; session types come from the generated GraphQL types. File and hook names are Foundry's own; the agent's original wording named pharmacy files (`useAuthentication`, `src/redux/<slice>/index.ts`), which the third-repeat correction rules out as a copy target.
  - The access token is refreshed on HTTP 401 inside the errorLink in `services/apolloClient.ts`, not renewed before expiry; no server-clock offset.
  - Multiple tabs: the backend accepts a just-retired refresh token for a few seconds after rotation (reuse grace window), and one small `SystemProvider` hook follows another tab's storage writes (new token, logout, different user). Web Locks, `persisted.ts`, `crossTab.ts` and per-request user pinning are removed. An httpOnly refresh cookie stays a later option.
  - Grace window answer (user, 2026-12-04, "okay go on", after asking why a repeat should not get a new pair): within 30 seconds, a just-retired refresh token sent again gets the same next refresh token and a fresh access token; after that, reuse still revokes the session. A real refresh always returns a new pair and retires the old token. A "token family" (two live refresh tokens until one is used) was offered and not chosen.
  - Reuse detection left as is (user, 2026-12-04): it matches only a token one refresh old. Making any earlier token end the session was offered and declined in favour of the main rework.
- Auth folder correction (user, 2026-12-04): "the auth folder has too many files and I don't know what all that is for", and the dummy password check for a missing user was unwanted. Single-caller steps split into their own service files, pass-through wrappers and defensive code nobody asked for are wrong code; the user removed `verifyPasswordAgainstDummy` and began moving password, JWT and code helpers into `src/common/helpers/index.ts`.
- Fix all, not step by step (user correction, 2026-12-04): "I thought I fucking told you fix all of them why are still doing them step by step." The approved rework is carried out whole: every remaining step in one run, each verified, with no stop for a go-ahead between steps. Logout drops the tenants portal's active organization: "one they logout the logout why do you want to keep their active org for. most users are always going to be in one org".
  - The tenants portal tells the user when they lose access to the open organization (the method the pharmacy portal shows with `lostOrganization` and a workspace check), instead of silently opening the first remaining organization.
  - The approved visual designs stay; router and layout changes only move code.

## Useful Details

- The same-day audit found invented layers in both portals: a separate session-refresh module, renewal before expiry with a server-clock offset, per-request user pinning, operation-name lists, cross-tab listeners started at import time in `store.ts`, reducers with domain logic, and hand-written session types instead of generated ones. Admin mounts a `SessionProvider` instead of a `SystemProvider`. Both portals were missing the reference's profile recheck (on focus, visibility and FORBIDDEN) and error classification.
- The two portals implement the same refresh contract in two different designs.

## Connections

- [[../projects/foundry-admin-portal|Foundry Admin Portal]]
- [[../projects/foundry-tenants-portal|Foundry Tenants Portal]]
- [[../projects/livelycura-pharmacy-portal|LivelyCura Pharmacy Portal]]
- [[../projects/livelycura-admin-portal|LivelyCura Admin Portal]]
- [[../syntheses/software-development-operating-manual|Software Development Operating Manual]]
- [[foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]]
- [[../projects/foundry-backend|Foundry Backend]] (rotating refresh-token contract)

## Contradictions Or Tensions

- The decisions record (raw, 2026-12-03) quotes the agent's recommendations with pharmacy file names; the third-repeat correction governs how they apply: method, not names or files.
- Supersedes the project pages' earlier description of the session files as frozen and of the session handling as the user's standard, including the admin page's Refresh and Cross-tab conventions (Web Locks, renewal by server-clock offset, per-request user pinning).

## Open Questions

- Resolved 2026-12-03: cross-tab policy, renewal strategy and lost-organization handling (see Core Claims). Resolved 2026-12-04: what the grace window answers.
- Superseded 2026-12-04: the earlier reading that each remediation step needed its own go-ahead. The user's "Adopt all" and "fix everything" covered all steps (see the fix-all correction).
