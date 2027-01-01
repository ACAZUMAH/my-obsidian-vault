---
type: project
status: active
created: 2026-12-01
updated: 2027-01-01
tags: [project, imperium-vault-guard, foundry, gold-trading, custody, hub]
sources:
  - ../sources/imperium-react-email-status-notifications-correction.md
  - ../sources/imperium-vault-guard-platform-brief.md
  - ../sources/foundry-livelycura-structure-correction.md
  - ../sources/foundry-admin-and-tenants-portal-directive.md
  - ../sources/imperium-website-redesign-directive.md
  - ../sources/foundry-hosting-storage-company-info.md
  - ../sources/imperium-hostinger-mail-letter-template.md
confidence: medium
---

# Imperium Vault Guard

## Summary

Hub for the Imperium Vault Guard platform rebuild: a gold and precious-valuables trading business plus secure vault and safe-deposit custody with recurring storage billing, built on the multi-tenant [[foundry-backend|Foundry Backend]]. Started 2026-12-01 from the user's draft brief.

## Purpose

Run the whole customer lifecycle in one system: registration and KYC, gold purchases, deposit requests, physical receipt and verification, vault allocation, custody history, monthly storage billing, payments and withdrawals, plus the company's internal operations.

## Stack

Family baseline: Foundry Backend (Express 5, Apollo 5, MongoDB/Mongoose 8, GraphQL Shield, zod, Winston, Vitest) and Vite React web apps with Mantine, Apollo Client, Redux Toolkit and GraphQL Codegen. File storage is chosen (user, 2026-12-12): DigitalOcean Spaces, one bucket `imperium-storage` for staging and production, with uploads owned by the backend. Payment, pricing and messaging providers are proposed in the architecture page and not yet chosen.

## Architecture

Independent applications in `/Users/acazumah/Documents/Foundry`:

- [[foundry-backend|Foundry Backend]] (`Foundry-Backend`): the general multi-tenant platform API; Imperium is one organization on it, and platform code never names it.
- Public website and marketplace (`imperium-vault-gaurd`, Foundry-Ltd on GitHub; started 2026-12-05, a full redesign with a new logo: [[../sources/imperium-website-redesign-directive|Imperium Website Redesign Directive]]). Every public page was built on 2026-12-08 in the approved homepage system, from shared inner-page components in `src/components`, after the user said "Yes, build all". Wording waiting for company confirmation stays hidden (`confirm: true`). The enquiry, appointment and storage forms say that sending is not available yet, because the backend has no engagement module. The courier service (collecting customers' gold for the vault and delivering gold to buyers, with order tracking) moves in from its own website, https://www.imperiumsecurelogistics.com/ (user, 2026-12-08). It is planned after the new photographs and the storage and delivery pages.
- [[imperium-customer-portal|Imperium Customer Portal]] (`Imperium-customer-portal`): rebuilt in place for signed-in customers; purchases happen here.
- Tenants portal (`Foundry-tenants-portal`, built-in `TENANTS_PORTAL`): the platform's shared management system. Imperium staff use it to manage their customers, customer portal and website. Other organizations use the same app, and each sees only its own organization.
- Foundry admin (`Foundry-admin-portal`, built-in `ADMIN_PORTAL`): the platform owner's console, where the Imperium organization and its owner are created. It is not an Imperium staff tool.

Source: [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]].

Design, domain model, module breakdown, build plan and open questions: [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]].

## Folder Ownership

Each application owns its own dependencies and Yarn lockfile; there is no root workspace.

## Commands

See each application's page.

## Runtime/Deployment

Platform hosting is live (user, 2026-12-12): the [[foundry-backend|Foundry Backend]] API on DigitalOcean App Platform and the [[foundry-tenants-portal|tenants portal]] and [[foundry-admin-portal|Foundry admin]] on Netlify, each with staging and production; hostnames are on those pages. Files go to the shared DigitalOcean Spaces bucket `imperium-storage`; marketing-site images are identical in both environments and stored once. Hosting of the website and the rebuilt customer portal, the hosting region and the other providers are not recorded here. Source: [[../sources/foundry-hosting-storage-company-info|Foundry Hosting, Storage And Imperium Company Details]].

## Durable Conventions

- Foundry is multi-tenant: every business record carries `organizationId`, and requests identify their client app through the `client` header (user decision, 2026-12-01). The Imperium website and customer portal are Imperium's registered apps. Imperium staff work in the shared tenants portal (user topology, 2026-12-01). Sources: [[../sources/foundry-livelycura-structure-correction|Foundry LivelyCura Structure Correction]] and [[../sources/foundry-admin-and-tenants-portal-directive|Foundry Admin And Tenants Portal Directive]].
- The public website is a separate application from the customer portal (user decision, 2026-12-01).
- First market: United Kingdom, GBP (user decision, 2026-12-01).
- Never present unverified company statistics, testimonials or invented gold prices; the catalogue is filled by staff, never seeded with invented products.
- No automatic confiscation, release or disposal of assets for unpaid charges.
- Public company contact details, shown on the marketing site (user, 2026-12-12):
  - Address: 7th floor, 3 Shortlands, London W6 8DA, United Kingdom
  - Phone: +447888673156
  - Email: the company's public contact mailbox (address withheld here: the vault's publish gate refuses email addresses other than no-reply)
  - Working hours: 10am to 5pm
- Company details on the website (user, 2026-12-16): the company name is Imperium Vault Guard; the About and legal pages show only the name and the address from the company's Foundry profile, and the footer adds the profile's phone and email and ends with the line "© <current year> Imperium Vault Guard. All rights reserved." (user, 2026-12-16). No company number, registered office, VAT number, HMRC anti-money laundering registration or FCA safe custody registration is shown (user decision: other sites do not show them). The only company data are the Foundry profile and the old live site. The phone number is not a company number. Implemented on `feat/catalog-categories`, uncommitted at capture. Source: [[../sources/foundry-hosting-storage-company-info|Foundry Hosting, Storage And Imperium Company Details]].
- Portal links (2026-12-17, on `feat/customer-portal-links`, uncommitted): `src/constants/portal.ts` (`portalPaths`) names the customer portal's page for each portal action it serves (sign in `/sign-in`, open an account `/create-account`, verification `/identity`, deposits `/storage`, tracking `/deliveries`); a portal action links there only when `portalUrl` is set and the path is mapped, so buying, assets, billing and releases keep their fallbacks; the retired `/login`, `/user`, `/billing` and `/payment` redirect to the portal's `/sign-in`.

- No business service on the website (user decision 2026-12-20): the For businesses page and section, nav links, business storage service, enquiry topic, FAQ entry and copy are removed and `/business` redirects to the homepage. The header's Sign in defaults to the live customer portal's `/sign-in` when no portal URL is configured. Source: [[../sources/imperium-react-email-status-notifications-correction|Imperium React Email, Status Notifications And Business Removal]].

## Constraints

- The brief is a draft; business rules not confirmed by the company stay configurable or open.
- Public vault pages omit security-sensitive detail about the live site.

## Decisions And Rationale

- Build order: backend foundation and marketing website first, then catalogue and commerce, then KYC and custody, then billing and withdrawals, then administration depth, then quality and deployment.
- Direction (user, 2026-12-12): finish everything on the [[foundry-tenants-portal|tenants portal]]; then build the [[imperium-customer-portal|customer portal]] and link it; the marketing site, mostly hardcoded today, is to be connected to the backend.
- Site connection, slice 3 (`feat/organization-profile`, pushed 2026-12-13 at `2f3f277`, not merged at capture): the browser loads the company's public profile from Foundry-Backend once per visit, and phone, email, address and opening hours show it, with the placeholder until it arrives or while the profile leaves a fact empty. SSR shows placeholders, because the site's SSR package prefetches no data; crawlers therefore see "To be confirmed" for contact details until that rule is revisited. Access hours and every registration, fee and insurance fact stay code placeholders. The site's `client` key is the constant `clientKey` in `src/constants/site.ts` (`IMPERIUM_VAULT_GUARD_WEBSITE` since `46a9270`, 2026-12-14, on `develop`; `IMPERIUM_WEBSITE` before), the same in every environment (user correction 2026-12-13, following the CheckCity app; the first `VITE_CLIENT_KEY` environment variable was removed); Foundry admin must register it as Imperium's WEBSITE app in staging and production, with the site's origin as `webBaseUrl` for production CORS. `VITE_API_BASE_URL` is Foundry-Backend's origin and the site posts to `/graphql` on it (restructure below, reversing `511b2a2` and `2f3f277`), so the `STAGING_API_BASE_URL` and `PRODUCTION_API_BASE_URL` repository variables must hold the bare origin. The contact page's "Other ways to reach us" note hides once phone, email and opening hours are supplied (`contactNoteFacts`); the fraud warning's note once phone and email are. A read-only review before push found three defects in the first commit `374eae2` (env key never passed by CI, `/graphql` appended to the endpoint, the contact note waiting on the address); fix commits `ff3546d`, `511b2a2`, `b24c734` and `2f3f277` resolved them and a second review confirmed it. The request forms do not yet send the `client` header; the enquiries slice adds it. After the user's correction of 2026-12-13 ([[../sources/foundry-hosting-storage-company-info|source]]) the profile connection was restructured and pushed on 2026-12-14 as `1a65a29` on the same branch (not merged at capture): Apollo Client 3 configured in `src/apollo` (client and `ApolloProvider`), `src/providers/MantineThemeProvider.tsx` shared by the app and SSR, and `src/providers/organization` (`OrganizationProvider`, its context, query hook, reader hooks, helpers and interfaces), with types from GraphQL Codegen; the SSR bundle carries no Apollo, production builds define `globalThis.__DEV__` as false, and the Node floor is 22.15. A review found seven defects in the first restructure draft; an independent check confirmed six fixes, and the seventh (docs justifying the CI by reference repos) was finished in `1a65a29`. The user's `IMPERIUM_VAULT_GUARD_WEBSITE` key and `.env.default` edits were committed later as `46a9270` (2026-12-14).
- Collection categories come from the backend (user correction, 2026-12-14: "the collections should work like categories that's loaded from the backend for imperium vault and displayed instead of it being hard coded"): staff keep them in the [[foundry-tenants-portal|tenants portal]] (Catalog > Categories) and the site's `src/providers/catalog` loads the published ones at runtime, in that order, for the homepage track, `/collection`, each `/collection/:slug` page and the footer; an unpublished or unknown slug is the 404 page. The catalogue is entered by staff, never seeded; the six categories the site used to hardcode were handed to the user as a field-by-field list to enter in production. Each category's photo is chosen from the organization's media library, so the same image serves the site and the portal with one upload. SSR still prefetches nothing, so category pages render a loading state there; the sitemap reads the published slugs from the API at build time and omits them, with a warning, when it cannot. Slug-keyed tables stay in code and must match staff slugs: the tax and terminology notes (unrendered) and the sell-your-gold page's `buys`. Built and verified end to end on `feat/organization-profile` (2026-12-14), committed 2026-12-15 on the new branch `feat/catalog-categories` as `73ca19d` (not pushed at capture): publishing, unpublishing and reordering in the portal change the site on its next load, with no rebuild. The legal line about stock photographs was narrowed to the site's own stock images in its own commit, `48d02de`, so the company can review or revert it alone.
- Enquiries (user, 2026-12-15, "Adopt all" on the recommended options): the site's contact, request-storage and appointment forms send to Foundry-Backend's `createWebsiteEnquiry` with the site's `client` header, and staff work them in the [[foundry-tenants-portal|tenants portal]] inbox. The live site stays unconnected until the company approves its privacy notice: a code constant, `enquiryFormsApproved` in `src/constants/site.ts`, turns sending on through one reviewed commit, while staging and test harnesses send (the policy still reads "Not yet in force", and its controller, purposes, recipients and retention clauses are hidden, which UK GDPR Article 13 needs at collection). The homepage strip asks for no name or email, so its Request opens `/request-storage` prefilled and sends nothing itself. Spam controls are per-IP and per-email limits plus a hidden honeypot field named `k7q`, discarded behind the normal success line; Turnstile only if staff report spam getting through. The organization gets at most one short alert email every 30 minutes at its contact address, with a link and nothing the visitor typed. Statuses are New, In progress and Closed. Enquiries are kept until staff delete them, permanently; automatic expiry waits for Imperium's retention period (`enquiry-retention` on the site's confirm list). The site's forms move to React Hook Form with yup. End-of-build fixes (2026-12-15): the company phone shows with its country code ("+44 20 7946 0958", user correction 2026-12-15) through a lazily loaded `awesome-phonenumber` formatter, kept out of the entry bundle; the forms' Send stays focused after sending (`aria-disabled` while sending, never `disabled`); and the SSR markup carries a link's preselected kind, item, date or topic. Before the live site connects, confirm that the production proxy passes the real visitor IP (a curl check is in the slice spec), the API instance count, the Resend plan's quota, and that no staging organization has a real company contact email.
- Operations connection (user, 2026-12-15: “everything should have be working, appointment, requesting storage, tracking delivery, customers, kyc, and each collections should have had test products and the ask availability removed”), committed 2026-12-15 as `a1d1feb` on `feat/catalog-categories` with the enquiries forms, not pushed at capture: each category page lists that category's published products from the catalogue (`ProductsProvider`, `getPublicProducts`: photo, weight with troy ounces, fineness, price from minor units, In stock or Sold out, and “Book an appointment to buy” only when in stock); every “ask about availability” offer and every page-opening note (launch, draft or “once confirmed”, legal pages included) is removed (user decision, 2026-12-15, which took over five files the user had edited); the three forms send on their own operations (`createWebsiteEnquiry`, `requestAppointment`, `requestStorage`); `/tracking` looks a delivery up live (`TrackingProvider`, `trackDelivery`) and shows status and timeline only. The dev server always sends (`isDevServer`); production still waits on `enquiryFormsApproved`. 734 tests pass and `build:ssr:local` succeeds.
- The existing customer portal is rebuilt in place rather than refactored, because its data access is browser-side and not safe to keep.
- The brand is replaced (user, 2026-12-05: "we changing everything even the logo as well"): a new identity and logo, first on the website; the old crest and look are evidence only. Every service and product category Imperium sells appears on the website.
- The website's look is chosen from real references, not agent-drawn concepts (user, 2026-12-05: "looking too ai ... search for inspo from the internet and other ui inspo websites"), and the site carries motion design within the brief's subtle-animation rule. Source: [[../sources/imperium-website-redesign-directive|Imperium Website Redesign Directive]].
- Website direction (user pick, 2026-12-05: "A, with C and 13, 15"): dark maison with gold as light, the object-led custodian's catalogue grammar for collection pages, and motion from Cartier's object isolation and Bulgari's pinned horizontal track. The reference gallery is `/Users/acazumah/Documents/Foundry/design-inspo/imperium-website.html`.
- Website photographs are licensed stock with no visible credit or caption (user, 2026-12-05: "remove the credits you added to the images, that's not necessary"); provenance is kept in the repository (`docs/research/stock-media.md`, `src/constants/media.ts`).
- Storage request items built (R2, 2026-12-18, on `feat/customer-portal-links`, uncommitted at capture): the request form takes 1 to 20 items, a diamond's weight in carats and every other in grams, fineness for gold, silver and platinum only, and the declared value only once the organization's currency has loaded; the homepage's `?category=` fills the first item.
- Tracking built (R3, 2026-12-18, on `feat/customer-portal-links`, uncommitted at capture): still the reference plus the postcode of the address we deliver to or collect from, in any country's format; the result shows the status, From and To (town and country), the expected delivery and the timeline with each update's town, without updates staff marked as mistakes, and never a name, address, contact, contents, weight or carrier (reversed 2026-12-22, below). Every form (contact, appointment, storage request and the tracking lookup) moves focus to its submit before it resets (`focusSubmitBeforeReset`, fixed after R3, user: "Fix the three forms"): sent with Enter, a field still had focus, and `mode: "onTouched"` checks a field on every blur, a reset one too, so leaving the emptied field reported it missing beside the thank-you line. 84 test files and 790 tests pass, and `build:ssr:local` builds.
- Emails in Imperium's colours (user, 2026-12-20): set as Imperium's own email brand in the tenants portal (header #0b0d11, header text #eee6d6, accent #c6a26a, background #0b0d11 or #ede5d3), not hard-coded in Foundry's shared templates. See [[../sources/imperium-email-colours-per-organization-brand|the email colours decision]].
- Website Sign in opens the portal in a new tab, with a hidden ", opens in a new tab" for screen readers; other portal links stay in the same tab (user, 2026-12-20). The tracking page is "Track your shipment" in its title, heading and the links to it, so it can show among the site's Google sitelinks; sitelinks cannot be forced, and the live site still serves crawlers an empty shell. See [[../sources/imperium-website-sign-in-new-tab-and-track-your-shipment|the website decisions]].
- No send gates on the website (user, 2026-12-21: “why the fuck can't I track on the marketing site?”, then “why fuck should enquiry forms be approved and in what fucking privacy notice. don't fucking be putting any gates on them”): the live site's tracking and its three request forms sent nothing, because `enquiryFormsApproved` (false until the company approved the forms' privacy notice) held every send back on the live origin. The constant, `isDevServer` and `canSendEnquiries` are removed: the forms and the tracking lookup send whenever `VITE_API_BASE_URL` is set, in every build. This reverses the 2026-12-15 gate recorded under Enquiries. The privacy policy page itself still reads as a draft. Fixed on `feat/track-your-shipment`, uncommitted at capture; 790 tests and `build:ssr:local` pass, and a build on the live origin sent both a tracking lookup and a contact enquiry in a browser.
- Tracking shows the whole shipment (user, 2026-12-22: “the info displayed there is not complete, it needs to have everything”): once the reference and the postcode both match, the result shows the status, the shipper and receiver in full, every shipment detail (freight, payment mode and comments included) and the history with who updated it, with a Print button. The postcode check and the lookup limit stay; ids, the note for staff and updates marked as mistakes never show. The copy asks visitors to share the reference and postcode only with people they trust. Built on `feat/track-your-shipment`, uncommitted at capture.
- The tracking result sits on the site's cream stage (`#ede5d3`), the same colour as How tracking works, never pure white (user's correction, 2026-12-23: it “should … be the same color with the how tracking works section”; it was first built on `#fff`), found or not, with the rest of the page as it was. When the user says white on this site, they mean that cream. The shipment's second name, shown here since 2026-12-23, was removed on 2026-12-24 (user: “Remove it”; on `feat/joint-accounts`, uncommitted at capture): a joint customer's one name holds everyone's. Source: [[../sources/customer-onboarding-and-tenants-revision|Customer Onboarding And Tenants Revision]].
- The public website has no staging deployment (user, 2026-12-23; on `ci/remove-staging`, uncommitted at capture), as the backend and both Foundry portals no longer do: only `main` deploys, to production.
- Staff write to customers from Hostinger Mail with one branded letter template (user, 2027-01-01), pasted as HTML through the Templates dialog's Source code; its code is kept outside the repositories. See [[../sources/imperium-hostinger-mail-letter-template|the letter template]].

## Verification Expectations

Each phase ends with its features verified end to end (backend tests and live checks, real pages in the browser) before the next phase starts.

## Evidence

- [[../sources/imperium-vault-guard-platform-brief|Imperium Vault Guard Platform Brief]]
- [[../sources/foundry-hosting-storage-company-info|Foundry Hosting, Storage And Imperium Company Details]]

## Contradictions

- None recorded.

## Confidence

Medium: scope comes from a draft brief and many business rules are unconfirmed.

## Open Questions

- See [[../concepts/imperium-vault-guard-platform-architecture|Imperium Vault Guard Platform Architecture]].
- How product files are kept apart per environment in the shared `imperium-storage` bucket; decided when the products work starts (user, 2026-12-12).
- Which hardcoded marketing-site content moves to the backend, and through which modules, when the site is connected. Categories moved (2026-12-14); the request forms (enquiries) are being built (2026-12-15), and the storage form's "What to store" item types are still code.
