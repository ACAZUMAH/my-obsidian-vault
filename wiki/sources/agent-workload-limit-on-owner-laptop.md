---
type: source
status: active
created: 2026-11-16
updated: 2026-12-26
tags: [agents, workflows, performance, conventions, correction]
sources:
  - ../../raw/sources/2026-11-16-agent-workload-limit-on-owner-laptop.md
  - ../../raw/sources/2026-12-26-parallel-checks-exhausted-laptop-memory.md
source_date: 2026-11-16
ingested: 2026-11-16
confidence: high
---

# Agent Workload Limit On The Owner's Laptop

## Source

- Raw file: [Agent workload limit on the owner's laptop](../../raw/sources/2026-11-16-agent-workload-limit-on-owner-laptop.md)
- Raw file: [One agent's parallel checks exhausted the owner's laptop memory](../../raw/sources/2026-12-26-parallel-checks-exhausted-laptop-memory.md)
- Date: 2026-11-16, repeated 2026-12-26
- Author: The user (verbatim messages)
- Ingested: 2026-11-16

## Core Claims

- Multi-agent runs on the owner's 16 GB laptop must leave room for the owner's own work: about four agents at once, never an unbounded fan-out.
- Strictly one agent at a time is also wrong; the owner wants roughly four concurrent agents with heavy work throttled.
- Heavy commands (tsc, vitest or jest, builds, codegen, in-memory MongoDB) go through a shared machine-wide two-slot limiter, test runners use `--maxWorkers=2`, and headless Chrome captures run one at a time.
- The limit covers one agent's own shell jobs as much as a fleet of agents: a single agent runs one heavy command at a time, never test shards side by side and never tests beside `tsc` or a build (2026-12-26, after one agent's six parallel check parts exhausted memory and the laptop restarted).
- An instruction to make slow commands finish sooner by running parts in parallel does not override the limit.

## Useful Details

- The limiter is `/tmp/lc-heavy/run.sh "<label>" <command>` (two slots plus a wait for free memory); `LC_HEAVY_SLOTS=1` restricts a class of jobs, such as Chrome captures, to one at a time. It lives in `/tmp`, so it is lost on restart and must be recreated.
- Agents reuse an already-running dev server rather than starting their own, and stray headless Chrome processes are killed after captures.
- State the expected run time before a long run.
- Guard a heavy run with macOS's own figures: do not start unless `sysctl -n kern.memorystatus_vm_pressure_level` prints 1 and `sysctl -n kern.memorystatus_level` prints 40 or more; stop the job below 25, on a raised pressure level, or when its own processes pass about 2.5 GB.
- A test runner built on `ts-jest` type-checks inside every worker, so each worker costs over 1 GB. Measured on the Bora backend on 2026-12-26: `tsc --noEmit` about 5 seconds and 1.1 GB; the whole Jest suite (266 files) with one worker about four minutes and at most 1.5 GB. Parallel shards saved nothing worth having.
- A restart empties `/tmp`: the limiter is gone afterwards (it was on 2026-12-26), and so is any scratch work kept there. Keep scratch files that must survive outside `/tmp`.

## Connections

- [[../syntheses/software-development-operating-manual|Software Development Operating Manual]] carries the rule under Communication And Execution.
- [[../projects/serlp|SERLP]] is where the force-quits happened during the marketing site redesign.
- [[../projects/bora-capital-backend|Bora Capital Backend]] is where the 2026-12-26 restart happened; its Commands section carries the measured costs.

## Contradictions Or Tensions

- Supersedes an interim rule from the same day (work inline or one agent at a time), which the owner corrected as too slow.

## Open Questions

- None.
