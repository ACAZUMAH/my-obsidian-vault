---
type: source
status: active
created: 2026-12-20
updated: 2026-12-20
tags: [foundry, imperium, correction, email, notifications, website]
sources:
  - ../../raw/sources/2026-12-20-imperium-react-email-status-notifications-business-removal.md
confidence: high
---

# Imperium React Email, Status Notifications And Business Removal

## Source

- Raw file: [2026-12-20-imperium-react-email-status-notifications-business-removal.md](../../raw/sources/2026-12-20-imperium-react-email-status-notifications-business-removal.md)
- Date: 2026-12-20
- Author: User (correction and directives)
- Ingested: 2026-12-20

## Core Claims

- Transactional email in the user's backends is built with React Email, as in their other projects (compFlow, Bora); hand-built HTML strings were a correction ("why are they not built with react").
- Every shipment status update emails the customer, not only the booking. The user supplied a sample status-update email as the shape: a branded header, a greeting, the tracking number and new status, and a track button.
- The customer portal must show a notifications feature, not only backend plumbing.
- The Imperium website offers no business service: the For businesses section and everything about it are removed.

## Useful Details

- Backend shape adopted: templates as React components with a shared `EmailLayout`, an `index.tsx` of async `get…EmailTemplate` functions that `render()` and derive plain text with `toPlainText`; write each sentence as one template literal because React's server render inserts `<!-- -->` between adjacent text nodes.
- A status update is an event that becomes the shipment's latest live event; an event dated behind a later one fills in the timeline and tells nothing.
- Notices go to a feed keyed by the customer record with one item per event (`dedupeKey`), plus email; they never throw, so the staff action always stands.

## Connections

- [[../projects/foundry-backend|Foundry Backend]]
- [[../projects/imperium-customer-portal|Imperium Customer Portal]]
- [[../projects/imperium-vault-guard|Imperium Vault Guard]]
- [[../syntheses/software-development-operating-manual|Software Development Operating Manual]]

## Contradictions Or Tensions

- Supersedes the Foundry Backend page's earlier description of email templates as plain TypeScript with no React.

## Open Questions

- Website appointment requests not yet linked to a customer get no confirmation email; only linked customers are told.
- Overdue-invoice reminders wait for the scheduled billing work.
