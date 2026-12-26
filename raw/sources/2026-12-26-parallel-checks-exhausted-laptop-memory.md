# One agent's parallel checks exhausted the owner's laptop memory

- Date: 2026-12-26
- Author: the user (product owner), during a Bora Capital backend Claude Code session
- Recorded from: the user's own message, the incident it reacted to, and measurements taken afterwards on the same laptop

## What happened

- A single agent, with no subagents running, started the backend's checks as six parallel parts in one command: three Jest shards with the default worker count, the in-band security tests, `tsc` and Prettier.
- The backend's Jest uses the `ts-jest` preset, which type-checks inside every worker. Three shards at the default nine workers each is up to 27 type-checking workers on a 16 GB laptop (the agent's estimate from the settings, not a measured count).
- The laptop restarted during the first run and the Claude app was quit during the second. Test files that normally take seconds had taken 190 to 630 seconds each.
- The restart emptied `/private/tmp`: the agent's scratch scripts, saved outputs, private notes file and local test stack were gone, and so was the shared limiter `/tmp/lc-heavy/run.sh` from the 2026-11-16 rule.
- The 2026-11-16 rule was already in the vault. It is worded for multi-agent runs, and the agent had not applied it to its own parallel shell jobs.

## The user's words

- "continue, don't … be maxing my computer memory out" (one expletive left out)

## Measurements taken afterwards

Same laptop, same repository, with VS Code, Chrome and the Claude app open.

- `tsc --noEmit` over 3,394 files: about 5 seconds, about 1.1 GB at its peak.
- All 260 unit test files (2,892 tests) with one Jest worker, in four groups run one after another: 45 to 56 seconds a group, about three and a half minutes in all, 1.3 to 1.5 GB at the peak, and the share of memory macOS reports as available never below 43%.
- The six security test files in band: 8 seconds, about 1.1 GB.
- The parallel layout saved no time worth having: the whole suite takes under four minutes with one worker.

## What was adopted in response

- One heavy command at a time for a single agent too: never Jest shards side by side, never a test run beside `tsc`, a build or Prettier, never a local stack while tests run.
- Jest with `--maxWorkers=1` (or 2) and `--workerIdleMemoryLimit=1GB`, under `nice`.
- A guard around every heavy run: not started unless `sysctl -n kern.memorystatus_vm_pressure_level` prints 1 and `sysctl -n kern.memorystatus_level` prints 40 or more; stopped at once below 25, on a raised pressure level, or when the job's own processes pass 2.5 GB. The first guarded run was stopped this way after 20 seconds, when other apps took memory, and nothing else was started.
- Scratch files that must survive a restart are kept outside `/tmp`.
- An instruction to make slow commands finish sooner by running parts in parallel does not override any of this.
