# Correction: vault auto-publish was not enforced; agents left changes unpushed

- Date: 2026-12-12
- Author: the user, in a Claude Code session in the vault
- Recorded from: the user's own message (quoted verbatim) and the diagnosis and fix that followed in the same session

## The user's words (verbatim)

> I fucking told you to add rule for agents to push to the github immediately it writes an update to the vault so why the fuck it's not working??

## Diagnosis (agent, same session)

- The 2026-11-23 rule was instruction-only. Between 2026-11-23 and 2026-12-11, agents made 137 publishes with `wiki_tool.py publish`. Even so, 38 files stayed unpublished, all written by Claude Code sessions started in other repositories (Foundry and Imperium work, 2026-12-02 to 2026-12-08, and some Bora work).
- Cascade mechanism: some sessions wrote vault changes and never ran publish. Their new lines in shared files (`index.md`, `log.md`, manuals) linked to pages that were never published. `publish` commits named shared files whole, so every later session that touched those files was blocked with `PUBLISH=BLOCKED stage=validation`. A 2026-12-08 session was blocked twice and gave up. Others published subsets without the shared files, which left more lines behind.
- The rule's own fallback ("wait briefly and retry; tell the user") had no automatic recovery, so the backlog grew.

## Fix (agent, same session)

- `publish_vault.py --pending` sweeps every pending change from any agent behind the same gates. It holds back only the offending new lines (reverted to their `HEAD` form in the commit) or files, and publishes the rest.
- A global Claude Code Stop hook (`publish_vault.py --hook`) runs the sweep when every turn ends, in every session and repository. It is silent when nothing is pending and reports pushes and held-back items to the user.
- The hook went live mid-session. Another session's Stop hook published the 39 stuck changes as commit `c54f676`.
- Codex and Hermes have no hook. Their instructions now require an explicit publish, with `--pending` as the fallback. Any later Claude Code turn sweeps what they leave.
