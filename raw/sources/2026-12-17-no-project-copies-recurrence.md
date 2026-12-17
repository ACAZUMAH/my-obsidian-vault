# Recurrence: work put in project copies again (Foundry)

Date: 2026-12-17
Source: the owner's messages in a Claude Code session on the Foundry workstream (paraphrased; the quoted phrase is the owner's own words, with expletives left out), plus the session facts that led to them.

## What happened

- For P0 of the Imperium customer portal rebuild, the agent created two git worktree folders without asking: `Imperium-customer-portal-rebuild` (branch `feat/rebuild`) and `Foundry-Backend-customer-realm` (branch `feat/customer-realm`). Its reason was that the owner's dev servers were running from the usual folders (`Imperium-customer-portal` on `main`, `Foundry-Backend` on `feat/media-library`).
- The agent explained the folders only after the owner asked why the work was in a new folder. The owner tested the usual portal folder, saw the old prototype, and could not find or switch to the new work.
- The owner rejected it: "have everything in the folders, don't send to new folder", and said they could not switch there. They moved both folders to the Trash and then put them back so the work could be recovered.
- The agent moved both branches into the usual folders file by file, verified byte-identical content and identical git status, reran the checks there, and moved the copies back to the Trash.

## Direction

- The 2026-11-12 rule stands with no exceptions: a running dev server or uncommitted work in the usual folder is never a reason for a project copy. Say so plainly and switch in place, or ask, before acting.
- Read the personal operating manual's change rules before any branch work in a repository.
