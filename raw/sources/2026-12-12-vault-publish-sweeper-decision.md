# Decision: add a background sweeper so every vault writer is published

- Date: 2026-12-12
- Author: the user, in a Claude Code session in the vault
- Recorded from: the user's own message (quoted verbatim) and the implementation that followed in the same session

## The user's words (verbatim)

> Add the sweeper

## Context

- The Claude Code Stop hook only fires when a Claude Code turn ends. Codex, Hermes, and the user's own Obsidian edits were published only if an agent remembered to publish, or when some later Claude Code turn ended.

## Implementation (agent, same session)

- A launchd user agent (`local.vault.publish-sweeper`) runs `publish_vault.py --pending --quiet` every 60 seconds and at login, behind the same secret-scan and validation gates. It logs one timestamped line to `~/Library/Logs/vault-publish-sweeper.log` only when something is pushed or the held-back set changes.
- Failure found and fixed: macOS privacy protection (TCC) blocked a launchd-started `python3` from reading `~/Documents` (`Operation not permitted`). The agent did not grant Full Disk Access to `python3`, which would cover every Python script on the machine. Instead, the sweep runs inside a dedicated, ad-hoc-signed applet, `~/Applications/VaultSweeper.app`, which the user grants Documents access once. The grant is tied to that build, so the installer reuses the applet and rebuilds only on request.
- `scripts/install_sweeper.py install|uninstall|status` reproduces the setup on another machine or account.
