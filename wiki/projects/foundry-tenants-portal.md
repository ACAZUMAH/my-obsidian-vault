---
type: project
status: active
created: 2026-12-02
updated: 2026-12-02
tags: [project, foundry, tenants-portal, multi-tenant, react, vite]
sources:
  - ../sources/foundry-own-ui-design-directive.md
  - ../sources/foundry-admin-and-tenants-portal-directive.md
confidence: medium
---

# Foundry Tenants Portal

## Summary

The tenants portal (`/Users/acazumah/Documents/Foundry/Foundry-tenants-portal`, built-in client `TENANTS_PORTAL`) is the one management system that every organization's staff share on [[foundry-backend|Foundry Backend]]. [[imperium-vault-guard|Imperium Vault Guard]] staff are the first users. It mirrors [[livelycura-pharmacy-portal|LivelyCura Pharmacy Portal]] (SERLP), trimmed to a foundation:

- login and password set/reset;
- the organization switcher and the no-workspace page;
- the app shell;
- an Organization overview that proves the organization-scoped permission path end to end.

## Purpose

The shared tenant management system, from the user directive of 2026-12-01 in [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]]. Platform roles never open it.

## Stack

Same as [[foundry-admin-portal|Foundry Admin Portal]]: React 19, Vite 6, Mantine 9, Apollo Client 3, Redux Toolkit with redux-persist, React Router 7, React Hook Form and Yup (Formik removed and banned), and Vitest. It also uses `@mantine/modals`.

## Architecture

- **Folders.** Feature folders are `src/<area>/<feature>/`, each with its screen, `components/`, `hooks/`, `interfaces/` and `__tests__/`.
- **Startup.** `SystemProvider` refetches `me` and the active organization.
- **Organization switcher.** It lists `me.employeeAt`. The active organization persists; if it is gone, the first listed one is used; if there is none, the user goes to `/no-workspace`.
- **Permissions.** They come from the active organization's `organizationRoles[].permissions` for that employee. Platform roles never count.
- **Organization scope** travels only in operation arguments (`useAppMode()`); there is no organization header.

## Folder Ownership

Its own Yarn project and git repository (no commits yet). Rules for agents live in its `AGENTS.md`; `CLAUDE.md` imports it.

## Commands

`yarn dev` (port 3002), `yarn generate`, `yarn type-check`, `yarn lint`, `yarn format:check`, `yarn test`, `yarn build`.

## Runtime/Deployment

Not deployed. `VITE_API_BASE_URL` handling is the same as Foundry admin's. Production CORS refuses the app until the backend's built-in `TENANTS_PORTAL` domain is set.

## Durable Conventions

- Foundry has its own visual identity: UI, colors, typography and layout are not copied from LivelyCura or any other reference project. Those stay references for structure, naming and flows (user directive, 2026-12-02, [[../sources/foundry-own-ui-design-directive|Foundry Own UI Design Directive]]). The Cast identity (concrete grey, Oswald capitals, orange) was rejected on 2026-12-02. The new direction (user pick, 2026-12-02) follows Dribbble's "Mate" by Shakuro: charcoal sidebar, light content, dense crisp tables, slide-over detail, and colour only for status. Other gallery shots and Pinterest are inspiration.
- **Approved design (user, 2026-12-02: "Approved, build it").** The mock is `design-inspo/tenants-mock.html`. It uses the Foundry admin look:
  - an organization switcher at the top of the sidebar (tile, name, your role);
  - sidebar groups per app (Organization > Overview); the Home launcher is dropped and the index opens the first app;
  - the Overview page: a breadcrumb, then the tile, the name and a status pill; then Details, Locale and Your access cards (your roles and permissions there);
  - a centred-card No workspace page with Sign out and Check again, and the admin sign-in card labelled "Workspace";
  - only what the API supports: staff can read their own organization and rename themselves. There is no edit on the organization.
  The code follows the user's standard, as Foundry admin's does.
- **Session handling** is the same as [[foundry-admin-portal|Foundry Admin Portal]]: Web Lock `foundry-tenants-portal:refresh`, re-read inside the lock, a 15 s timeout, the server-clock offset, cross-tab following, retries only for the user who sent the request, no-cache auth mutations and devtools off.
- **Refresh keeps the workspace.** Every login, refresh and `me` selects the same user fragment, including `employeeAt`, and the reducer merges. A refresh therefore never wipes the organizations or the active organization.
- **Cache on session change.** The Apollo cache is cleared when the session ends, and reset (refetched) when another user's session replaces it.
- **Return paths.** `returnTo` is never `/login`, `/reset-password` or `/no-workspace`, and it is checked again after dot segments collapse.

## Constraints

- **Built (2026-12-03).** The tenants portal was rebuilt to the approved mock and the user's code standard, with Foundry admin as the model:
  - a sidebar topped by the organization switcher, whose menu always opens and leads to the overview;
  - the Organization overview;
  - sign in, password reset and No workspace;
  - React Hook Form;
  - `src/structure.test.ts`, naming tests and ESLint import bans (checked by `importBans.test.ts`).
  The frozen session and workspace files are byte-identical. 417 tests pass. Sign-in, the overview, switching organizations, dark mode and the phone layout were checked in a browser against the seeded backend.
- An owner's access card reads "Every permission in this organization": the backend's Owner role holds `*`. Permission names come from a local map, because tenants cannot read the permission catalog (a backend gap).
- The "System" tag on system roles needs `isSystem` in the frozen session fragment; this awaits the user's decision.
- No staff management, business modules or i18n yet. The main JS chunk is over 500 kB.

## Decisions And Rationale

- Built through the same multi-agent build, review, parity and fix workflows as Foundry admin.
- No organization header: tenant scope travels in arguments, so the backend's `requirePermission` resolves the organization from the record or from `organizationId`.

## Verification Expectations

Verified 2026-12-01 against an isolated backend, in a real browser:

- A platform admin's account is refused.
- An owner of two organizations logs in.
- The Organization overview loads through the organization-scoped permission.
- Switching organizations works.
- Refreshing an expired token keeps `employeeAt` and the active organization.
- Two tabs share one session: a tab adopts another tab's rotated token with no write-back of the retired one, and a logout in one tab logs the other out.
- The server refuses the old refresh token after logout.

Verified again 2026-12-02 after the final fixes.

Checks (2026-12-02): type check, lint, format and build pass. 154 tests pass, ten consecutive runs are green, and mutants of each layer of the cross-user retry guard and the logout user check are all caught.

## Evidence

- Repository: `/Users/acazumah/Documents/Foundry/Foundry-tenants-portal`.
- [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]].

## Contradictions

- None recorded.

## Confidence

High for the session and workspace foundation; medium overall, since no business modules exist yet. It shares Foundry admin's two low-severity logout edges.

## Open Questions

- Staff invitations and organization roles beyond `Owner`.
- Production domain and hosting.
