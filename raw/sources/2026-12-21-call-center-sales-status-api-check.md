# C.E.Q.A Call Center: live check of the totals API's sales default, and the dashboard switch (2026-12-21)

- Date: 2026-12-21
- Author: the user, in a C.E.Q.A Claude Code session ("okay check and update", after the teammate's 2026-12-19 definition was explained)
- Recorded from: read-only GraphQL probes run from the user's signed-in local dev session (agent token), plus the change built from them
- Repository: `call-center-web-app`, `src/dashboard`
- Status when recorded: built and verified in the browser; not committed

## Probe

Each totals query was sent with no `status`, with the five sales statuses, with all nine statuses, and with each status alone. Two scopes were used: the signed-in agent for 2026-01-01 to now, and the whole brand with `allTime: true`.

| Query | No `status` sent | Matches |
|---|---|---|
| `getTotalCallCenterAgentOrderSales` | agent 109,400 / brand 152,400 pesewas | exactly `ACCEPTED`+`READY`+`DELIVERING`+`DELIVERED`+`COMPLETED` |
| `getTotalCallCenterAgentOrderSalesList` | agent 7 orders / 109,400; brand 10 / 152,400 | the same five statuses |
| `getTotalCallCenterAgentOrders` (count) | agent 64 / brand 175 | **all nine statuses**, pending and cancelled included (five-status count: 7 / 10) |

- The teammate's claim holds for sales totals and the per-branch list, but not for the order count, which has no sales default.
- `getTotalCallCenterAgentOrderSalesList` returns `salesList: null`, not `[]`, when nothing matches.

## What was built

- Sales totals and the per-branch list send no `status`, so the API's sales default applies. Order counts send `SALES_ORDER_STATUSES` (`ACCEPTED`, `READY`, `DELIVERING`, `DELIVERED`, `COMPLETED`) explicitly, because without it they would count pending, cancelled and failed orders.
- `FULFILLED_ORDER_STATUSES` was replaced by `SALES_ORDER_STATUSES`. The summary aliases and fields were renamed from fulfilled* to sales/orders/previousSales/previousOrders.
- Copy: "fulfilled" and "delivered or picked up" wording was replaced. The Total orders footnote reads "Counted once accepted", empty states read "once an order is accepted", and the header reads "Your sales from accepted orders onward, by order date".
- Checked in the browser: every sales field went out with no status and every count field with the five statuses. Year showed GH¢1,094.00, 7 orders and a GH¢156.29 average, matching the probe (previously GH¢280.00 under delivered/completed only).

## Follow-up for the backend

- Ask the backend to give `getTotalCallCenterAgentOrders` the same sales default as the sales totals. The dashboard can then drop its explicit count statuses, and the business rule lives in one place.
