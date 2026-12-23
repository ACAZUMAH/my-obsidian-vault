---
type: source
status: active
created: 2026-12-23
updated: 2026-12-23
tags: [livelycura, serlp, custom-apps, storefront, branches, decision]
sources:
  - ../../raw/sources/2026-12-23-livelycura-branch-opening-delivery-hours-decisions.md
source_date: 2026-12-23
ingested: 2026-12-23
confidence: high
---

# LivelyCura: Branch Opening And Delivery Hours For Storefront Apps

## Source

- Raw file: [Branch hours decisions](../../raw/sources/2026-12-23-livelycura-branch-opening-delivery-hours-decisions.md)
- Date: 2026-12-23
- Author: Product owner (verbatim acceptance of the agent's listed picks)
- Ingested: 2026-12-23

## Core Claims

- Each Branch gets opening hours per day of the week (any day can be Closed) and delivery hours per day; storefront apps (Check City, Red and Hot) take orders only while the branch is open, and delivery only inside delivery hours, so outside them only Pickup is offered.
- "Automatic" is computed from the clock at every listing, fee estimate and order; the Sells online, Pickup and Delivery switches are never flipped by a timer and remain the manual override for holidays or early closes.
- Empty delivery hours follow opening hours; delivery hours must sit inside opening hours; a closing time earlier than the opening time runs past midnight and belongs to the opening day; a branch with no hours is open all day, so no migration is needed.
- Times are read in the organization's existing time zone; no new time-zone settings are added.
- Apps keep closed branches listed with "Closed · opens …", pick the nearest open branch, turn Place Order off when every branch is closed, and grey Delivery with its start time; the backend refuses late fee estimates and orders with a closing message. Walk-in counter sales are not checked.
- The portal edits hours on the custom app Branches tab (shared with Selling's Online store) and on each branch page, with the switches' permission; serlp-mobile gets the switches and hours for parity.
- Ordering ahead for opening time is out of scope.

## Useful Details

- Work lives on `feature/branch-hours` branches cut from `develop` in livelycura-backend, livelycura-pharmacy-portal, serlp-mobile, livelycura-check-city-app and livelycura-red-and-hot-app. Release order: backend, then portal and serlp-mobile, then the apps, because the apps query the new fields.

## Contradictions Or Tensions

- None known. The organization time zone is read only; time-zone features remain owned elsewhere.

## Open Questions

- None at capture.

## Connections

- [[../projects/livelycura-backend|LivelyCura Backend]]
- [[../projects/livelycura-pharmacy-portal|LivelyCura Pharmacy Portal]]
- [[../projects/serlp-mobile|SERLP Mobile]]
- [[../projects/livelycura-check-city-app|LivelyCura Check City App]]
- [[../projects/livelycura-red-and-hot-app|LivelyCura Red And Hot App]]
