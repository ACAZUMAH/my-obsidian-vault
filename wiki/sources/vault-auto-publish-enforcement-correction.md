---
type: source
status: active
created: 2026-12-12
updated: 2026-12-12
tags: [shared-brain, vault-operations, publishing, enforcement, failure-lesson]
sources:
  - ../../raw/sources/2026-12-12-vault-auto-publish-enforcement-correction.md
  - ../../raw/sources/2026-12-12-vault-publish-sweeper-decision.md
source_date: 2026-12-12
ingested: 2026-12-12
confidence: high
---

# Vault Auto-Publish Enforcement Correction

## Source

- Raw file: [Correction: vault auto-publish was not enforced](../../raw/sources/2026-12-12-vault-auto-publish-enforcement-correction.md)
- Raw file: [Decision: add a background sweeper](../../raw/sources/2026-12-12-vault-publish-sweeper-decision.md)
- Date: 2026-12-12
- Author: The user (verbatim message) plus the same-session diagnosis and fix
- Ingested: 2026-12-12

## Core Claims

- The user expects every vault update to reach GitHub immediately, without exception. An instruction that agents can skip does not meet that expectation.
- Publishing is now enforced by machinery. A global Claude Code Stop hook sweeps all pending vault changes when every turn ends, in every session.
- The sweep (`publish --pending`) holds back only content that fails a gate, so one agent's unfinished or abandoned lines no longer block everyone else.

## Useful Details

- Failure lesson: in a shared working tree, a strict whole-file gate combined with instruction-only compliance cascades. One non-publishing session poisons the shared files, every later publish that touches them is blocked, and agents work around the block by leaving files behind.
- Line-level hold-back reverts only the new or changed lines whose wikilink target is not yet publishable. Files named by validator errors or secret-scan findings are excluded. Everything held back stays in the working tree and goes out on a later sweep.
- Codex and Hermes have no hook. They must still publish explicitly. On the user's 2026-12-12 decision ("Add the sweeper"), a launchd sweeper runs the same sweep every 60 seconds, which covers Codex, Hermes, and Obsidian edits even when no Claude Code session is active.
- The sweeper runs inside a dedicated applet, `~/Applications/VaultSweeper.app`, because macOS privacy protection blocks background `python3` from `~/Documents`. Granting Documents access to that one applet is narrower than giving `python3` Full Disk Access. Rebuilding the applet invalidates the grant. `scripts/install_sweeper.py` installs, removes, and reports on the sweeper.

## Connections

- [[vault-capture-first-auto-publish-directive|Vault Capture-First Auto-Publish Directive]]: the 2026-11-23 rule this enforces.
- [[../syntheses/personal-operating-manual|Personal Operating Manual]] (Knowledge And Memory).

## Contradictions Or Tensions

- Supersedes the 2026-11-23 design choice that an agent should wait, retry, and report when another agent's lines block a shared file. That fallback produced the backlog.
- The sweep publishes other agents' consistent in-progress work, not only the current agent's files. This matches the user's directive but gives up per-agent commit scoping.

## Open Questions

- Should sweeper failures notify the user directly instead of only writing to `~/Library/Logs/vault-publish-sweeper.log`?
