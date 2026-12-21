---
type: source
status: active
created: 2026-12-21
updated: 2026-12-21
tags: [foundry, admin, ux, navigation, decision]
sources:
  - ../../raw/sources/2026-12-20-foundry-admin-no-slide-overs.md
  - ../../raw/sources/2026-12-21-foundry-admin-organization-page-tabs.md
confidence: high
---

# Foundry Admin No Slide-Overs

## Source

- Raw file: [2026-12-20-foundry-admin-no-slide-overs.md](../../raw/sources/2026-12-20-foundry-admin-no-slide-overs.md)
- Raw file: [2026-12-21-foundry-admin-organization-page-tabs.md](../../raw/sources/2026-12-21-foundry-admin-organization-page-tabs.md)
- Date: 2026-12-20
- Author: User (directive)
- Ingested: 2026-12-21

## Core Claims

- Foundry admin opens every record on its own full page; registers use no slide-over drawers (user correction, 2026-12-20).
- The row, its name and the menu's "View details" open the page; the menu's edit items open the page on that editor.
- The organization page shows its sections in tabs, one at a time, not all laid out at once (user correction, 2026-12-21): Overview (facts, settings, status), Apps, Roles, Staff.

## Useful Details

- The page's back link returns to the register as it was left (filters, search, page), from history state, not the URL.
- An editor requested from the row menu opens only when the user may use it, and stays open across a reload of that history entry.
- The app shell must not take focus from an editor that a page opens on arrival.
- The tab lives in the URL and replaces the history entry; choosing another tab closes an open editor.

## Connections

- [[../projects/foundry-admin-portal|Foundry Admin Portal]]
- [[foundry-own-ui-design-directive|Foundry Own UI Design Directive]]

## Contradictions Or Tensions

- Supersedes the 2026-12-02 choice of slide-over detail with underline tabs (the Mate direction otherwise stands).

## Open Questions

- Whether the tenants portal should drop slide-overs the same way.
