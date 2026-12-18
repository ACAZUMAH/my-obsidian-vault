# Shipping And Tracking: Reference Site Study And Decisions

- Date: 2026-12-18
- Source: the user's screenshots of `imperiumsecurelogistics.com` (public tracking result and WordPress admin: shipment list, add and edit shipment, invoice and waybill prints), shared in a Claude Code session after neither the in-app browser nor Claude in Chrome could pass the site's Cloudflare check; then the user's answer to four questions in the agent's plan (local file `/Users/acazumah/Documents/Foundry/onboarding-and-tenants-revision-plan.md`, section R3 and section 5)
- Follows: `raw/sources/2026-12-17-onboarding-revision-decisions.md`
- Personal data shown in the screenshots (names, addresses, phones, emails) is deliberately not recorded here.

## What The Screenshots Show (Agent's Reading)

- WordPress 6.5 with the WPCargo plugin (6.6.15), WPBakery, Hostinger, PHP 7.3.
- Public tracking asks only for the consignment number and then shows the shipper's and receiver's names, addresses, phones and emails, the product and package, weight, payment mode, freight, dates and a shipment history (date, time, location, status, updated by, remarks).
- Admin shipment fields: shipper and receiver (name, phone, one-line address, email); type of shipment (an Incoterm, e.g. FOB), weight and packages as free text, product, payment mode, carrier, courier, mode (e.g. air freight), quantity, total freight, carrier reference no., origin and destination countries, departure time, pickup date and time, expected delivery date, comments; a current-status box (date, time, location, status, remarks) that appends a history row; history rows editable and deletable.
- Tracking numbers are 12 sequential-looking digits, one with an `ISL` prefix.
- Prints: an "Invoice" (company, barcode, both parties; no amounts) and a waybill in three copies (accounts, consignee, shipper) with a barcode and all shipment details.

## The User's Answer

The agent asked "Take the recommended answers for Q5 to Q8?"; the user answered "Use the recommendations". The four recommendations:

- Q5, public tracking: reference plus postcode; show only the status, places at city level, the expected delivery date and the timeline; never the parties, contents, weight, freight or payment.
- Q6, naming: "Shipments" in the tenants portal and the customer portal.
- Q7, international: a shipper's or receiver's address may be in any country.
- Q8, reference format: keep Foundry's random reference (e.g. `7KQ4-92XD`), with no prefix; the site's sequential digits are not copied.
