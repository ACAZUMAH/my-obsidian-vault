---
type: source
status: active
created: 2026-12-27
updated: 2026-12-27
tags: [backend, conventions, concurrency, correction]
sources:
  - ../../raw/sources/2026-12-27-changed-time-not-version-numbers.md
source_date: 2026-12-27
ingested: 2026-12-27
confidence: high
---

# Compare Changed Time, Not Version Numbers

## Source

- Raw file: [Compare the last-changed time; no version numbers on records](../../raw/sources/2026-12-27-changed-time-not-version-numbers.md)
- Date: 2026-12-27
- Author: The user (verbatim messages)
- Ingested: 2026-12-27

## Core Claims

- Do not add version or revision numbers to records so that people can work on them safely.
- When an action must apply only to what a person has read, compare the record's stored last-changed time: the client sends the time it showed, and the server refuses with a conflict when the record has changed since.

## Useful Details

- Match the time inside the database update itself, as well as in an earlier check that gives the clear message. An edit that lands between the two is then refused too.
- Bookkeeping writes that change nothing a reader sees must not move the time. In Mongoose, pass `{ timestamps: false }` to that update.
- Leave the check off actions that must always work, such as cancelling something whose record is updated in the background.

## Connections

- [[../syntheses/software-development-operating-manual|Software Development Operating Manual]] carries the rule under TypeScript And Backend Boundaries.

## Contradictions Or Tensions

- None.

## Open Questions

- None.
