# Bora Ghana Card verification page: page and server must say the same thing

Date: 2026-12-09
Source: direct user correction in a `bora-capital-backend` Claude Code session, with a screenshot of the `/verify/` page and the backend log for the same request, plus the code changed and verified in response (paraphrased except where quoted; profanity elided as [...]).

What the user saw: the page showed "Check not completed: Ghana Card verification is switched off. Contact your administrator.", while the backend logged `404 NotFoundError "Unable to find the requested resource"` from `verifyPageAccessKey` for `POST /verify/api/nia/kyc`. The user's words: "the page is saying something else and the backend is showing some thing else what the [...] kinda inconsistency is that? and they should try again".

Cause: the access-key middleware answered 404 with a generic message while `NIA_VERIFY_ACCESS_KEY` was missing or shorter than 32 characters, and the page replaced every server error except 400, 401 and 429 with its own text, partly because the shared error handler masked all 5xx messages.

Changed in response (uncommitted at recording):

- The server writes the staff-facing text and the page shows it as is. A missing or short key now answers `503` "Ghana Card verification is not set up on this server: its access key is missing or shorter than 32 characters. Contact your administrator."; missing NIA settings answer `503` with "the NIA connection details are missing"; NIA failures answer `502` "NIA did not complete the check. Try again in a few minutes." (NIA's own failure detail is still logged by the NIA client).
- The shared `errorHandler` now shows a 5xx message only when the code that raised it set `expose: true`; every other 5xx stays masked.
- The page uses its own text only when no server answer arrived or it could not be read, and shows the response's `X-Request-Id` as "Server reference" so the message on screen matches its log line.
- A check that was not completed now offers "Try again" (main action), which re-runs the check with the same Ghana Card number, photo and check type, beside "Next customer".

Verification: `tsc` clean, the affected suites (route, service, error handler) pass, and on the user's running dev server the page showed the server's exact 503 message with its reference; Try again sent a new request with the inputs kept; after an NIA answer, Next customer stays the main action.
