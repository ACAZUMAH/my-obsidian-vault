# Foundry Backend Shutdown Correction

- Date: 2026-12-01
- Source: Direct user correction in Claude Code
- Project root: `/Users/acazumah/Documents/Foundry/Foundry-Backend`

## User Correction

> the stop app logic is not necessary

## Context

The first Foundry bootstrap added an app-level `stopApp` (Apollo drain, WebSocket dispose, Mongo disconnect) called from a bounded SIGINT/SIGTERM handler. The LivelyCura reference has no such function: its signal handler logs and exits. The user had begun removing `stopApp` from `app.ts` before the correction; the agent completed the removal.

## Evidence Boundary

This establishes the user's expected backend shutdown shape for new backend bootstraps. It does not remove Apollo's own drain plugins, which the reference also keeps inside the GraphQL server factory.
