---
type: source
status: active
created: 2026-12-20
updated: 2026-12-20
tags: [foundry, imperium, correction, billing, scope]
sources:
  - ../../raw/sources/2026-12-20-scheduled-storage-billing-build-correction.md
confidence: high
---

# Scheduled Storage Billing Build Correction

## Source

- Raw file: [2026-12-20-scheduled-storage-billing-build-correction.md](../../raw/sources/2026-12-20-scheduled-storage-billing-build-correction.md)
- Date: 2026-12-20
- Author: User (correction)
- Ingested: 2026-12-20

## Core Claims

- Once the user has answered the design questions for a request, every part of it is ordered: build all of it in the same run. Building some parts and leaving another unbuilt until the user asks is a scope failure ("I said do it").
- Scheduled storage billing is built to the user's 2026-12-20 choices: an hourly in-process check, a Billing settings switch, the previous month billed from the 1st in the organization's time zone, and manual Bill storage kept.

## Useful Details

- Backend: `runScheduledStorageBilling` records each organization's last automatically billed month as `autoBilledThrough` (`$max`), so the hourly check bills a month once, a server that was down on the 1st catches up, and a failure is retried next hour; `runStorageBilling`'s per-customer idempotency keeps a second server or a manual run from billing twice. Suspended organizations are skipped. Only `src/main.ts` starts the timer, so the app and tests never run it.
- Tenants portal: Mantine's `Switch` keeps its own checked state, so `register` cannot set it from saved values; it is controlled with `useController`, as the working-hours switches are. Mantine's wrapping label also folds the description into the switch's accessible name, so tests match the name by prefix.

## Connections

- [[../projects/foundry-backend|Foundry Backend]]
- [[../projects/foundry-tenants-portal|Foundry Tenants Portal]]
- [[../syntheses/personal-operating-manual|Personal Operating Manual]]
- [[customer-onboarding-and-tenants-revision|Customer Onboarding And Tenants Portal Revision]]

## Contradictions Or Tensions

- None. It repeats the existing whole-scope rule in the personal operating manual.

## Open Questions

- Invoice notices from scheduled runs arrive once the notifications branch and this branch are both merged.
