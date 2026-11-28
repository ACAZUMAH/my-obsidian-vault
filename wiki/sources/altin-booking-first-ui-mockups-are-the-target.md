---
type: source
status: active
created: 2026-11-28
updated: 2026-11-28
tags: [altin, mobile, react-native, ui, design, correction]
sources:
  - ../../raw/sources/2026-11-28-altin-booking-first-ui-not-drafted.md
confidence: high
---

# Altin Booking-First UI: The Drafts Are The Visual Target

## Source

- Raw file: [Built booking-first UI rejected as not matching the drafts](../../raw/sources/2026-11-28-altin-booking-first-ui-not-drafted.md)
- Date: 2026-11-28
- Author: the user, after checking the app on the simulator
- Ingested: 2026-11-28

## Core Claims

- User correction, 2026-11-28: the approved booking-first drafts (`docs/proposals/booking-first/mockups.html` and `screens/*.png`) are the visual target, not just a content and wording guide. A screen that reuses the drafted sentences but keeps the old look is not done.
- The user's UI standard is the one recorded in the vault and shown by the LivelyCura app redesigns (SERLP Mobile is the method and quality bar, never a template). Agents must read those before Altin UI work, not rely on the repository's summary of them.
- The rejected state: phase-0-hosted old screens in Book, Money, More and the fleet tabs, and a rebuilt Orders tab drawn with pre-booking-first shared components (uppercase section labels, dotted four-tone status badge, filled dark avatars and call buttons, 24/800 titles, no shared large-title header, legacy order-page sections left as they were).

## Useful Details

- Build order that follows the SERLP method: change the shared primitives first (theme tokens, a shared large-title tab header, section heading, status pill, avatar, call button, rows card, tab bar, sheet shell), then rebuild each tab against its PNG, one tab at a time with the owner checking on the device.
- Before calling a tab done, compare the device screenshot side by side with the drafted PNG, in light and dark.
- The drafts are light-only. Dark mode has to keep the drafted structure using the theme's dark tokens.
- The drafts conflict with some standing repository rules, so these need the owner's decision rather than an agent's choice: the organization line on tab headers versus "don't repeat the active organization's name in headers", weight 700 versus the theme guide's 800 titles, one outline icon set versus "don't swap icons not mentioned", and 0.5 versus the 0.3 card border.

## Connections

- [[../projects/altin-partner-mobile|Altin Partner Mobile]]
- [[altin-booking-first-approval|Altin Booking-First Plan Approval]]: the approval of the plan and drafts this correction enforces.
- [[altin-ui-serlp-reference-correction|Altin UI SERLP Reference Correction]]: the method and quality bar the user points to.

## Contradictions Or Tensions

- The approved drafts use sentence-case section headings, while the 2026-11-24 approved baseline (commit `ec4c43f`) had uppercase tracked More labels. Best current reading: the later approved drafts govern every booking-first screen.

## Open Questions

- The four rule conflicts listed above, put to the user on 2026-11-28.
