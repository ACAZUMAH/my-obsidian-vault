---
type: project
status: active
created: 2026-12-02
updated: 2026-12-02
tags: [project, foundry, admin-portal, react, vite]
sources:
  - ../sources/foundry-own-ui-design-directive.md
  - ../sources/foundry-admin-and-tenants-portal-directive.md
confidence: medium
---

# Foundry Admin Portal

## Summary

Foundry admin (`/Users/acazumah/Documents/Foundry/Foundry-admin-portal`, built-in client `ADMIN_PORTAL`) is the platform owner's console for [[foundry-backend|Foundry Backend]]. The owner uses it to manage users, organizations, platform roles and permissions. Its code structure follows the user's own frontend standard (see Durable Conventions); its look is Foundry's own (the Mate direction). As of 2026-12-02 it has login and password reset, the session foundation, and working Organizations, Users and Roles screens: registers, slide-over detail, full pages and create pages. None of it is committed yet.

## Purpose

The platform owner's own tool, from the user directive of 2026-12-01 in [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]]. Tenants never use it.

## Stack

- React 19, TypeScript (strict), Vite 6, Mantine 9, Apollo Client 3, Redux Toolkit with redux-persist, React Router 7, React Hook Form with yup (Formik removed and banned by ESLint). Geist variable font.
- Vitest with jsdom and Testing Library; GraphQL Codegen CLI 5.0.5 (types only, generated from the running backend). Yarn 1.

## Architecture

- `App.tsx` nests the providers in this order: Provider, PersistGate, Mantine theme, ApolloProvider, SessionProvider, router.
- `appRegistry.ts` is the single source for the launcher cards, sidebar and breadcrumbs.
- Apollo links run `errorLink`, then `authLink`, then `httpLink`.
- Session refresh lives in `src/apollo/sessionRefresh.ts`. Cross-tab session following lives in `src/redux/authentication/{persisted,crossTab}.ts`.
- The app's permissions are the union of `user.platformRoles[].permissions`, with `*` and `prefix.*` wildcards.

## Folder Ownership

Its own Yarn project and git repository (no commits yet). Rules for agents live in its `AGENTS.md`; `CLAUDE.md` imports it.

## Commands

`yarn dev` (port 3001), `yarn generate` (backend running at http://localhost:8000), `yarn type-check`, `yarn lint`, `yarn format:check`, `yarn test`, `yarn build`.

## Runtime/Deployment

Not deployed. `VITE_API_BASE_URL` comes from `.env.default` (lowest layer), then `.env` files and the environment. `vite.config.ts` refuses to build or start without a valid http(s) URL. Production CORS refuses the app until the backend's built-in `ADMIN_PORTAL` domain is set.

## Durable Conventions

- Foundry has its own visual identity: UI, colors, typography and layout are not copied from LivelyCura or any other reference project. Those stay references for structure, naming and flows (user directive, 2026-12-02, [[../sources/foundry-own-ui-design-directive|Foundry Own UI Design Directive]]). The Cast identity (concrete grey, Oswald capitals, orange) was rejected on 2026-12-02. The new direction (user pick, 2026-12-02) follows Dribbble's "Mate" by Shakuro: charcoal sidebar, light content, dense crisp tables, slide-over detail, and colour only for status. Other gallery shots and Pinterest are inspiration.
- **Components and data access.** Components render and hooks hold the logic. ESLint bans `@apollo/client` and its subpaths in `.tsx` files outside hooks, `App.tsx` and tests.
- **Public operations.** Every request sends `client: ADMIN_PORTAL`. Public operations (login, code completion, refresh, password reset) never carry `Authorization`, because the API answers a stale Bearer token with HTTP 401 before GraphQL runs.
- **Refresh.** Refresh is single-flight per tab, and per browser through the Web Lock `foundry-admin-portal:refresh`.
  - Inside the lock it re-reads `persist:root` first. Presenting a retired refresh token revokes the whole session.
  - The request is given up after 15 s.
  - Only a refusal from the server resets the session; a network failure, timeout or rate limit keeps it.
  - Renewal uses the server's clock, an offset read from the access token's `iat`.
- **Cross-tab.**
  - A tab adopts a newer session, follows logouts and repairs a retired token that a stale tab wrote back.
  - A request is retried only for the user who sent it, never with another user's token.
  - Route loaders revalidate when the signed-in user changes.
- **Session data.**
  - The signed-in user is refetched network-only on load.
  - Auth mutations use `no-cache`, and Apollo devtools are off, so no password, code or token is kept in Apollo's cache or mutation store.
  - The password lives only in form state.
- **Logout** renews an expiring token first, so the server can revoke the session, and is never retried.

- **Code structure (user correction, 2026-12-02).** The first build's structure was rejected as messy. The portal now follows the user's own standard, derived from Keks, Call Center and the LivelyCura portals:
  - domain folders split into flow folders (`organizations/{organizations,createOrganization,organizationDetails}`), each with `components/`, `hooks/`, `helpers/`, `constants/`, `interfaces/` and `__tests__/`;
  - one component per file, typed `React.FC<Props>` with props in the flow's `interfaces/`;
  - one GraphQL operation per hook;
  - React Hook Form with yup, where screens own submit;
  - `<Conditional>` for branches;
  - no `shared/`, `common/` or `utils/` folders, and domains never import each other.
  `src/structure.test.ts` and ESLint import bans enforce the standard, and `AGENTS.md` states it with templates.
- **Register design (user approved, 2026-12-02).** The mock is `design-inspo/organizations-mock.html`, without its totals strip:
  - the sidebar grouped under Network (Organizations) and Platform (Users, Roles);
  - a breadcrumb, then the title with a count chip of the whole register, a one-line description and the primary action;
  - a bordered table card with status tabs and counts plus search inside it, a tinted header band, 56px rows, monogram tiles or initials, and soft status pills;
  - a footer with rows per page, the range and page numbers.
  Only controls the API supports appear. Rows open a slide-over (`?selected=`) for all three registers.
- **Slide-overs, toasts and titles (user choices, 2026-12-02).**
  - Every record slide-over (organizations, users, roles) uses underline tabs, one section at a time, with its actions pinned in a footer. Stacked cards are not used in the drawer.
  - Toasts sit bottom-right, clear of the drawer's header buttons.
  - Page titles are 24px, as in the approved mock.
- **Approved (user, 2026-12-02).** After the slide-over, toast and title changes the user approved the admin screens ("Approved, mock tenants") and moved on to the tenants portal.
- **Page width (user correction, 2026-12-02: "the pages is too limited to the middle open up a bit").** Content fills the width beside the sidebar, with only the gutter (40px on desktop). There is no centred max-width. Create forms alone stop at 80rem (`--form-max`), aligned left, so field rows stay readable.

## Constraints

- No client-app registration screens. The backend has no user disable, no organization owner or staff view, and no client-app registration API.
- The main JS chunk is over 500 kB. Code splitting is deferred until real screens exist.

## Decisions And Rationale

- Built and reviewed by multi-agent workflows on 2026-12-01 and 2026-12-02: build, a two-lens review, fixes, a parity pass against the tenants portal, then two targeted fix rounds. Each round was verified independently, with mutation checks.
- A router revalidation keyed on the user id replaced recreating the router, which leaks history listeners.

## Verification Expectations

2026-12-02, after the code-standard refactor and redesign: type check, lint, format and build pass, and 548 tests in 98 files pass on repeated runs. The Organizations, Users and Roles registers, slide-overs and the create page were checked in light and dark mode against a seeded isolated backend.


Verified 2026-12-01 against an isolated backend (in-memory replica set, seeded test accounts, email stubbed), in a real browser:

- A tenant owner's account is refused.
- Login with the code step works.
- The session persists without the password.
- An expired token is refreshed before Logout.
- Logout revokes the session on the server.

Verified again 2026-12-02 after the final fixes: login, and a `me` refetch on load.

Checks (2026-12-02): type check, lint, format and build pass. 131 tests pass, repeated runs are stable, and targeted mutants of the session guards are all caught. The guards covered:

- the cross-user retry guard and the retry pinned to the sender's renewed token;
- the logout user check;
- `resetStore` on a user switch;
- the post-request lock check;
- the reset-password race.

## Evidence

- Repository: `/Users/acazumah/Documents/Foundry/Foundry-admin-portal`.
- [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]].

## Contradictions

- None recorded.

## Confidence

High for the session foundation (tested and verified in a browser); medium overall, since no business screens exist yet.

Known low-severity edges:

- If the same user signs in again in another tab while their earlier Logout is in flight, the new session is ended locally.
- If a different user takes over during Logout's token renewal, the server never receives Logout. The old session is not revoked and expires on its own.

## Open Questions

- Production domain and hosting.
- Whether to move refresh tokens out of `localStorage` (for example to an httpOnly cookie) before production.
