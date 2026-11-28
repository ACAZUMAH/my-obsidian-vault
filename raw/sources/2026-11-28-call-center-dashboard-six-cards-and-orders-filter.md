# C.E.Q.A Call Center: dashboard cut to six cards, agent filter on the Orders tab (2026-11-28)

- Date: 2026-11-28
- Author: the user, in a C.E.Q.A Claude Code session
- Recorded from: the user's message (quoted verbatim below), the change built from it, and browser checks against the user's local dev server and live API
- Repository: `call-center-web-app`, `src/dashboard` and `src/orders`
- Status when recorded: built and verified in the browser; not committed

## The user's words (verbatim)

> You can take these out:
> Customer support
> Order status
> Your latest orders
>
> and give them only these on the dashboard:
>
> Net sales
> Total Orders
> Average order
> Payment method
> Sales by branch
> Delivery vs pickup
>
> and at the orders tab let's add a filter for them to be able filter the latest orders

## What was built

- The dashboard shows exactly six cards: net sales, total orders, average order, payment method, sales by branch, delivery vs pickup. "Only these" also removed the this-period-vs-last chart and the "Not counted yet" card, which were not on the list.
- Their hooks and queries went with them: previous-period trend, latest orders, resolved chats, the chat queue reads, the in-progress/cancelled/failed totals in the summary request (8 aliases to 4), and the nine order-status counts in the breakdown request (20 aliases to 11).
- "Orders fulfilled" is labelled "Total orders", with a "Delivered or picked up" footnote, because the count is still fulfilled orders only.
- Layout: wide screens 3 x 2 (key figures over breakdowns, both rows the same height); tablets put the payment card on its own row; phones are one column with orders and average side by side.
- Orders tab: a "Taken by: Everyone / Me" filter, first in the filter panel. "Me" sends `callCenterAgentId: [<signed-in agent id>]` to `getAllCallCenterAgentOrders`. Checked against the live API: with "Me", every returned order belonged to the signed-in agent; "Everyone" returned several agents' orders and some with no agent.
- The filter state is persisted (redux-persist on the whole root), so the stored value is the choice ("me"), not the agent id. The id is read from the signed-in user at query time, so another agent signing in on the same browser sees their own orders, never the previous agent's.

## Noticed in passing

- The Orders "Show Filters" badge counts `filters.status !== null`, which is true while status is undefined, so it shows 1 with no filter set. This bug was there before this change and was left unchanged.
