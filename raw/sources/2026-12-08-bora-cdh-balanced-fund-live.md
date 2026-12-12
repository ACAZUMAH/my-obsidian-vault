# Bora CDH Balanced Fund goes live without a benchmark

Date: 2026-12-08
Source: Direct user request on `bora-capital-backend` with the CDH Balanced Fund fact sheet of 31 October 2026 (PDF) and the production BCL row the user pasted, plus the user's answers to two questions and the resulting change.

## User statement

- "The fourth fund is not live in the app yet; add its info to production and make it live."
- Production BCL row: `CBF1100`, `CDH BALANCED FUND`, offer price 0.9280.

## What the sheet required

- The sheet prints no benchmark, but `normalizeAndValidateFundFacts` required a benchmark name and a benchmark figure on every performance row.
- Its performance headings are Q1, Q2, Q3, YTD and Since Inception. The validator read no quarters.
- Its asset allocation has "Cocoa Bonds", which the closed asset-class map did not know.
- The Journey of GH¢10,000 prints nine amounts but no dates. Earlier funds were dated by label position plus a matching daily price, and no CDH daily prices were available.

## User decisions

- **Benchmark:** make it optional (the agent's recommendation), rather than wait for Bora to supply one.
- **Journey:** seed only the two points whose dates are certain (the agent's recommendation): 71,823 on 31 Oct 2025, the 0.7182 the price trend prints for that date, and 97,000 on 31 Oct 2026, the as-of NAV. The other seven amounts (10,053, 18,591, 23,913, 28,771, 25,310, 46,315, 52,453) can be added in the admin portal once BCL's daily prices date them.

## Implementation

- `FundFacts.benchmark` is optional in the interface and the fund model. In admin GraphQL, `FundFacts.benchmark` is nullable and `FundFactsInput.benchmark` is optional. Null means the sheet prints none; leaving the field out of `updateFund` keeps the stored benchmark, because the draft merges the input over the stored facts.
- The validator keeps the old rules when a benchmark is present. Without one, every row needs a fund return ("Each performance period needs a fund return") and no row may carry a benchmark return ("A fund with no benchmark cannot have benchmark returns").
- `normalizePerformancePeriod` reads calendar quarters, as it reads half-years: "Q3" takes the as-of year and must have ended by the as-of date; codes are `Q<n>_<yyyy>` with labels "Q<n> <yyyy>".
- The asset-class map gains `cocoa bonds` → `Cocoa bonds`.
- Customers are unaffected: `CISFundDetails` never exposed the benchmark and shows only the 1M, 3M, 6M, 1Y and YTD rows.
- `scripts/funds_production` (gitignored) gains `cdhBalancedPortfolio`, `cdhBalancedFundFacts`, and `seedCdhBalancedFund.ts`. A shared `createFundUnlessPresent` now backs `seedHiddenFund` and a new `seedLiveFund`; CDH is created with `visible: true`, as the user asked. An existing fund is still skipped unchanged.
- Run order in the README: deploy the backend first (an older server's non-null admin `benchmark` would break the admin fund queries), run `setupCdhBalancedPortfolio.ts` (it skips when configured), run the seed, then attach the PDF in the admin portal once it handles a null benchmark.
- New handoff `docs/frontend-handoff-2026-12-08-fund-without-benchmark.md`, admin portal only. The mobile app needs no change: its parity test forbids hard-coded portfolio IDs.

## Sheet observations

- NAV 0.9700 on 31 Oct 2026 from an initial 0.1000 is exactly the printed 870.00% since inception.
- The Q1, Q2 and Q3 figures are the year's return to each quarter's end, not each quarter's own return. With the 31 Dec 2025 price the YTD implies (0.9700 / 1.2365 = 0.7845), they give 0.9758, 0.9529 and 0.9522, the levels the price trend shows on those dates. They are stored as printed.
- Asset allocation totals 100.00%, holdings 100%, and sector bars 100.01%.

## Verification

- `tsc --noEmit` over `src`, `tests` and `scripts` is clean.
- Fund service specs: 105 tests pass. Local-only production script specs (`fundsProduction`, `seedFundCatalog`): 26 tests pass, including CDH created with `visible: true` and its normalized sheet figures.
