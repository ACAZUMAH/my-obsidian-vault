# Bora Oye moves from Ollama Cloud to OpenAI gpt-6-luna

Date: 2026-11-30
Source: Direct user decision on `bora-capital-backend`, after agent research (paraphrased).

## User statements

- Oye stopped working: Ollama Cloud now needs a subscription or credits. The team wanted something free so customers could start using Oye while usage is monitored, before switching to OpenAI.
- After the research below: "we want lower cost as much as possible so let's use luna." The user noted LivelyCura's SERLP AI already uses OpenAI, but its flow and usage differ from Oye's.

## Research findings (2026-11-30)

- Ollama Cloud: ollama.com/pricing lists no free cloud usage. The $0 "Pay as you go" tier has no subscription, no included usage and 3 concurrent requests; cloud calls need purchased credits. Third-party reports date the removal of the free plan's starter credits to 26-27 Oct 2026. `gemma4` cloud: US$0.14 input, US$0.05 cached, US$0.40 output per million tokens. Ollama states zero data retention for cloud models.
- Free tiers judged unfit for customer traffic: Gemini API free tier (official pricing page: free-tier data "used to improve our products"; about 20 requests a day on Flash in third-party readings); Groq free (third-party: about 8K tokens a minute and 200K a day on larger models, roughly one Oye message a minute); OpenRouter free models and GitHub Models (too small or prototyping-only).
- OpenAI API (developers.openai.com/api/docs/pricing, standard tier per million tokens): `gpt-6-luna` US$0.10 input, US$0.01 cached, US$0.50 output, the cheapest current small model. Model page: reasoning model, `reasoning.effort` none/low/medium (default)/high/xhigh/max, Responses and Chat Completions supported, 1.05M context, 128K max output, first tier 5,000 RPM / 2M TPM. No free API tier; prepaid credits.
- Oye's worst-case request is about 7.5K input tokens (instructions about 3K characters, up to 24K characters of website excerpts, up to 2K characters of question): about US$1 per 1,000 messages on `gpt-6-luna`, about US$1.25 on Ollama `gemma4`.

## Implementation (uncommitted at recording)

- `src/services/agent/agent.ts` calls the OpenAI Responses API through the `openai` SDK (7.65.0, added to package.json by the user): `OPENAI_MODEL` or default `gpt-6-luna`, `reasoning.effort: 'low'`, `max_output_tokens: 4000`, `store: false`, client created on first use (the SDK throws without `OPENAI_API_KEY`), 30 s timeout, 1 retry. An answer whose status is not `completed` (for example cut off at the token cap) returns "No response generated." instead of partial text.
- `ollama` dependency and `OLLAMA_*` variables removed from code and `.env.default`; `OPENAI_API_KEY` and `OPENAI_MODEL` documented there. No app change: the GraphQL response shape is unchanged.
- Verified: agent tests 9/9 with 4 mutations caught; full suite 219 suites / 2,101 tests; `tsc`, build and Prettier clean.
- A live call reached OpenAI and returned 429 "You have no credits remaining", so the account needs credits before Oye works.
