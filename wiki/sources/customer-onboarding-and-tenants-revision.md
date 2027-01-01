---
type: source
status: active
created: 2026-12-17
updated: 2027-01-01
tags: [imperium-vault-guard, customer-portal, tenants-portal, foundry, kyc, shipping, decision]
sources:
  - ../../raw/sources/2026-12-17-customer-onboarding-and-tenants-revision.md
  - ../../raw/sources/2026-12-17-onboarding-revision-decisions.md
  - ../../raw/sources/2026-12-18-shipping-and-tracking-decisions.md
  - ../../raw/sources/2026-12-20-billing-notifications-support-decisions.md
confidence: high
---

# Customer Onboarding And Tenants Portal Revision

## Source

- Raw file: [2026-12-17-customer-onboarding-and-tenants-revision.md](../../raw/sources/2026-12-17-customer-onboarding-and-tenants-revision.md)
- Raw file: [2026-12-17-onboarding-revision-decisions.md](../../raw/sources/2026-12-17-onboarding-revision-decisions.md)
- Raw file: [2026-12-18-shipping-and-tracking-decisions.md](../../raw/sources/2026-12-18-shipping-and-tracking-decisions.md)
- Raw file: [2026-12-20-billing-notifications-support-decisions.md](../../raw/sources/2026-12-20-billing-notifications-support-decisions.md)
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

## Decisions (User, 2026-12-18: Shipping And Tracking)

- Public tracking keeps the reference plus the postcode and shows only the status, places at city level, the expected delivery date and the timeline; never the parties' names, addresses, phones or emails, the contents, weight, freight or payment, since for valuables those mark a target.
- Deliveries are called Shipments in the tenants portal and the customer portal.
- A shipper's or receiver's address may be in any country.
- Foundry's random tracking reference stays, with no prefix; the reference site's sequential digits are not copied. Amended 2026-12-22: it is what a booking starts with, and staff may change it (below).

## Decisions (User, 2026-12-20: Scheduled Billing, Notifications, Support)

- Scheduled storage billing runs inside the backend: an hourly check bills every opted-in organization whose last month has ended in its time zone and is not yet billed, catching up after restarts; no DigitalOcean job or external cron. It relies on `runStorageBilling` being idempotent per customer and month.
- Each organization opts in with a "Bill storage automatically" switch in the tenants portal's Billing settings; it bills the previous month from the 1st. The manual Bill storage stays.
- Customer portal notifications are an in-app feed with read and unread plus email for the important events (invoice issued or overdue, shipment status change, identity decision, appointment confirmed or cancelled, order price confirmed, support reply).
- Support is threaded tickets: the customer opens one with a subject and a message, staff reply from a Support inbox in the tenants portal, both sides see the thread, and a ticket is open, answered or closed. No attachments in this round.

## Decisions (User, 2026-12-22: Staff KYC, Tracking Numbers)

- Staff can create a customer with the whole KYC, profile picture included, and edit all of it afterwards; it is not only for the customer's own onboarding.
- A generated tracking number is editable until the shipment moves from Shipping initiated to any other status, then it is fixed. Earlier numbers keep finding the shipment (agent's design, so a number already given out still works).

## Decisions (User, 2026-12-23: Joint Names, Documents, White Tracking)

- A shipment can be in joint names: the second name is optional, for whether the shipment is joined or not. It applies to the shipper and the receiver alike (agent's reading). Withdrawn on 2026-12-24 (below).
- A customer has a documents section: staff upload documents for them in the staff app and the customer sees them in the customer portal.
- The website's tracking information shows on a white background, not black. Corrected the same day: “white” meant the cream of the How tracking works section, never pure white.

## Decisions (User, 2026-12-24: Joint Accounts)

- Joint belongs to the customer, not to a shipment: the user had misheard the client (“I didn't listen well when they were explaining”). The second name on a shipment, built on 2026-12-23, came from that mishearing, and the user had it removed the same day (“Remove it”): a shipment's shipper and receiver have one name each, which holds everyone's for a joint customer.
- Creating a customer in the staff app has two tabs, Single and Joint. Single makes one customer with all the details; Joint makes one joint account for two, three or four people, with each one's details entered.
- In the customer portal, a joint account's holding shows its holders' details side by side, then the holding's details below.
- Agent's design, not yet confirmed by the user: a joint account is one customer record with one reference, one identity check that needs everyone complete, and one set of holdings, orders and invoices; only the first person's email signs in; nobody can be added to or removed from an account once it exists; a shipment saved with a second name keeps both, joined into its one name.

## Decisions (User, 2026-12-24: Support Chat)

- The user rejected how the support screens built on 2026-12-22 look, in both apps (“I still don't like how the ui looks, both the tenants and the portal”), and picked each new look from a board of real product screens.
- Staff app: a chat inbox, the tickets, the open conversation and the customer's details side by side, filling the window.
- Customer portal: two panes, the customer's conversations on the left and the open one on the right, down to the message box. With nothing open it asks “How can we help?” over ready topics, so there is no separate ticket form. On a phone it is the list, then the conversation.
- Unchanged: a conversation is a ticket with a reference and one of three statuses, live, without attachments, and the customer sees the organization's name, never the staff member's.
- Agent's design, not yet confirmed by the user: the topics are Shipment, Storage, Invoice and Documents; the topic picked names the ticket, and without one its first words do; staff see each customer's picture, a small copy of their identity check photo, beside their tickets.

## Decisions (User, 2026-12-31: Joint Onboarding)

- A real customer with a joint account for two could not finish the portal's onboarding: it went back and forth between them, and though they uploaded documents and filled everything in, it never reached Review and submit (user report).
- When staff have filled in everything for one person and not the other, the onboarding shows only the forms of the person who isn't complete.
- When neither is filled in, it shows both people's forms side by side.
- Agent's design, not yet confirmed by the user: the same holds for three or four people; someone who is complete stays named above the steps, with a Change button that brings their forms back; one Save and continue saves each person's part, so one person's gap never holds back another's; the review always opens and lists what is still needed.

## Decisions (User, 2027-01-01: A Customer On A New Shipment)

- Staff could book a shipment for a customer only by opening that customer's record first. The new shipment page opened from Shipments must offer the customer too (user: “there should be an option at the shipment part on the create shipment page for the use a customer as well”).
- Agent's design, not yet confirmed by the user: an optional Customer field at the top of the page. Choosing one fills the receiver of a delivery, or the shipper of a collection, from their record, and books the shipment for them, so it shows in their customer portal. Taking the choice back takes their details out again unless staff have changed them, because the tracking number goes to the email on that side. A collection still needs the customer's identity verified first, and the page says so before staff press Book shipment.

## Useful Details

- The old table mixed identity with a single deposit on one row and kept a `password` column; Foundry keeps identity on the customer and KYC, declared items on the storage request, and verified custody facts (vault number, fees per day, date of deposit) on a deposit record, so one customer can hold several deposits (agent recommendation, pending the user's confirmation).
- The catalogue's photo picker reads the media library; removing the library needs another way to add category and product photos (agent finding).
- The reference logistics site is WordPress with the WPCargo plugin. Each shipment has a shipper and a receiver, shipment details (Incoterm, mode, packages, weight, carrier and its reference, pickup, departure and expected delivery dates, freight, payment mode) and a history whose rows carry a location and who handled them; it prints a three-copy waybill with a barcode. Its public tracking shows both parties' contact details to anyone with the number, its history rows can be deleted, and it checks none of its dates or amounts (agent reading of the user's screenshots, 2026-12-18). Foundry adopts the fields, typed and validated, with updates never deleted.

## Connections

- [[../projects/imperium-customer-portal|Imperium Customer Portal]]
- [[../projects/foundry-tenants-portal|Foundry Tenants Portal]]
- [[../projects/foundry-backend|Foundry Backend]]
- [[imperium-customer-portal-rebuild-decisions|Imperium Customer Portal Rebuild Decisions]]

## Contradictions Or Tensions

- Supersedes the P1 KYC scope in [[imperium-customer-portal-rebuild-decisions|Imperium Customer Portal Rebuild Decisions]] (documents and their outcome only).
- Reverses the tenants portal's media library and KYC reviews screens and its create cards above registers.
- The 2026-12-24 joint account decision replaces the 2026-12-23 reading that a shipment is what is in joint names, and takes the shipment's second name away.

## Open Questions

- The units for weight and purity (proposed: grams, fineness in parts per thousand, carats for diamonds), VAT and the storage fee cadence for invoices.
