# Out-of-branch Ghana Card verification: the customer takes a selfie and enters or scans the card number

Date: 2026-12-10
Source: direct user message in a `bora-capital-backend` Claude Code session, plus the backend the agent built from it that day (paraphrased).

User statement: "so the out branch feature, the should be able to take a selfie and enter the ghana card number or scan the card to capture it. start building".

Decision:

- On an out-of-branch link the customer, not the officer, supplies the Ghana Card number: typed, or captured by scanning the card with the phone camera. The customer then takes a selfie with the phone camera, and NIA checks the selfie against that card.
- Building starts now (no further planning round).

Defaults the agent set for the user to correct:

- Card scanning reads the printed number on the phone with on-device OCR (Tesseract.js); the customer confirms the number, and the card image never leaves the phone.
- A link lasts 24 hours and allows 3 checks. A match, or a card NIA flags (watch list), completes it; any other answer leaves it pending until the third check. If NIA does not answer, or a daily limit refuses the check, the attempt is given back.
- The customer sees only whether the selfie matched and how to try again; the NIA record goes to the officer, who watches the result arrive live (GraphQL subscription).
- Officers start links from the new staff app; the SMS goes through the existing `sendSms` (Nalo, or Hubtel when configured).

Built in `bora-capital-backend` the same day (uncommitted at recording): the `ghanaCardVerifications` collection; GraphQL operations `verifyGhanaCard`, `sendGhanaCardVerificationLink`, `cancelGhanaCardVerification`, `getGhanaCardVerifications`, `getGhanaCardVerification`, the public `getGhanaCardVerificationLink` and `submitGhanaCardVerification`, and the `ghanaCardVerificationUpdated` subscription; permissions `ghanaCardVerification.verify` (check, send links, own records) and `ghanaCardVerification.read` (all records); a `GHANA_CARD_VERIFICATION` client app that, like the admin portal, takes only accepted staff accounts; `GHANA_CARD_VERIFICATION_APP_URL` for the link and the production CORS list. The PIN and the NIA record are stored encrypted with the existing AES-256-GCM credential envelope, the photo in private storage, the link token only as a hash. The REST `/verify` page, its routes and `NIA_VERIFY_ACCESS_KEY` were removed (never live; the key was unset). GraphQL now shows a 5xx message when the error is marked `expose: true`, as the REST error handler already did. Verification: `yarn run check` passed (format, build, 226 suites and 2215 tests, production audit 0/0/0/0). Not exercised: a real MongoDB, NIA, SMS provider or storage.
