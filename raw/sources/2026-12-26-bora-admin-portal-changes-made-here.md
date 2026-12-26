# Bora: admin portal changes are made here, the handoff is for the customer app

Date: 2026-12-26
Source: owner instruction in a Claude Code session on `bora-capital-backend`.

## The owner's words (verbatim)

> we can fix the admin portal here only the customer app needs an md

## What happened

- The agent had just handed over one frontend handoff file for a backend update, with items for the customer app and for the admin portal.
- The owner answered that the admin portal's items are to be done in the same session, and that only the customer app needs a handoff file.

## Resolution

- The agent changed the admin portal's code, tests and documents in `Kusantec/bora-admin-portal`, and checked them against the updated backend.
- `docs/frontend-handoff-2026-12-26.md` was cut down to the customer app.
- Reading the portal's code found more places that depended on the old answers than the handoff had listed.
