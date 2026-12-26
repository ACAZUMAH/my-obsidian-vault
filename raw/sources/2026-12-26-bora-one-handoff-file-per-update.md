# Bora: one update, one handoff file

Date: 2026-12-26
Source: owner instruction in a Claude Code session on `bora-capital-backend`.

## The owner's words (verbatim)

> if there's an md I should send to the frontend guy, please put all in one md file

## What happened

- One uncommitted backend update was built fix by fix over several days. The agent wrote a separate dated handoff each time a fix touched the app or the admin portal, so the owner had three files for one update.
- This repeats the 2026-10-13 correction, which merged two files of one unpushed batch into one.

## Resolution

- `docs/frontend-handoff-2026-12-26.md` covers the whole update in its final state, with each item marked for the customer app or the admin portal. It replaces the three separate files.
- Before it was handed over, every quoted text, file name and operation in it was checked against the clients' latest pushed code and the current backend.
