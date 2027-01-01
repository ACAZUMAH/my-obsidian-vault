---
type: source
status: active
created: 2027-01-01
updated: 2027-01-01
tags: [imperium-vault-guard, email, hostinger, template, branding]
sources:
  - ../../raw/sources/2027-01-01-imperium-hostinger-mail-letter-template.md
confidence: high
---

# Imperium Letter Template For Hostinger Mail

## Source

- Raw file: [2027-01-01-imperium-hostinger-mail-letter-template.md](../../raw/sources/2027-01-01-imperium-hostinger-mail-letter-template.md)
- Date: 2027-01-01
- Author: User (request); agent (design and editor findings)
- Ingested: 2027-01-01

## Core Claims

- Imperium wants a ready-made template in Hostinger Mail, which its staff use to write to customers (user, 2027-01-01).
- It is one branded letter for any subject, in the colours of Imperium's other emails: near-black band with the gold logo, letter on the cream `#ede5d3`, near-black footer with the public contact details.
- Hostinger Mail takes HTML for a template: in the Templates dialog, the A icon, then Source code.

## Useful Details

- Text that staff edit sits in one table cell as plain lines that take the cell's style. Hostinger's editor joins table rows that look alike when a line between them is deleted, and Enter copies the style of the line above.
- The editor keeps tables, inline styles, `bgcolor` and embedded images; it removes `<style>` blocks and comments, so Outlook-only code does not survive. An embedded image is sent as an inline attachment named from its `data-filename`.
- Only the body goes into the message, above the mailbox signature, so staff choose no signature for these letters.
- Files: `/Users/acazumah/Documents/Foundry/hostinger-mail-template/`, outside every repository.

## Connections

- [[../projects/imperium-vault-guard|Imperium Vault Guard]]
- [[imperium-email-colours-per-organization-brand|Imperium Email Colours Per-Organization Brand]]

## Contradictions Or Tensions

- The platform's own emails draw the message on a white card; this letter uses the brand's cream.

## Open Questions

- Not yet saved in the real mailbox, nor opened in real Gmail or Outlook.
