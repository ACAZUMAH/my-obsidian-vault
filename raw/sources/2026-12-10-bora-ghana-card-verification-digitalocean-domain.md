# Ghana Card verification app's DigitalOcean address

Date: 2026-12-10
Source: the user's own edit to `bora-capital-backend/src/common/constants/index.ts`, committed at their request ("commit and push again").

- The Ghana Card verification app is a static site on DigitalOcean App Platform at `https://verify-gh-card-qviy2.ondigitalocean.app`. It is the first Bora frontend moved off Netlify.
- `ghanaCardVerificationApp.domain` and the matching `productionWhitelist` entry are that address. Backend commit `38852f3` is on `feature/updates`.
- The production API deploys from `main`, which at the time had neither the Ghana Card verification API nor this CORS entry. The site therefore works against production only after `feature/updates` reaches `main` and deploys.
