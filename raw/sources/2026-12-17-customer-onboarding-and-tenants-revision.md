# Customer Onboarding, KYC Fields And Tenants Portal Revision

- Date: 2026-12-17
- Source: The user's message in a Claude Code session, after the agent reported the customer portal P1 build (portal, tenants, backend, website) as verified
- Workspace: `/Users/acazumah/Documents/Foundry`
- Follows: `raw/sources/2026-12-16-imperium-customer-portal-rebuild-decisions.md`

## The User's Words (Verbatim)

> kyc is wrong, that's now how it's supposed to be done the fucking old system taking user info wasn't this way

The user pasted the old prototype's Supabase `public."user"` table definition (reproduced below).

> they should be more info, there and also the type of valuables, the number of them, the commodity, number of pieces and all that, which will come from them they request. and we should be able to navigate them to the portal for them to log in with the email, finish up their kyc and set a new password, once it's approved then we book the delivery to pick the valuables from their place back to our storage facility
>
> also I noticed something, all the create screens on the tenant should have their own pages not sit ontop of the view all pages, and remove the kyc review tab away, name the label crm and change the directory into customers and remove the media and library tab and codes away.
>
> and the tenants portal is not complete, I don't see billing, billing history, transactions, orders,
>
> the shipping and the tracking of the order and everything is here https://www.imperiumsecurelogistics.com/ so le't try to reverse engineer it and see

## The Old Prototype's Customer Table (Pasted By The User)

One row per customer, mixing identity and one deposit:

- Identity: `username` (3 to 20), `first_name`, `last_name` (up to 100), `image_url`, `phone_number` (10 to 15, required), `email`, `password`, `address` (text, 10 to 200, required), `id_type` (`passport`, `driver_license`, `national_id`; required), `next_of_kin` (JSON: `name` 3 to 100 and `relationship` 3 to 50, both required), `comments`, `created_at`.
- Deposit: `vault_number`, `reference_number`, `commodity` (`gold`, `silver`, `platinum`, `diamond`, `other`), `form` (`bar`, `dust`, `coin`, `jewelry`, `other`), `number_of_pieces` (1 to 1000), `net_quantity` (0.1 to 10000, unit not stated), `purity` (0.1 to 100), `declared_value` (0 to 1,000,000,000), `fees_per_day` (0 to 1,000,000,000), `date_of_deposit`.

## Agent Findings The Same Day (Read-Only)

- The old portal's customer page showed every field above; its billing page listed invoices (`invoice_number`, `due_date`, `amount_due`, status Pending, Overdue or Paid) with the year's amount due, past overdue, a printable invoice and Pay; its tracking page read `shipments` (tracking number, current status, location and description, origin, destination, support contact) and `shipment_events` (status, location, description, event type, time).
- Foundry today: the customer record has names, email, phone, date of birth, address and notes, but no photo, ID type or next of kin; a storage request has a kind, one free-text item category, a description and a preferred date, with no commodity, form, pieces, weight, purity or declared value; a delivery has an address and events (status, note, time) but no origin, destination or per-event location; the catalogue's photo picker reads the media library.
- The logistics site answered with a Cloudflare human-verification check, which the agent does not complete.
