---
type: source
status: active
created: 2026-12-17
updated: 2026-12-17
tags: [imperium-vault-guard, customer-portal, tenants-portal, foundry, kyc, decision]
sources:
  - ../../raw/sources/2026-12-17-customer-onboarding-and-tenants-revision.md
  - ../../raw/sources/2026-12-17-onboarding-revision-decisions.md
confidence: high
---

# Customer Onboarding And Tenants Portal Revision

## Source

- Raw file: [2026-12-17-customer-onboarding-and-tenants-revision.md](../../raw/sources/2026-12-17-customer-onboarding-and-tenants-revision.md)
- Raw file: [2026-12-17-onboarding-revision-decisions.md](../../raw/sources/2026-12-17-onboarding-revision-decisions.md)
- Date: 2026-12-17
- Author: User (correction after the P1 build report), with the agent's read-only findings the same day
- Ingested: 2026-12-17

## Core Claims

- KYC must collect more about the customer than P1 does, as the old prototype did: at least a photo, the ID type and a next of kin (name and relationship), with phone and address (user correction).
- What the customer wants stored comes from their storage request: the commodity, its form, the number of pieces and the rest of the old deposit fields (user direction).
- Onboarding order: staff send the customer to the portal, the customer signs in with their email, sets a password and finishes KYC; once staff approve it, staff book a collection to bring the valuables from the customer's address to the storage facility (user direction).
- Tenants portal: every create screen is its own page, never a card above a register; the KYC reviews tab goes; the Customers group is labelled CRM and its Directory entry becomes Customers; the Media > Library tab and its code go (user direction).
- The tenants portal still lacks billing, billing history, transactions and orders (user statement).
- Shipping and order tracking should follow `imperiumsecurelogistics.com`, to be studied (user direction).

## Decisions (User, 2026-12-17)

- KYC collects the old fields plus an ID number: photo, phone, date of birth, address, ID type and number, next of kin (name, relationship, phone), proof of address and comments.
- Catalogue photos are uploaded inside the category and product forms; the backend's upload stays, the tenants Media screen and its code go.
- CRM holds Customers, Enquiries, Appointments and Storage requests, as the backend's crm module does; in the tenants code they become one `src/crm` domain with routes under `/crm`.
- Payments: customers pay by bank transfer or in person and staff record each payment against its invoice; no card data, a card gateway later.

## Useful Details

- The old table mixed identity with a single deposit on one row and kept a `password` column; Foundry keeps identity on the customer and KYC, declared items on the storage request, and verified custody facts (vault number, fees per day, date of deposit) on a deposit record, so one customer can hold several deposits (agent recommendation, pending the user's confirmation).
- The catalogue's photo picker reads the media library; removing the library needs another way to add category and product photos (agent finding).

## Connections

- [[../projects/imperium-customer-portal|Imperium Customer Portal]]
- [[../projects/foundry-tenants-portal|Foundry Tenants Portal]]
- [[../projects/foundry-backend|Foundry Backend]]
- [[imperium-customer-portal-rebuild-decisions|Imperium Customer Portal Rebuild Decisions]]

## Contradictions Or Tensions

- Supersedes the P1 KYC scope in [[imperium-customer-portal-rebuild-decisions|Imperium Customer Portal Rebuild Decisions]] (documents and their outcome only).
- Reverses the tenants portal's media library and KYC reviews screens and its create cards above registers.

## Open Questions

- The units for weight and purity (proposed: grams, fineness in parts per thousand, carats for diamonds), VAT and the storage fee cadence for invoices, and what the logistics site shows behind its human-verification check.
