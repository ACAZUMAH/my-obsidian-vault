---
type: source
status: active
created: 2026-11-30
updated: 2026-11-30
tags: [bora-capital, oye, ai, openai, cost]
sources:
  - ../../raw/sources/2026-11-30-bora-oye-openai-gpt-6-luna.md
related:
  - ../projects/bora-capital-backend.md
  - bora-oye-website-grounding.md
---

# Bora Oye OpenAI Provider

## Source

- Raw file: [Direct user decision and research](../../raw/sources/2026-11-30-bora-oye-openai-gpt-6-luna.md)
- Date: 2026-11-30
- Author: User, with agent research of provider pricing pages
- Ingested: 2026-11-30

## Core Claims

- Oye uses OpenAI `gpt-6-luna` through the Responses API, chosen because the user wants the lowest cost (user decision, 2026-11-30). It replaces Ollama Cloud, which no longer has free cloud usage.
- No free LLM tier fits Oye's customer traffic: free quotas are far below one grounded Oye request a minute, or free-tier prompts may be used for training (Gemini). Do not re-propose free tiers for Oye without new evidence.
- Paid costs are close: about US$1 per 1,000 worst-case Oye messages on `gpt-6-luna` and about US$1.25 on Ollama `gemma4`.

## Useful Details

- Settings in `src/services/agent/agent.ts`: `OPENAI_MODEL`, default `gpt-6-luna`; `reasoning.effort: 'low'` (default `medium` bills more reasoning tokens as output); `max_output_tokens: 4000`; `store: false`; 30 s timeout, 1 retry. The client is created on first use, so a missing `OPENAI_API_KEY` fails only Oye, not server start.
- An answer that is not `completed` returns "No response generated." rather than a cut-off answer that may lose its source line or disclaimer.
- `OPENAI_MODEL` must name a model that accepts reasoning effort. The SDK also reads `OPENAI_BASE_URL` if another OpenAI-compatible provider is ever needed.
- LivelyCura's SERLP agent uses the same model through the Vercel AI SDK and Mastra with metering; Oye deliberately stays a single direct SDK call.
- At recording the change was uncommitted, and the OpenAI account had no credits (429), so Oye needed a credit top-up before it worked.

## Connections

- [[../projects/bora-capital-backend|Bora Capital Backend]]
- [[bora-oye-website-grounding|Bora Oye Website Grounding]]

## Contradictions Or Tensions

- Supersedes the project page's Ollama provider and `OLLAMA_MODEL` notes.
- Ollama states zero data retention for cloud prompts; OpenAI API data is not used for training by default but may be kept for abuse monitoring (agent's recollection, not re-checked on 2026-11-30).

## Open Questions

- Whether `reasoning.effort: 'low'` or `'none'` holds Oye's refusal and citation rules best at the lowest cost, once real questions run.
