# LivelyCura: Barcode Scanning At The Tills And On Products — Owner Decisions

- Date: 2026-12-19
- Source: The product owner's reply in a Claude Code session, after the agent presented its picks for the HQ board task `pos-barcode-scanning`
- Workspace: `/Users/acazumah/Documents/LivelyCura`

## Verbatim

> "okay all you picks, but create new branches"

## Context

The agent's message listed these picks, which the reply accepts in full:

- Scanners: on the web portal and the desktop app, any USB or Bluetooth scanner that types like a keyboard. On serlp-mobile, the phone camera; a Bluetooth scanner paired to the phone works by typing into the product search box.
- Codes: EAN-13, EAN-8, UPC-A, UPC-E, Code 128, Code 39, QR and GS1 DataMatrix (the square code on many medicine packs, with the product number read out of it).
- What a scan matches, in order: the product's Barcode field, then its product code (SKU), then the EAN, UPC or GTIN numbers under Compliance. Leading zeros are ignored, because iPhones read a UPC label with an extra 0 in front.
- A scan follows the same rules as tapping the product (a price at the branch, the stock warnings). An archived or not-for-sale product is named in the message rather than "not found". A code matching several products (possible only through product codes and Compliance numbers) shows a short list to pick from.
- Carton barcodes: one barcode always means one unit; selling by the carton stays out of this work.
- Unknown barcode at the till: the "No product has barcode …" message carries an Add product button for people allowed to add products, opening New product with the barcode filled in (a new tab on the web, a screen on top on the phone). The new product is not put in the cart.
- Other screens (stock taking, receiving, transfers): not in this build. Search matching exact barcodes and product codes lets scanning into any product search box find the product; "each scan adds or counts one" on those screens is the next round.
- What people meet: the web tills (Sale POS, Order POS and the fixed Sell screen listener) take a scan whether or not the cursor is in the search box; the phone tills get a Scan button that keeps the camera open, vibrates and beeps per scan, and adds a held item only once; the web Barcode field takes a scan without saving the form and warns at once when another product uses the code; the phone Barcode field gets a scan icon; duplicate barcodes get a plain message instead of the database error; the phone's camera permission text mentions scanning barcodes.

The added instruction "create new branches" moved the work off the shared `feature/hrm` branch. The agent cut `feature/barcode-scanning` from `develop` in livelycura-backend, livelycura-pharmacy-portal (with main's release commits routed through local develop) and serlp-mobile, without switching the working folders.
