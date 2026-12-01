# Foundry CORS Not In Env

- Date: 2026-12-01
- Source: Direct user instruction in Claude Code
- Project root: `/Users/acazumah/Documents/Foundry/Foundry-Backend`

## User Instruction

> allowed cors shouldn't be in env remove it

## Context

Foundry read allowed browser origins from a `CORS_ALLOWED_ORIGINS` environment variable. The agent removed it and adopted LivelyCura's rule: no Origin passes; development and staging accept every origin; production accepts built-in app domains and the web addresses of active apps that organizations registered (LivelyCura checks its custom apps' `webBaseUrl` the same way).

## Evidence Boundary

Establishes that allowed origins are not environment configuration in Foundry.
