---
type: source
status: active
created: 2026-12-19
updated: 2026-12-19
tags: [livelycura, serlp, pos, catalog, barcode, decision]
sources:
  - ../../raw/sources/2026-12-19-livelycura-pos-barcode-scanning-decisions.md
source_date: 2026-12-19
ingested: 2026-12-19
confidence: high
---

# LivelyCura: Barcode Scanning At The Tills And On Products

## Source

- Raw file: [Barcode scanning decisions](../../raw/sources/2026-12-19-livelycura-pos-barcode-scanning-decisions.md)
- Date: 2026-12-19
- Author: Product owner (verbatim acceptance of the agent's listed picks)
- Ingested: 2026-12-19

## Core Claims

- Scanning covers the web portal, the desktop app and serlp-mobile. Web and desktop take any keyboard-style USB or Bluetooth scanner; serlp-mobile uses the phone camera, and a phone-paired Bluetooth scanner types into the product search box.
- Supported codes are EAN-13, EAN-8, UPC-A, UPC-E, Code 128, Code 39, QR and GS1 DataMatrix, with the GTIN read out of GS1 codes.
- A scan matches the product's Barcode, then its product code (SKU), then EAN/UPC/GTIN Compliance identifiers, ignoring leading zeros. It follows the same rules as tapping the product, names archived or not-for-sale products, and offers a short pick list when a code matches several products.
- One barcode is always one unit at the till; selling by the carton is out of scope.
- An unknown barcode at the till offers Add product (New product with the barcode filled in) to people allowed to add products; the new product is not put in the cart.
- Stock taking, receiving and transfers get only search-box scanning in this build; scan-to-add or scan-to-count there is the next round.
- The work lives on its own `feature/barcode-scanning` branches cut from `develop` in livelycura-backend, livelycura-pharmacy-portal and serlp-mobile, not on `feature/hrm` (owner: "create new branches").

## Useful Details

- The HQ board task is `tasks/pos-barcode-scanning.md` in livelycura-hq; its sub-tasks B-01 to B-03 record these decisions, and B-12 and B-13 carry the unknown-barcode and other-screens choices.
- Before this decision, the web Sell screen's scanner listener could never match (its queries fetched no barcode or SKU), product search matched only name, brand, manufacturer and description, and a duplicate barcode surfaced the raw MongoDB duplicate-key message.

## Connections

- [[../projects/livelycura-backend|LivelyCura Backend]]
- [[../projects/livelycura-pharmacy-portal|LivelyCura Pharmacy Portal]]
- [[../projects/serlp-mobile|SERLP Mobile]]
- [[../projects/serlp|SERLP]] (proposals keep scanning out until it ships)

## Contradictions Or Tensions

- None recorded. [[../projects/serlp|SERLP]] still lists barcode scanning as not built, which stays true until this ships.

## Open Questions

- None for the owner; build details are in the HQ build design for this task.
