---
type: project
status: active
created: 2026-12-01
updated: 2026-12-31
tags: [project, imperium-vault-guard, customer-portal, frontend, react]
sources:
  - ../sources/imperium-react-email-status-notifications-correction.md
  - ../sources/customer-onboarding-and-tenants-revision.md
  - ../sources/imperium-vault-guard-platform-brief.md
  - ../sources/imperium-website-redesign-directive.md
  - ../sources/foundry-hosting-storage-company-info.md
  - ../sources/imperium-customer-portal-rebuild-decisions.md
  - ../sources/imperium-customer-portal-design-direction.md
  - ../sources/imperium-customer-portal-design-round-2.md
confidence: medium
---

# Imperium Customer Portal

## Summary

The signed-in customer application of [[imperium-vault-guard|Imperium Vault Guard]]. Today it is the prototype behind the live imperiumvaultguard.com; it is to be rebuilt in place on the family web stack against [[foundry-backend|Foundry Backend]].

## Purpose

After the rebuild: sign-up and sign-in, KYC, cart and checkout, purchases, stored assets, deposit requests, storage agreements, billing and invoices, payments, withdrawals, notifications and support.

## Stack

Current (2026-12-01): Vite 6, React 18, TypeScript 5.6, Mantine 7, Redux Toolkit with redux-persist, React Router 7, Supabase client; Apollo Client and Sanity installed but unused. Yarn. Build output goes to `../live`. Package name is still `findjobs`.

Rebuild (P0 built and verified 2026-12-17 on `feat/rebuild`, from `main` `c1eb6f9`, uncommitted at capture): package `imperium-customer-portal`; Vite 6, React 19, TypeScript strict, Mantine 9 with CSS modules, Apollo Client 3 with GraphQL Codegen (generated types committed), Redux Toolkit with redux-persist for the session only, React Router 7, Vitest 2 with jsdom and Testing Library; Newsreader and Geist from Fontsource; Yarn 1 (lockfile seeded from the tenants portal); dev port 3003. Written with the method of the [[foundry-tenants-portal|Foundry Tenants Portal]], never copied from it.

## Architecture

Current: feature folders directly under `src` (`home`, `buy`, `cart`, `deposit`, `payment`, `billing`, `tracking`, `contacts`, `about`, `user`, `login`), with hooks calling Supabase tables from the browser and client-side route protection.

## Folder Ownership

Rebuild: `src/app` (providers), `src/apollo` (cache policies), `src/asset/css` (`tokens.css` holds every colour, typeface, radius and duration), `src/authentication`, `src/components` (`AppLoader`, `Conditional`), `src/constants` (with `themes/` mapping Mantine onto the tokens), `src/hooks`, `src/interfaces` (with generated `graphql/`), `src/layouts/auth`, `src/providers` (`system/` keeps tabs on one session), `src/redux`, `src/router`, `src/services/apolloClient.ts`. Feature folders join at the `src` root; no `shared`, `common` or `utils` folders (`src/structure.test.ts` and `src/namingConventions.test.ts` enforce the family rules). The repository carries `AGENTS.md` (with `CLAUDE.md` pointing to it), `PRODUCT.md` and `DESIGN.md` in Impeccable's schemas.

## Commands

Current: `yarn dev`, `yarn build`, `yarn lint`, `yarn preview`.

Rebuild: `yarn generate` (from a running backend; `GRAPHQL_SCHEMA` overrides the URL), `yarn type-check`, `yarn lint`, `yarn format:check`, `yarn test` (on the laptop `--minWorkers=1 --maxWorkers=2`; Vitest 2 rejects `--maxWorkers` alone), `yarn build`. `vite.config.ts` refuses to start or build without `VITE_API_BASE_URL`.

## Runtime/Deployment

Current site serves imperiumvaultguard.com; hosting details not inspected. The prototype's `main` has no GitHub workflows.

Rebuild: the family CI/CD shape (`ci.yml` and `ci_reuseable.yml` with install, lint-format, build, test and a gating `CI` job; `staging.yml` on `develop`, `production.yml` on `main`; Netlify deploy jobs; `STAGING_API_BASE_URL`/`PRODUCTION_API_BASE_URL` variables; `NETLIFY_AUTH_TOKEN`, `NETLIFY_STAGING_SITE_ID`, `NETLIFY_PRODUCTION_SITE_ID` secrets), documented in `.github/CI.md`. The production site carries `account.imperiumvaultguard.com`. Until P1 is live, `main` keeps the prototype and the rebuild deploys from `develop` to staging only; the `develop` to `main` pull request is the cut-over. Superseded in part (user, 2026-12-19, verbatim): "the customer portal will not have staging on production so take note". Read as: the customer portal gets no staging environment, only production. On the user's word ("Remove staging", 2026-12-19) `staging.yml` was deleted and `.github/CI.md`, `ci.yml` (pull requests to `main` only) and AGENTS.md now describe production alone: one Netlify site, `PRODUCTION_API_BASE_URL`, `NETLIFY_AUTH_TOKEN` and `NETLIFY_PRODUCTION_SITE_ID`, the `production` environment. The rebuild (`feat/rebuild`, pushed 2026-12-19) reaches production only through its pull request to `main`, the cut-over.

## Durable Conventions

- Rebuild in place on a branch in the same repository (user decision, 2026-12-01); drop the Supabase data code. The crest logo and the old look are no longer kept: the brand is replaced with a new identity and logo (user, 2026-12-05, [[../sources/imperium-website-redesign-directive|Imperium Website Redesign Directive]]).
- The public marketing site moves to a separate website application.
- Rebuild decisions (user, 2026-12-16): the first release is account plus what staff already manage (sign-up and sign-in, profile, KYC uploads, the customer's appointments, storage requests and deliveries, the collection with "book to buy"); the prototype's Supabase data is test data and is not migrated; the portal lives at `account.imperiumvaultguard.com`; the prototype's payment screen is already taken down. First backend work: a customer realm (signed-in user on the organization's `CUSTOMER_PORTAL` app, scoped "my" operations). Source: [[../sources/imperium-customer-portal-rebuild-decisions|Imperium Customer Portal Rebuild Decisions]].
- Design direction (user, 2026-12-18, final): "Picked dashboard refs", chosen after the first Maison noir build was rejected as "too ai and confusing to use, it's a portal not a marketing site". Imperium's dark colours and logo, laid out as an app like board refs 2, 3, 4 and 27: a sidebar with icons, a top bar, panels, tables with headers, real buttons, status badges and plain sans text (Albert Sans), with the serif (Noto Serif Display) only in the brand mark; gold a small accent, never a fill or a number; objects keep their ivory plates. The repository's DESIGN.md is the visual authority. Source: [[../sources/imperium-customer-portal-design-round-2|Imperium Customer Portal Design Round 2]].
- Superseded design direction (user, 2026-12-18, round 2, chosen from a second board of real reference screenshots after "I don't like what I am seeing"): Maison noir, the website signed in, with ivory plates for objects. The website's near-black ground, gold used as light (one main action and one status at a time, never on body text), a serif for names and large figures; every holding a photographed object on an ivory plate inside the dark page; Billing and Orders as quiet ruled tables; no price charts. Photographs from the company's category pictures by material and form, a drawn plate otherwise. Supersedes the 2026-12-16 ivory ledger, which had been built without its photographs, object cards and type scale. Source: [[../sources/imperium-customer-portal-design-round-2|Imperium Customer Portal Design Round 2]].
- Superseded design direction (user, 2026-12-16, chosen from a board of real reference screenshots): the ivory private-bank ledger (warm ivory, ink-brown text, serif headings and totals, ruled tables with right-aligned figures, almost no colour) with object cards for items (photo plus weight, purity, serial number and insured value, grouped by category, money secondary). Anchors: Goldmoney's Holding sign-in, the C. Hoare & Co. app, the Cult Wines portal and Chrono24's watch collection. Not the dark trading-style console. Source: [[../sources/imperium-customer-portal-design-direction|Imperium Customer Portal Design Direction]].

- Client key (2026-12-17): `IMPERIUM_VAULT_GUARD_PORTAL`, a code constant (`clientName`), registered per environment in Foundry admin as the organization's `CUSTOMER_PORTAL` app; its web address drives production CORS (development and staging accept any origin). Registered on the local development backend under the active Imperium organization (`imperium-vault-guard-1`; a suspended duplicate `imperium-vault-guard` also exists there) with `https://account.imperiumvaultguard.com`. Access tokens are bound to the app that issued them, so the portal's tokens work only here (see [[foundry-backend|Foundry Backend]]).
- P0 shape (2026-12-17): one page, Sign in, under the organization's name from `getPublicOrganizationProfile`, saying signing in opens soon; every other path redirects to it. The session layer refreshes once on an HTTP 401 (single flight, `refreshSession` with the client header alone) and keeps tabs on one session. The router is built once until guarded pages arrive in P1.
- P1 shape (built and verified 2026-12-17 on `feat/rebuild`, uncommitted): signed out, under the organization's masthead, Sign in, Create an account, Forgotten password and Set a password (where staff's invitation links), each an email and password step and then the emailed 6-digit code; a 409 on Create an account offers Set your password or Sign in. Signed in, in the account's shell: Overview, Details, Identity (KYC status, staff's notes, each document's outcome and note, upload), Appointments (request, cancel), Storage (requests), Deliveries (only those staff booked with the customer's `customerId`, with their timeline and public notes) and the Collection (Book an appointment to buy opens the request filled in through router state, read once). The router is rebuilt on sign-in and sign-out, so its guards run again. The customer's record is created by the first request, document or saved change. 17 test files, 61 tests; the 1.34 MB single bundle is a code-splitting follow-up.

## Constraints

- The current browser-side data access and payment handling are unsafe and must not be reused. Specifics were reported to the user directly and are withheld from this public vault until remediated.
- Products and prices are hardcoded test data; site statistics and testimonials are unverified.

## Decisions And Rationale

See [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]].

Sequencing (user, 2026-12-12): the rebuild starts after everything on the [[foundry-tenants-portal|Foundry Tenants Portal]] is finished; then the portal is built and linked (the user did not say what it links to). Source: [[../sources/foundry-hosting-storage-company-info|Foundry Hosting, Storage And Imperium Company Details]].
- Onboarding and KYC (user, 2026-12-17): KYC collects more than documents, as the old prototype did (photo, ID type, next of kin, phone, address); what is stored comes from the storage request (commodity, form, number of pieces and the old deposit fields); staff send the customer to the portal to sign in, set a password and finish KYC, and once approved staff book a collection from the customer's address to the storage facility. Shipping and tracking are to follow `imperiumsecurelogistics.com`. Source: [[../sources/customer-onboarding-and-tenants-revision|Customer Onboarding And Tenants Portal Revision]].
- Onboarding built (R2, 2026-12-18, on `feat/rebuild`, uncommitted at capture): Identity is "Complete your verification" in five steps (About you, Next of kin, Your ID with the ID copy and a photo, Proof of address, Review and submit), and Storage takes 1 to 20 items, worked out on the typed digits. The first step is "About you" because "Your details" is the profile page its hint links to, and before the first save creates the customer record it shows the account's name.
- Shipments built (R3, 2026-12-18, on `feat/rebuild`, uncommitted at capture): Deliveries became Shipments (`/shipments`, `/shipments/:reference`; the old `/deliveries` paths redirect). A shipment's page shows everything `CustomerDelivery` holds (both parties, the details and the timeline, without updates staff marked as mistakes) and offers Print, a print stylesheet of the tracking view; its tab is titled with the stored reference. 22 test files and 103 tests pass.
- Holdings, orders and billing built (R4, 2026-12-19, on `feat/rebuild`; the whole rebuild committed and pushed there as `e8a1eb0` on the user's word, not merged), with every screen rebuilt as the dashboard app: the Overview's four stat tiles and its attention, activity and shipments panels; Holdings as tiles or a table; Orders with each order's progress; Billing with the balance due, what is overdue and what was paid this year; an invoice that prints on A4; and Request to buy, for verified identities only. A screenshot run at desktop and phone widths led to four fixes. On one column, "Needs your attention" follows the stat tiles (the column `display: contents`, then `order`). A flush panel clips its lit row to its corners. A ledger row keeps its reference on one line on a phone. Date ranges read "1 to 30 November 2026". 29 test files and 132 tests pass.
- Shell corrections (user, 2026-12-19: "the body should be at the center, and the sidebar footer is design is wrong and not nice"). On a wide screen the page body and the footer centre in the space beside the sidebar once wider than `--content-width`, rather than sitting left with a wide gap on the right. The sidebar's account is one compact row (initials, name, email, a selector icon) opening a menu upwards with Your details and Sign out (`AccountMenu`, after refs 2 and 3's account block), replacing the stacked details link and full-width Sign out button. 30 test files and 135 tests pass.
- Scheduled billing, notifications and support (user, 2026-12-20; not built at capture): monthly storage billing runs from an hourly in-process check for organizations that switch on "Bill storage automatically" in Billing settings, billing the previous month from the 1st in the organization's time zone (manual Bill storage stays); the customer portal gets an in-app notification feed with read and unread plus email for important events; support is threaded tickets the customer opens and staff answer from a tenants Support inbox (open, answered, closed; no attachments). See [[../sources/customer-onboarding-and-tenants-revision|Customer Onboarding And Tenants Portal Revision]].
- Support tickets built 2026-12-22 (branch `feat/customer-support` in the three Foundry repositories): the customer opens and follows tickets under Support, live over one WebSocket. Staff's messages show the organization's name, never the staff member's. The live connection code is kept the same as the tenants portal's.
- A customer whose KYC staff completed and submitted goes straight to the portal's home, never to `/verify`; a shipment opened by an earlier tracking number shows under its current one (user decisions, 2026-12-22, on [[foundry-tenants-portal|Foundry Tenants Portal]]).
- Documents (user, 2026-12-23; built on `feat/customer-documents`, uncommitted at capture): a Documents page in the navigation lists what staff uploaded for the customer, read-only, newest first; they are told of each one in Notifications and by email. Source: [[../sources/customer-onboarding-and-tenants-revision|Customer Onboarding And Tenants Revision]].
- Joint accounts (user, 2026-12-24; built on `feat/joint-accounts`, uncommitted at capture): a joint account's holding shows its two to four holders side by side (picture, name, contact, address, ID, next of kin), then the holding's details, then its items. The profile shows the same columns with Edit details for each person, the identity check takes each person through their own steps to one submission, and an invoice is billed to everyone. An account of one person looks as it did. Source: [[../sources/customer-onboarding-and-tenants-revision|Customer Onboarding And Tenants Revision]].
- Joint onboarding (user, 2026-12-31; pushed on `fix/joint-onboarding` as `a16b8fc`, not merged at capture): each step of the verification shows only the forms of the people staff have not completed, side by side when that is more than one, and goes forward to Review and submit without turning back. A real joint account had never got there: a chosen file had its own small Upload button, the step's main button dropped it without a word, and after one person's last step the page went back to the other. So one button saves everything on a step, files included. Source: [[../sources/customer-onboarding-and-tenants-revision|Customer Onboarding And Tenants Revision]].
- Support as a two-pane chat (user, 2026-12-24, picked from a board of real products; built on `feat/joint-accounts`, uncommitted at capture): the conversations on the left, the open one on the right down to the message box, the customer's own messages in ivory and the team's in charcoal beside the crest. With nothing open it asks “How can we help?” over four topics; the topic picked names the ticket, else its first words do. Support is the one page that fills the window, without the footer. It replaces the list, the Open a ticket tray and the ticket page of 2026-12-22. Source: [[../sources/customer-onboarding-and-tenants-revision|Customer Onboarding And Tenants Revision]].

- Real photos on holdings (user, 2026-12-22: “we need to have real image of the particular thing stored in the deposit”, not a “dummy sticker”): staff add one private photo per deposit item in the tenants portal, and the holding's tile and item rows show it through a link signed for an hour; an item without one says "No photo yet", never a drawing in its place. Built on `feat/identity-onboarding`, uncommitted at capture.
- The account holder's picture on a holding (user, 2026-12-22): a holding's page shows the customer's profile picture, square, at the top of Account holder with their name and customer reference beside it, not their details alone; their initials without one. Everywhere else the picture stays a circle. Built on `feat/identity-onboarding`, uncommitted at capture.
- Vault number and date of deposit (user, 2026-12-22: “there should be vault number and date of deposit inputs which is different from the created at”): staff type both on a deposit, any past day for the date, and the customer sees both on the holding's page. The vault location and the note stay for staff only.
- Printing an invoice (user, 2026-12-22) gives a document of its own, laid out as the staff portal's (the crest, the organization's name and address, Bill to, the dates, what is due, payments, how to pay), never the web page's cards. An invoice made without VAT never mentions VAT, on screen or on paper; it shows its issue date, not when it was created.
- Notifications page (2026-12-20, uncommitted at capture): `/notifications` lists the customer's notices newest first, all or unread, twenty a page; opening one marks it read on the way to its page; Mark all as read; the sidebar's Notifications entry shows the unread count and the phone bar has a bell. Built after the user said the feature was not visible. Source: [[../sources/imperium-react-email-status-notifications-correction|Imperium React Email, Status Notifications And Business Removal]].

## Verification Expectations

After the rebuild: generation, type check, lint, tests, build, and real-browser checks of each flow against the backend.

Look at a control in every state it has, not only at rest (2026-12-24): the chat's Send arrow was ivory on ivory only once there was something to send, because Mantine writes a button's colour variables on the element, where a class can't change them; they belong in the theme's `vars`. A pane that slides in on a phone also widened the page for a moment, which zooms it out: take a picture mid-movement too.

The in-app browser's accessibility tree names an input by its placeholder when it has one; confirm a missing label with `input.labels` before reporting it (2026-12-18: the Mantine labels it flagged were associated).

## Evidence

- Repository inspection on 2026-12-01 (remote `vault`, first commit 2025-09-06) and [[../sources/imperium-vault-guard-platform-brief|Imperium Vault Guard Platform Brief]].

## Contradictions

- None recorded.

## Confidence

High for the current-state inventory; medium for the rebuild plan.

## Open Questions

- The production Netlify site, its repository variables and secrets, and the production registration of `IMPERIUM_VAULT_GUARD_PORTAL` (left to the user, 2026-12-17). No staging site or `develop` branch (user, 2026-12-19); the staging workflow and docs are removed.
- Which of the reference board's motion references to adopt.
