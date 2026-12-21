---
type: source
status: active
created: 2026-12-21
updated: 2026-12-21
tags: [ceqa, call-center, orders, order-notes, graphql, subscriptions, notifications]
sources:
  - ../../raw/sources/2026-12-21-call-center-order-notes-integration.md
confidence: high
---

# Call Center Order Notes Integration

## Source

- Raw file: [2026-12-21-call-center-order-notes-integration.md](../../raw/sources/2026-12-21-call-center-order-notes-integration.md)
- Date: 2026-12-21
- Author: the user, with the backend team's integration guide (kept in the repository as `docs/ORDER_NOTES_CALL_CENTER_GUIDE.md`)
- Ingested: 2026-12-21

## Core Claims

- Order notes are a short, two-sided channel between the call centre (`CALL_CENTRE`: agents, brand admins, super admins) and the branch (`BRANCH`: sales persons). Each side reads the other side's notes; every call names the order by `orderType` plus `orderId`.
- The staging API authorizes `orderNoteAdded` per subscription field: without a token in graphql-ws `connectionParams` it acks the connection but answers `Invalid credentials`. The call-centre app's WebSocket client must therefore send `Authorization: Bearer <token>`, read at connect time, and reconnect on login or brand switch.
- Agents see notes in a panel on both order screens, badges from `noteSummary` on both order lists and mobile cards, unread branch replies inside the header notifications bell, and order-note bell/push clicks that open the order. The first build gave replies their own header icon; the user rejected that on 2026-12-21: "everything should go into the notifications menu, so remove the chat and the cart menus away".
- Branch replies are marked read only while the notes are on a visible screen, because `markOrderNotesRead` marks them read for the whole call-centre side and the branch sees "Read by".

## Useful Details

- `noteSummary` is null on orders placed before the release; treat it as no notes. `lastAt` follows the order's epoch-millisecond dates while note dates are ISO text.
- Live list badges are patched into cached infinite-query pages by order id; refetching would re-request every loaded page for each brand-wide event.
- The inbox refreshes only on `NEW` from `BRANCH` or `READ` by `CALL_CENTRE`; other events cannot change it.
- A disposable mock built from the staging introspection schema (`buildClientSchema` plus root resolvers and a graphql-ws server) validates operation documents and can fire branch events, which no agent session can produce alone.

## Connections

- [[../projects/call-center-web-app|Call Center Web App]]
- [[call-center-wider-search-hook-and-action-correction|Call Center Wider Search Hook And Action Correction]] (mutation hook shape reused)

## Contradictions Or Tensions

- The repository now has two query-hook styles for messaging features: chat/notifications use `executeGraphQL` and throw on `success: false`, while order notes return the payload so the global 401/403 handling sees `statusCode`.
- Foreground FCM messages are still not handled in the app; `ORDER_NOTE_UNREAD` reaches an open tab only through the 30-second staff-notification poll.

## Open Questions

- Does the server bind brand scope at WebSocket connect or per event? The app reconnects on tenant change either way.
- Should the in-app bell raise a toast for `ORDER_NOTE_UNREAD`, since it asks the agent to phone the branch?
