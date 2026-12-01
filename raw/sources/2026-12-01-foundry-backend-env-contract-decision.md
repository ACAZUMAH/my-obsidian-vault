# Foundry Backend Environment Contract Decision

- Date: 2026-12-01
- Source: Direct user instruction in Claude Code
- Project root: `/Users/acazumah/Documents/Foundry/Foundry-Backend`

## User Instruction

> no don't copy any envs from livelycura, there already fucking envs you added in the env.default use those

## Context

The agent had offered to add LivelyCura's provider variables (payments, SMS, email, storage, AI, telemetry) to Foundry's environment schema. Foundry's `.env.default` held `NODE_ENV`, `PORT`, `MONGO_URL`, `JWT_SECRET_KEY` and `CORS_ALLOWED_ORIGINS`, all read through `getEnv`.

## Evidence Boundary

Establishes that Foundry's environment contract is its own `.env.default`, not LivelyCura's variable list.
