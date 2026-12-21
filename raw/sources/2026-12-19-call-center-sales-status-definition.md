# C.E.Q.A Call Center: which order statuses count as sales (2026-12-19)

- Date: 2026-12-19 (relayed by the user on 2026-12-21)
- Author: a teammate, in a chat the user pasted into a C.E.Q.A Claude Code session
- Repository: `call-center-web-app`, `src/dashboard`
- Status when recorded: reported, not yet checked against the live API, and not adopted. The dashboard still counts only `DELIVERED` and `COMPLETED`.

## The teammate's words (verbatim, sender name removed)

> sales orders includes:
>
> accepted, ready, delivering,delivered,completed
>
> So update your analytics

> and by default the api gives you sales figures without passing any filters to override it

## Reading

- The business counts an order as a sale from `ACCEPTED` onward: `ACCEPTED`, `READY`, `DELIVERING`, `DELIVERED`, `COMPLETED`. `PREORDER`, `PENDING`, `CANCELLED` and `FAILED` are not sales.
- The totals queries reportedly apply that set by default when `status` is omitted. Sending `status` replaces the default, which is what the dashboard does today with `[DELIVERED, COMPLETED]`.
- This conflicts with the manager's original wording, "based on fulfilled orders". Under the teammate's definition, an accepted order counts immediately and drops out if it is later cancelled or fails.
