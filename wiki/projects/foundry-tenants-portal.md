---
type: project
status: active
created: 2026-12-02
updated: 2026-12-22
tags: [project, foundry, tenants-portal, multi-tenant, react, vite]
sources:
  - ../sources/customer-onboarding-and-tenants-revision.md
  - ../sources/foundry-own-ui-design-directive.md
  - ../sources/foundry-admin-and-tenants-portal-directive.md
  - ../sources/foundry-hosting-storage-company-info.md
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

The shared tenant management system, from the user directive of 2026-12-01 in [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]]. Platform roles never open it, and organizations are not created here: Foundry admin creates them (`createOrganization`, platform permission `organizations.create`).

## Stack

Same as [[foundry-admin-portal|Foundry Admin Portal]]: React 19, Vite 6, Mantine 9, Apollo Client 3, Redux Toolkit with redux-persist, React Router 7, React Hook Form and Yup (Formik removed and banned), and Vitest. It also uses `@mantine/modals`.

## Architecture

- **Folders.** Feature folders are `src/<area>/<feature>/`, each with its screen, `components/`, `hooks/`, `interfaces/` and `__tests__/`.
- **Startup.** `SystemProvider` refetches `me` (`CurrentUser`) and the active organization, and mounts `useAccessRecheck` (rework step 3, 2026-12-04): `CurrentUser` is asked again on window focus, on the tab being shown, and on a `FORBIDDEN` answer (heard by `accessRefusalLink`, in front of `errorLink`), at most once per 30 s; every answer reaches the session, so a revoked organization role stops counting without a reload. It also mounts `useSessionFromOtherTabs` (Session handling, below).
- **Organization switcher and lost access (rework steps 5 to 15, 2026-12-05).** The switcher and the access-lost page live in `src/switcher/` (`organizationSwitcher/`, `accessLost/`). Login opens the first organization listed. When `CurrentUser` no longer lists the open organization, the session records it as `lostOrganization` and the user sees `/access-lost` (names the organization, lists the remaining ones, offers Sign out); picking one makes it active. There is never a silent switch. With no organization at all the user goes to `/no-workspace`.
- **Permissions.** They come from the active organization's `organizationRoles[].permissions` for that employee. Platform roles never count.
- **Organization scope** travels only in operation arguments (`useAppMode()`); there is no organization header.

## Folder Ownership

Its own Yarn project and git repository: first commit `dd29d89 feat: foundry tenants portal` (2026-12-05), pushed to `Foundry-Ltd/foundry-tenants-portal` on GitHub (`main`), at the user's request. Rules for agents live in its `AGENTS.md`; `CLAUDE.md` imports it.

## Commands

`yarn dev` (port 3002), `yarn generate`, `yarn type-check`, `yarn lint`, `yarn format:check`, `yarn test`, `yarn build`.

## Runtime/Deployment

Live on Netlify (user, 2026-12-12): production `https://foundry-tenats-portal.netlify.app`, staging `https://staging-foundry-tenants-portal.netlify.app` (the `tenats` spelling is the real hostname). Checked 2026-12-12: both return 200, and each bundle calls its matching API's `/graphql` (production to production, staging to staging). Vite reads `VITE_API_BASE_URL` from `.env` (copied from `.env.default`, which points at the backend's default `http://localhost:8000`), and `vite.config.ts` refuses to build or start without it. Production CORS still refuses the app until the backend's built-in `TENANTS_PORTAL` domain is set: on 2026-12-12 a preflight from the production origin got 400 with no `Access-Control-Allow-Origin`. Source: [[../sources/foundry-hosting-storage-company-info|Foundry Hosting, Storage And Imperium Company Details]].

CI/CD (GitHub Actions, `.github/`, merged into `develop` through PR #2 and into `main` through PR #3, 2026-12-12): a reusable workflow runs `Install`, `Lint and Format`, `Build Web` (with `.env.default`, since `vite.config.ts` needs `VITE_API_BASE_URL`) and `Test`, gated by one `CI` job; `staging.yml` (`develop`) and `production.yml` (`main`) run CI, build with the repository variable `STAGING_API_BASE_URL` or `PRODUCTION_API_BASE_URL`, upload the bundle, check that the commit is still the branch head, then deploy it with netlify-cli 17.38.1 (secrets `NETLIFY_AUTH_TOKEN`, `NETLIFY_STAGING_SITE_ID`, `NETLIFY_PRODUCTION_SITE_ID`). Netlify began as the agent's default, copied from the Imperium website's workflows; since 2026-12-12 it is the user's live hosting for the portal. Setup steps live in the repository's `.github/CI.md`.

## Durable Conventions

- Foundry has its own visual identity: UI, colors, typography and layout are not copied from LivelyCura or any other reference project. Those stay references for structure, naming and flows (user directive, 2026-12-02, [[../sources/foundry-own-ui-design-directive|Foundry Own UI Design Directive]]). The Cast identity (concrete grey, Oswald capitals, orange) was rejected on 2026-12-02. The new direction (user pick, 2026-12-02) follows Dribbble's "Mate" by Shakuro: charcoal sidebar, light content, dense crisp tables, slide-over detail, and colour only for status. Other gallery shots and Pinterest are inspiration.
- **Approved design (user, 2026-12-02: "Approved, build it").** The mock is `design-inspo/tenants-mock.html`. It uses the Foundry admin look:
  - an organization switcher at the top of the sidebar (tile, name, your role; the role was dropped by user correction on 2026-12-05);
  - sidebar groups per app (Organization > Overview); the Home launcher is dropped and the index opens the first app;
  - the Overview page: a breadcrumb, then the tile, the name and a status pill; then Details, Locale and Your access cards (your roles and permissions there);
  - a centred-card No workspace page with Sign out and Check again, and the admin sign-in card labelled "Workspace";
  - only what the API supports: staff can read their own organization and rename themselves. There is no edit on the organization.
  The code follows the user's standard, as Foundry admin's does.
- **Runtime follows the reference (user correction, 2026-12-03).** The user rejected the Redux, Apollo configuration and provider code described below ("doesn't follow how I do things"). `src/redux`, `src/services/apolloClient.ts`, `src/apollo` and `src/providers/system` must follow the user's method (which the pharmacy portal shows), written for Foundry and never copied (third-repeat correction, same day); Foundry's rotating refresh token justifies the behavior it needs, not a foreign structure. The earlier "frozen" status of these files was an agent constraint, not a user rule. See [[../sources/foundry-portal-runtime-reference-correction|Foundry Portal Runtime Reference Correction]].
- **Runtime decisions (user, 2026-12-03, "Adopt all").** The tenants portal follows the same method as admin, in Foundry's own names: the access token is refreshed on HTTP 401 inside the errorLink, the backend has a 30 s reuse window for a just-retired refresh token, and a `SystemProvider` hook follows other tabs' storage writes. A lost organization is shown to the user, never a silent switch. The user approved every remaining rework step in one run on 2026-12-04 (fix-all correction); all fifteen steps are done.
- **Session handling (rework steps 4 to 15, 2026-12-05)** is line for line [[foundry-admin-portal|Foundry Admin Portal]]'s, apart from names: refresh only on HTTP 401 inside `errorLink` in `src/services/apolloClient.ts`, one shared refresh per tab, RefreshSession selecting and updating only the three token fields, its answer counting only while the store still holds the sent refresh token, a refusal (HTTP 401/403 or `UNAUTHORIZED`, `FORBIDDEN`, `BAD_REQUEST`, `BAD_USER_INPUT`) clearing the cache then resetting. No Web Lock, timeout, server-clock offset, operation list or renewal before expiry. `useSessionFromOtherTabs` follows other tabs with rules R1 to R4. No-cache auth mutations and Apollo devtools off stay (deliberate privacy choices).
- **Logout drops everything, the active organization included (user decision, 2026-12-04: "one they logout the logout why do you want to keep their active org for. most users are always going to be in one org").** `useLogoutMutation` (`src/hooks`) sends Logout, shows a red toast if it fails, then clears the Apollo cache and resets the slice to its initial state whatever the server answered.
- **Refresh keeps the workspace.** The slice's `update` is a plain spread, and a refresh updates only `token`, `refreshToken` and `tokenExpiresAt`, so the user, `employeeAt` and the active organization stay. Login and `me` select the one session fragment, which now includes roles' `isSystem`.
- **Cache on session change.** The Apollo cache is cleared only where a session ends (logout, a refused refresh, another tab's logout), always before the reset. Another user's session reaches a tab only through a reload.
- **Return paths.** `returnTo` accepts only same-origin paths, checked again after dot segments collapse, and never `/login` or `/reset-password`. `/no-workspace` and `/access-lost` sit behind `requireLoginIn` only and send a user who does have a workspace on to "/" themselves.
- **Page width cap (user correction, 2026-12-05).** As in [[foundry-admin-portal|Foundry Admin Portal]]: content is fluid up to `--content-max` (74rem, the MacBook width), then centred on wider screens.
- **Switcher reworked (user, 2026-12-05: "the org switcher at the side bar of the tenants portal is not nice rework it").** The switcher sits on the charcoal without a frame (it fills on hover and while open), shows the organization's monogram in the sidebar's deep hues (`--color-sidebar-monogram-*`, a deep tile with a light ink) and the name, with no role on the button or the menu rows (user correction, 2026-12-05: "I don't fucking want no role at the org switcher"; the agent had restored the mock's role line). Its menu is as wide as the sidebar's content, so it stays inside the sidebar and keeps that width in the phone drawer, with a shorter hint. Behaviour and keyboard handling are unchanged. Not yet shown to the user for approval.
- Customer portal hand-offs (2026-12-17, P1 of the [[imperium-customer-portal|Imperium Customer Portal]] rebuild, on `feat/customer-portal-invite`, uncommitted): a customer's page carries a Portal account card (No account, Not invited, Invited, Active; Invite to the portal or Send the invitation again, confirmed in place, `customers.update`) and Book a delivery in its header (`deliveries.create`, an active customer), which opens the deliveries register filled in through router state (`bookFor`, read once) and sends the customer's `customerId`. A delivery reaches a customer's portal only through that link: before it, staff had no way to set `customerId`, a gap found in the end-to-end browser run, not by the tests.

## Constraints

- **Built (2026-12-03).** The tenants portal was rebuilt to the approved mock and the user's code standard, with Foundry admin as the model:
  - a sidebar topped by the organization switcher, whose menu always opens and leads to the overview;
  - the Organization overview;
  - sign in, password reset and No workspace;
  - React Hook Form;
  - `src/structure.test.ts`, naming tests and ESLint import bans (checked by `importBans.test.ts`).
  The session and workspace files were left byte-identical (an agent freeze, later rejected by the user). 417 tests pass. Sign-in, the overview, switching organizations, dark mode and the phone layout were checked in a browser against the seeded backend.
- An owner's access card reads "Every permission in this organization": the backend's Owner role holds `*`. Permission names come from a local map, because tenants cannot read the permission catalog (a backend gap).
- The "System" tag on system roles shows: the session fragment selects `isSystem` since rework step 8 (2026-12-05).
- No staff management, business modules or i18n yet. The main JS chunk is over 500 kB.

## Decisions And Rationale

- Media library (slice 4a, built 2026-12-14 on `feat/media-library`, committed 2026-12-15 as `d0a19d1`, not pushed at capture): Media > Library at `/media/library` uploads, searches, pages, edits and deletes images in place, one panel at a time; `InlineConfirm` and `useEditButtonFocus` moved to shared folders with their second owner, and `EmptyState` and `usePendingFocus` arrived. 513 tests pass; checked in a browser against the harness in light, dark and phone layouts.
- Catalog > Categories (collections slice, built and verified 2026-12-14 on `feat/media-library` on top of slice 4a, committed 2026-12-15 as `3e0b0ae`, not pushed at capture): the `catalog` domain at `/catalog/categories`, between Organization and Media in the sidebar, keeps the categories the organization's website shows, in order: a new category card (name, optional slug, summary), rows with Edit, Publish or Unpublish, Move up and Move down, and Delete (`InlineConfirm`), and an in-place editor with the description, material, listing summary, details (`useFieldArray`), SEO description and a photo picker. The picker (`GetMediaChoices`, named apart from the library's `GetMedia`) chooses an image from the media library, needs `media.read`, opens the library in a new tab for uploads so an open edit is kept, and asks again when the window is back in front. A move holds the order sent until the answer and stays off while the list is read again (a category just added is not yet on screen, and the API refuses an order that leaves one out). 620 tests pass and the impeccable sweep reports 0.
- Both slices committed 2026-12-15 on `feat/media-library` as `d0a19d1` (media library, checked alone) and `3e0b0ae` (catalog); not pushed at capture.
- Enquiries inbox (user, 2026-12-15, "Adopt all"): Enquiries > Inbox, second in the sidebar, reuses admin's register kit (status tabs with counts, a kind filter, search, a dense table, rows per page and paging, filters kept in the URL) with a separate record page per enquiry, as the tenants portal follows admin's standard; no slide-over. Statuses are New, In progress and Closed, with Mark in progress, Close, Reopen and a confirmed permanent delete, each under its own `enquiries.*` permission. Dates show in the organization's time zone, which joins the session fragment.
- Phone numbers (2026-12-15, after the user's correction that `awesome-phonenumber` is their standard and agents should know it): `src/helpers/phoneNumbers.ts` (`validatePhoneNumber`, `getPhoneNumberWithCode`, `formatPhoneNumber`, `getExamplePhoneNumber`). The contact details editor takes a number as dialled in the organization's country (its `countryCode`, which joins the session fragment) or with its code, and sends E.164; the contact card, the editor and an enquiry's record show every number with its country code ("+44 20 7946 0958"; user correction 2026-12-15, replacing a first version that showed the organization's own numbers in national form), while `tel:` links keep E.164. The inbox's topic also takes a whole line on phones (`wideOnPhone` on `DataTable` columns). Uncommitted at capture.
- Operations screens (user, 2026-12-15: “everything should have be working, appointment, requesting storage, tracking delivery, customers, kyc, and each collections should have had test products and the ask availability removed”), committed 2026-12-15 as `6153bc6` on `feat/media-library` with the enquiries inbox and the register kit, not pushed at capture: Catalog > Products (register and record page; prices in the organization's currency as minor units, weight and fineness as scaled integers), Appointments > Schedule (confirm and reschedule on the organization's clock, complete, cancel, reopen), Storage > Requests (next steps and Set status), Deliveries > Tracking (book, edit, Add update with a public note customers see), Customers > Directory and KYC reviews (customer record with in-place editors, KYC card with upload, accept or reject with a note, status, history, signed document links, and an Activity card). Add as customer links an appointment's or storage request's visitor; `LinkedCustomer` and `useLinkedCustomerFocus` moved to shared folders with their owners. 1306 tests pass and the impeccable sweep reports 0; checked in a browser against the harness, including a logistics-only login that sees only Deliveries and is sent back from other routes.
- React Hook Form lesson (2026-12-14): a component's `form.formState` is the render snapshot of the component that called `useForm`, and it refreshes only for keys something has read. A form that outlives its fields (the upload card's form lives in the screen hook) can show errors that were already cleared while nothing displayed them: the mount-time `trigger` then `clearErrors` left "Enter the image’s name." on the card's first opening. Fields components of such a form read errors with `useFormState({ control })`, which starts from the form's current state.
- Built through the same multi-agent build, review, parity and fix workflows as Foundry admin.
- No organization header: tenant scope travels in arguments, so the backend's `requirePermission` resolves the organization from the record or from `organizationId`.
- Screens revision (user, 2026-12-17): every create screen is its own page, never a card above its register; the KYC reviews tab is removed; the Customers group is labelled CRM and its Directory entry is Customers; the Media > Library tab and its code are removed. Billing, billing history, transactions and orders are still missing. Source: [[../sources/customer-onboarding-and-tenants-revision|Customer Onboarding And Tenants Portal Revision]].
- Screens revision built (R1, 2026-12-17, on `feat/customer-portal-invite`, uncommitted at capture): the CRM group (Customers, Enquiries, Appointments, Storage requests) lives under `/crm`, with the old paths redirecting; new customers, deliveries, categories and products are added on their own pages (`/crm/customers/new`, `/deliveries/tracking/new`, `/catalog/categories/new`, `/catalog/products/new`), each guarded by the register's read and create permissions, Cancel going back when the register opened the page; the KYC reviews tab and the media library screen are gone. A category's or a product's photo is uploaded from its form: the file is checked as it is chosen (JPEG, PNG or WebP, up to 5 MB), uploaded only on Save (so Cancel stores nothing), and the uploaded photo replaces the file in the form so a save refused afterwards never uploads it twice. The upload mutation shows only the red toast, since the save that follows reports the outcome. 152 test files and 1235 tests pass, with type-check, lint, format, the build and the impeccable sweep clean. A browser run against the e2e backend confirmed a real upload end to end. It also caught a shared field group's `autoFocus` that put focus in a new record page's first field, against the no-mount-focus rule the other create pages follow.
- Onboarding data built (R2, 2026-12-18, on `feat/customer-portal-invite`, uncommitted at capture): a storage request's page lists its items, each weight and declared value a total for the item, never multiplied by its pieces; a customer's page edits the ID type, ID number and next of kin; Book a collection, on the customer's page and on a linked storage request, stays off until KYC is verified and hands the new delivery page the customer and the storage request; Invite to the portal is offered from a linked storage request too; the KYC card labels `submittedAt` "First document". 153 test files and 1284 tests pass; a browser run against the local backend booked a collection that carried its storage request.
- Shipping and tracking built (R3, 2026-12-18, on `feat/customer-portal-invite`, uncommitted at capture): the Deliveries group became Shipments (`src/shipments`: register, new shipment, a shipment's page, and the waybill and tracking print pages outside the shell), while the code keeps the API's `Delivery*` names and `deliveries.*` keys; the old `/deliveries` paths redirect. A new shipment has Shipper and Receiver cards with "Use our vault" and "Use the customer" and an optional Booked at; a shipment's page edits each card in place, adds updates with a time, place and handler, and marks one as a mistake (struck through, kept). The waybill prints three A4 copies with an in-house Code 128 barcode, no dependency. Lessons from the run: retired paths redirect from a component, not a loader, because React Router strips the hash from a loader's request, and for the same reason the login guard's `returnTo` reads the hash from the address bar while it shows the same path and query (fixed after R3, user: "Fix returnTo hash"); a gold shipment's weight in kilograms is never rounded (1.2505 kg); a button turned off while pending sets its focus flag before the await. 164 test files and 1347 tests pass, `impeccable detect` is clean, and a browser run covered every screen and the redirects.
- Orders and billing built (R4, 2026-12-19, on `feat/customer-portal-invite`; R1 to R4 committed and pushed there as `0521d44` on the user's word, not merged): the Orders group, the Billing group (Invoices, Payments, Deposits), New order, New invoice, Bill storage, Record deposit, the order, invoice and deposit pages, an invoice's A4 print page, a customer's Billing card, the Overview's Billing settings card and a product's VAT rate. A review found nine issues, each fixed test first. Reusable lessons: Apollo's `MockedProvider` hands back every field a mock returns while the API answers only what the document selects, so a toast reading an unselected field (an order's `reference`) passed its test and failed in the app; the order page's test server now cuts each answer to its document's selection. An in-place panel closes when the record no longer allows it (confirmed, paid or voided elsewhere), not only when a permission goes, and a refusal meaning the record moved on (`CONFLICT`, an over-balance `BAD_REQUEST`) reads it again. Where a first save turns a `null` query into a record, the card shows loading until the reread answers rather than awaiting the refetch, which the code standard bans. An amount takes a comma only between thousands, so "7,5" is refused, not read as 75. 193 test files and 1,575 tests pass. A read-only browser run on the user's own sign-in (2026-12-19) found every R4 screen rendering with no console errors: the four registers in their empty states, the four create forms, the Billing settings card and a customer's Billing card. The write flows (confirm, cancel, pay, void, fulfil, bill storage) were not run there, since they would create records in the user's database.
- Scheduled billing, notifications and support (user, 2026-12-20; not built at capture): monthly storage billing runs from an hourly in-process check for organizations that switch on "Bill storage automatically" in Billing settings, billing the previous month from the 1st in the organization's time zone (manual Bill storage stays); the customer portal gets an in-app notification feed with read and unread plus email for important events; support is threaded tickets the customer opens and staff answer from a tenants Support inbox (open, answered, closed; no attachments). See [[../sources/customer-onboarding-and-tenants-revision|Customer Onboarding And Tenants Portal Revision]].
- Support tickets built 2026-12-22 (branch `feat/customer-support` in the three Foundry repositories): staff answer from CRM > Support, with the number of open tickets in the sidebar, updating live over one WebSocket. It needs the `supportTickets.read` and `supportTickets.update` permissions, which only the Owner role has until a role is given them.
- Staff can do the whole KYC (user, 2026-12-22: it “shouldn't be on the customer onboarding only”; built on `feat/customer-support`, uncommitted at capture): the new customer page takes the profile picture, the ID and its copy, proof of address and the next of kin, and sends a complete application to review as the customer is added, so the customer portal never asks for it. The customer's page changes any of it later, has a Profile picture card, and offers Submit for review. A shipment's tracking number has an Edit until the shipment moves on from Shipping initiated. Source: [[../sources/customer-onboarding-and-tenants-revision|Customer Onboarding And Tenants Revision]].
- Bill storage automatically built (2026-12-20, `feat/scheduled-storage-billing` from develop, uncommitted at capture): a switch in the Overview's Billing settings editor, controlled with `useController` because Mantine's `Switch` keeps its own checked state, and a Storage billing line on the card (by hand, or automatic with the last month billed); `formatMonth` moved to `src/helpers`. 193 test files and 1,578 tests pass, the build passes, and the editor was viewed on the user's running portal without saving. See [[../sources/scheduled-storage-billing-build-correction|the build correction]].
- Email brand card (user, 2026-12-20; `feat/organization-email-brand` from develop, uncommitted at capture): the Overview's Email brand card (organization.update to edit) sets the header, header text, accent and background colours of the organization's emails with Mantine `ColorInput`s held by `useController`, sent whole as `emailBrand` (blank colours standard, all blank `null`). See [[../sources/imperium-email-colours-per-organization-brand|the email colours decision]].
- Printed invoice (user, 2026-12-22: “the receipts are still wrong … including the company logo and name nicely”; on `feat/weight-units`, uncommitted at capture): one A4 document with the organization's logo beside its name and address, Bill to beside the issue and due dates, what is due, the lines, the payments received and how to pay; VAT appears only when a line carries it. The customer portal prints the same document; change both together. New invoice has an Issue date, and an invoice's page has Change issue date.
- Vault number and date of deposit (user, 2026-12-22: “inputs which is different from the created at”): Record deposit and Edit details take both, and the deposit's page shows Created apart from the date of deposit. Pushed on `feat/weight-units` as `bd8df7e` with the invoice work; not merged at capture.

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

Verified 2026-12-04 (rework step 4, cross-tab follow): type check, lint, format and build pass; 446 tests pass. 4 UI tests fail (Avatar, MainLayout and two OrganizationSwitcher tests), caused by concurrent component edits outside step 4. 21 of 21 targeted mutants were caught, plus a check that the refresh-race test fails on the old code. Not checked in a browser. The 2026-12-01 two-tab check above describes the old Web Lock design.

Verified 2026-12-05 (rework steps 5 to 15, done in one workflow run): type check, lint, format, build and the design sweep pass; 356 tests pass on repeated runs (the four UI failures above are gone). 55 of 55 mutants of the session runtime, workspace check, loaders and `returnTo` were caught. In a browser against an isolated backend: login with the code step, landing on the first organization's overview, an expired token refreshed once with every refused request sent again, two tabs adopting one refresh and following one logout, switching organization, access removed leading to `/access-lost` and picking a remaining organization there, logout revoking the session on the server, and the route error page. An independent pre-push review found no behaviour bugs; its three findings (tests that could not fail) were fixed and each shown to fail against broken code.

## Evidence

- Repository: `/Users/acazumah/Documents/Foundry/Foundry-tenants-portal`.
- [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]].

## Contradictions

- None recorded.

## Confidence

High for the session and workspace foundation; medium for the business modules (CRM, shipments, catalog, orders and billing), which are built and tested but uncommitted, the R4 screens walked read-only in a browser, their write flows not yet run. It shares Foundry admin's two low-severity logout edges.

## Open Questions

- Staff invitations and organization roles beyond `Owner`.
- Hosting resolved 2026-12-12: Netlify, on the hostnames in Runtime/Deployment. Production use waits on the backend's `TENANTS_PORTAL` CORS domain.
- Direction (user, 2026-12-12): finish everything on the tenants portal first; the [[imperium-customer-portal|Imperium Customer Portal]] is built and linked after it.
