# C.E.Q.A Call Center: order notes integration (2026-12-21)

- Date: 2026-12-21
- Author: the user, in a C.E.Q.A Claude Code session ("there is a new chat feature for the orders, so let's add that"), supplying the backend team's order-notes integration guide
- Recorded from: the guide (kept in the repository as `call-center-web-app/docs/ORDER_NOTES_CALL_CENTER_GUIDE.md`), staging schema introspection, read-only staging WebSocket probes, and the change built from them
- Repository: `call-center-web-app`, new `src/orderNotes` feature root
- Status when recorded: built and verified against a disposable schema-backed mock; not committed

## Contract (from the guide, confirmed in the staging schema)

- Call-centre agents, brand admins and super admins are the `CALL_CENTRE` side; sales persons are `BRANCH`. Each side reads the other's notes.
- Every call names the order with `orderType` (`CUSTOMER_ORDER` for app/website, `CALL_CENTER_ORDER` for call-centre and scan-to-order) plus `orderId`.
- Operations: `getOrderNotes` (oldest first, max 200), `getUnreadOrderNotes` (branch replies unread by the call centre, newest first, cursor paged, limit ≤ 100), `sendOrderNote` (1–500 chars, trimmed, `statusCode` 201), `markOrderNotesRead` (marks the other side's notes read for the whole side; `data` = count), subscription `orderNoteAdded(orderId, branchId)` with `NEW`/`READ` events.
- Both order types expose `noteSummary { count unreadForBranch unreadForCallCentre lastText lastAt lastFromSide }`; pre-release orders return null. Note dates are ISO text; `noteSummary.lastAt` uses the order's epoch-millisecond format.
- Pushes `ORDER_NOTE` (branch replied) and `ORDER_NOTE_UNREAD` (branch has not read after 5 min) carry `kind`, `orderType`, `orderId`, `orderCode`, `noteId`, `entity`, `notificationId`, and also appear in `getStaffNotifications`.

## Probe (staging WebSocket, no credentials)

- `orderNoteAdded` without a token, and with an invalid token, both get a connection ack, then a field error `Invalid credentials` (`UNAUTHORIZED`, 401) and completion.
- So authorization is per subscription field, not at connect: the app's previous token-less graphql-ws client could never receive order-note events, and adding the token to `connectionParams` cannot break the existing chat/payment subscriptions.

## What was built

- `SubscriptionProvider` reads the token from the Redux store in `connectionParams` at every (re)connect and calls `wsClient.terminate()` when token or active tenant scope changes; graphql-ws treats 4499 as retryable, so live subscriptions resubscribe on a fresh, correctly scoped connection.
- `src/orderNotes`: one-operation hooks (queries as `queryOptions`/`infiniteQueryOptions` plus fetch returning the payload so the global `statusCode` 401/403 handling applies; mutations in the location-hook `handle<Operation>` shape; the subscription via graphql-hooks), pure helpers, constants, interfaces, components, and tests.
- `OrderNotes` panel at the top of the right column on both order screens; marks branch replies read only while the document is visible, once per new set of unread replies.
- `OrderNotesInbox` header menu of unread replies (polls every 30 s, Load more by cursor); its brand-wide subscription patches `noteSummary` inside cached order-list pages instead of refetching every loaded page, and refreshes the inbox only on branch replies or call-centre reads.
- `OrderNoteSummaryBadge` in desktop rows and mobile cards: new replies (red), "Not read by branch" (orange), else a note count.
- Bell and service-worker clicks on order-note notifications open the order route by `orderType`.

## Verification

- `tsc`, ESLint on touched files, 60 focused tests, and `yarn build` pass. Five `src/customer` failures (JSDOM AbortSignal realm) also fail on a clean HEAD.
- A disposable local mock built from the staging introspection schema validated every operation document (zero validation errors), enforced the Bearer token on the socket, and exercised: list badges, inbox → order, automatic mark-read, sending, live branch read receipt, live branch reply while the screen is open, a live badge on an order with no notes (no list refetch), bell routing, the app-order screen, and dark/mobile layouts.
- Mantine `Badge` labels ellipsize inside auto-layout table cells; `styles={{ label: { overflow: "visible" } }}` lets the full label set the column's minimum width.
