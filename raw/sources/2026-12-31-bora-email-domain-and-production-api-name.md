# Bora: emails come from boradvisors.com, and the production API's own name

Date: 2026-12-31
Source: owner instruction in a Claude Code session on `bora-capital-backend`, with a screenshot of the domain in Resend; repository and DNS facts checked by the agent.

## The owner's words (verbatim, shortened)

> I added the boradvisors domain to resend so we now going to be using that for sending the email not the kusantecsolutions domain.

## What was checked

- Resend shows `boradvisors.com` as verified (added 2026-12-30).
- The sender address is not in the backend code. It is the `NOTIFICATION_EMAIL` setting of each deployment, read in `src/services/notifications/resend/index.ts`, which adds the name "Bora Capital Advisors". Changing the domain is therefore a change of that setting on staging and on production, made by the owner, with no code change.
- `app.api.boradvisors.com` is a CNAME to `api-production-bora-x7evx.ondigitalocean.app` and answers as the production API. On 2026-12-11 the name did not exist yet.

## Resolution

- Bora's emails are sent from `boradvisors.com` through Resend. `kusantecsolutions.com` is no longer the sending domain.
- `app.api.boradvisors.com` is the production API's own name. The phone app still calls the DigitalOcean address and pins its certificate, so moving the app to the new name needs a new app build.
