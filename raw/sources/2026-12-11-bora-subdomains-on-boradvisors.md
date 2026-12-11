# Bora subdomains on boradvisors.com (Bluehost DNS → DigitalOcean App Platform)

Date: 2026-12-11
Source: the user's screenshots and statement in a Claude Code session, plus the agent's DNS and HTTPS checks.

User statement (verbatim): "the api is used for a different server, so I won't delete it"

Context: the agent had suggested `api.boradvisors.com` for the production API and said its existing A record (162.241.7.83, Bluehost shared hosting) had to be deleted first. The user rejected that: `api.boradvisors.com` belongs to a different server and stays as it is.

What the user set up (Bluehost portal → Domains → boradvisors.com → DNS; DigitalOcean app → Networking → Domains → "You manage your domain"):

- `verify.boradvisors.com` CNAME `verify-gh-card-qviy2.ondigitalocean.app`. DigitalOcean shows it Active and marked PRIMARY on the Ghana Card verification app.
- `staging.app.api.boradvisors.com` CNAME `api-staging-bora-zrm4j.ondigitalocean.app` (staging API).
- No record yet for a production API or admin portal name (`app.api.boradvisors.com` is NXDOMAIN).

Agent checks (2026-12-11): both CNAMEs answer from ns1/ns2.bluehost.com, 1.1.1.1 and 8.8.8.8. `https://verify.boradvisors.com/` and `/v/x` return 200 with a valid certificate for `verify.boradvisors.com` (so the catchall document is now set), and `https://staging.app.api.boradvisors.com/graphql` answers with a valid certificate. The user's browser still showed DNS_PROBE_FINISHED_NXDOMAIN because the Mac and its router (192.168.100.1) cached the earlier "no such name" answer; the zone's negative TTL is 300 seconds.

Not yet done: the backend's `ghanaCardVerificationApp` domain constant and production CORS list still name `https://verify-gh-card-qviy2.ondigitalocean.app`.
