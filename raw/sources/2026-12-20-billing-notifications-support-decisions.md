# Imperium: Scheduled Storage Billing, Portal Notifications And Support — User Decisions

- Date: 2026-12-20
- Source: The user's answers to four design questions in a Claude Code session (Foundry workspace), after asking to "work on these 'Notifications and support in the portal. Both are waiting on their backend modules.and Scheduled storage billing. Staff press Bill storage each month by hand; nothing runs it automatically.'"
- Workspace: `/Users/acazumah/Documents/Foundry`

## Verbatim answers

> Scheduler: "In-process hourly check (Recommended)"
> Billing rule: "Toggle, bills on the 1st (Recommended)"
> Notifications: "In-app feed + email (Recommended)"
> Support: "Threaded tickets (Recommended)"

## Context: the options as offered

- Scheduler, chosen: the backend checks every hour, and any organization due and not yet billed for the last month is billed; it catches up after deploys and restarts and needs no new infrastructure. Not chosen: a DigitalOcean App Platform scheduled job (a cron container in the app spec), or an external cron calling a protected endpoint with a secret. `runStorageBilling` is already idempotent per customer and month, so overlapping runs issue each invoice once.
- Billing rule, chosen: a "Bill storage automatically" switch in the tenants portal's Billing settings; it bills the previous month once that month has ended in the organization's time zone; the manual Bill storage stays. Not chosen: a switch plus a run day (1 to 28), or always on for every organization with billing settings.
- Notifications, chosen: a feed in the customer portal with read and unread, plus an email for the important events: invoice issued or overdue, shipment status change, identity decision, appointment confirmed or cancelled, order price confirmed, support reply. Not chosen: in-app only, or email only.
- Support, chosen: a customer opens a ticket with a subject and a message; staff reply from a Support inbox in the tenants portal; both sides see the thread; statuses open, answered and closed. Not chosen: tickets with file attachments, or a simple message into the existing inbox answered by email.

The same session also built, on the user's request "there shipment to if we create one there should be an email send to them with the tracking number", an email to the customer's side of a new shipment with its tracking number (uncommitted at capture).
