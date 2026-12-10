# Bora frontends move from Netlify to DigitalOcean

Date: 2026-12-10
Source: direct user statement in a Claude Code session (quoted), plus the agent's research against DigitalOcean's documentation the same day.

User decision: "we are going to move all the projects from netlify to digital ocean, so how do we do it?. and I hope hosting on digital ocean is free".

Projects on Netlify at the time: the admin portal (production `admin-bora-capital.netlify.app` and staging `staging-admin-bora.netlify.app`) and the new Ghana Card verification app (production only). The backend already runs on DigitalOcean App Platform, and its GitHub Actions deploy runs `doctl apps create-deployment <app id> --wait`.

DigitalOcean facts checked on 2026-12-10 (App Platform pricing and app spec docs):

- Static sites are free for up to three apps that contain only static site components. Each such app includes 1 GiB of outbound transfer a month, and further transfer costs $0.02 per GiB. Each further static-site app costs $3.00 a month.
- A static site component has `catchall_document`, which gives a single-page app its fallback to `index.html`, and `BUILD_TIME` environment variables.
- A static site component has no field for custom response headers. Netlify headers such as `Referrer-Policy`, `X-Frame-Options` and `Permissions-Policy` do not carry over. A `<meta name="referrer">` tag can replace `Referrer-Policy`, but the other two have no replacement.
- App Platform assigns `<name>-<random>.ondigitalocean.app` domains, so the backend's hardcoded app domains and CORS whitelist change once each app exists.
