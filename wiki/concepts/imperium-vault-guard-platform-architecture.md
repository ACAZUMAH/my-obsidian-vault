---
type: concept
status: needs-review
created: 2026-12-01
updated: 2026-12-05
tags: [imperium-vault-guard, foundry, architecture, custody, gold-trading, billing, multi-tenant]
sources:
  - ../sources/imperium-vault-guard-platform-brief.md
  - ../sources/foundry-livelycura-structure-correction.md
  - ../sources/imperium-website-redesign-directive.md
confidence: medium
---

# Imperium Vault Guard Platform Architecture

## Working Definition

Target architecture, domain model, module breakdown, phased build plan and open business questions for the Imperium Vault Guard platform: gold trading, physical custody, vault allocation, recurring storage billing and withdrawals, served by the multi-tenant [[../projects/foundry-backend|Foundry Backend]] to three client applications. Proposed 2026-12-01 from the user's draft brief; business rules marked *proposed* still need company confirmation.

## Current Synthesis

### Existing Codebase Assessment (2026-12-01)

- `Foundry-Backend`: verified foundation only (Express 5, Apollo 5, Mongoose 8, Shield deny-by-default, health, logging, tests). No domains yet.
- `Imperium-customer-portal` (repository `vault`, first commit 2025-09-06): the current live `imperiumvaultguard.com`. Vite + React 18 + Mantine 7 + Redux; talks to Supabase directly from the browser; Apollo and Sanity are installed but unused; products and prices are hardcoded test data; route protection is client-side only. Its data access and payment handling are not safe to retain. Specific findings were given to the user directly and are withheld from this public vault until remediated. Reusable: the page inventory. The crest logo and the dark-vault-and-gold look were to carry over, until the user replaced the brand on 2026-12-05 (new identity and logo; [[../sources/imperium-website-redesign-directive|Imperium Website Redesign Directive]]).
- `Imperium-admin-portal`: empty folder. Superseded the same day by `Foundry-tenants-portal` (shared tenant management) and `Foundry-admin-portal` (platform owner).
- The live site's statistics, founding year, insurance figure and testimonials are unverified (some testimonials name another brand). None carries over without company confirmation.

### Applications

Independent folders with their own Yarn lifecycles; no monorepo.

| Application | Folder | Role |
|---|---|---|
| Foundry Backend | `Foundry-Backend` | Multi-tenant GraphQL API, database, auth, business logic, jobs, webhooks |
| Public website | `imperium-vault-gaurd` (started 2026-12-05) | Marketing pages, marketplace browsing, contact and appointment requests, links to sign-up |
| Customer portal | `Imperium-customer-portal` (rebuilt in place) | Sign-up/sign-in, KYC, cart and checkout, assets, deposits, agreements, billing, withdrawals, notifications, support |
| Tenants portal | `Foundry-tenants-portal` (built-in `TENANTS_PORTAL`) | The platform's shared management system: each organization's staff operations, permissions, reports and settings |
| Foundry admin | `Foundry-admin-portal` (built-in `ADMIN_PORTAL`) | Platform owner's console: users, organizations, platform roles and permissions; not a tenant tool |

Purchases happen in the customer portal: the website shows catalogue and product detail and hands "Buy" to the portal, where identity, KYC gates and payment live. Web apps follow the family web baseline (Vite, React, Mantine, Apollo Client, Redux Toolkit, React Router, GraphQL Codegen). Website SEO approach (LivelyCura-style crawler SSR versus prerendering) is decided when the website is scaffolded.

### Backend Architecture

#### Tenancy

- `Organization` is the tenant; Imperium Vault Guard is the first. It carries country (GB), currency (GBP), time zone (Europe/London), status and settings.
- Every business record carries `organizationId`; every tenant query filters it (LivelyCura multi-tenant scoping rule). Cross-organization reads are impossible through services.
- Apps: each request sends a `client` header. An organization's registered apps (`WEBSITE`, `CUSTOMER_PORTAL`, in `clientapps`) resolve to that organization; the built-in `TENANTS_PORTAL` (shared by every organization's staff) and `ADMIN_PORTAL` (platform owner) are code constants and name no organization; tenant operations carry `organizationId` in their arguments. Unknown clients are refused. Built 2026-12-01.
- Platform operators (Foundry staff) use platform roles on `User`, separate from organization roles (LivelyCura platform-role pattern).

#### Identity and sessions (built 2026-12-01)

- One global `User` per email in the `users` domain (LivelyCura "one account, many apps" pattern). A tenant's customer is a CRM record (`crm/customers`, `upsertCustomer`) created on the first business action at that organization, never at signup; staff are employees (later slice). Built 2026-12-01 after the user's correction; the earlier `CustomerProfile` design was dropped.
- Email and password per the brief: Argon2id hashing (user decision), email verification and password reset by emailed 6-digit codes (no per-tenant link URL needed), resets revoke every session, rate limits on auth operations.
- Sessions: short-lived access JWT plus rotating opaque refresh token stored hashed in `Session` (user, organization, client app, realm, IP, user agent, expiry, revocation), with reuse detection. This departs from the family's 50-day JWT on purpose, chosen by the user on 2026-12-01: a custody platform needs revocable sessions.
- MFA: TOTP required for staff; optional for customers, with step-up for withdrawals and other sensitive changes. Recovery codes stored hashed.
- Login follows LivelyCura's flow with a password: `loginWithEmail(email, password)` emails a code and `completeLoginWithToken(email, token)` returns `Authenticated`. Customers sign up only through customer-facing apps; staff sign in to the tenants portal as employees with an active organization role at an `ACTIVE` organization (built 2026-12-01); platform roles never open it.

#### Authorization

- Code-owned permission catalog (for example `kyc.review`, `products.manage`, `pricing.manage`, `orders.manage`, `vaults.manage`, `storageUnits.allocate`, `deposits.receive`, `deposits.verify`, `deposits.approve`, `custody.move`, `vaultLocations.read`, `agreements.manage`, `billing.manage`, `payments.verify`, `refunds.manage`, `withdrawals.approve`, `withdrawals.release`, `employees.manage`, `roles.manage`, `reports.read`, `audit.read`, `settings.manage`).
- `Role` is organization-scoped. The six brief roles (Super Administrator, Operations Manager, Vault Officer, Sales Manager, Finance Officer, Customer Support) are seeded through a registered migration, then editable.
- GraphQL Shield denies every root operation by default; rules check client realm, permission and verification gates. Services fetch the entity and enforce ownership (`organizationId`, and `customerId` for customers).
- Segregation of duties: a requester never approves their own request, and one person counts once toward a multi-person approval.
- Physical vault location detail is readable only with `vaultLocations.read`; customer-facing types never expose it.

#### Cross-cutting rules (family conventions)

- Money: integer minor units (pence) plus ISO currency.
- Weights: integer milligrams. Fineness: parts per ten thousand (9999 = 999.9); carat derived for display.
- Business dates versus instants per the LivelyCura date standard; billing days use the organization time zone.
- References: per-organization counters (`ORD-`, `AST-`, `DEP-`, `WDR-`, `AGR-`, `INV-`, `PAY-`, `KYC-`) with unique `(organizationId, reference)` indexes.
- Immutable records: custody events, ledger transactions and audit entries are append-only; corrections are new entries. Issued invoices are voided and reissued, never edited.
- Multi-document workflows use Mongo transactions, so every environment, including local development, runs MongoDB as a replica set.
- Inputs validated with zod in services; resolvers stay transport-only; every critical mutation writes an audit entry in the same transaction.

#### Integrations (proposed, pending confirmation)

- Payments: Stripe-class UK gateway with hosted card entry (no card data touches Foundry), signed webhooks verified on the raw body, idempotent event processing (unique provider event ID), payment never confirmed from a browser return. Bank transfers recorded by finance and verified separately.
- Metal prices: an external provider of spot prices in GBP, stored as timestamped snapshots; shown with their update time; spot-linked checkout blocked when prices are stale. Manual pricing works without the provider.
- Files: private S3-compatible bucket (UK region if residency requires), presigned uploads and downloads, content type checked by file signature. KYC documents and asset photographs are never public.
- Email: Resend (family). SMS and WhatsApp later.
- Environment variables are added to Foundry's `.env.default` only with the feature that reads them.

### Domain Model

Every entity below carries `organizationId`, timestamps and soft-archive metadata where the family conventions require it.

#### Identity and access

- `Organization`; `ClientApp` (key, kind, organization, origins).
- `User` (email unique, password hash, email verified at, MFA secret encrypted, platform roles); `Session`; `EmailVerificationToken` / `PasswordResetToken` (hashed, single use).
- `Customer` (`crm/customers`: organization, user, names, email, phone; KYC fields to come) created by `upsertCustomer`.
- `Employee` (user, job title, status, role IDs); `Role` (name, permission keys, system flag).

#### KYC

- `KycApplication` (customer, status: NOT_STARTED, PENDING, UNDER_REVIEW, VERIFIED, REJECTED, REQUIRES_ADDITIONAL_INFORMATION; submitted data; reviewer; notes; status history).
- `KycDocument` (application, type: passport, driving licence, national ID, proof of address; private file; review outcome).
- Verification gates per operation live in organization settings.

#### Catalogue, pricing and inventory

- `ProductCategory`; `Product` (name, description, images, category, metal, weight mg, fineness, carat, manufacturer/refiner, pricing mode MANUAL or SPOT_LINKED, manual price, premium, serialized flag, status, availability).
- `ProductUnit` for serialized stock (serial number unique per product, status IN_STOCK, RESERVED, SOLD); `InventoryMovement` ledger for quantity stock.
- `MetalPrice` snapshots (metal, currency, price per gram and per troy ounce, provider, fetched at); `PricingRule` / service charges in settings; `PriceQuote` (locked price for a checkout, expiry).

#### Commerce

- `Cart` (customer, items) in the customer portal.
- `Order` (reference, customer, items with price snapshot, totals, VAT, fulfilment: COLLECTION, DELIVERY or STORE_IN_VAULT if offered, status: PENDING, AWAITING_PAYMENT, PAID, PROCESSING, READY_FOR_COLLECTION, DISPATCHED, COMPLETED, CANCELLED, REFUNDED, status history). Order items reference reserved `ProductUnit`s.

#### Vaults and custody

- `VaultFacility` (reference, name, location (restricted), description, security classification, capacity, status).
- `StorageUnit` (unit number unique per facility, type, size, capacity, standard fee, status: AVAILABLE, RESERVED, OCCUPIED, MAINTENANCE, INACTIVE).
- `StorageAssignment` (unit, customer, agreement, start, end, status). A unique partial index on `storageUnitId` for active assignments makes double allocation impossible; unit status changes in the same transaction.
- `DepositRequest` (reference, customer, declared items, photos and documents, preferred appointment, status: DRAFT, SUBMITTED, PENDING_REVIEW, AWAITING_PHYSICAL_DELIVERY, RECEIVED, UNDER_INSPECTION, APPROVED, STORED, REJECTED, WITHDRAWN, status history).
- `StoredAsset` (unique asset reference, customer, category, name, description, quantity, weight, fineness or carat, declared value, verified value if appraised, serial number, current facility and unit, custody status). Its location and status are a projection of custody events, updated in the same transaction.
- `AssetDocument` (asset, kind, private file).
- `AssetCustodyEvent`, append-only: RECEIVED, INSPECTED, VERIFIED, APPROVED, STORED, MOVED, ACCESSED, RETRIEVED, RELEASED, STATUS_CHANGED, with actor, time, from and to location, notes and evidence. Vault movements are `MOVED` events, not a second collection.

#### Agreements, billing and payments

- `StorageAgreement` (reference, customer, facility, units, covered assets, pricing model: FIXED, UNIT_SIZE, QUANTITY_OR_WEIGHT, CUSTOM; charge, currency, frequency, billing anchor, start, end, next billing date, payment terms, status). The billing configuration lives on the agreement, so an active agreement cannot exist without one.
- `Invoice` (reference, customer, kind STORAGE, ORDER or FEE; agreement and period for storage; items, VAT, total, amount paid; status UPCOMING, PENDING, PAID, PARTIALLY_PAID, OVERDUE, FAILED, CANCELLED). A unique `(organizationId, storageAgreementId, periodStart)` index stops duplicate monthly invoices.
- `Payment` (reference, customer, method, provider and provider reference, amount, status, allocations to orders or invoices, manual verification fields); `Refund`; `ProviderWebhookEvent` (unique provider event ID).
- `LedgerTransaction`, append-only, unique reference, category GOLD_SALE versus STORAGE_SERVICE so the two divisions stay separable.
- Scheduled jobs per organization in its time zone: invoice generation, reminders, due and overdue marking, policy-driven late fees, admin alerts. No job ever releases or disposes of assets.

#### Withdrawals and deliveries

- `WithdrawalRequest` (reference, customer, items (asset, quantity or whole), collection or delivery, preferred date, instructions, required approvals from policy, approvals, identity check, release proof, status: SUBMITTED, UNDER_REVIEW, AWAITING_APPROVAL, APPROVED, PREPARING_FOR_RELEASE, READY_FOR_COLLECTION, DISPATCHED, COMPLETED, REJECTED, CANCELLED, status history). Submission requires customer step-up MFA; release writes RETRIEVED and RELEASED custody events.
- `Delivery` (reference, kind: order dispatch, withdrawal delivery or inbound collection; carrier, tracking reference, status, events). Public tracking reveals only status and timeline.

#### Engagement, notifications, audit, settings

- `Appointment` (contact details or customer, purpose, preferred slot, status) and `Enquiry` from the website; `SupportTicket` for signed-in customers.
- `Notification` (in-app, per user); `NotificationTemplate` (organization, event key, channel, content); delivery attempts log.
- `AuditLog`, append-only: actor, action, entity, before and after (redacted), IP, client app, request, time.
- `OrganizationSetting`: typed policies (KYC gates, approval thresholds, billing grace days and late fees, price staleness, references). Changes audited.

### Module Breakdown

- Backend domains (`src/graphql|services|models/<domain>`): organizations, clientApps, auth, users, crm (customers), employees, access, kyc, catalog, pricing, inventory, commerce, vaults, custody, deposits, agreements, billing, payments, withdrawals, deliveries, engagement (appointments, enquiries, support), notifications, uploads, audit, settings, reports.
- Website: home, about, services, gold trading, vault storage, safe deposit boxes, secure delivery and collection, marketplace (list, filter, detail), FAQ, contact and appointments, legal pages, delivery tracking.
- Customer portal: auth (sign-up, verify email, sign-in, reset, MFA), overview, profile and security, KYC, cart and checkout, purchases, assets and asset detail, vaults, deposits, agreements, billing and invoices, payments, withdrawals, transactions, notifications, support.
- Tenants portal: dashboard analytics, customers, KYC review, products, inventory, pricing, orders, facilities, storage units, deposits, custody, agreements, recurring billing, invoices, payments and reconciliation, withdrawals and approvals, deliveries, employees, roles and permissions, reports, notification templates, settings, audit log.

### Build Plan

The user chose to start with the backend and the marketing website. Each phase ends with its features verified end to end before the next starts.

1. **Phase 1 — Platform foundation (backend).** Replica-set local MongoDB; migrations runner; organizations and client-app registry with the `client` header; per-organization reference counters; users, registration, email verification, sign-in, refresh sessions, sign-out, password reset, rate limits; Resend email for auth messages; employees, permission catalog, seeded roles, Shield rules, staff TOTP; audit log; private uploads.
2. **Phase 1W — Website (in parallel once the client registry exists; started 2026-12-05 in `imperium-vault-gaurd` as a full redesign with a new logo).** Scaffold the website, design system (near-black and navy, metallic gold, ivory), layout, homepage and company pages with company-approved content, contact enquiries and appointment requests (backend engagement module with rate limiting).
3. **Phase 2 — Catalogue and commerce.** Catalogue, pricing (manual first, provider once chosen), inventory; tenants portal product management (the catalogue is filled by staff, never seeded with invented products); website marketplace pages; customer portal rebuild with auth screens, cart, checkout, payments, orders.
4. **Phase 3 — KYC, vaults, deposits, custody.**
5. **Phase 4 — Agreements, recurring billing, withdrawals, deliveries.**
6. **Phase 5 — Administration depth.** Analytics, reports, notification templates, settings, audit views.
7. **Phase 6 — Quality and deployment.** Security testing, performance, accessibility and responsive checks, deployment, documentation.

## Supporting Sources

- [[../sources/imperium-vault-guard-platform-brief|Imperium Vault Guard Platform Brief]]: the user's draft brief and architecture decisions.
- Repository and live-site inspection on 2026-12-01.

## Related

- [[../projects/imperium-vault-guard|Imperium Vault Guard]]
- [[../projects/foundry-backend|Foundry Backend]]
- [[../projects/imperium-customer-portal|Imperium Customer Portal]]
- [[../syntheses/new-project-bootstrap-operating-manual|New Project Bootstrap Operating Manual]]
- [[../syntheses/software-development-operating-manual|Software Development Operating Manual]]

## Open Questions

- **Regulation:** Imperium's HMRC anti-money-laundering supervision status, required customer due diligence, sanctions and politically exposed person screening, record retention, and whether cash payments are accepted.
- **VAT:** treatment of investment gold, jewellery, silver and storage services, to be confirmed by the company's accountant.
- **Payments:** gateway choice, limits for high-value card payments, bank-transfer workflow.
- **Pricing:** live price provider, premiums and service charges, price-lock window, or manual prices at launch.
- **Scope:** customer sell-back or trade-in at launch; buy-and-store directly into a vault; delivery partners and service areas.
- **Billing policy:** in advance or arrears, anchor date, proration, minimum term, grace period, late fees, arrears handling under the customer contract.
- **Withdrawals:** value thresholds and approvers for multi-person approval; vault dual-control rules.
- **Data:** hosting region and residency for KYC documents, retention periods, whether existing Supabase data must be migrated.
- **Content:** company facts (founding year, locations, insurance cover), verified testimonials, photography, legal pages.
- **Facilities:** vault locations, unit types, sizes and fee schedule.
- **Brand and domains:** vector logo, typography, domain plan for website, portal, admin and API.
