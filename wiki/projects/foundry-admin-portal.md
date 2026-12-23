---
type: project
status: active
created: 2026-12-02
updated: 2026-12-23
tags: [project, foundry, admin-portal, react, vite]
sources:
  - ../sources/foundry-own-ui-design-directive.md
  - ../sources/foundry-admin-and-tenants-portal-directive.md
  - ../sources/foundry-hosting-storage-company-info.md
  - ../sources/foundry-admin-no-slide-overs.md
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

- `App.tsx` nests the providers in this order: Provider, PersistGate, Mantine theme, ApolloProvider, SystemProvider, router. `src/providers/system/SystemProvider` (a named export, by admin's own no-default-exports rule) replaced the agent-built `SessionProvider` on 2026-12-03 (rework step 2); its hooks write the session through `useAppAuthentication().updateAuthentication`. Names stay admin's own; no rename to match any reference. Rework step 3 (2026-12-04) added `useAccessRecheck` beside `useCurrentUserQuery`: while the app stays open, `CurrentUser` is asked again on window focus, on the tab being shown, and when `accessRefusalLink` fires the window event `accessRefusedEvent` for a `FORBIDDEN` answer, at most once per 30 s (approved by the user). Every answer reaches the session (`notifyOnNetworkStatusChange`, failed asks ignored), so a revoked platform role stops counting without a reload.
- The navigation registry (`NAVIGATION_GROUPS` in `src/layouts/main/constants`) is the single source for the sidebar groups, the landing route (`useLandingRoute`) and breadcrumbs. There is no Home launcher (rework step 12, 2026-12-05).
- Apollo links run `accessRefusalLink`, then `errorLink`, then `authLink`, then `httpLink`. `accessRefusalLink` sits in front of `errorLink` so it also hears the answer to a request `errorLink` renewed and sent again.
- Session refresh lives in `errorLink` in `src/services/apolloClient.ts` (rework step 5, 2026-12-05; `sessionRefresh.ts`, `accessToken.ts` and the clock offset are gone). Other tabs are followed by `useSessionFromOtherTabs` in `src/providers/system/hooks`, with its rules in `src/providers/system/helpers` (rework step 4, 2026-12-04).
- **Rejected runtime (user correction, 2026-12-03).** The user rejected this Redux, Apollo and provider code ("doesn't follow how I do things") and the missing `SystemProvider` ("I don't see the system provider"). The runtime must follow the user's method, with a `src/providers/system/SystemProvider` (the pharmacy portal and Keks show the method), written for Foundry and never copied. The session layer above was agent-built; its "frozen" status was an agent constraint, not a user rule. See [[../sources/foundry-portal-runtime-reference-correction|Foundry Portal Runtime Reference Correction]].
- The app's permissions are the union of `user.platformRoles[].permissions`, with `*` and `prefix.*` wildcards.

## Folder Ownership

Its own Yarn project and git repository: first commit `6c88426 feat: foundry admin portal` (2026-12-05), pushed to `Foundry-Ltd/foundry-admin-portal` on GitHub (`main`), at the user's request. Rules for agents live in its `AGENTS.md`; `CLAUDE.md` imports it.

## Commands

`yarn dev` (port 3001), `yarn generate` (backend running at http://localhost:8000), `yarn type-check`, `yarn lint`, `yarn format:check`, `yarn test`, `yarn build`.

## Runtime/Deployment

Live on Netlify (user, 2026-12-12): production `https://foundary-admin-portal.netlify.app`, staging `https://staging-foundry-admin-portal.netlify.app` (the `foundary` spelling is the real hostname). Checked 2026-12-12: both return 200, and each bundle calls its matching API's `/graphql` (production to production, staging to staging). Vite reads `VITE_API_BASE_URL` from `.env` (copied from `.env.default`, which points at the backend's default `http://localhost:8000`), and `vite.config.ts` refuses to build or start without it. Production CORS still refuses the app until the backend's built-in `ADMIN_PORTAL` domain is set: on 2026-12-12 a preflight from the production origin got 400 with no `Access-Control-Allow-Origin`, while the staging origin got 204 from the staging API. Source: [[../sources/foundry-hosting-storage-company-info|Foundry Hosting, Storage And Imperium Company Details]].

Organizations are created here, never in the tenants portal (`createOrganization`, platform permission `organizations.create`). Since 2026-12-13 the first production platform admin is created or promoted by the backend's local, gitignored `scripts/admin_production/createAdministrator.ts` (the user's Bora pattern, run by hand, never committed), which writes to the production database and gives a new account its password from the script's local constants; signing in here still needs the emailed code, so production email must work. The older route (the committed grant script run in the backend container, then "Set or reset password" here) is gone: the user decided on 2026-12-13 to remove `scripts/grantPlatformSuperAdmin.ts` and its yarn commands (committed as backend `374691a` on `chore/remove-grant-script` and pushed, not merged at capture), so the local script is the only grant path (see [[foundry-backend|Foundry Backend]] Durable Conventions, Bootstrap).

CI/CD (GitHub Actions, `.github/`, merged into `develop` through PR #1 and into `main` through PR #2, 2026-12-12): a reusable workflow runs `Install`, `Lint and Format`, `Build Web` (with `.env.default`, since `vite.config.ts` needs `VITE_API_BASE_URL`) and `Test`, gated by one `CI` job; `staging.yml` (`develop`) and `production.yml` (`main`) run CI, build with the repository variable `STAGING_API_BASE_URL` or `PRODUCTION_API_BASE_URL`, upload the bundle, check that the commit is still the branch head, then deploy it with netlify-cli 17.38.1 (secrets `NETLIFY_AUTH_TOKEN`, `NETLIFY_STAGING_SITE_ID`, `NETLIFY_PRODUCTION_SITE_ID`). Netlify began as the agent's default, copied from the Imperium website's workflows; since 2026-12-12 it is the user's live hosting for the portal. Setup steps live in the repository's `.github/CI.md`.

Staging removed from CI (user, 2026-12-23: “remove all the staging cis away and leave only the productions”; on `ci/remove-staging`, uncommitted at capture): `staging.yml` is gone, so a push to `develop` deploys nothing and only `main` deploys, to production. Pull requests to either branch still run CI. The staging site on Netlify itself, its secrets and its variables are the user's to remove.

## Durable Conventions

- Foundry has its own visual identity: UI, colors, typography and layout are not copied from LivelyCura or any other reference project. Those stay references for structure, naming and flows (user directive, 2026-12-02, [[../sources/foundry-own-ui-design-directive|Foundry Own UI Design Directive]]). The Cast identity (concrete grey, Oswald capitals, orange) was rejected on 2026-12-02. The new direction (user pick, 2026-12-02) follows Dribbble's "Mate" by Shakuro: charcoal sidebar, light content, dense crisp tables, slide-over detail, and colour only for status. Other gallery shots and Pinterest are inspiration.
- **Components and data access.** Components render and hooks hold the logic. ESLint bans `@apollo/client` outside hooks, the session layer (`src/apollo`, `src/services`), `App.tsx` and tests. The deep `src/components/<x>` and generated-types import bans were dropped on 2026-12-05 (no reference or owner rule supports them); barrel imports stay a written convention.
- **Requests.** Every request sends `client: ADMIN_PORTAL`, and `Authorization` whenever the store holds a token (`authLink`). Login and password reset run only while logged out, so they go without one; RefreshSession is a plain `fetch` with the client header only.
- **Runtime decisions (user, 2026-12-03, "Adopt all"; never-copy correction the same day).** Both portals follow the user's method, written for Foundry: a `SystemProvider` whose hooks write through `updateAuthentication`, state-only slices, session types from generated GraphQL types, refresh on HTTP 401 inside the errorLink, the backend's 30 s reuse window and a `SystemProvider` hook following other tabs. Names and files are Foundry's own, never copied from a reference. The user approved every remaining step in one run on 2026-12-04 (fix-all correction); all fifteen steps are done (2026-12-05). See [[../sources/foundry-portal-runtime-reference-correction|Foundry Portal Runtime Reference Correction]].
- **Refresh (rework step 4, 2026-12-04).** The Web Lock, the in-lock storage re-read and per-request user pinning are gone; the backend's 30 s reuse window covers two tabs refreshing at once.
  - One refresh runs at a time in a tab, and its callers share it.
  - A RefreshSession answer, a refusal included, counts only while the store still holds the refresh token that was sent; otherwise the store's session (another tab's adopted tokens, or logged out) counts.
  - `errorLink` retries once, through `authLink`, so the retry carries the store's token then.
  - A refusal (HTTP 401/403, or `UNAUTHORIZED`, `FORBIDDEN`, `BAD_REQUEST`, `BAD_USER_INPUT`) clears the cache, then resets the session; no answer, a 5xx or rate limiting keep it. There is no timeout, server-clock renewal or operation list (rework step 5, 2026-12-05).
- **Other tabs (rework step 4, 2026-12-04).** Each tab saves its whole state to `persist:root` (last writer wins). `useSessionFromOtherTabs`, mounted by `SystemProvider`, compares this tab's session with the stored one through `getStoredSessionAction`; newer means a later `tokenExpiresAt`.
  - R1: nothing whole stored while this tab is logged in resets it locally, without sending Logout.
  - R2: a session stored while this tab has no whole session reloads the page.
  - R3, same user: a newer stored session's tokens are adopted; an older one is written over.
  - R4, another user: a newer session reloads the page; an older one is written over.
  - It checks on mount, on `storage` events for `persist:root` and on a back/forward-cache `pageshow`.
  - The tenants portal has the same helpers and hook, line for line, apart from imports.
- **Session data.**
  - The signed-in user is refetched network-only on load.
  - Auth mutations use `no-cache`, and Apollo devtools are off, so no password, code or token is kept in Apollo's cache or mutation store.
  - The password lives only in form state.
- **Logout** (`useLogoutMutation` in `src/hooks`): Logout is sent (refreshed and sent once more on a 401, like any request); a failure shows a red toast; then, whatever the answer, the cache is cleared and the session reset. `useAppAuthentication` is Redux only.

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
  Only controls the API supports appear. Rows open the record's full page for all three registers (slide-overs removed 2026-12-20, below).
- **No slide-overs (user correction, 2026-12-20: "remove the drawers away make them a full view page").** Every record opens on its own page; the row menu's edit items open the page on that editor, and the back link returns to the register as it was left. Supersedes the slide-over choice below. See [[../sources/foundry-admin-no-slide-overs|Foundry Admin No Slide-Overs]].
- **Organization page in tabs (user correction, 2026-12-21: "the org view put them in tabs I don't like how everything is displayed out like that").** Overview (facts, Settings, Status), Apps, Roles and Staff are underline tabs, one on screen at a time, the tab in the URL. User and role pages keep their cards.
- **Slide-overs, toasts and titles (user choices, 2026-12-02; slide-overs superseded 2026-12-20).**
  - Every record slide-over (organizations, users, roles) uses underline tabs, one section at a time, with its actions pinned in a footer. Stacked cards are not used in the drawer.
  - Toasts sit bottom-right, clear of the drawer's header buttons.
  - Page titles are 24px, as in the approved mock.
- **Approved (user, 2026-12-02).** After the slide-over, toast and title changes the user approved the admin screens ("Approved, mock tenants") and moved on to the tenants portal.
- **Page width (user correction, 2026-12-02: "the pages is too limited to the middle open up a bit").** Content fills the width beside the sidebar, with only the gutter (40px on desktop). There is no centred max-width. Create forms alone stop at 80rem (`--form-max`), aligned left, so field rows stay readable.
- **Page width cap (user correction, 2026-12-05: "the size on macbook is okay and that size should restrict for wider screens").** Content is fluid up to `--content-max` (74rem, 1184px: the width beside the full sidebar on the user's 14" MacBook Pro, 1512px less the sidebar and two 40px gutters), then centred. At 1512px nothing changes; at 1920px and on the 3440px ultrawide the page keeps the MacBook width. Same rule in the tenants portal. See [[../sources/foundry-own-ui-design-directive|Foundry Own UI Design Directive]].

## Constraints

- Client-app registration screens (the organization page's Apps card and the slide-over's Apps tab) are committed as `98f44b5` on `feat/client-apps` and pushed 2026-12-13, not merged at capture; they need the backend's `feat/client-apps`. The backend has no user disable and no organization owner or staff view.
- The main JS chunk is over 500 kB. Code splitting is deferred until real screens exist.

## Decisions And Rationale

- Built and reviewed by multi-agent workflows on 2026-12-01 and 2026-12-02: build, a two-lens review, fixes, a parity pass against the tenants portal, then two targeted fix rounds. Each round was verified independently, with mutation checks.
- One router for the app's life; its loaders run again (`revalidate`) when `isLoggedIn` or the platform permissions change. No user id in the key: another user's session reaches a tab only through a reload. The tenants portal rebuilds its router per organization instead. The root route's `errorElement` is `RouteError` with Retry (rework steps 11 and 14, 2026-12-05).
- Organization roles and staff (user, 2026-12-20; on `feat/organization-staff`, uncommitted at capture): Roles and Staff cards on the organization page, gated by `organizations.staff` for changes; the permission editor moved to `src/components` so platform and organization roles share it. See [[../sources/foundry-admin-organization-roles-and-staff|Foundry Admin Organization Roles And Staff]].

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

Verified 2026-12-04 (rework step 4, cross-tab follow): type check, lint, format and build pass; 616 tests pass. 18 of 18 targeted mutants of the hook, refresh and retry were caught, and every mutated file was confirmed restored byte for byte. Not checked in a browser.

Verified 2026-12-05 (rework steps 5 to 15, done in one workflow run): type check, lint, format, build and the design sweep pass; 653 tests pass on repeated runs. 50 of 50 mutants of the session runtime, loaders and `returnTo` were caught. In a browser against an isolated backend: login with the code step, the landing, an expired token refreshed once with every refused request sent again, two tabs adopting one refresh and following one logout, logout revoking the session on the server, a user without a permission sent away from a gated route, and the route error page. An independent pre-push review found no behaviour bugs; its one admin finding (a reset-password gate test that could not fail) was fixed and shown to fail against broken code.

## Evidence

- Repository: `/Users/acazumah/Documents/Foundry/Foundry-admin-portal`.
- [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]].

## Contradictions

- None recorded.

## Confidence

High for the session foundation (tested and verified in a browser); medium overall, since no business screens exist yet.

Known low-severity edge (since rework step 4): if another tab saves its still-signed-in state after this tab logged out but before it heard of the logout, this tab reloads into the ended session. Its first request then gets a 401, the refresh is refused, and it lands on login. Every tab settles logged out.

## Open Questions

- Hosting resolved 2026-12-12: Netlify, on the hostnames in Runtime/Deployment. Production use waits on the backend's `ADMIN_PORTAL` CORS domain.
- Whether to move refresh tokens out of `localStorage` (for example to an httpOnly cookie) before production.
