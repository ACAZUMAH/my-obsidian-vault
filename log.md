# LLM Wiki Log

Append-only chronological record of wiki operations. New entries go directly under this note.

## [2027-01-01] ingest | Imperium Letter Template For Hostinger Mail

What changed:

- Recorded the client's request for a Hostinger Mail template for emails to customers, the letter made for it, and how Hostinger's editor treats pasted HTML.

Files touched:

- `raw/sources/2027-01-01-imperium-hostinger-mail-letter-template.md`
- `wiki/sources/imperium-hostinger-mail-letter-template.md`
- `wiki/projects/imperium-vault-guard.md`
- `index.md`
- `log.md`

Key result:

- Text that staff edit in a Hostinger template belongs in one table cell with plain lines; the template is ready but not yet saved in the mailbox.

## [2027-01-01] update | Imperium Joint Onboarding Merged

What changed:

- Replaced "not merged" on the customer portal's page and its index entry, checked against `origin/main`.

Files touched:

- `wiki/projects/imperium-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- The joint onboarding rework is on the portal's `main` as `fca8067`.

## [2027-01-01] update | Foundry New Shipment Customer Pushed

What changed:

- Replaced "uncommitted" on the staff app's page and its index entry with the pushed commit.

Files touched:

- `wiki/projects/foundry-tenants-portal.md`
- `index.md`
- `log.md`

Key result:

- `dd9766b` on `feat/shipment-customer`. It is live once the user merges it to `main`.

## [2027-01-01] ingest | Foundry New Shipment Offers The Customer

What changed:

- Recorded the user's decision that staff can choose the customer on the new shipment page itself, not only from the customer's record.
- Recorded how the choice fills and empties the shipment's two sides, as the agent's design.

Files touched:

- `wiki/sources/customer-onboarding-and-tenants-revision.md`
- `wiki/projects/foundry-tenants-portal.md`
- `index.md`
- `log.md`

Key result:

- Built on the staff app's `feat/shipment-customer` branch, uncommitted at capture.

## [2026-12-31] update | Imperium Joint Onboarding Pushed

What changed:

- Replaced "uncommitted" on the customer portal's page and its index entry with the pushed commit.

Files touched:

- `wiki/projects/imperium-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- `a16b8fc` on `fix/joint-onboarding`. It is live once the user merges it to `main`.

## [2026-12-31] ingest | Imperium Joint Onboarding Shows Only Who Is Left

What changed:

- Recorded the user's decision that a joint account's onboarding shows only the forms of the people staff have not completed, and everyone's side by side when nobody is complete.
- Recorded why a real joint account never reached Review and submit.

Files touched:

- `wiki/sources/customer-onboarding-and-tenants-revision.md`
- `wiki/projects/imperium-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- Built on the customer portal's `fix/joint-onboarding` branch, uncommitted at capture.

## [2026-12-31] update | Bora No-Access Sign-In Answer Committed

What changed:

- Replaced "uncommitted" on the backend project page with the commits that hold the no-access sign-in answer.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Pushed on feature branches on 2026-12-31. Check `develop` and `main` before saying what a server answers.

## [2026-12-31] ingest | Bora Sign-In Says When Access Is Missing

What changed:

- Recorded the owner's decision that someone with the right password but no access to a Bora app is told so, instead of "Invalid credentials".

Files touched:

- `raw/sources/2026-12-31-bora-no-access-sign-in-answer.md`
- `wiki/sources/bora-staff-records-and-invites.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents do not merge the two answers again. The next customer-app handoff corrects one line of the file sent on 2026-12-31.

## [2026-12-31] ingest | Bora Portal Netlify File Removed On Purpose

What changed:

- Recorded that the owner removed `netlify.toml` from the Bora admin portal on purpose, so agents leave it removed and do not raise it.

Files touched:

- `raw/sources/2026-12-31-bora-portal-netlify-toml-removed.md`
- `wiki/sources/bora-admin-portal-ci-cd-convention.md`
- `index.md`
- `log.md`

Key result:

- A deleted `netlify.toml` in the portal's working folder is expected.

## [2026-12-31] ingest | Bora Email Domain And Production API Name

What changed:

- Recorded that Bora's emails are sent from `boradvisors.com` through Resend, by a deployment setting rather than code, and that the production API also answers at `app.api.boradvisors.com`.
- Corrected the statements that no production API name was chosen, and the mobile app page's recommendation of `api.boradvisors.com`, which belongs to a different server.

Files touched:

- `raw/sources/2026-12-31-bora-email-domain-and-production-api-name.md`
- `wiki/sources/bora-notifications-marketing.md`
- `wiki/sources/bora-accepted-risks-deposit-path-and-api-domain.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/projects/bora-capital-mobile-app.md`
- `index.md`
- `log.md`

Key result:

- Moving the phone app to `app.api.boradvisors.com` needs a new app build, because the app pins the DigitalOcean certificate.

## [2026-12-31] ingest | Bora Unsent Handoffs In One File

What changed:

- Recorded that handoffs the owner has not sent yet are put into one file before they go to the app developer, and that the 2026-12-31 handoff is now the one that counts as sent.

Files touched:

- `raw/sources/2026-12-31-bora-unsent-handoffs-in-one-file.md`
- `wiki/sources/bora-frontend-handoff-frozen.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The next Bora backend update starts a new handoff file.

## [2026-12-27] ingest | HummyTots Farm Song Voice

What changed:

- Recorded that the user chose the man alone for the farm song, and what made ElevenLabs Music sing the words correctly.

Files touched:

- `raw/sources/2026-12-27-hummytots-farm-song-voice.md`
- `wiki/sources/hummytots-kids-channel-direction.md`
- `wiki/entities/hummytots.md`
- `index.md`
- `log.md`

Key result:

- Words that teach something are sung by one singer, and every take is checked with speech recognition.

## [2026-12-27] ingest | HummyTots Kids In Reels

What changed:

- Recorded that the user wants the cartoon boy and girl in reels, not only animals, and approved the kids version of the digger reel.

Files touched:

- `raw/sources/2026-12-27-hummytots-kids-in-reels.md`
- `wiki/sources/hummytots-kids-channel-direction.md`
- `wiki/entities/hummytots.md`
- `index.md`
- `log.md`

Key result:

- New HummyTots reels start with the boy, the girl and the lion.

Follow-ups:

- Full-body pictures of the two children are still open.

## [2026-12-27] ingest | Compare Changed Time, Not Version Numbers

What changed:

- Recorded the user's preference for comparing a record's last-changed time instead of putting version numbers on records.

Files touched:

- `raw/sources/2026-12-27-changed-time-not-version-numbers.md`
- `wiki/sources/changed-time-not-version-numbers.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Conflicting edits are detected with the stored last-changed time, matched inside the update.

## [2026-12-27] ingest | HummyTots Single Singer Voice

What changed:

- Recorded that the user chose one grown-up man for the "Build It: Digger" jingle instead of the children's group.

Files touched:

- `raw/sources/2026-12-27-hummytots-single-singer-voice.md`
- `wiki/sources/hummytots-kids-channel-direction.md`
- `wiki/entities/hummytots.md`
- `index.md`
- `log.md`

Key result:

- Short HummyTots jingles start with a single singer; the children's group stays approved for ABC Car Wash.

Follow-ups:

- None.

## [2026-12-27] ingest | HummyTots Approved Look

What changed:

- Recorded the user's approval of the first reel's look for the other HummyTots reels, and how the videos are made.
- Closed the open question about which tool produces the videos.

Files touched:

- `raw/sources/2026-12-27-hummytots-approved-look.md`
- `wiki/sources/hummytots-kids-channel-direction.md`
- `wiki/entities/hummytots.md`
- `index.md`
- `log.md`

Key result:

- Videos are made from reusable AI pictures and free local animation, not mainly from AI video clips.

Follow-ups:

- None.

## [2026-12-26] ingest | One Heavy Command At A Time On The Owner's Laptop

What changed:

- Recorded the owner's second correction on laptop memory: one agent ran six check parts in parallel, memory ran out and the laptop restarted. The 2026-11-16 limit now also covers a single agent's own shell jobs, with a free-memory check and the measured cost of the Bora backend's checks.

Files touched:

- `raw/sources/2026-12-26-parallel-checks-exhausted-laptop-memory.md`
- `wiki/sources/agent-workload-limit-on-owner-laptop.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- One heavy command at a time per agent, test runners at one or two workers, free memory checked before and during the run, and scratch files kept outside `/tmp`.

Follow-ups:

- None.

## [2026-12-26] ingest | Bora Admin Portal Changes Are Made Here

What changed:

- Recorded the owner's decision that the agent makes the admin portal's side of a backend update in the portal repository, and that a frontend handoff file covers the customer app only. It replaces the earlier rule that the portal was left to the frontend developer.

Files touched:

- `raw/sources/2026-12-26-bora-admin-portal-changes-made-here.md`
- `wiki/sources/bora-frontend-handoff-frozen.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Portal changes ship from the portal repository after the backend; the handoff file is only for the customer app.

## [2026-12-26] ingest | Bora One Handoff File Per Update

What changed:

- Recorded the owner's instruction that one backend update goes to the frontend developer as one handoff file, also when it was built fix by fix. It repeats the 2026-10-13 correction.
- Removed two outdated notes on which handoff file is the newest.

Files touched:

- `raw/sources/2026-12-26-bora-one-handoff-file-per-update.md`
- `wiki/sources/bora-frontend-handoff-frozen.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents note the app changes while they work and write one handoff for the whole update when it is ready to send.

Follow-ups:

- None.

## [2026-12-25] ingest | HummyTots Kids Channel Direction

What changed:

- Recorded the user's decisions for the HummyTots YouTube channel and created its entity page.

Files touched:

- `raw/sources/2026-12-25-hummytots-kids-channel-direction.md`
- `wiki/sources/hummytots-kids-channel-direction.md`
- `wiki/entities/hummytots.md`
- `index.md`
- `log.md`

Key result:

- Channel is global and broadly branded; one video topic never becomes the channel theme.

Follow-ups:

- Confirm the permanent cast and the production tools.

## [2026-12-24] update | Fetch Before Citing Another Repository

What changed:

- Added the rule to fetch another repository, and compare its last push with the release or change in question, before stating what its code does.

Files touched:

- `wiki/syntheses/software-development-operating-manual.md`
- `log.md`

Key result:

- Old code is no longer used as evidence for what a live app does.

## [2026-12-24] update | Tests That Run Out Of Time Only In CI

What changed:

- Added the rule for a test that passes locally and runs out of time in CI: reproduce it on the Mac's slow cores, then set the suite's limits once.

Files touched:

- `wiki/syntheses/software-development-operating-manual.md`
- `log.md`

Key result:

- The next CI-only timeout can be reproduced here in about a minute instead of guessed at.

## [2026-12-24] update | Support Becomes A Chat In Both Apps

What changed:

- Recorded that the user rejected the look of the support screens and picked a chat inbox for the staff app and a two-pane chat for the customer portal, with what stays the same, the small customer pictures the backend now keeps, and two lessons from checking the screens.

Files touched:

- `wiki/sources/customer-onboarding-and-tenants-revision.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- A support ticket keeps its reference, statuses and live updates; only how it looks and how one is started changed.

## [2026-12-24] update | Shipments Lose The Second Name

What changed:

- Recorded the user's decision to remove the second name from shipments, now that joint belongs to the customer, with how saved names are kept and what the API still answers until every app is released.

Files touched:

- `wiki/sources/customer-onboarding-and-tenants-revision.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `wiki/projects/imperium-vault-guard.md`
- `index.md`
- `log.md`

Key result:

- A shipment's side has one name; second names already saved are joined to it, so none is lost.

## [2026-12-24] update | Joint Accounts Belong To The Customer

What changed:

- Recorded the user's correction that joint belongs to the customer, not to a shipment: a joint account of two to four people, made from a Joint tab beside Single, whose holders show side by side above a holding's details in the customer portal.

Files touched:

- `wiki/sources/customer-onboarding-and-tenants-revision.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- A joint account is one customer record that embeds its people, so holdings, orders, invoices and shipments needed no change.

## [2026-12-24] update | Local Speed Is Not A Verdict On Production

What changed:

- Added a verification rule to the software development operating manual: judge production risk by what the code does, not by timings from the local machine.

Files touched:

- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents stop turning local timings into predictions about hosted production, which is many times faster.

## [2026-12-23] update | Tracking Result On Cream

What changed:

- Corrected the tracking result's background from pure white to the website's cream, on the user's correction.

Files touched:

- `wiki/projects/imperium-vault-guard.md`
- `wiki/sources/customer-onboarding-and-tenants-revision.md`
- `log.md`

Key result:

- A colour word from the user means the nearest colour the design already has, not a new one.

## [2026-12-23] update | Production-Only CI

What changed:

- Recorded the user's decision to remove the staging deployments from the Foundry repositories' CI and keep production only.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-admin-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-vault-guard.md`
- `index.md`
- `log.md`

Key result:

- `develop` collects work and deploys nothing; `main` is the only branch that deploys.

## [2026-12-23] update | Joint Names, Customer Documents, White Tracking

What changed:

- Recorded the user's decisions that a shipment may carry an optional second name, that staff upload documents for a customer who sees them in the customer portal, and that the website's tracking result shows on white.

Files touched:

- `wiki/sources/customer-onboarding-and-tenants-revision.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `wiki/projects/imperium-vault-guard.md`
- `index.md`
- `log.md`

Key result:

- Documents staff share with a customer are kept apart from KYC documents, which are evidence and reviewed.

## [2026-12-22] update | Staff KYC And Editable Tracking Numbers

What changed:

- Recorded the user's decisions that staff can fill in, submit and edit a customer's whole KYC, and that a shipment's tracking number is editable until it moves on from Shipping initiated.

Files touched:

- `wiki/sources/customer-onboarding-and-tenants-revision.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `log.md`

Key result:

- KYC completeness is one rule for the customer and staff, and an old tracking number is never reused.

## [2026-12-22] update | Foundry Support Tickets

What changed:

- The Foundry Backend, Tenants Portal and Imperium Customer Portal pages record how support tickets were built: who a message leaves waiting, what notices never repeat, live updates over GraphQL subscriptions, and the one-process limit of the in-memory PubSub.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `log.md`

Key result:

- Agents keep live updates on subscriptions, check a subscription's caller before the stream opens, and never show customers a staff member's name.

## [2026-12-22] maintenance | Vault Number And Date Of Deposit

What changed:

- Recorded the user's decision that staff type a vault number and a date of deposit on a deposit, apart from when it was created, and that the customer sees both.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `log.md`

Key result:

- The customer sees the vault number; the vault location and note stay staff only.

Follow-ups:

- None.

## [2026-12-22] ingest | Bora Signup Welcome Is Never An SMS

What changed:

- Recorded the owner's instruction that Bora's signup welcome is not sent by SMS. It goes by email, and the push and inbox item stay as they were.
- Corrected the channel list for KYC approval, which goes by push only in the current code.

Files touched:

- `raw/sources/2026-12-22-bora-welcome-no-sms.md`
- `wiki/sources/bora-notifications-marketing.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents do not add an SMS to the signup welcome.

Follow-ups:

- None.

## [2026-12-22] maintenance | Profile Picture On A Holding's Page

What changed:

- Recorded the user's decision that a holding's page in the customer portal shows the account holder's profile picture, square, with their details.

Files touched:

- `wiki/projects/imperium-customer-portal.md`
- `log.md`

Key result:

- The picture is square on a holding's page and a circle everywhere else.

Follow-ups:

- None.

## [2026-12-21] maintenance | Call Center Header Has One Notifications Menu

What changed:

- Recorded the user's correction that all alerts, including branch replies, belong in the header bell, with no separate chat or cart icons.

Files touched:

- `wiki/projects/call-center-web-app.md`
- `wiki/sources/call-center-order-notes-integration.md`
- `log.md`

Key result:

- New alert types extend `StaffNotificationsMenu` instead of adding header icons.

Follow-ups:

- None.

## [2026-12-21] ingest | Call Center Order Notes Integration

What changed:

- Recorded the call-centre order-notes contract, the staging finding that `orderNoteAdded` needs the token in graphql-ws `connectionParams`, and the conventions for marking replies read, patching list badges, and routing order-note notifications.

Files touched:

- `raw/sources/2026-12-21-call-center-order-notes-integration.md`
- `wiki/sources/call-center-order-notes-integration.md`
- `wiki/projects/call-center-web-app.md`
- `index.md`
- `log.md`

Key result:

- Call Center Web App gains `src/orderNotes` ownership, the WebSocket authentication rule, and a schema-backed mock verification path.

Follow-ups:

- Confirm whether the server binds brand scope at connect; decide whether `ORDER_NOTE_UNREAD` deserves an in-app toast.

## [2026-12-20] ingest | Imperium React Email, Status Notifications And Business Removal

What changed:

- Recorded the user's correction that backend emails use React Email like their other backends, the directive that every shipment status update emails the customer, the visible portal notifications feed, and the website's business service removal.

Files touched:

- `raw/sources/2026-12-20-imperium-react-email-status-notifications-business-removal.md`
- `wiki/sources/imperium-react-email-status-notifications-correction.md`
- `wiki/projects/foundry-backend.md`, `wiki/projects/imperium-customer-portal.md`, `wiki/projects/imperium-vault-guard.md`
- `wiki/syntheses/software-development-operating-manual.md`, `index.md`

Key result:

- The backend page no longer says templates are plain TypeScript; the manual carries the React Email rule for the user's Node backends.

Follow-ups:

- Update the project pages when the work is committed; scheduled billing and support tickets remain.

## [2026-12-19] update | Imperium Customer Portal Staging Removed

What changed:

- Recorded that the customer portal's staging workflow and its documentation were removed at the user's word, leaving production as the only deploy target.

Files touched:

- `wiki/projects/imperium-customer-portal.md`
- `log.md`

## [2026-12-19] update | Foundry Revision Pushed And Customer Portal Without Staging

What changed:

- Recorded the user's decision that the customer portal has no staging environment, only production, and what in its repository still assumes one.
- Recorded that the four revision branches were committed and pushed on the user's word (backend `feat/customer-realm`, website `feat/customer-portal-links`, customer portal `feat/rebuild`, tenants `feat/customer-portal-invite`); nothing merged.

Files touched:

- `wiki/projects/imperium-customer-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/foundry-backend.md`
- `log.md`

## [2026-12-19] update | Imperium Portal Shell Corrections And Tenants R4 Browser Run

What changed:

- Recorded the user's two shell corrections to the customer portal: the page body centres beside the sidebar on wide screens, and the sidebar's account is one compact row opening a menu (Your details, Sign out).
- Recorded the tenants R4 read-only browser run on the user's sign-in: every screen renders; the write flows wait, since they would create records in the user's database.

Files touched:

- `wiki/projects/imperium-customer-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `log.md`

## [2026-12-19] update | Foundry R4 Orders, Billing And Portal Dashboard Built

What changed:

- Recorded R4 as built (uncommitted on each branch): the backend `billing` module, the tenants portal's Orders and Billing groups with the nine review fixes and their reusable test lessons, and the customer portal rebuilt as the dashboard app with holdings, orders and billing.
- Recorded the user's final design pick for the customer portal, "Picked dashboard refs", and marked Maison noir's editorial direction superseded.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `wiki/sources/imperium-customer-portal-design-round-2.md`
- `index.md`
- `log.md`

Key result:

- Test servers should answer only what each document selects, since `MockedProvider` passes extra fields that the real API never sends.

Follow-ups:

- A browser run of the tenants R4 screens, which waits on the user to sign in; commits per repository on the user's word.

## [2026-12-17] update | Imperium Customer Portal P0 Foundations

What changed:

- Recorded the customer portal rebuild's P0 as built and verified (uncommitted): the `feat/rebuild` scaffold and its stack, layout, commands, CI/CD shape and docs; the constant client key `IMPERIUM_VAULT_GUARD_PORTAL` and its local registration; and, on Foundry-Backend's `feat/customer-realm`, the token-to-app binding, `isCustomerPortalUser` and `getMyCustomerProfile`.

Files touched:

- `wiki/projects/imperium-customer-portal.md`
- `wiki/projects/foundry-backend.md`
- `index.md`
- `log.md`

Key result:

- The portal's rebuild state, its client key rules (production CORS only) and the backend's customer realm are findable without the session; the rebuild stays off `main` until P1 is live.

## [2026-12-13] update | Imperium Site Restructured To Providers And Apollo

What changed:

- Recorded the website's restructure after the user's correction: Apollo client in `src/apollo`, providers in `src/providers` (Mantine theme, organization), GraphQL Codegen types, and `VITE_API_BASE_URL` back to the backend origin. The correction itself (raw evidence, manual rule, source claim) was published as `9419c4e`.

Files touched:

- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- The restructure is verified (536 tests, SSR build, browser check) but uncommitted at capture.

Follow-ups:

- Confirm `STAGING_API_BASE_URL` and `PRODUCTION_API_BASE_URL` hold the backend origin before the change reaches `develop` or `main`.

## [2026-12-13] update | Imperium Site Slice 3 Fixed And Pushed

What changed:

- Recorded the site's slice 3 as pushed at `2f3f277`: the `client` key is the constant `IMPERIUM_WEBSITE`, `VITE_API_BASE_URL` stays the GraphQL endpoint, and the contact note checks only the details it names.

Files touched:

- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- Before it goes live, Foundry admin must register `IMPERIUM_WEBSITE` as Imperium's WEBSITE app in each environment.

Follow-ups:

- Drop the "not merged at capture" qualifier after merge.

## [2026-12-13] ingest | Client Keys Are Code Constants

What changed:

- Added the user's correction: an organization's app sends a fixed `client` key written in its code, never an environment variable; the backend resolves the organization from it. Checked against the LivelyCura CheckCity app and backend.
- Added a raw file, a development manual rule, a claim on the Foundry Source Record, and updated the Imperium page's slice 3 decision.

Files touched:

- `raw/sources/2026-12-13-client-key-code-constant-correction.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/sources/foundry-hosting-storage-company-info.md`
- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- Agents give an organization's app its client key as a constant in code, as CheckCity does.

Follow-ups:

- Replace the Imperium website's `VITE_CLIENT_KEY` with a constant once the user approves the slice 3 fixes.

## [2026-12-13] update | Foundry Slice 3 Committed, Site Review Findings

What changed:

- Recorded backend slice 3 as committed and pushed (`b0b3d54`), and the site commit `374eae2` as local only, with the three defects a read-only review confirmed before push.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- The site's `VITE_API_BASE_URL` already means the GraphQL endpoint (enquiry forms, CI.md); site code must not append `/graphql` to it.

Follow-ups:

- Update both pages when the site fixes land and the branches merge.

## [2026-12-13] update | Foundry Slice 3 Public Organization Profile

What changed:

- Recorded slice 3 as built and verified but uncommitted: the backend's `getPublicOrganizationProfile` and the Imperium site loading phone, email, address and opening hours from it in the browser, with SSR keeping placeholders.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- The SSR trade-off (crawlers see placeholders for contact details) is on record for a later decision.

Follow-ups:

- Update both pages when slice 3 is committed and merged.

## [2026-12-13] update | Foundry Slice 2 And Grant Removal Committed

What changed:

- Recorded that the grant-script removal is committed as backend `374691a` on its own branch `chore/remove-grant-script`, and slice 2 (client-app registration) as backend `1f82c61` and admin `98f44b5` on `feat/client-apps`; all three pushed, none merged at capture. Slice 1 and the CORS fix were already merged to `develop` and `main`.
- Replaced the "uncommitted at capture" and "no client-app registration" claims on the Foundry pages and the Foundry Source Record.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-admin-portal.md`
- `wiki/sources/foundry-hosting-storage-company-info.md`
- `log.md`

Key result:

- Foundry pages match Git: the remaining step for slice 2 and the removal is review and merge.

Follow-ups:

- After merge, drop the "not merged at capture" qualifiers.

## [2026-12-13] ingest | Never Commit Access-Grant Scripts In Any Environment

What changed:

- Widened the software development manual's never-commit rule from production access to any environment. No script or command that grants access is committed: no bootstrap grant scripts, no `package.json` grant commands, and no `AGENTS.md` or README lines for them. Such scripts live in local, gitignored folders, as in Bora (`scripts/admin_production` and `scripts/bootstrap`, both confirmed ignored with `git check-ignore`). A migration may create a role but never grants it.
- Recorded the user's verbatim words: "nothing about the granting the access should commit, can't you see how I write production scripts in the bora backend". Added a new raw file; the earlier, narrower paraphrase in the local-script correction raw file is left unedited.
- Brought the Foundry Source Record, the Foundry Backend page and two `index.md` summaries in line with the wider rule.

Files touched:

- `raw/sources/2026-12-13-never-commit-access-grant-scripts-rule.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/sources/foundry-hosting-storage-company-info.md`
- `wiki/projects/foundry-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents in any project keep access-granting scripts local and gitignored, whatever the environment, and follow the user's own Bora scripts.

Follow-ups:

- None.

## [2026-12-13] ingest | Foundry Committed Grant Script Removed

What changed:

- Recorded the user's decision ("Yes, remove it") to remove Foundry-Backend's committed one-off `scripts/grantPlatformSuperAdmin.ts`, its yarn commands `grant:platform-admin` and `grant:platform-admin:dev`, its repository `AGENTS.md` line and the migration comment that named it; the `createPlatformSuperAdminRole` migration (now documented as never granting the role) and `findOrCreatePlatformSuperAdminRole` stay. Reason as relayed: nothing about granting access is ever committed; the local, gitignored `scripts/admin_production/` is the only grant path.
- Verified with git on `feat/client-apps`: deletion staged, other edits unstaged, nothing committed or pushed, unrelated slice 2 work in the same tree; the script stays in history (`8bbe125`, on `origin/main` and `origin/develop`) until merged. Checks after the removal (45 unit, 120 integration, typecheck, lint, format, build) are the main agent's report.
- Marked the container-console route, the "grant script unchanged" state and the 2026-12-01 one-off-script choice as superseded; added a new raw source instead of editing the earlier one.

Files touched:

- `raw/sources/2026-12-13-foundry-grant-script-removal-decision.md`
- `wiki/sources/foundry-hosting-storage-company-info.md`
- `wiki/sources/foundry-admin-and-tenants-portal-directive.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- The vault no longer documents any committed Foundry grant command; the only documented grant path is the local production script.

Follow-ups:

- Update the Foundry pages when the removal is committed and merged. The software development manual still scopes the never-commit rule to production access; widen it only if the user states the general rule.

## [2026-12-13] ingest | Foundry Production Admin Local-Script Correction

What changed:

- Corrected the same day's record (commits `d2b07f5`, `438c8fd`) of a committed `yarn grant:platform-admin:production` (`--production --set-password`, `PROD_MONGO_URL` in `env.ts` and `.env.default`, `connectToDb` taking a URL): the user rejected it and it was reverted before any commit.
- Recorded the user's rule: nothing about granting production access is ever committed; production setup scripts first follow how the user wrote them in their own projects (Bora Capital backend's gitignored `scripts/<purpose>_production/`), stay local, read the production database variable straight from `process.env` and get no env-schema, `.env.default` or package.json entry. The production-targeted-path rule stays, with this mechanism.
- Recorded Foundry-Backend's verified state: a local, gitignored `scripts/admin_production/` (`createAdministrator.ts`, `README.md`, `constants`, `helpers`, `interfaces`) that creates or promotes the Platform Super Admin, sets a password only when the account has none, refuses disabled accounts and changes nothing on a validation failure; the only tracked change is the `.gitignore` line; `scripts/grantPlatformSuperAdmin.ts` is unchanged.
- Added a superseding raw source instead of editing the earlier raw file, whose "Fix" section stays as evidence of the uncommitted state at capture.

Files touched:

- `raw/sources/2026-12-13-foundry-production-admin-local-script-correction.md`
- `wiki/sources/foundry-hosting-storage-company-info.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-admin-portal.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents asked for production setup reference the user's own production scripts first and keep production access scripts local and uncommitted. Sign-in still emails a code, so the first production admin still depends on production email.

Follow-ups:

- None for the vault. The earlier raw file is unchanged; annotate it only if the user asks.

## [2026-12-13] ingest | Foundry Production-Targeted Admin Grant Correction

What changed:

- Preserved the user's correction that production work gets a production-targeted path: asked for a production Foundry admin with `Platform Super Admin`, the agent first pointed to `scripts/grantPlatformSuperAdmin.ts`, which writes only to `MONGO_URL`. When the user keeps per-environment variables (`PROD_MONGO_URL` for production), the agent builds and uses a command that writes to production.
- Recorded the fix: `yarn grant:platform-admin:production` (`--production --set-password`) connects to `PROD_MONGO_URL` from a developer machine and asks for the password twice at a hidden prompt before connecting; the agent never types or stores a user's real password. The container-console grant stays as the older route that needs production email.
- Added the general rule to the software development manual's Change Control.

Files touched:

- `raw/sources/2026-12-13-foundry-production-admin-grant-correction.md`
- `wiki/sources/foundry-hosting-storage-company-info.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-admin-portal.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents asked to do something in production build a production-targeted command instead of handing back a tool bound to the default environment, and the first production admin no longer depends on unverified production email.

Follow-ups:

- The repository change was uncommitted on `feat/client-apps` at capture; record the commit once it lands.

## [2026-12-12] ingest | Foundry Hosting, Storage And Imperium Company Details

What changed:

- Recorded that Foundry is live: the backend API on DigitalOcean App Platform and both portals on Netlify, staging and production, with the portals' CI merged into `develop` and `main`. Netlify is now the user's live hosting, not the agent's default.
- Recorded the agent's live checks: both APIs answer `Hello world!`, all four portals return 200 and call the matching API, staging CORS passes, and production CORS refuses both production portals because the built-in domains are unset (fix prepared, not committed).
- Recorded the shared DigitalOcean Spaces bucket `imperium-storage` (variable names only), Imperium's public contact details for the marketing site, the roadmap (tenants portal, then customer portal, then the marketing site on the backend), the production platform-admin bootstrap, and the unverified production email delivery.

Files touched:

- `raw/sources/2026-12-12-foundry-hosting-storage-company-info.md`
- `wiki/sources/foundry-hosting-storage-company-info.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-admin-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-vault-guard.md`
- `wiki/projects/imperium-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- The portal pages no longer say "Not deployed" or "not yet merged"; agents know the live hostnames, why production CORS fails, and how the first production admin is created.

Follow-ups:

- Ship the production CORS domain fix; confirm which Resend account sends production email; decide per-environment separation of product files in the shared bucket.

## [2026-12-12] ingest | Bora Staff Names

What changed:

- Preserved the owner's decision that staff names are kept on the staff record, apart from the account names that must match KYC, with only email and phone shared.
- Added a Source Record and marked the staff-records claim that names stay on the user as superseded.

Files touched:

- `raw/sources/2026-12-12-bora-staff-names.md`
- `wiki/sources/bora-staff-names.md`
- `wiki/sources/bora-staff-records-and-invites.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents know to read `User.staffName` for staff and never to change an account's KYC names from staff tools.

Follow-ups:

- Owner decision: should `updateUser` stop letting users change their own names.

## [2026-12-12] ingest | Bora Staff Records And Invites

What changed:

- Preserved the owner's instruction to rework staff invitations: a `staff` model for staff data, the password kept on the user, and no password setup for someone who already has a Bora account.
- Added a Source Record for the staff record design, the invite branching, the startup migration and the checks run.

Files touched:

- `raw/sources/2026-12-12-bora-staff-records-and-invites.md`
- `wiki/sources/bora-staff-records-and-invites.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents know admin access lives on `staff` records keyed by `userId`, that the user password is shared by the Bora app and the portal, and that an existing account is never sent a password setup.

Follow-ups:

- Owner decisions: customer access for invite-made accounts; when to remove the unread old staff fields from users.

## [2026-12-12] maintenance | Launchd Vault Publish Sweeper

What changed:

- On the user's "Add the sweeper", added `scripts/install_sweeper.py`. It installs a launchd user agent that runs `publish_vault.py --pending --quiet` every 60 seconds and at login, covering Codex, Hermes, and Obsidian edits.
- macOS privacy protection blocked a background `python3` from `~/Documents`. Instead of granting Full Disk Access to `python3`, the sweep runs inside a dedicated ad-hoc-signed applet, `~/Applications/VaultSweeper.app`, which needs a one-time Documents grant.
- Added `--quiet` sweep logging. Registered the installer in schema contract v7. Updated `AGENTS.md`, the scripts README, the personal operating manual, `~/.claude/CLAUDE.md`, and `~/.codex/AGENTS.md`. Recorded the decision as a raw source covered by the enforcement Source Record.

Files touched: `scripts/{install_sweeper.py,publish_vault.py,README.md}`, `schema/vault-structure.json`, `AGENTS.md`, `raw/sources/2026-12-12-vault-publish-sweeper-decision.md`, `wiki/sources/vault-auto-publish-enforcement-correction.md`, `wiki/syntheses/personal-operating-manual.md`, `index.md`, `log.md`.

Key result: verified end to end. After the Documents grant, the launchd applet swept and pushed this change as `6a63655` (`SWEEP=pushed`, exit code 0), which proves privacy access, keychain push credentials, and the gates from the background context.

Follow-ups: none.

## [2026-12-12] maintenance | Enforce Vault Auto-Publish With A Stop-Hook Sweep

What changed:

- Diagnosed why vault updates were not reaching GitHub. Some Claude Code sessions never ran publish, and their lines in `index.md`, `log.md`, and the manuals linked to pages that were never published. That blocked every later whole-file publish, and agents left files behind.
- Added `publish --pending`: it sweeps all pending changes behind the same gates and holds back only the offending lines or files. Added `publish_vault.py --hook`, registered as a global Claude Code Stop hook. The hook went live mid-session and pushed the 39 stuck changes as `c54f676`.
- Updated `AGENTS.md` (Publish Every Change), the workflow guide, the scripts README, `~/.claude/CLAUDE.md`, and `~/.codex/AGENTS.md`. Recorded the correction as a raw source and Source Record, and updated the personal operating manual.

Files touched: `scripts/publish_vault.py`, `scripts/README.md`, `AGENTS.md`, `schema/workflows.md`, `raw/sources/2026-12-12-vault-auto-publish-enforcement-correction.md`, `wiki/sources/vault-auto-publish-enforcement-correction.md`, `wiki/syntheses/personal-operating-manual.md`, `index.md`, `log.md`.

Key result: tested in a throwaway clone. The sweep held back exactly an abandoned index line, a changed line with a broken link, an uncovered raw source, and a file with a secret, and published the rest. It published the held lines once their page existed. The idle hook is silent and takes about 50 ms.

Follow-ups: consider a launchd sweeper for changes made while no Claude Code session is active.

## [2026-12-11] ingest | Bora KYC Queue And Customer 360

What changed:

- Preserved the owner's instruction to build APIs for the admin portal's KYC queue and Customers tabs and to remove Finance operations.
- Added a Source Record for the staff permissions, KYC stages, queries and the review fixes.

Files touched:

- `raw/sources/2026-12-11-bora-kyc-queue-and-customer-360-apis.md`
- `wiki/sources/bora-kyc-queue-and-customer-360.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents know the `customers.*` and `kyc.*` permissions, that BCL decides KYC and Bora only derives a stage, and that the B10 reconciliation APIs have no portal screen after Finance operations was removed.

Follow-ups:

- The owner decides where staff close stuck deposits now.
- Committed and pushed on 2026-12-12: backend `8d330d6`, portal `1a31b9b`.

## [2026-12-10] project | Bora Admin Portal Not A Reference; Codegen From Local API

What changed:

- Recorded the user's correction that `bora-admin-portal` is not their pattern, and that their GraphQL Codegen reads the running local API without a schema folder.

Files touched:

- `raw/sources/2026-12-10-bora-admin-portal-not-a-reference-codegen.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- Agents copy the user's own frontends, not the admin portal, and never add a root schema folder or sync script.

Follow-ups:

- None.

## [2026-12-10] project | Bora Ghana Card Verification On DigitalOcean

What changed:

- Recorded the Ghana Card verification app's DigitalOcean address, replacing the Netlify placeholder on the project page.

Files touched:

- `raw/sources/2026-12-10-bora-ghana-card-verification-digitalocean-domain.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- Agents use `https://verify-gh-card-qviy2.ondigitalocean.app` for the app and know it needs the backend branch on `main` to work in production.

Follow-ups:

- Move the admin portal next.

## [2026-12-10] project | Bora Frontends Move To DigitalOcean

What changed:

- Recorded the user's decision to move every Bora web frontend from Netlify to DigitalOcean App Platform, with the free-tier limits and the loss of custom response headers checked against DigitalOcean's docs.

Files touched:

- `raw/sources/2026-12-10-bora-frontends-move-to-digitalocean.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- Agents plan frontend hosting on App Platform, within three free static apps, and change the backend's app domains when the apps exist.

Follow-ups:

- Record the new app domains once the apps exist.

## [2026-12-10] project | Bora App Domains Are Code Constants

What changed:

- Recorded the user's correction that Bora client app domains are literals in the backend constants and CORS whitelist, as the admin portal's is, never env variables. Replaced the Ghana Card verification app's env-based address on the project page.

Files touched:

- `raw/sources/2026-12-10-bora-app-domain-constant-not-env.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- Agents copy the admin portal's domain pattern instead of adding configuration.

Follow-ups:

- Confirm the Netlify site name matches `bora-ghana-card-verification`.

## [2026-12-10] project | Bora Ghana Card Verification Production-Only CI/CD

What changed:

- Recorded the user's decision that the Ghana Card verification frontend deploys to production only, and the GitHub Actions and Netlify setup built for it.

Files touched:

- `raw/sources/2026-12-10-bora-ghana-card-verification-production-only-cicd.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- Agents do not add a staging pipeline for this app, and know the repository secrets and backend setting it needs.

Follow-ups:

- Confirm the first GitHub run once the repository exists.

## [2026-12-10] project | Bora Wallet Key Fix And Verification Delete

What changed:

- Recorded that the wallet credential helper now accepts the owner's generator keys while still opening ciphertexts written under a canonical base64 key, closing the open risk logged earlier today. Recorded the new staff delete for Ghana Card verifications and its `ghanaCardVerification.delete` permission.

Files touched:

- `raw/sources/2026-12-10-bora-wallet-key-fix-and-verification-delete.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- Agents stop treating the wallet key format as a risk, and know how verification deletion behaves and who can do it.

Follow-ups:

- Grant `ghanaCardVerification.delete` to officer roles that should delete verifications.

## [2026-12-10] project | Bora Ghana Card Key Accepts Generator Keys

What changed:

- Recorded the user's decision that `GHANA_CARD_ENCRYPTION_KEY` accepts any random secret of at least 32 characters, including the owner's alphanumeric 256-bit generator keys. Also recorded the open risk that the wallet helper still rejects such keys.

Files touched:

- `raw/sources/2026-12-10-bora-ghana-card-key-any-secret.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- Agents stop requiring base64 keys from the owner, and know an alphanumeric wallet key breaks wallet encryption.

Follow-ups:

- Confirm each environment's wallet key format before relying on wallet credential encryption.

## [2026-12-10] project | Bora Ghana Card Limit Kept Under Its Own Key

What changed:

- Recorded the user's decision to keep the per-card daily limit (5 checks per Ghana Card per 24 hours) and that its lookup key now uses Ghana Card's own key instead of `NIA_MERCHANT_KEY`.

Files touched:

- `raw/sources/2026-12-10-bora-ghana-card-limit-kept-own-key.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- No Ghana Card secret depends on another feature's or provider's key.

Follow-ups:

- The 100-a-day cap for all of Bora is still an agent default awaiting the user's number.

## [2026-12-10] project | Bora Features Own Their Helpers And Keys

What changed:

- Recorded the user's correction that every Bora feature owns its helpers, keys and secrets. Ghana Card verification now encrypts the PIN and NIA record under its own `GHANA_CARD_ENCRYPTION_KEY`, not the wallet credential envelope.

Files touched:

- `raw/sources/2026-12-10-bora-ghana-card-own-encryption-key.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Agents stop reusing one feature's security helper or key for another.

Follow-ups:

- None.

## [2026-12-10] synthesis | Existing Client Brands Beat Outside References

What changed:

- Added to the UI-reference rule that a client with an existing brand keeps it: outside references shape layout and flow only. Recorded Bora's brand sources (admin portal tokens, Inter for staff tools, Manrope for customer pages).

Files touched:

- `wiki/syntheses/software-development-operating-manual.md`
- `log.md`

Key result:

- Agents stop offering third-party colour directions for Bora apps.

Follow-ups:

- None.

## [2026-12-10] maintenance | Bora Ghana Card Verification Frontend Built

What changed:

- Recorded the React frontend `bora-ghana-card-verification`, its end-to-end check against a throwaway local stack, the four bugs that run fixed, and the local-stack lessons (staging `.env` fallback, hard-coded SMS URLs, migrations failing on a fresh database, the admin portal stack seeding no administrator).

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Agents can run the verification app locally without reaching staging, NIA or real SMS, and know what the local stack cannot show.

Follow-ups:

- Commit both repositories when the user asks; check the camera and scan on a real phone and against live NIA.

## [2026-11-30] ingest | Bora Oye Moves To OpenAI gpt-6-luna

What changed:

- Recorded the user's 2026-11-30 decision to run Oye on OpenAI `gpt-6-luna` for lowest cost, after Ollama Cloud dropped free cloud usage, with the free-tier research, cost figures and the implementation settings.
- Marked the project page's Ollama provider and `OLLAMA_MODEL` notes as superseded.

Files touched:

- `raw/sources/2026-11-30-bora-oye-openai-gpt-6-luna.md`
- `wiki/sources/bora-oye-openai-provider.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents know Oye's provider, its cost-bounding settings, and not to re-propose free LLM tiers without new evidence.

Follow-ups:

- The change is uncommitted and the OpenAI account had no credits at recording.
- Compare `low` and `none` reasoning effort once real questions run.

## [2026-11-28] ingest | Altin Booking-First Plan Approved, Phase 0 Started

What changed:

- Preserved the user's 2026-11-28 report that their boss approved the booking-first plan for Altin Partner Mobile and accepted plan section 10's recommendations 6 to 10, with the tab sets, the phase 0 scope and the API facts the plan established.
- Recorded the decision as approved and in progress, not built; annotated the five-control bottom-bar convention as superseded once phase 0 lands, and noted the conflict in Contradictions.

Files touched:

- `raw/sources/2026-11-28-altin-booking-first-approval.md`
- `wiki/sources/altin-booking-first-approval.md`
- `wiki/projects/altin-partner-mobile.md`
- `index.md`
- `log.md`

Key result:

- Agents know the mobile app is becoming the phone-first booking app with organization-type tab sets (shipper Book/Orders/Money/More, outlet-limited staff Book/My orders/More, fleet Today/Riders/Orders/Money/More), and that the old navigation rules hold only until phase 0 lands.

Follow-ups:

- When phase 0 lands, mark the superseded navigation, Search, Apps-directory, Home-analytics and module-overview conventions and the Architecture tab line accordingly.
- Confirm partner access to `order.cancel` with the backend, and whether section 10's brief questions 3 to 5 were settled as recommended.

## [2026-11-24] ingest | Bora Optional Withdrawal Reason

What changed:

- Preserved the owner's decision that customers may give an optional reason for a withdrawal, sent to BCL as `Comment`.
- Recorded the backend change, the new handoff, and the schema-description quoting gotcha.
- Marked the "Comment is always Withdrawal" note superseded.

Files touched:

- `raw/sources/2026-11-24-bora-withdrawal-reason-comment.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Agents know `requestWithdrawal.comment` is optional: up to 100 characters, "Withdrawal" by default.

Follow-ups:

- Commit and push when the owner asks.
- Correct the Comment line in the payout-field message to BCL.

## [2026-11-24] ingest | Bora Withdrawal Payouts Built

What changed:

- Preserved the owner's answers and the build instruction for withdrawal payouts.
- Recorded the production check: BCL's `fetchbanks` returns `{}` in production and has no `BankCode` in staging, so banks go by `BankID`.
- Recorded the owner's decision against name checks, and the build and push of `4310bb5`.

Files touched:

- `raw/sources/2026-11-24-bora-withdrawal-payouts-built.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/projects/bora-capital-mobile-app.md`
- `log.md`

Key result:

- Agents know the payout field contract, that bank numbers are stored only encrypted, and that payout accounts are never name-checked.

Follow-ups:

- BCL must load its production bank list, add the payout fields, and confirm `BankID` is enough.
- The frontend implements the 2026-11-24 handoff.

## [2026-11-24] ingest | BCL Production Live, Payout Field Names Requested

What changed:

- Recorded that BCL enabled production deposits and withdrawals, and that BCL agreed to add payout fields to `addcicashwithdrawal_bcl` and asked what Bora calls them.
- Captured the agent's mapping of payout data:
  - bank wallets keep only the last 4 digits and a nickname as `accountName`;
  - the app drops `BankID`;
  - `mobileNetwork` is free text.
- Captured the proposed field names (pending the owner).

Files touched:

- `raw/sources/2026-11-24-bora-bcl-production-live-and-payout-fields-request.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Agents know BCL is live and that the payout fields are being agreed. Bank payouts need Bora-side storage changes before any field can be filled.

Follow-ups:

- Owner approves or changes the field names and sends them to BCL.
- Get BCL's answers on branch codes, network codes, investor-name rule and number format.

## [2026-11-23] ingest | Bora Email Matching And BCL Fix Pushed

What changed:

- Recorded the owner-instructed commits and pushes on `feature/updates`:
  - `1ab2559`: case-insensitive email matching;
  - `6f053be`: the BCL sign-in 403 fix.
- The first push also carried `ca3cfa1`, the backlog.
- Replaced the stale "Uncommitted" and "Not pushed" statuses.

Files touched:

- `raw/sources/2026-11-23-bora-email-matching-and-bcl-fix-committed-and-pushed.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `log.md`

Key result:

- Agents know `feature/updates` matches origin at `6f053be`, with no PR and no deploy.

Follow-ups:

- A PR or deploy happens only when the owner asks.

## [2026-11-23] ingest | Bora BCL Sign-In 403 Hang Fixed

What changed:

- Preserved the owner's approval ("Yes, fix it") and the uncommitted fix.
  - The BCL client's 403 retry skips the sign-in request, so a refused sign-in fails at once instead of hanging every BCL call until a restart.

Files touched:

- `raw/sources/2026-11-23-bora-bcl-sign-in-403-hang-fix.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Agents know the sign-in 403 hang is fixed, not open. Verification: 217 suites, 2,026 tests; 3 mutation checks caught.

Follow-ups:

- Commit when the owner asks.

## [2026-11-23] maintenance | Capture-First Auto-Publish Rule

What changed:

- Recorded the user's directive: add vault-worthy knowledge straight away and tell the user afterward, and push every vault change right away.
- Added `scripts/publish_vault.py`, exposed as `python3 scripts/wiki_tool.py publish -m "<message>" -- <paths>`. It commits exactly the named files from a private index under an exclusive lock, scans added lines for secrets and personal emails, validates the exact committed tree, commits with compare-and-swap, and pushes without force.
- Added a Capture And Publish section to `AGENTS.md`. Rewrote the ingest, query, lint, and default-behavior rules, the workflow guide, the lint checklist, the scripts README, and the ingest, query, lint, and vault-maintenance skills. Schema contract v6 registers the publisher.
- Replaced "never push unless asked" in `~/.claude/CLAUDE.md` and added the same rule to `~/.codex/AGENTS.md`. Neither file is versioned. Hermes profile memories defer to `AGENTS.md` and needed no change.

Files touched: `AGENTS.md`, `schema/{workflows.md,lint-checklist.md,README.md,vault-structure.json}`, `scripts/{publish_vault.py,wiki_tool.py,README.md}`, four skill files, `raw/sources/2026-11-23-vault-capture-first-auto-publish-directive.md`, `wiki/sources/vault-capture-first-auto-publish-directive.md`, `wiki/syntheses/personal-operating-manual.md`, `index.md`, `log.md`.

Key result: the publisher was tested in a throwaway clone with a bare remote. Covered: push, isolation from other agents' staged and untracked work, secret and email blocks, validation blocks, refusals, no-op, deletion, diverged remote, offline recovery, and lock serialization. Each publish takes about 0.4 s.

Follow-ups: decide whether to publish the uncommitted backlog from earlier sessions, and whether a Claude Code hook should enforce publishing.

## [2026-11-23] ingest | Bora A4 Wording Approved, BCL Email Case Deferred

What changed:

- Preserved the owner's 2026-11-23 answers:
  - the A4 deposit result wording in the sent 2026-11-22 handoff is approved;
  - the BCL email letter-case check is deferred until production raises it;
  - the production email audit is done and the emails handoff is sent.
- Recorded the agent's reproduction of the BCL sign-in 403 hang and of the proposed fix. The fix is still undecided.

Files touched:

- `raw/sources/2026-11-23-bora-a4-wording-approved-bcl-email-case-deferred.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/projects/bora-capital-mobile-app.md`
- `log.md`

Key result:

- Agents stop treating A4 as an open question and stop listing the BCL email case check.

Follow-ups:

- The owner decides whether to apply the one-line BCL sign-in 403 fix in `src/services/bcl/client.ts`.

## [2026-11-23] maintenance | Agent Context SessionStart Hook

What changed:

- Added an `agent_context.py hook` subcommand and registered it as a Claude Code SessionStart hook (`startup|resume|clear`, 15-second timeout) in `~/.claude/settings.json`. Open handoffs for the session's repository now surface automatically.
- Preserved the user's go-ahead as raw evidence and folded it into the existing Source Record.

Files touched:

- `.agents/skills/agent-context/scripts/agent_context.py`
- `.agents/skills/agent-context/SKILL.md`
- `raw/sources/2026-11-23-agent-context-session-start-hook.md`
- `wiki/sources/agent-context-handoffs-directive.md`
- `wiki/concepts/hermes-obsidian-memory-architecture.md`
- `index.md`
- `log.md`
- Outside the vault: `~/.claude/settings.json`, `~/.claude/CLAUDE.md`

Key result:

- The hook prints nothing when no handoff is open and exits 0 on any error, so it cannot block a session. It was pipe-tested on real, worktree, empty, malformed, and missing-directory payloads.

Follow-ups:

- Confirm the hook fires in a fresh session.
- Hermes profile memories are still not wired.

## [2026-11-23] maintenance | Agent Context Handoffs

What changed:

- Added `raw/agent-contexts/` as a local-only, append-only handoff layer so agents can continue work after the user switches accounts. Everything except its README is gitignored.
- Added the `agent-context` skill with a standard-library helper (`new`, `status`, `transcripts`, `digest`) for save, resume, and recover-from-native-transcript.
- Registered the path and skill in `schema/vault-structure.json` (version 5), the schema docs, and the skills catalog. Documented the layer in `AGENTS.md`.
- Preserved the user's directive as raw evidence with a Source Record, and updated the shared-brain architecture concept and the personal operating manual.
- Outside the vault: symlinked `~/.claude/skills/agent-context`, and added a Session Handoffs section to `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md`.

Files touched:

- `.gitignore`
- `raw/agent-contexts/README.md`
- `.agents/skills/agent-context/SKILL.md`
- `.agents/skills/agent-context/scripts/agent_context.py`
- `.agents/skills/README.md`
- `schema/vault-structure.json`
- `schema/README.md`
- `schema/local-skills.md`
- `AGENTS.md`
- `raw/sources/2026-11-23-agent-context-handoffs-directive.md`
- `wiki/sources/agent-context-handoffs-directive.md`
- `wiki/concepts/hermes-obsidian-memory-architecture.md`
- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Snapshots are curated rather than copied transcripts. Recovery orders native transcripts by the last record's timestamp because file mtimes on this machine were rewritten in bulk.

Follow-ups:

- Hermes profile memories are not wired to the skill yet.
- A Claude Code SessionStart hook could surface open handoffs automatically.
- No snapshot pruning policy yet.

## [2026-11-22] ingest | Bora Remaining Fixes Done, Handoff Ready

What changed:

- Preserved the owner's instruction to do every remaining fix at once, and the fixes themselves:
  - customer wording for refunded goal top-ups;
  - `limit: null` giving the default;
  - the restored `NEW_SIGNIN` description;
  - wallet paging fetching one extra row.
- Preserved the final four-agent review: 7 of 8 findings confirmed and applied.
- Marked the handoff check's findings settled on the backlog record and the backend page.

Files touched:

- `raw/sources/2026-11-22-bora-remaining-fixes-and-handoff-ready.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- `docs/frontend-handoff-2026-11-22.md` is ready for the owner to send. Everything is uncommitted; the BCL client's 403 sign-in retry is still undecided.

## [2026-11-22] update | Bora Email Lowercasing Reverted

What changed:

- Preserved the owner's decision to keep email lookups exact, with the reasoning: staging users came from the app, production is TestFlight only, and those users linked successfully.
- Recorded the revert of the agent's lowercasing, the tests now guarding emails kept as typed, and the new handoff section telling the app to stop lowercasing.

Files touched:

- `raw/sources/2026-11-22-bora-email-as-typed-revert-and-handoff.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Emails stay as typed end to end; the frontend handoff carries the app change.

## [2026-11-22] update | Bora Emails Kept Exactly As Typed

What changed:

- Preserved the owner's correction: BCL keeps an email exactly as the customer typed it, neither Bora nor the app may change its letter case, and the app's lowercasing goes to the frontend handoff.
- Replaced the agent's "store emails lowercased" rule on the backend page and reopened the finding on the backlog record.

Files touched:

- `raw/sources/2026-11-22-bora-email-kept-as-typed-owner-correction.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents never lowercase or reformat a stored email. The owner has not yet said whether email lookups should ignore letter case.

## [2026-11-22] ingest | Bora Linked-Account Email Case Fixed

What changed:

- Preserved the fix for password recovery failing for linked investors whose BCL email has capitals: linked accounts now store the email lowercased. Also preserved its tests, three mutation checks and the independent review.
- Marked the finding resolved on the backlog record and the backend page, with the rule that account emails are stored trimmed and lowercased.

Files touched:

- `raw/sources/2026-11-22-bora-linked-account-email-case-fix.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Three findings from the handoff check remain for the owner: the Oye cap, the refund reason shown to customers, and `limit: null`.

## [2026-11-22] ingest | Bora 2026-11-22 Frontend Handoff Written

What changed:

- Preserved what the new dated frontend handoff covers, how it was checked (306 claims, 20 upheld findings fixed), and four undecided owner findings: the Oye cap breaking current app builds, password recovery failing for linked investors whose BCL email has capitals, the refund reason shown to customers, and `limit: null`.
- Recorded the handoff on the backlog record, the handoff-rules record (read client code from the remote `develop`, not stale checkouts), and the backend and mobile app pages.

Files touched:

- `raw/sources/2026-11-22-bora-frontend-handoff-2026-11-22.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/sources/bora-frontend-handoff-frozen.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/projects/bora-capital-mobile-app.md`
- `index.md`
- `log.md`

Key result:

- `docs/frontend-handoff-2026-11-22.md` is written, verified and unsent; the owner sends it and decides the four findings.

## [2026-11-22] ingest | Bora A1 Customer Pays The Paystack Fee Built

What changed:

- Preserved the A1 evidence and the owner's choices: the fee is on at deploy, and card auto top-ups add it too.
- Recorded A1 as built and uncommitted on the backlog record and the backend page, with the fee-charging convention; updated the mobile app handoff item with the new fields.

Files touched:

- `raw/sources/2026-11-22-bora-a1-customer-pays-paystack-fee-implementation.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/projects/bora-capital-mobile-app.md`
- `index.md`
- `log.md`

Key result:

- Every approved backend item (A2, A3, A6, B7, B8, B10, B11, B12, B14, B15 and A1) is built and uncommitted; what remains is the frontend handoffs and the owner's live settlement check.

Follow-ups:

- The owner commits and deploys, then confirms settlement with one small live deposit.
- Write the dated frontend handoff (mobile app and admin portal) when the owner asks.

## [2026-11-22] update | Bora B11 Look-Back Back To 72 Hours

What changed:

- Preserved the owner's statement that the 16 Nov GH¢1.00 production deposit was a test, and his instruction to set the B11 look-back back to 72 hours.
- Updated the backlog record and the backend page from 30 days to 72 hours.

Files touched:

- `raw/sources/2026-11-22-bora-b11-lookback-back-to-72-hours.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The vault matches the code: the hourly re-check looks back 72 hours.

Follow-ups:

- None.

## [2026-11-22] ingest | Bora B11 Hourly Paystack Re-Check Built

What changed:

- Preserved the B11 evidence and the owner's choice of a 30-day look-back, which reaches deposits paid before the live webhook existed.
- Recorded B11 as built and uncommitted on the backlog record and the backend page, with the re-check convention; removed it from the not-yet-built lists.

Files touched:

- `raw/sources/2026-11-22-bora-b11-hourly-paystack-recheck-implementation.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The next session sees that B7, A2, A3, A6, B14, B15, B12, B10, B8 and B11 are built and uncommitted, and that A1 (customer pays the fee) remains, plus the frontend handoffs.

Follow-ups:

- The owner commits these fixes.
- A1 next, only on the owner's go-ahead.

## [2026-11-22] ingest | Bora B8 Auto Top-Up Never Charges A Period Twice

What changed:

- Preserved the B8 evidence: unknown charge outcomes wait and are settled with Paystack before any new charge; the review's older duplicate-period bug (a write error swallowed inside a MongoDB transaction) is fixed.
- Recorded B8 as built and uncommitted on the backlog record and the backend page, with the waiting-charge and transaction-error conventions.
- Recorded an incident: a deadlocked mutation run left one file mutated; it was restored and checked.

Files touched:

- `raw/sources/2026-11-22-bora-b8-auto-top-up-unknown-charge-implementation.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The next session sees that B7, A2, A3, A6, B14, B15, B12, B10 and B8 are built and uncommitted, and that B11 and A1 remain.

Follow-ups:

- The owner commits these fixes.
- B11 covers auto top-up deposits whose webhook never arrives.

## [2026-11-21] ingest | Bora B10 Staff Transactions And Deposit Reconciliation Built

What changed:

- Preserved the owner's close-action choices (send to BCL again or mark refunded; refunds made in the Paystack dashboard and recorded in Bora; per-deposit Sentry alert removed) and the B10 build evidence.
- Recorded B10 as built and uncommitted on the backlog record and the backend page, with the staff close-action convention, and added the admin portal work to the next handoff list.
- Recorded an incident: an overwritten test file was restored the same session.

Files touched:

- `raw/sources/2026-11-21-bora-b10-staff-transactions-and-reconciliation-implementation.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The next session sees that B7, A2, A3, A6, B14, B15, B12 and B10 are built and uncommitted, and that B8, B11 and A1 remain.

Follow-ups:

- The owner commits these fixes; the admin portal needs a dated handoff when the owner asks.
- The owner decides what to do with `scripts/deposits_production`, whose README still names the removed alert.

## [2026-11-21] ingest | Bora Reconciliation Is Staff Work In The Admin Portal

What changed:

- Preserved the owner's correction: staff reconcile deposits in the admin portal, not the owner. Sentry is not a reconciliation channel, and `scripts/deposits_production/inspectDeposit.ts` is a diagnostic script, not a reconciliation tool.
- Added the decision to the backlog record, with B10 marked as being for staff in the admin portal, and added it as a convention on the backend page.

Files touched:

- `raw/sources/2026-11-21-bora-reconciliation-is-staff-work-in-admin-portal.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents design reconciliation for staff in the admin portal and stop treating Sentry or the diagnostic script as the way cases get handled.

Follow-ups:

- Whether to undo the agent's B7 and B12 README edits, and what Sentry should keep, wait on the owner.

## [2026-11-21] ingest | Bora B12 BCL Reply And Unsent Deposit Retry Built

What changed:

- Preserved the evidence for B12, built in the backend working tree and uncommitted.
  - Every BCL deposit failure stores BCL's reply on the deposit; a finalize failure after BCL accepted also stores BCL's ERP reference.
  - A deposit BCL certainly never received waits in the new `RETRY_PENDING` status and the hourly reconciliation job sends it again, after a fresh Paystack check, up to 25 posts in all; timeouts and every other BCL answer stay manual cases.
  - One hourly summary alert names deposits still waiting after 3 posts; they must never be posted by hand.
- Recorded the verification: full suite, build, eleven mutation checks, and an independent review whose 3 confirmed findings were fixed.
- Moved B12 to "built" on the backlog record and the backend page, added the `RETRY_PENDING` convention, and noted what the B10 admin view must show for waiting deposits.

Files touched:

- `raw/sources/2026-11-21-bora-b12-bcl-reply-and-unsent-deposit-retry-implementation.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The next session sees that B7, A2, A3, A6, B14, B15 and B12 are built and uncommitted, and that B8, B10, B11 and A1 remain.

Follow-ups:

- The owner commits these fixes with the other uncommitted backend work.
- Next backlog item only after the owner's go-ahead.

## [2026-11-21] ingest | Record LivelyCura HRM Shift Management Scope Decision

What changed:

- Preserved the product owner's 2026-11-21 shift-management concern and his answer "B: roles decide" verbatim, with the investigation findings and the two options, as conversation evidence.
- Added a Source Record, plus a "Shift Management Scope (Decided, Not Yet Built)" subsection and an Evidence entry on the backend page.
- Added one decision line to the Pharmacy Portal and SERLP Mobile pages, the source to all three pages' sources, and refreshed their index entries.

Files touched:

- `raw/sources/2026-11-21-livelycura-hrm-shift-management-scope-decision.md`
- `wiki/sources/livelycura-hrm-shift-management-scope-decision.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/serlp-mobile.md`
- `index.md`
- `log.md`

Key result:

- Shift work is HR-led through roles: every shift action counts roles at the shift's own branch on every screen and in SERLP AI, HR's organization-wide role covers every branch, a branch manager needs a branch role with shift rights, and nothing is locked to organization level. Open-shift publishing and pickup approvals keep counting roles at the branch; the rest of Employees decision 5 stays organization-level.

Follow-ups:

- Nothing is built yet; verify the pages against the implementation once it lands.
- The Employees decisions, including decision 5, have no Source Record yet.

## [2026-11-21] ingest | Bora Decimal-Comma Note For The Frontend Handoff

What changed:

- Preserved the owner's decision, in their words, to tell the frontend developer in the next dated handoff that a decimal-comma keyboard turns the withdrawal amount "500,50" into 50050, which the confirm screen shows before the customer confirms.
- Added the item to the handoff lists on the backlog record and the mobile app page.

Files touched:

- `raw/sources/2026-11-21-bora-handoff-decimal-comma-note.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-mobile-app.md`
- `log.md`

Key result:

- Whoever writes the next frontend handoff sees this app-only note along with the other items.

Follow-ups:

- Include the note when the owner asks for the next dated frontend handoff.

## [2026-11-21] ingest | Bora B15 Withdrawal Amount Format Built

What changed:

- Preserved the evidence for B15, built in the backend working tree and uncommitted.
  - `requestWithdrawal` now refuses any amount that is not a plain number greater than zero with up to two decimal places (a 400), before saving or sending anything.
  - It checks the format only; the limits stay with BCL.
- Recorded the verification: full suite, build, five mutation checks, and one independent check. That check confirmed every amount the app can send still passes, and that no other path sends withdrawal amounts to BCL.
- Moved B15 to "built" on the backlog record and the backend page.

Files touched:

- `raw/sources/2026-11-21-bora-b15-withdrawal-amount-format-implementation.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The next session sees that B7, A2, A3, A6, B14 and B15 are built and uncommitted.

Follow-ups:

- The owner commits these fixes with the other uncommitted backend work.
- Next backlog item only after the owner's go-ahead.

## [2026-11-21] ingest | Bora B14 Withdrawal Refusal Messages Built

What changed:

- Preserved the evidence for B14, built in the backend working tree and uncommitted.
  - BCL's own refusal text (`Status[0].Description`, then `Message`, whatever the HTTP status) now reaches the customer as a 400.
  - BCL refusing our own sign-in or access token, unreadable replies and network failures stay a hidden 502.
  - New pure helpers in `src/services/bcl/replies.ts` are used only by the withdrawal code.
- Recorded what was tried and reverted: a shared BCL client change that would have stranded KYC submissions, and an "any 403" rule that would have hidden real BCL refusals.
- Added the withdrawal rule to the backend's BCL-error convention. Moved B14 to "built". Recorded the BCL client 403 hang as an open item raised with the owner, and how B14 interacts with the C23 app item.

Files touched:

- `raw/sources/2026-11-21-bora-b14-withdrawal-refusal-messages-implementation.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The next session sees that B7, A2, A3, A6 and B14 are built and uncommitted, how withdrawal failures are reported, and which BCL client issue awaits the owner's decision.

Follow-ups:

- The owner decides whether to fix the BCL client 403 hang.
- The owner commits these fixes with the other uncommitted backend work.
- Ship C23 (app) with or after B14.
- Next backlog item only after the owner's go-ahead.

## [2026-11-21] ingest | Bora A6 Withdrawal Date Format Built

What changed:

- Preserved the evidence for A6, built in the backend working tree and uncommitted. The withdrawal `TransactionDate` is now sent to BCL, and stored on the withdrawal record, as `DD MMM YYYY` (English month), the format deposits already use.
- Recorded the verification: full suite, build, a revert check that fails six tests, and one independent review. The review found no reader of the stored date and no other BCL withdrawal path.
- Moved A6 to "built". Resolved the stale "not yet implemented" notes on the backlog record and the backend page. Added to the B10 design note that withdrawal lists must sort on `createdAt` or `submittedAt`, never on the date text.

Files touched:

- `raw/sources/2026-11-21-bora-a6-withdrawal-date-implementation.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The next session sees that B7, A2, A3 and A6 are built and uncommitted, and that the withdrawal date matches BCL's format.

Follow-ups:

- The owner commits these fixes with the other uncommitted backend work.
- Next backlog item only after the owner's go-ahead.

## [2026-11-21] ingest | Bora A2 And A3 Deposit Alerts Built

What changed:

- Preserved the evidence for A2 and A3, built in the backend working tree and uncommitted.
  - Bora's only deposit alert is now the existing `DEPOSIT_PENDING` type, worded "Payment received, awaiting confirmation". It is sent alongside the BCL post only when the caller wins the deposit's claim.
  - "Deposit completed" is no longer sent, and `DEPOSIT_SUCCESSFUL` is deprecated in the schema.
  - `transferCash`'s dead after-BCL alert option is removed.
- Recorded the verification: full suite, build, a rendered-email check, seven mutation checks on the alert's timing and count, and a three-lens review. The review's one confirmed test gap was covered.
- Moved A2 and A3 to "built" on the backlog record and the backend page. Added a possible frontend handoff line for the owner to decide on.

Files touched:

- `raw/sources/2026-11-21-bora-a2-a3-deposit-alerts-implementation.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The next session sees that B7, A2 and A3 are built, how the deposit alert now behaves, and how it was verified.

Follow-ups:

- The owner may change the alert's wording.
- The owner commits B7, A2 and A3 with the other uncommitted backend work.
- Next backlog item only after the owner's go-ahead.

## [2026-11-21] ingest | Bora B7 Deposit Double-Post Guard Built

What changed:

- Preserved the evidence for B7, the first item of the approved Bora backlog. It was built in the backend working tree and is uncommitted.
  - Only a deposit with no `bclSync.status` may be claimed or take a non-success write.
  - Finalize requires the caller's own claim.
  - The auto top-up failure path leaves claimed deposits and their contributions alone.
  - One shared deposit read replaces four identical queries.
- Recorded the verification: the full suite, the build, seven mutation checks, a sift-backed race spec that fails on the pre-change code, and a three-lens review in which a skeptic checked each finding.
- Added the deposit claim rule to the backend's durable conventions. Moved B7 from "approved" to "built". Widened the B10 reconciliation view to cover any deposit left with `bclSync.status IN_PROGRESS`.
- Corrected the stale "unconfigured Paystack live webhook" in the backend index entry, and removed "Docker smoke checks" from the backend verification expectations, following the owner's 2026-11-21 no-Docker decision.

Files touched:

- `raw/sources/2026-11-21-bora-b7-deposit-double-post-guard-implementation.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The next session sees that B7 is built, what rule it enforces, and how it was verified. The backlog continues from the next item.

Follow-ups:

- The owner reviews and commits B7 together with the other uncommitted backend work.
- Next backlog items, one at a time, after the owner's go-ahead.

## [2026-11-21] ingest | Bora Deposit And Withdrawal Flow Decisions And Fix Backlog

What changed:

- Preserved the owner's 2026-11-19 to 2026-11-21 Bora decisions:
  - go-live audit fixes (one shared signup code, linking only after the emailed code, GraphQL operation limits, Oye and WebSocket caps, cooldown buckets), all uncommitted;
  - the deposit and withdrawal flow sent to BCL: the customer bears the Paystack fee, Bora's "payment received, awaiting confirmation" alert, BCL's confirmation alerts, payout fields waiting on BCL;
  - the owner's answers to a double-checked open-issue list.
- Recorded the approved fix backlog, the next frontend-handoff items, findings never to re-raise, and the Paystack live webhook now configured.
- Marked as superseded the subaccount-as-fee-bearer decision, the withdrawal `YYYY-MM-DD` date, and the separate-signup-codes rationale.
- Added three working preferences: plain explanations, never re-raise decided findings, and partner documents covering only what was asked.

Files touched:

- `raw/sources/2026-11-21-bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/projects/bora-capital-mobile-app.md`
- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- The next session can resume the Bora backlog from one record: what is approved, what waits on BCL, what goes in the frontend handoff, and what must not be raised again.

Follow-ups:

- Build the approved backlog one item at a time, starting with the double-post guard.
- Get the owner's deposit result wording.
- Write the dated frontend handoff.
- Commit the uncommitted audit fixes.
- Wait for BCL to enable production deposits and withdrawals and to add the payout fields.

## [2026-11-19] ingest | Bora Accepted Risks, Deposit Path, And API Domain

What changed:

- Preserved the owner's 2026-11-19 Bora backend statements: the signup cap stays at 200 per IP per hour (raised from 20 in `8da3912`, 2026-10-30); four accepted risks never to re-flag in audits; `depositCash` removed from schema, resolver and shield (uncommitted, not deployed), leaving Paystack as the only deposit path; production App Platform host, `boracapital.com` not Bora's, `api.boradvisors.com` as the recommended API domain with a new app build for the pinned certificate; and the open item that the Paystack live webhook is not configured.
- Marked the 20-per-hour signup cap and the "legacy direct-deposit mutation remains" note as superseded, and resolved the open `depositCash` concern pending deploy.

Files touched:

- `raw/sources/2026-11-19-bora-accepted-risks-deposit-path-and-api-domain.md`
- `wiki/sources/bora-accepted-risks-deposit-path-and-api-domain.md`
- `wiki/sources/bora-client-ip-app-platform.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/projects/bora-capital-mobile-app.md`
- `index.md`
- `log.md`

Key result:

- Audits have one place listing the accepted Bora risks and the current signup cap; the cap, commit, CORS origins and uncommitted `depositCash` removal were checked in the local checkout.

Follow-ups:

- Configure the Paystack live webhook URL; commit and deploy the `depositCash` removal; move the app to `api.boradvisors.com` with its next build.

## [2026-11-13] ingest | LivelyCura Customer Mobile iOS 27 Cart, Glass And Scene Startup

What changed:

- Preserved the owner's decisions on the iOS 27 cart tab, the Reduce Transparency glass fallback and the UIScene life cycle adoption, all committed on `feature/ui-updates`.
- Marked the earlier iOS 27 "prominent" cart role as superseded.

Files touched:

- `raw/sources/2026-11-13-livelycura-customer-mobile-ios27-cart-glass-scenes.md`
- `wiki/sources/livelycura-customer-mobile-ios27-cart-glass-scenes.md`
- `wiki/sources/livelycura-customer-mobile-glass-home-direction.md`
- `wiki/projects/livelycura-customer-mobile.md`
- `index.md`
- `log.md`

Key result:

- Xcode 27 builds of the customer app launch on iOS 27, and the cart follows each iOS version's tab bar.

## [2026-11-13] ingest | LivelyCura Customer Portal Cancel Reason And Redesign Commit

What changed:

- Preserved the owner's decision to add an optional shopper cancel reason (web, mobile app and backend), the header-doubling fix, and the commit of the portal redesign.
- Replaced the stale "uncommitted" and "no shopper cancel note" statements.

Files touched:

- `raw/sources/2026-11-13-livelycura-customer-portal-cancel-reason-and-commit.md`
- `wiki/sources/livelycura-customer-portal-redesign-direction.md`
- `wiki/projects/livelycura-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- The portal redesign is committed on `feature/portal-ui` (`fe03c61`); the backend cancel change on `feature/hrm` must go live first.

## [2026-11-12] ingest | No Project Copies Direction

What changed:

- Preserved the owner's direction that agents never make a copy of a project folder (git worktree) to do work, after a second unexpected copy.
- Added the rule to the Personal Operating Manual's change-work preferences.

Files touched:

- `raw/sources/2026-11-12-no-project-copies-direction.md`
- `wiki/sources/no-project-copies-direction.md`
- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Branch work stays in the existing folder; blockers are raised plainly with in-place choices.

## [2026-11-12] update | Bora Live NIA Matches A JPEG Selfie

What changed:

- Preserved the user's live run with `--format jpg`: their own selfie as a 129 KB JPEG with `dataType` `JPG` returned HTTP 200, code `00`, "Verified Successfully". Closed the JPEG open question, and recorded that earlier `.jpg` runs were converted to PNG by the script.

Files touched:

- `raw/sources/2026-11-12-bora-nia-live-jpeg-match.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- NIA accepts JPEG selfies with `dataType` `JPG`; the backend change and the 2026-11-12 handoff are confirmed.

## [2026-11-12] update | Bora KYC Selfie Can Be A JPEG

What changed:

- Preserved the user's request to accept JPEG selfies as well as PNG: the backend reads the format from the bytes and sends NIA `dataType` `PNG` or `JPG`. Recorded that NIA's document shows only PNG, so a live JPEG check through `scripts/nia_staging/testNiaSelfie.ts --format jpg` comes before release, and the new `docs/frontend-handoff-2026-11-12.md`.

Files touched:

- `raw/sources/2026-11-12-bora-kyc-jpeg-selfie.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- PNG and JPEG selfies reach NIA; whether live NIA accepts `JPG` as the `dataType` is the open check.

## [2026-11-12] ingest | LivelyCura Customer Portal Privacy And Terms Approved

What changed:

- Preserved the owner's approval of the redesigned Privacy and Terms pages and their two additions ("On this page" for Privacy, the reading marker on both).
- Recorded the Privacy Policy text review and the pending commit as open questions.

Files touched:

- `raw/sources/2026-11-12-livelycura-customer-portal-policy-pages-approved.md`
- `wiki/sources/livelycura-customer-portal-redesign-direction.md`
- `wiki/projects/livelycura-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- Every page in the customer portal redesign is built and approved; all of it is uncommitted on `feature/portal-ui`.

## [2026-11-12] ingest | LivelyCura Customer Portal Login Frame Approved

What changed:

- Preserved the owner's approval of the redesigned Login page frame and the move of sign-in messages to the forest toast.

Files touched:

- `raw/sources/2026-11-12-livelycura-customer-portal-login-approved.md`
- `wiki/sources/livelycura-customer-portal-redesign-direction.md`
- `index.md`
- `log.md`

Key result:

- Only Privacy and Terms remain in the old design.

## [2026-11-12] ingest | LivelyCura Customer Portal Get Care Approved

What changed:

- Preserved the owner's approval of the redesigned Get Care page, its two additions (phone number shown, WhatsApp wording) and the dial-directly fix.

Files touched:

- `raw/sources/2026-11-12-livelycura-customer-portal-get-care-approved.md`
- `wiki/sources/livelycura-customer-portal-redesign-direction.md`
- `index.md`
- `log.md`

Key result:

- Only the Login page frame and the Privacy and Terms pages remain in the old design.

## [2026-11-12] ingest | LivelyCura Customer Portal Account Pages Approved

What changed:

- Preserved the owner's approval of the redesigned account area (frame, Dashboard, Orders, Prescriptions, Notifications, Support, Settings), the bugs fixed on the way, and the owner's calls: no note on the shopper's cancel, no side-stripe borders.
- Updated the support rendering convention: inbox rows keep the latest-chat preview and also show the case number and status.
- Recorded backend follow-ups (refill orders, prescription edit permissions, cancel note).

Files touched:

- `raw/sources/2026-11-12-livelycura-customer-portal-account-pages-approved.md`
- `wiki/sources/livelycura-customer-portal-redesign-direction.md`
- `wiki/sources/customer-portal-support-rendering-conventions.md`
- `wiki/projects/livelycura-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- Home, Products, the product page, the checkout flow and the whole account area are approved; Get Care, the Login frame and the policy pages remain.

## [2026-11-11] ingest | LivelyCura Customer Portal Checkout Flow Approved

What changed:

- Preserved the owner's acceptance of the redesigned checkout flow and its five additions, plus the preference for spinners (not bar loaders) on busy buttons. Added the spinner convention to the project page.

Files touched:

- `raw/sources/2026-11-11-livelycura-customer-portal-checkout-flow-approved.md`
- `wiki/sources/livelycura-customer-portal-redesign-direction.md`
- `wiki/projects/livelycura-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- Home, Products, the product page and the checkout flow are built and approved; the account orders pages are next.

## [2026-11-11] ingest | LivelyCura Customer Portal Product Page Approved

What changed:

- Preserved the owner's approval of the redesigned single product page and its five additions, the lean build approach, and the dark-mode footer-corner fix. Recorded the cache-first arrival, the scroll-snap gallery and the footer-band overlap convention in the redesign Source Record.

Files touched:

- `raw/sources/2026-11-11-livelycura-customer-portal-product-page-approved.md`
- `wiki/sources/livelycura-customer-portal-redesign-direction.md`
- `index.md`
- `log.md`

Key result:

- Home, Products and the product page are approved, still uncommitted on `feature/portal-ui` at the owner's request.

## [2026-11-11] ingest | LivelyCura Customer Portal Products Page Approved

What changed:

- Preserved the owner's approval of the redesigned Products list and category pages, the four approved additions, the cost question and the "keep full run" choice, and the SSR head-tag fix that affects every page. Recorded the Products conventions (history-state search, 24 per page, view-transition naming safe under the SSR router, the whole-document crawler render) on the project page and in the redesign Source Record.

Files touched:

- `raw/sources/2026-11-11-livelycura-customer-portal-products-page-approved.md`
- `wiki/sources/livelycura-customer-portal-redesign-direction.md`
- `wiki/projects/livelycura-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- Home and Products are built and approved, still uncommitted on `feature/portal-ui` at the owner's request. Crawlers now get head tags in `<head>` once the branch ships.

## [2026-11-10] update | LivelyCura HRM Review Screen Items Belong To Their Module

What changed:

- Preserved the user's 2026-11-10 correction during the Roles review: a "boxes that do nothing, and misleading names" decision mixed other modules' permission boxes (Products, Accounting, CRM, Leaves, Shifts) into Roles. Added the rule that an item merely shown on the current feature's screen belongs to its own module, and that briefs are filtered before presenting, to the feature-by-feature Source Record and the operating manual.

Files touched:

- `raw/sources/2026-11-10-livelycura-hrm-review-screen-items-belong-to-their-module.md`
- `wiki/sources/livelycura-hrm-feature-by-feature-review.md`
- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- The feature-by-feature scope rule now covers items that appear on the current screen but belong to other modules.

## [2026-11-10] update | LivelyCura Customer Portal Home Scroll Motion Approved

What changed:

- Preserved the owner's approval ("Looks right") of the customer portal Home's scroll layer after scrolling the built page, with no changes asked, including the hero plus's turn that briefly reads as an "×". Marked it approved in the redesign Source Record (core claim and open question) and in the project page's motion convention.

Files touched:

- `raw/sources/2026-11-10-livelycura-customer-portal-home-scroll-motion-approved.md`
- `wiki/sources/livelycura-customer-portal-redesign-direction.md`
- `wiki/projects/livelycura-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- Home's per-section scroll moments are approved; the work is still uncommitted on `feature/portal-ui`, and whether later pages get their own scroll moments stays open.

## [2026-11-10] update | Bora Live NIA Match And Non-Match

What changed:

- Preserved the user's two live NIA runs through `scripts/nia_staging/testNiaSelfie.ts`: a photo of someone else returned HTTP 200, code `01`, "Not Matched Found", `verified` "FALSE" (backend 400 "Your selfie did not match…"); their own selfie returned HTTP 200, code `00`, "Verified Successfully", `verified` "TRUE" (on to BCL). `success` is true for both. Code `11` was not reproduced.

Files touched:

- `raw/sources/2026-11-10-bora-nia-live-selfie-results.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The live NIA contract matches the backend's reading: only `code` and `verified` decide, and the customer gets verified or not verified.

## [2026-11-09] update | Bora NIA Unrecognised Answers Return 400

What changed:

- Preserved the user's decision that an NIA answer the backend does not recognise is a 400 "NIA could not verify this Ghana Card and selfie", not a 502, after staging got code `11` with `code`, `success` and `msg` beside `data`; recorded the code-11 open question and the `scripts/nia_staging` test script.

Files touched:

- `raw/sources/2026-11-09-bora-nia-unrecognised-answer-400.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Only an NIA outage or a reply with no code is a 502; every other non-match is a 400 and never reaches BCL.

## [2026-11-09] ingest | LivelyCura Customer Portal Home Scroll Motion

What changed:

- Preserved the owner's 2026-11-09 follow-up on the customer portal redesign: after reviewing the rebuilt Home they asked to keep its animations and add scroll animations before moving to the next page. Recorded what was built (uncommitted on `feature/portal-ui`, owner review pending): one CSS scroll-scrubbed moment fitted to each Home section, with the Shop tiles' rolling forest doors as the signature, behind an `@supports` test and a reduced-motion gate so Firefox, reduced motion and print show the finished page.
- Extended the redesign Source Record with the new raw file, the refined motion claim, the mechanics, a load-time lesson (a scrubbed reveal freezes part-way at the bottom edge on load, so ranges must keep common window heights from loading cut text), a tension note reconciling it with "not scroll-reveal on every section", and an open question about later pages.
- Updated the project page's motion convention and rationale.

Files touched:

- `raw/sources/2026-11-09-livelycura-customer-portal-home-scroll-motion.md`
- `wiki/sources/livelycura-customer-portal-redesign-direction.md`
- `wiki/projects/livelycura-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- Future portal pages treat scroll motion as part of Green Room: one fitted moment per section, never a repeated fade-up, CSS only, gated, and text never moving on its own.

Follow-ups:

- The owner reviews Home's scroll layer; Safari 26, Firefox and real Android phones were not run at recording.

## [2026-11-09] ingest | Bora Fund NAV History From BCL

What changed:

- Preserved the user's 2026-11-09 decision, after Bora told the client presentation that BCL keeps each fund's NAV history and updates it daily: customer fund NAV history loads from BCL's `CIPortfolioPrices` (through `fetchBclData`, cached 30 minutes with a 7-day last-known fallback, `[]` with a warning when BCL fails and nothing is cached), and the stored `navHistory` is removed from the facts, types, model, validation, seeds and production fund scripts and unset on deploy by `REMOVE_FUND_NAV_HISTORY_V1`. The customer GraphQL contract is unchanged; the admin portal must ship with the backend release.
- Marked the superseded claims rather than deleting them: local facts owning NAV history, the seed's `navHistory` as the 1 Year Price Trend shown to customers, and the 2026-10-27 no-silent-shrink rule, now noted as lapsed with the field. Added Contradictions Or Tensions notes with sources on each side and a confidence split (high for code, medium for BCL data depth), plus an open question on how far back BCL's history goes.
- Left the mobile app page alone: it does not describe the fund chart's data source, and the app needs no change.

Files touched:

- `raw/sources/2026-11-09-bora-fund-nav-history-from-bcl.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Future Bora fund work treats BCL as the only customer NAV-history source and does not reintroduce a stored series; `sinceInceptionJourney` and `factSheetNav` stay local.

Follow-ups:

- Verify BCL's history depth with a live `CIPortfolioPrices` call; the user runs credentialed calls.
- The backend change was uncommitted at recording; `docs/frontend-handoff-2026-11-09.md` goes to the admin-portal developer.

## [2026-11-09] ingest | LivelyCura Customer Portal Redesign Direction

What changed:

- Preserved the owner's 2026-11-09 decisions for the customer web portal: a page-by-page restyle, Home first, on `feature/portal-ui` (cut from `develop` at `72b656b`), merged only when the owner says so; the same colours as the customer app but a web style of its own; the "Green Room" direction picked from three probes; a few signature motion moments with CSS and View Transitions instead of scroll-reveal everywhere; Unsplash stock checked for foreign signage until real photos; and the approved Home plan with its additions, bundled fixes and the create-the-router-once prerequisite.
- Added the redesign, motion and imagery conventions, the rationale, the router constraint, an open question on real photos, and a tension note to the project page. The older "extend the existing theme" convention stays, marked with the redesign as its exception.
- Left the software development manual alone: its LivelyCura section holds family-wide rules and already links the project page, and this direction is portal-specific.

Files touched:

- `raw/sources/2026-11-09-livelycura-customer-portal-redesign-direction.md`
- `wiki/sources/livelycura-customer-portal-redesign-direction.md`
- `wiki/projects/livelycura-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- Future customer-portal UI work on `feature/portal-ui` follows Green Room and its motion rules and does not copy the mobile app's look.

Follow-ups:

- Replace the Unsplash stock with real photos, ideally from Kumasi, when they exist.

## [2026-11-08] ingest | LivelyCura Customer Mobile Dark Mode And Drawn Tab Bar

What changed:

- Preserved the user's request that Android and pre-iOS 26 devices keep the same tab bar design as iOS 26, drawn on solid surfaces like Telegram, and the built dark mode (iOS-style, following the phone by default, with a Light/Dark/System choice).
- Removed the open question about how dark mode is chosen, now settled, and the superseded "light first" convention. Visual approval is pending.

Files touched:

- `raw/sources/2026-11-08-livelycura-customer-mobile-dark-mode-and-drawn-tab-bar.md`
- `wiki/sources/livelycura-customer-mobile-glass-home-direction.md`
- `wiki/projects/livelycura-customer-mobile.md`
- `log.md`

Key result:

- Future customer-mobile work keeps one tab bar design on every platform and builds every screen for both light and dark mode.

## [2026-11-08] ingest | LivelyCura Customer Mobile Cart Button Cover

What changed:

- Preserved the user's approved cart design: the tab bar's separate round button with a full count badge, which grows a full-screen cart cover out of itself (tab bar included) and shrinks it back on close, like Telegram's iOS 26 search. The floating cart bubble is gone.
- Recorded the correction that the first version, a normal Cart tab, was not what the user meant.
- Updated the glass Home Source Record, the project page's conventions and the index line.

Files touched:

- `raw/sources/2026-11-08-livelycura-customer-mobile-cart-button-cover.md`
- `wiki/sources/livelycura-customer-mobile-glass-home-direction.md`
- `wiki/projects/livelycura-customer-mobile.md`
- `index.md`
- `log.md`

Key result:

- Future customer-mobile work keeps the cart as a cover opened from the tab bar's round button, not a tab or a floating bubble.

## [2026-11-08] update | LivelyCura Customer Mobile Profile Title

What changed:

- Preserved the user's instruction that Profile also gets a title centred on its back-button row. This replaces the earlier note that Profile has none.

Files touched:

- `raw/sources/2026-11-08-livelycura-customer-mobile-profile-title.md`
- `wiki/sources/livelycura-customer-mobile-glass-home-direction.md`
- `wiki/projects/livelycura-customer-mobile.md`
- `log.md`

Key result:

- Pushed customer-mobile screens with a back button carry their title centred on that row, Profile included.

## [2026-11-08] ingest | LivelyCura Customer Mobile Pushed-Screen Headers

What changed:

- Preserved the user's correction that customer-mobile pushed screens never put a title under the back button. A title, if any, sits centred on the same row as the glass back button, and Profile has none.
- Preserved the correction that inspo images are style references, not templates: Sign out and Delete Account get their own group, and settings tiles are brand green.
- Added both to the glass Home Source Record and the project page's conventions, and updated the index line.

Files touched:

- `raw/sources/2026-11-08-livelycura-customer-mobile-pushed-screen-headers.md`
- `wiki/sources/livelycura-customer-mobile-glass-home-direction.md`
- `wiki/projects/livelycura-customer-mobile.md`
- `index.md`
- `log.md`

Key result:

- Future customer-mobile screens use the shared back-and-title row instead of stacking titles under the back button.

## [2026-11-07] ingest | LivelyCura Customer Mobile Native Glass Approved

What changed:

- Preserved the user's approved customer-mobile design. The tab bar is the platform's native one (Liquid Glass with the sliding selection on iOS 26, Material on Android), header controls use clear glass, and the Home top row floats with no bar behind it. Tab screens run edge to edge, and the hero green runs from `primary`, fading from the search bar to the banner.
- Rewrote the glass Home Source Record to the approved state, which drops the superseded custom tab bar and strip-colouring details. Updated the project page's visual-direction convention.

Files touched:

- `raw/sources/2026-11-07-livelycura-customer-mobile-native-glass-approved.md`
- `wiki/sources/livelycura-customer-mobile-glass-home-direction.md`
- `wiki/projects/livelycura-customer-mobile.md`
- `index.md`
- `log.md`

Key result:

- Future customer-mobile work keeps the native tab bar and the approved Home top instead of rebuilding them.

Follow-ups:

- Record how dark mode is chosen once the user decides.

## [2026-11-07] ingest | LivelyCura Customer Mobile Hero Fade Clarification

What changed:

- Preserved the user's clarification that the Home hero green fades softly into the page behind the banner, not ending with a hard edge above it. That reverses the agent's reading recorded in the previous entry.
- Updated the glass Home Source Record's sources and Core Claims, and its index line.

Files touched:

- `raw/sources/2026-11-07-livelycura-customer-mobile-hero-fade-clarification.md`
- `wiki/sources/livelycura-customer-mobile-glass-home-direction.md`
- `index.md`
- `log.md`

Key result:

- The Source Record describes the shipped hero: solid green behind the controls, fading behind the banner.

Follow-ups:

- None.

## [2026-11-07] ingest | LivelyCura Customer Mobile Home Header Correction

What changed:

- Preserved the user's correction that the Home header must follow the inspo: green ends below the search bar, location picker left, Favourites and Profile right, no greeting, banner on the page as a solid green card.
- Updated the glass Home Source Record's sources and Core Claims (the banner is no longer glass).

Files touched:

- `raw/sources/2026-11-07-livelycura-customer-mobile-home-header-correction.md`
- `wiki/sources/livelycura-customer-mobile-glass-home-direction.md`
- `log.md`

Key result:

- The Source Record now matches the shipped Home layout.

Follow-ups:

- None.

## [2026-11-07] ingest | LivelyCura Customer Mobile Glass Home Direction

What changed:

- Preserved the user's design decisions for the customer app: iOS Liquid Glass on the controls layer only with solid content cards, no blur on Android, light mode first then dark, and the support card holding the Home banner slot until marketing banners exist.
- Updated the project page's Stack (Expo SDK 57), Durable Conventions, Evidence and Open Questions.

Files touched:

- `raw/sources/2026-11-07-livelycura-customer-mobile-glass-home-direction.md`
- `wiki/sources/livelycura-customer-mobile-glass-home-direction.md`
- `wiki/projects/livelycura-customer-mobile.md`
- `index.md`
- `log.md`

Key result:

- Future customer-mobile work reads the glass direction from the vault and the repo `PRODUCT.md`, which no longer lists glassmorphism as an anti-reference.

Follow-ups:

- Record how dark mode is chosen once the user decides.

## [2026-11-06] update | Bora Refused KYC Form Saved In One Transaction

What changed:

- Preserved the user's same-day decision to move the refused-form save into one `withTransaction` with the claim release, which removed the best-effort exception to the 2026-10-16 `withTransaction` rule recorded in the previous entry.
- Updated the KYC Source Record's Core Claims and Contradictions, and the backend project page's KYC and Evidence bullets.

Files touched:

- `raw/sources/2026-11-06-bora-refused-form-one-transaction.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- A refused KYC form and its claim release now commit or roll back together; if either fails, the claim stays `SUBMITTED` for reconciliation.

## [2026-11-06] ingest | Record Bora KYC NIA Gate, ID Image, And Refused Forms

What changed:

- Preserved the user's 2026-11-06 Bora backend decisions after a production `413 PayloadTooLargeError` on a KYC submission: the NIA selfie check gates the BCL post and returns any NIA error to the customer; the Express JSON body limit stays at 5 MB for security (shrink payloads, never raise it); the app sends the ID front image once as `imgIDFrontString` (`imgIDString` removed from both KYC inputs, sent to BCL by `formatPayload`); refused KYC forms are saved while the claim is held so `updateKyc` serves refused `PENDING` users as well as `REJECTED` ones.
- Recorded the user's statement that the customer app ships only through TestFlight as of 2026-11-06, which allowed the breaking input change without a deprecation phase.
- Extended the existing KYC Source Record instead of creating a near-duplicate; added KYC, Constraints, and Evidence bullets on the backend project page and a distribution note on the mobile app page.
- Flagged the best-effort refused-form save as a narrow exception to the 2026-10-16 `withTransaction` rule, and the 413 cause as likely rather than confirmed.

Files touched:

- `raw/sources/2026-11-06-bora-kyc-id-image-and-refused-form.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/projects/bora-capital-mobile-app.md`
- `index.md`
- `log.md`

Key result:

- KYC submissions stop at NIA before BCL, refused forms survive for correction, and 413s are fixed by smaller payloads, not a larger body limit.

Follow-ups:

- Re-check the TestFlight-only status before the next breaking GraphQL input change.
- The backend change was uncommitted at recording, with no live NIA or BCL call.

## [2026-11-05] ingest | Record LivelyCura SERLP Mobile Portal Parity

What changed:

- Preserved the user's 2026-11-05 rule from the HRM Employees work: serlp-mobile is the mobile version of the ERP, so anything the SERLP portal (`livelycura-pharmacy-portal`) does, serlp-mobile must also do, adapted to mobile. Agents never offer "portal-only" or ask how much of a feature belongs on serlp-mobile; gaps are parity work.
- Added a Source Record, a Durable Conventions bullet on the serlp-mobile and pharmacy portal project pages, and a LivelyCura Family bullet in the development manual.
- Updated the development manual's index source count to match its frontmatter (62).

Files touched:

- `raw/sources/2026-11-05-livelycura-serlp-mobile-portal-parity.md`
- `wiki/sources/livelycura-serlp-mobile-portal-parity.md`
- `wiki/projects/serlp-mobile.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Portal features are in scope for serlp-mobile by default; how much belongs on mobile is not offered as a choice.

Follow-ups:

- None.

## [2026-11-02] ingest | Record LivelyCura Refetch Queries After Mutation

What changed:

- Preserved the user's 2026-11-02 rule from the HRM Employees review: LivelyCura client apps (SERLP portal, serlp-mobile, Loop) refresh screen data after a mutation with Apollo `refetchQueries` project-wide; the brief old value after Save (about 2–3 seconds on the Employees page) is accepted; don't propose `awaitRefetchQueries`, extra returned fields for cache writes, or `cache.modify` to change it.
- Added a Source Record with a repository usage check, a Durable Conventions bullet on the portal, serlp-mobile and Loop project pages, and a LivelyCura Family bullet in the development manual.
- Corrected the development manual's index source count to match its frontmatter (61).

Files touched:

- `raw/sources/2026-11-02-livelycura-refetch-queries-after-mutation.md`
- `wiki/sources/livelycura-refetch-queries-after-mutation.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/serlp-mobile.md`
- `wiki/projects/livelycura-loop-app.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Post-mutation refresh stays on `refetchQueries`; the save delay is not offered as a fix.

Follow-ups:

- None.

## [2026-11-01] ingest | Record LivelyCura HRM Feature-By-Feature Review Scope

What changed:

- Preserved the user's 2026-11-01 correction from the HRM Employees review: report and decide only the current feature's items, keep finished features closed even for findings the current change caused, park later-feature items silently until that feature is reached, and don't call a message vague when it already tells the user what happened. Earlier consistent statements (Payroll 2026-10-19, Admin Portal 2026-10-25) are kept as context.
- Added a Source Record, one bullet under the Personal Operating Manual's Change And Remediation Work, and a Durable Conventions bullet on the portal, serlp-mobile and Loop project pages.

Files touched:

- `raw/sources/2026-11-01-livelycura-hrm-feature-by-feature-review.md`
- `wiki/sources/livelycura-hrm-feature-by-feature-review.md`
- `wiki/syntheses/personal-operating-manual.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/serlp-mobile.md`
- `wiki/projects/livelycura-loop-app.md`
- `index.md`
- `log.md`

Key result:

- HRM review reports stay inside the current feature; closed and later features are not raised.

Follow-ups:

- None.

## [2026-10-31] ingest | C.E.Q.A React Hook Form Migration

What changed:

- Recorded the user's decision to move Call Center Web App and Keks Admin Portal from Formik to React Hook Form with the Yup resolver, and the correction to keep the existing form structure ("follow how I do things already").
- Replaced the Formik form rules in the development manual with the React Hook Form convention, keeping the structural rules (private schema, named form hook, screen-owned submission, no form controllers) and noting that unmigrated repositories stay on Formik.
- Updated both project pages: stack, form conventions, verification expectations, evidence, and the production Keks CORS ports.

Files touched:

- `raw/sources/2026-10-31-ceqa-react-hook-form-migration.md`
- `wiki/sources/ceqa-react-hook-form-migration.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/projects/call-center-web-app.md`
- `wiki/projects/keks-admin-portal.md`
- `index.md`

Key result:

- React Hook Form is the current form convention; verified pitfalls (stale `isValid` after `reset()`, `setValue` without validation, schema-inferred form types) are recorded with the fixes used.

Follow-ups:

- Decide whether and in what order the remaining Formik repositories migrate.

## [2026-10-29] correction | Bora Production Scripts Follow paystack_production

What changed:

- Recorded the user's correction that production scripts must follow the `scripts/paystack_production` pattern: `PROD_` env values and pasted production data in `constants`, never the local runtime, which is staging, and never fetching what the constants hold.
- Replaced the production seed and admin bootstrap description on the project page.

Files touched:

- `raw/sources/2026-10-29-bora-production-scripts-follow-paystack-production.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The project page names the production-script pattern and the two corrected scripts.

## [2026-10-28] update | Bora Production Admin Bootstrap And Fund Seed

What changed:

- Recorded the production fund seed for `BBF1100`, from the printed sheet and created hidden, and the bootstrap path that invites a missing first administrator.

Files touched:

- `raw/sources/2026-10-28-bora-production-admin-and-fund-seed.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- The project page says how production gets its first administrator and its funds.

## [2026-10-28] decision | Bora Journey Since Inception Cannot Be Cleared

What changed:

- Recorded the user's decision that `updateFund` refuses an explicit `null` or `[]` for `sinceInceptionJourney` once a fund has a journey.

Files touched:

- `raw/sources/2026-10-28-bora-journey-cannot-be-cleared.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- The Bora fund convention states how a stored journey is protected from clearing.

## [2026-10-28] correction | Bora New Handoff Per Update And Admin Portal Ownership

What changed:

- Recorded the user's repeated correction that each new backend update gets a new dated handoff, and that the sent 2026-10-24 handoff was restored and the journey change moved to 2026-10-28.
- Recorded that the admin portal is the frontend developer's work, its data is unverified, and Bora's PDFs are the only fund data source.

Files touched:

- `raw/sources/2026-10-28-bora-new-handoff-per-update-and-portal-ownership.md`
- `wiki/sources/bora-frontend-handoff-frozen.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Handoff and data-source rules now name the per-update file and the portal's ownership.

## [2026-10-28] correction | Bora Fund Chart Series Are The Printed Points

What changed:

- Recorded the user's correction that each chart series holds the values printed on that chart. `navHistory` holds the trend's NAV prices. The new `sinceInceptionJourney` holds the journey's GH¢ amounts.
- Recorded that the earlier seed data came from the portal's chart-line-reconstructed CSVs.

Files touched:

- `raw/sources/2026-10-28-bora-fund-charts-are-printed-points.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The fund convention names both series, their units, and their source.

## [2026-10-27] correction | Bora Funds Keep Two NAV Series

What changed:

- Recorded the user's correction that the 1 Year Price Trend (customers) and the Journey since inception (admin) are separate. `navHistory` is now the year only, and a new admin-only `sinceInceptionNavHistory` holds the journey. The seed writes both inline, with no CSV.

Files touched:

- `raw/sources/2026-10-27-bora-two-nav-series.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- The fund convention names both series and who sees each.

## [2026-10-27] correction | Bora Seed Restored And NAV History Is The 1 Year Price Trend

What changed:

- Recorded that `navHistory` is the sheet's 1 Year Price Trend.
- Recorded that the 30 Sep seed is the user's original file restored and updated in place, keeping its original wording.

Files touched:

- `raw/sources/2026-10-27-bora-seed-restored-with-price-trend.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- The seed convention names the price trend and the update-in-place rule.

## [2026-10-27] correction | Bora Fund Seed Keeps The Full NAV History

What changed:

- Recorded the user's correction that the 30 Sep seed must keep each fund's full daily NAV series. Its single printed point had wiped the dev history.
- The seed rule now includes the portal's 30 Sep NAV CSVs and forbids shrinking `navHistory` without confirmation.

Files touched:

- `raw/sources/2026-10-27-bora-seed-keeps-full-nav-history.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The seed convention no longer says single printed point.

## [2026-10-26] decision | Bora Fund Facts In One Stored Format

What changed:

- Preserved the user's decisions and the audit behind them. Fund facts are now stored in one format: known sheet wording is normalized and unknown wording rejected. A benchmark figure is required on every performance row. NAV series are allowed with range checks. The seed uses the 30 Sep 2026 sheets with the printed text verbatim.
- Recorded that the sheets' '1H' is calendar H1, not trailing 6M, and the open Bora sheet questions.

Files touched:

- `raw/sources/2026-10-26-bora-fund-fact-formats-and-sep-seed.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The fund-administration record carries the stored-format rules and the seed's 30 Sep basis.

## [2026-10-26] decision | Empty Bora Exit-Fee List Means Nil

What changed:

- Recorded that the dev fund values are the 30 Sep sheets, republished through the portal on 2026-10-23, not seed errors.
- Recorded that the portal saves a "Nil" redemption fee as an empty list, and the user's decision that an empty list shows "No exit fee".
- Added an open question about the Balanced 30 Sep sheet's NAV label.

Files touched:

- `raw/sources/2026-10-26-bora-empty-exit-fees-mean-nil.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- The customer exit-fee contract defines what an empty list means.

## [2026-10-26] decision | Show Bora Customers Holding Period And Exit Fees

What changed:

- Preserved the user's requirement that customers see each fund's recommended holding period and redemption (exit) fee tiers before investing. Both were already stored; `CISFundDetails` now exposes them.
- Recorded that `totalAum` is the fact sheet's "Fund Size".

Files touched:

- `raw/sources/2026-10-26-bora-customer-holding-period-exit-fees.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The customer fund contract carries the two disclosures customers need before investing.

## [2026-10-26] correction | Bora Handoffs Carry Only Frontend Items

What changed:

- Recorded the user's correction that a frontend handoff is written for the frontend developer: backend open questions, deferred backend decisions, backend-owned issues, and questions for the user go to the user in chat, never into the handoff.
- Recorded that the staging 502 was the 2026-10-23 `SPACES_ENDPOINT` fix (missing `https://`), and that earlier session transcripts are searched before a status claim is repeated.

Files touched:

- `raw/sources/2026-10-26-bora-handoff-audience-frontend-only.md`
- `wiki/sources/bora-frontend-handoff-frozen.md`
- `wiki/sources/bora-fund-fact-sheet-pdfs.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The handoff convention states its audience and what stays out of it.

## [2026-10-26] correction | Remove Stale Bora Staging Storage Claim

What changed:

- Recorded the user's correction that staging storage was already fixed. The "staging banner uploads return 502" claim came from Kusantec's 23 Oct handoff and was stale; it was removed from the fact-sheet Source Record and the backend page.
- Added the rule that status claims from third-party documents are confirmed with the user before they go into a handoff.

Files touched:

- `raw/sources/2026-10-26-bora-staging-storage-already-fixed.md`
- `wiki/sources/bora-fund-fact-sheet-pdfs.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- No vault page says staging storage is broken.

## [2026-10-25] ingest | Record LivelyCura HRM Employee Record Design

What changed:

- Preserved the user's 2026-10-25 employee-record redesign request, the "ERP is general-purpose" correction and their four plan answers.
- Added a Source Record and a backend Durable Conventions bullet.

Files touched:

- `raw/sources/2026-10-25-livelycura-hrm-employee-record-design.md`
- `wiki/sources/livelycura-hrm-employee-record-design.md`
- `wiki/projects/livelycura-backend.md`
- `index.md`
- `log.md`

Key result:

- Employee work starts from industry-neutral built-in fields plus organization-defined questions.

## [2026-10-25] ingest | Record LivelyCura User Account Versus Employee Rule

What changed:

- Preserved the user's 2026-10-25 rule that the shared login account and an organization's employee record stay separate, with no syncing of HR edits.
- Added a Source Record, a backend Durable Conventions bullet and a Loop App note.

Files touched:

- `raw/sources/2026-10-25-livelycura-user-account-vs-employee.md`
- `wiki/sources/livelycura-user-account-vs-employee.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-loop-app.md`
- `index.md`
- `log.md`

Key result:

- Employee fixes and account fixes stay separate; Loop shows employee details.

## [2026-10-25] ingest | Record Think-Like-A-User Direction

What changed:

- Preserved the user's 2026-10-25 direction to judge fixes by real user behaviour, skip guards against unlikely actions, and avoid internal jargon.
- Added a Source Record and one bullet under the Personal Operating Manual's Change And Remediation Work.

Files touched:

- `raw/sources/2026-10-25-think-like-a-user-direction.md`
- `wiki/sources/think-like-a-user-direction.md`
- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Future proposals are weighed by what real users would plausibly do.

## [2026-10-25] decision | Record Bora Fund Fact-Sheet PDF Storage

What changed:

- Preserved the user's 2026-10-24 decisions on official fund fact-sheet PDFs: no versioning, extraction stays in the portal, a 3 MiB cap, a publish date guard, a new dated handoff, and the `SetFundVisibilityInput` rename.
- Added a Source Record and updated the Bora backend page (fund model, private signed URLs and reference-checked deletes, current handoff, offline codegen) and the frozen-handoff record.

Files touched:

- `raw/sources/2026-10-25-bora-fund-fact-sheet-pdfs.md`
- `wiki/sources/bora-fund-fact-sheet-pdfs.md`
- `wiki/sources/bora-frontend-handoff-frozen.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The backend page carries the fact-sheet slot model, the private-upload serving rule, and `docs/frontend-handoff-2026-10-24.md` as the current handoff.

## [2026-10-24] update | Drop the Holidays "Still to be announced" Card

What changed:

- Preserved the product owner's 2026-10-24 decision to remove the Eid "still to be announced" card: HR adds announced holidays itself, and a day HR doesn't add was not a holiday for that organization.
- Updated the holidays Source Record, the backend and Pharmacy Portal pages, and the index entry.

Files touched:

- `raw/sources/2026-10-24-livelycura-hrm-holidays-no-expected-card.md`
- `wiki/sources/livelycura-hrm-holidays-decisions.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `index.md`
- `log.md`

Key result:

- No holiday reminder card on any screen; Eid and other announced days are created with New Holiday.

## [2026-10-24] update | Record LivelyCura HRM Holidays Build-Spec Answers

What changed:

- Preserved the product owner's two answers to the Holidays build spec as conversation evidence.
- Added them to the holidays Source Record and the backend page's Holidays subsection.

Files touched:

- `raw/sources/2026-10-24-livelycura-hrm-holidays-spec-answers.md`
- `wiki/sources/livelycura-hrm-holidays-decisions.md`
- `wiki/projects/livelycura-backend.md`
- `index.md`
- `log.md`

Key result:

- Holiday open-shift pickups count only for the picked-up shift, and unmarked holiday clock-ins are allowed but flagged for the manager.

## [2026-10-23] ingest | Record LivelyCura HRM Holidays Decisions

What changed:

- Preserved the product owner's nine 2026-10-23 holiday decisions verbatim, with the research findings that prompted them, as conversation evidence.
- Added a Source Record and a "Holidays (Decided, Not Yet Built)" subsection under the backend page's Decisions And Rationale.
- Linked the Pharmacy Portal, Loop App, SERLP Mobile and Admin Portal pages to the backend rules.

Files touched:

- `raw/sources/2026-10-23-livelycura-hrm-holidays-decisions.md`
- `wiki/sources/livelycura-hrm-holidays-decisions.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/livelycura-loop-app.md`
- `wiki/projects/serlp-mobile.md`
- `wiki/projects/livelycura-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- Future HRM holiday work starts from the decided rules: everyone off by default with a per-holiday working list, one entry per year with a type, and attendance that corrects itself without overwriting clock-ins or manual corrections.

Follow-ups:

- Nothing is built yet; verify the pages against the implementation once it lands. Holiday pay waits for the Payroll feature.

## [2026-10-23] ingest | Record LivelyCura HRM Leave Balances Decisions

What changed:

- Preserved the product owner's 2026-10-22/23 leave-balance decisions, the Labour Act 2003 (Act 651) sections they rely on, and the adopted review safeguards as conversation evidence.
- Added a Source Record and a "Leave Balances (Decided, Not Yet Built)" subsection under the backend page's Decisions And Rationale.
- Linked the Pharmacy Portal, Loop App, and SERLP Mobile pages to the backend rules.

Files touched:

- `raw/sources/2026-10-23-livelycura-hrm-leave-balances-decisions.md`
- `wiki/sources/livelycura-hrm-leave-balances-decisions.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/livelycura-loop-app.md`
- `wiki/projects/serlp-mobile.md`
- `index.md`
- `log.md`

Key result:

- Future HRM leave work starts from the decided rules: hard annual balance in working days, reasoned append-only HR adjustments as the only override, full carry-over, and warn-only limits for other leave types.

Follow-ups:

- Nothing is built yet; verify the pages against the implementation once it lands. Payroll links (unpaid deductions, exit payout) wait for the Payroll feature.

## [2026-10-22] update | Record Bora Handoff Sent-Status Correction

What changed:

- Recorded the user's correction that git state does not show whether a frontend handoff was sent: ask before adding to an existing dated handoff, and start a new one if it was sent or the answer is unknown.
- Recorded that `docs/frontend-handoff-2026-10-17.md` was already sent and restored to that version, and that the push-device contract moved to `docs/frontend-handoff-2026-10-22.md`.
- Pointed the backend, mobile, and push-device pages at the 2026-10-22 handoff.

Files touched:

- `raw/sources/2026-10-22-bora-handoff-sent-status-correction.md`
- `wiki/sources/bora-frontend-handoff-frozen.md`
- `wiki/sources/bora-push-device-binding.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/projects/bora-capital-mobile-app.md`
- `index.md`
- `log.md`

Key result:

- Future Bora work asks before extending a dated handoff instead of inferring sent status from git.

## [2026-10-21] update | Record Nalo Recipient Format For Bora

What changed:

- Recorded the user's correction that Nalo rejects a number with a leading `+`, and that the adapter must remove it itself, as LivelyCura's does.
- Recorded the user's own adapter rewrite, which is not matched to LivelyCura: any failure now returns false instead of throwing, and Hubtel always sends from `BoraCapital`.

Files touched:

- `raw/sources/2026-10-21-bora-nalo-msisdn-plus.md`
- `wiki/sources/bora-notifications-marketing.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- The Bora SMS records match the current adapter: numbers are sent without the plus, and failures return false.

## [2026-10-21] update | Correct Bora Nalo SMS Record To The Simplified Build

What changed:

- Recorded the user's correction that the first Nalo build was over-engineered, given that LivelyCura had been named as the reference, and the simplified build that replaced it: a LivelyCura-shaped Nalo adapter, `SMS_PROVIDER=hubtel` as the only switch, bulk sending of identical texts, and every failure retried.
- Removed the outcome classification, batch fallback, send budget, and startup credential check claims from the Bora pages.
- Added a Change Control rule: build to a named reference implementation's scope, and propose any extra layers separately.

Files touched:

- `raw/sources/2026-10-21-bora-nalo-sms-simplification.md`
- `wiki/sources/bora-notifications-marketing.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- The Bora SMS records now match the simplified Nalo build, and the manual records how to build from a named reference.

## [2026-10-21] ingest | Record Bora Nalo SMS Provider And Hubtel Switch

What changed:

- Recorded the user's requirement that Nalo becomes Bora's SMS provider while Hubtel stays switchable, and the five approved decisions: `SMS_PROVIDER` defaulting to `nalo`, a staging/production credential check at startup, unknown-outcome-no-resend for Nalo only, Nalo pacing of 100 SMS per 30 seconds with up to 100 recipients per request, and the campaign SMS hold unchanged.
- Recorded the Nalo API facts (JSON send-message, a comma-separated recipient list with one job ID, documented status codes, no published rate limit) and the LivelyCura conventions followed.
- Replaced the stale Hubtel-only pacing and hold wording, corrected the claim that Bora's `.env.default` is untracked, and replaced the Hubtel batch open question with the Nalo live checks.

Files touched:

- `raw/sources/2026-10-21-bora-nalo-sms-provider.md`
- `wiki/sources/bora-notifications-marketing.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Bora SMS conventions now name Nalo as the default provider, Hubtel as the switchable alternative, the per-provider pacing, and the live checks still required before campaign SMS can be enabled.

## [2026-10-21] ingest | Record Altin Onboarding And Post-Sign-In Gate

What changed:

- Recorded the user's onboarding request and decisions: onboarding (KYC) is how an organization gets approved, so pending or rejected organizations open it as the root screen; members with no organization, or a paused or closed one, see a blocking notice with contact support; approved organizations reach onboarding from More → Compliance.
- Recorded the gate design (status and VIEW_KYC only, composite navigation key), the System freshness rules, the one-screen tabs layout the user chose over an Apps module or separate More rows, and the instruction to verify KYC writes and uploads offline only.
- Noted the live finding that an active organization had no profile, and the open support-contact values and token-expiry remount.

Files touched:

- `raw/sources/2026-10-21-altin-onboarding-gate.md`
- `wiki/sources/altin-onboarding-gate.md`
- `wiki/projects/altin-partner-mobile.md`
- `index.md`
- `log.md`

Key result:

- Future Altin work treats onboarding as the pre-approval root screen and keeps the gate keyed on status alone.

Follow-ups:

- Record the support contact values when the user supplies them.

## [2026-10-21] ingest | Record Bora Push Device Binding And Input-Object Convention

What changed:

- Recorded the user's bug reports and decisions for the Bora push-notification fix: per-install, session-bound push devices; unbinding on session revocation; client-bound sign-in codes; the `NEW_SIGNIN` alert replacing the welcome-back push; Expo receipt pruning and per-message retries; token redaction; `PUSH_DEVICE_REASSIGNED` audit events; and the old token purge.
- Recorded the user's correction that Bora functions take one input object typed by an interface.
- Replaced the "welcome-back push" wording in the backend conventions and the notifications Source Record, and added the new registration contract to the mobile project page.

Files touched:

- `raw/sources/2026-10-21-bora-push-device-binding.md`
- `raw/sources/2026-10-21-bora-single-input-object-convention.md`
- `wiki/sources/bora-push-device-binding.md`
- `wiki/sources/bora-single-input-object-convention.md`
- `wiki/sources/bora-notifications-marketing.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/projects/bora-capital-mobile-app.md`
- `index.md`
- `log.md`

Key result:

- Future Bora work treats push registrations as per install and session-bound, and writes functions with one input object.

## [2026-10-20] ingest | Altin Reports Fixes

What changed:

- Recorded the user-approved 2026-10-20 Altin Partner Mobile Reports fixes:
  - web date-preset day ranges;
  - one date range computed per Generate, stored in `useReportFilters`, and shared by the query, the scope line and every export, rolling forward after midnight;
  - A4 landscape for Order funnel, Payment attempts and Assignment efficiency, with Print passing the matching orientation to the print sheet;
  - a 297 × 210 mm sheet for landscape reports, a deliberate difference from the web because iOS clipped the web's 210 mm sheet and cut off Payment attempts' last columns;
  - Receivables aging, which has no date filter, always just refetching on refresh;
  - per-report loading skeletons;
  - courier print lines with the web `CourierCell` wording;
  - deletion of the unused `ComingSoon` component.
- Replaced the stale claim that the repository docs keep "the web's backend values". They now say exports print the web's values except rates, which are scaled.
- Removed backend-data observations from the wiki pages, because the user put the backend out of scope. Raw evidence is unchanged.
- Recorded the 2026-10-20 device check: presets, landscape PDFs and Print, all 14 Payment attempts columns, three skeletons, and Dispatch backlog's exports.

Files touched:

- `raw/sources/2026-10-20-altin-reports-fixes.md`
- `raw/sources/2026-10-20-altin-reports-print-orientation-refresh.md`
- `raw/sources/2026-10-20-altin-reports-landscape-sheet-device-check.md`
- `wiki/sources/altin-reports-mobile.md`
- `wiki/projects/altin-partner-mobile.md`
- `index.md`
- `log.md`

Key result:

- The existing Reports Source Record and project page reflect the 2026-10-20 state, with no duplicate pages.

Follow-ups:

- A device pass for dark mode, Android, and the remaining unchecked PDF and Print exports.

## [2026-10-19] ingest | Bora Admin Portal CI/CD Convention

What changed:

- Recorded the user's correction that web portal CI/CD copies the `livelycura-pharmacy-portal` workflows: environment-named repository variables for API URLs, environment-named repository secrets for Netlify, and self-contained staging/production build → artifact → deploy jobs. API URLs never go in workflow YAML and values are not scoped per GitHub environment.

Files touched:

- `raw/sources/2026-10-19-bora-admin-portal-ci-cd-convention.md`
- `wiki/sources/bora-admin-portal-ci-cd-convention.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- The development manual's Change Control section carries the CI/CD convention.

## [2026-10-18] ingest | Altin Reports Rate Scaling

What changed:

- Recorded the user's decision that Altin Partner Mobile report exports scale the backend's rate fractions to percentages (`fractionToPercent`, decimal shift in the Decimal string) for Assignment efficiency, Payment attempts, and Revenue & commission. The web prints them unscaled, so this is a documented deliberate difference.
- Refreshed the Reports live-check state: every report screen was checked, COD reconciliation and Receivables aging were disabled server-side, and Order funnel returns zeros. This replaces the earlier "Courier earnings only" claim.
- Flagged that the repository's "exports keep the web's backend values" wording now means scaled backend values.

Files touched:

- `raw/sources/2026-10-18-altin-reports-rate-scaling.md`
- `wiki/sources/altin-reports-mobile.md`
- `wiki/projects/altin-partner-mobile.md`
- `index.md`
- `log.md`

Key result:

- The existing Reports Source Record and project page carry the rate-scaling decision and the current verification boundary, without a duplicate record.

Follow-ups:

- Dark mode, Dispatch backlog's exports, and the COD reconciliation and Receivables aging data once those reports are re-enabled.

## [2026-10-18] ingest | Altin Reports Mobile

What changed:

- Recorded the 2026-10-18 Altin Partner Mobile Reports build and the user's decisions: Reports in the web page order with per-report permission rules, one mobile card per record (no sideways tables, no separate status tables, no Summary label), Print/PDF/CSV identical to the web exports apart from documented deliberate fixes, and Revenue & commission kept with a deprecation caveat.
- Replaced the project page's "Reports tab remains a placeholder" statements.
- Added the lesson that `pod install` fails silently without a UTF-8 locale, so native rebuilds must be confirmed.

Files touched:

- `raw/sources/2026-10-18-altin-reports-mobile.md`
- `wiki/sources/altin-reports-mobile.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- The project page reflects the built Reports tab, its screen and export rules, and the native-rebuild check. Evidence is the repository's `docs/reports.md` and `AGENTS.md` Reports section.

Follow-ups:

- A live pass of the nine unchecked reports and dark mode.
- The project Summary still describes the pre-redo Support (Raise a ticket with order links); it predates the 2026-10-09 chat-first redo.

## [2026-10-17] update | Restore Sent Bora Handoff And Add 2026-10-17 Handoff

What changed:

- Recorded that the sent 2026-10-13 frontend handoff had been extended after it was pushed. It was restored to the sent content, and the additions moved to a new 2026-10-17 handoff.
- Added the rule to check the remote push history before extending a dated handoff.

Files touched:

- `raw/sources/2026-10-17-bora-frontend-handoff-2026-10-17.md`
- `wiki/sources/bora-frontend-handoff-frozen.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Sent handoffs stay frozen, and the frontend developer receives only the delta in the 2026-10-17 handoff.

Follow-ups:

- None.

## [2026-10-17] decision | Record Bora Local-Only Scripts

What changed:

- Recorded that the bootstrap, Paystack setup, and seed scripts, plus their two specs, are gitignored and never pushed. Committed tests use a synthetic fund-facts fixture.

Files touched:

- `raw/sources/2026-10-17-bora-local-only-scripts.md`
- `wiki/sources/bora-local-only-scripts.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Committed code must not depend on local-only scripts; a fresh-checkout simulation passes CI checks.

Follow-ups:

- None.

## [2026-10-16] update | Split Bora User Updates By Transaction

What changed:

- Recorded the user's correction: `updateUserInSession` is for transactions only, with the session as a required parameter, and other user writes use a generic `updateUser`. The profile service became `updateUserProfile`.

Files touched:

- `raw/sources/2026-10-16-bora-user-update-transaction-split.md`
- `wiki/sources/bora-single-user-update-path.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- The same-day single-function record is superseded by two typed paths that share one helper.

Follow-ups:

- None.

## [2026-10-16] ingest | Record Bora Single User-Update Path

What changed:

- Recorded the user's correction that repeated operations are written once and imported. In Bora, every single-user write now goes through `updateUserInSession`.

Files touched:

- `raw/sources/2026-10-16-bora-single-user-update-path.md`
- `wiki/sources/bora-single-user-update-path.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- One user-update path with a fixed credential projection and optional transaction session; the write-once rule is in the development manual.

Follow-ups:

- None.

## [2026-10-16] update | Correct Bora KYC Storage And Cash Movement Detection

What changed:

- Recorded the restructure of the KYC saved form after the user's correction. Images now live in the `kycSubmissions` document, the supervision reference and the form commit in one transaction, approval deletes the form transactionally, and best-effort try/catch was removed.
- Recorded that cash movement balance rows are found by position rather than wording, and that single-digit days are accepted.

Files touched:

- `raw/sources/2026-10-16-bora-kyc-repost-and-cash-movement.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- The saved KYC form is atomic with KYC state, and the statement parser no longer depends on BCL's wording.

Follow-ups:

- None.

## [2026-10-16] ingest | Record Bora KYC Re-post And Grow Wealth Cash Movements

What changed:

- Recorded BCL's answer: partners re-post a rejected KYC through `addindividualidentity_bcl` with amended fields, with no duplicate flag; IMS data is never edited. This supersedes the 2026-10-13 wait for an update endpoint.
- Recorded the implementation: the saved `kycSubmissions` form with private reused images, `updateKyc` for `REJECTED` users, the shared `submitKycToBcl`, the owner-only `User.kycSubmission`, and deletion after approval.
- Recorded the Grow Wealth cash movement statement (`LinkedPortfolioCMS`) and its structured GraphQL query.

Files touched:

- `raw/sources/2026-10-16-bora-kyc-repost-and-cash-movement.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `wiki/sources/bora-grow-wealth-existing-customer-valuations.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Rejected customers correct only what is wrong and re-post, and linked Grow Wealth customers can view cash movements.

Follow-ups:

- Verify a rejected-KYC re-post and a cash movement statement against staging BCL.

## [2026-10-13] ingest | Record Bora createKyc Without Resubmission

What changed:

- Recorded the user's correction: BCL's add endpoint only creates an individual and is never used to resubmit or update a rejected KYC. BCL will provide an update endpoint.
- Recorded the rename of `updateKyc`/`UpdateKycInput` to `createKyc`/`CreateKycInput`, which now accepts only `PENDING` users, and the removal of the 2026-09-06 resubmission design.

Files touched:

- `raw/sources/2026-10-13-bora-createkyc-no-resubmission.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Rejected customers see BCL's reason and cannot create a duplicate BCL individual by resubmitting.

Follow-ups:

- Build rejected-KYC updates on BCL's update endpoint when it is delivered.

## [2026-10-13] ingest | Record Bora Push Capability Gating Rejected

What changed:

- Recorded that Expo drops an Android push whose channel is missing on the device, and that iOS falls back to the default sound when the file is missing.
- Recorded the user's decision to skip the mobile developer's per-token capability gating, `appVersion`, and feature switch while the app is pre-production with reinstall-only builds.

Files touched:

- `raw/sources/2026-10-13-bora-push-sound-channel.md`
- `wiki/sources/bora-notifications-marketing.md`
- `log.md`

Key result:

- The backend keeps sending the Bora sound and channel on every push; testers reinstall the new build.

Follow-ups:

- Add per-device gating before any channel or sound change after the app is in production.

## [2026-10-13] ingest | Record Bora Push Sound And Channel

What changed:

- Recorded the user's choice of `bora_signature_v1.wav` (iOS sound) and `bora_updates_v1` (Android channel), applied to every push in `sendPushNotification` as overridable defaults.
- Recorded why the backend must send the iOS sound, and that a channel sound change ships as a new versioned file and channel.

Files touched:

- `raw/sources/2026-10-13-bora-push-sound-channel.md`
- `wiki/sources/bora-notifications-marketing.md`
- `index.md`
- `log.md`

Key result:

- Every Bora push plays the Bora sound once the app bundles the file and creates the channel.

Follow-ups:

- None.

## [2026-10-13] ingest | Record Bora One Handoff Per Unpushed Batch

What changed:

- Refined the handoff rule after a user correction: all uncommitted and unpushed updates go in one dated handoff, extended in place until pushed and sent, rather than several dated files.
- Recorded the merge into `docs/frontend-handoff-2026-10-13.md`, including another session's currency, lookup, and Grow Wealth notes, and the restoration of the sent app handoff.

Files touched:

- `raw/sources/2026-10-13-bora-one-handoff-per-unpushed-batch.md`
- `wiki/sources/bora-frontend-handoff-frozen.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- One handoff file covers the current unpushed batch in its final state, and the sent handoffs are back to their committed versions.

Follow-ups:

- None.

## [2026-10-13] ingest | Record Bora refreshToken Rate Limit Removed

What changed:

- Recorded the user-approved removal of all `refreshToken` rate limits (the per-IP limit, and the per-session limit from 2026-10-12) and of the `rateLimitRule` `getKey` option; `refreshToken` now has an explicit `allow` policy.
- Kept the frontend requirement to refresh one at a time per device.

Files touched:

- `raw/sources/2026-10-13-bora-refresh-token-limit-removed.md`
- `wiki/sources/bora-client-ip-app-platform.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Token refresh can no longer be blocked by a rate limit; signed single-use tokens and reuse detection remain the protection.

Follow-ups:

- Tell the frontend that the 10-per-minute refresh limit in `frontend-handoff-2026-10-12.md` no longer applies.

## [2026-10-12] ingest | Record Bora Error Format Consistency

What changed:

- Recorded the reproduced problems: Apollo request errors were shown as "Internal server error" and reported to Sentry; Express and REST errors lacked the error array and code; an expired OTP returned `INTERNAL_SERVER_ERROR`.
- Recorded the fixes: Apollo client codes map to `BAD_REQUEST`, a shared `getErrorCode` with a 4xx fallback, `constructHTTPResponse` in the GraphQL error shape, and schema hints hidden outside development.

Files touched:

- `raw/sources/2026-10-12-bora-error-format-consistency.md`
- `wiki/sources/bora-error-format-consistency.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Every error the frontend receives has the documented array shape and a code, and malformed requests no longer read as server crashes.

Follow-ups:

- None.

## [2026-10-12] ingest | Record Bora Existing-Customer Account Ownership

What changed:

- Recorded the confirmed CAL-05 problem: existing clients could list their BCL accounts but were blocked from transacting, because ownership was checked against a list only app-opened accounts filled.
- Recorded the approved fix: save BCL-confirmed account numbers at existing-customer onboarding and on every BCL account read, keeping the transaction check local.

Files touched:

- `raw/sources/2026-10-12-bora-existing-customer-account-ownership.md`
- `wiki/sources/bora-existing-customer-account-ownership.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Existing clients can transact on their BCL accounts once onboarded or once the accounts screen loads.

Follow-ups:

- Decide whether accounts BCL stops returning should ever be removed from the cache.

## [2026-10-12] ingest | Record Bora Frontend Handoffs Frozen Once Sent

What changed:

- Recorded the user's correction: never edit a frontend handoff that has been sent; each new batch of frontend-facing changes gets a new dated `docs/frontend-handoff-YYYY-MM-DD.md`.
- Replaced the 2026-10-01 convention of updating two living handoff files in place.

Files touched:

- `raw/sources/2026-10-12-bora-frontend-handoff-frozen.md`
- `wiki/sources/bora-frontend-handoff-frozen.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The 2026-10-12 changes live in `docs/frontend-handoff-2026-10-12.md`, and the sent handoffs no longer contain the agent's edits.

Follow-ups:

- The user decides whether another session's currency, lookup-filter, and Grow Wealth additions in the sent app handoff move to a dated file.

## [2026-10-12] ingest | Record Bora KYC ApprovalStatus Contract

What changed:

- Recorded BCL's ApprovalStatus samples (credentials and cookies omitted): `P` pending, `A` approved, `R` rejected with `Remarks`, and `0`+`Invalid` for an unrecognized reference. These supersede the 2026-09-18 uncertainty and the 2026-10-11 interim identity-lookup rule.
- Recorded the implementation: map by code, keep the IdentityID lookup only after approval, and store the rejection reason as `User.kycRejectionReason`.
- Recorded that the previous code required `Status: "0"` and would have kept every real submission pending.

Files touched:

- `raw/sources/2026-10-12-bora-kyc-approval-status-contract.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Approved and rejected KYC now reach the app, and rejected customers see BCL's reason.

Follow-ups:

- Ask BCL to include the IdentityID in the approved response.

## [2026-10-12] ingest | Record Bora Signup Flat IP Cap

What changed:

- Recorded the shared durable limiter `createRateLimitWindow` (`rateLimitWindows`, unique `{ scope, keyHash }`), now used by the sign-in password lock and signup.
- Recorded the flat signup cap of 20 per IP per hour, which replaces the escalating per-IP cooldown and the `ipHash` path on `authRequestThrottles`.
- Recorded the open questions: tuning the cap, SMS abuse spread across many IPs, and the leftover production `ipHash` index.

Files touched:

- `raw/sources/2026-10-12-bora-signup-flat-ip-cap.md`
- `wiki/sources/bora-client-ip-app-platform.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- A busy carrier or office IP waits at most an hour for signups instead of being locked out for a day.

Follow-ups:

- Decide on SMS fraud controls or country restrictions for signup numbers; optionally drop `ipHash_1_action_1`.

## [2026-10-12] ingest | Record Bora refreshToken Session Limit

What changed:

- Recorded the `refreshToken` limits: 120 per minute per IP as a flood guard, then 10 per minute per session keyed on the verified refresh JWT (`sid`, or the user for legacy tokens). `rateLimitRule` gained an optional `getKey`.
- Recorded that clients must refresh one at a time, because a reused refresh token revokes the whole session family.

Files touched:

- `raw/sources/2026-10-12-bora-refresh-token-session-limit.md`
- `wiki/sources/bora-client-ip-app-platform.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Customers behind a shared carrier IP no longer block each other's token refresh.

Follow-ups:

- Replace the escalating per-IP signup cooldown with a flat per-IP cap.

## [2026-10-11] ingest | Record Bora Sign-In Password Lock

What changed:

- Recorded that per-IP limits are only a flood guard and that OTP sends and guesses were already limited per customer.
- Recorded the new sign-in password lock: 5 attempts per phone number per 15 minutes, spent before the password check, unknown numbers counted alike, cleared by a correct password or any password reset or change.
- Withdrew the earlier idea of keying signup on email; the remaining follow-ups are `refreshToken` per session and a flat per-IP signup cap.

Files touched:

- `raw/sources/2026-10-11-bora-signin-password-lock.md`
- `wiki/sources/bora-client-ip-app-platform.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- An attacker rotating IPs can no longer guess passwords for one phone number without limit.

Follow-ups:

- Key `refreshToken` on the session; replace the escalating per-IP signup cooldown with a flat cap.

## [2026-10-11] ingest | Record Bora Client IP Behind App Platform

What changed:

- Recorded that App Platform puts the caller IP in `do-connecting-ip` and its own ingress address in `X-Forwarded-For`, so `trust proxy` cannot fix shared rate limits.
- Recorded the fix: `getClientIp` keys every shield rate limit and the signup cooldown on `do-connecting-ip` in both the HTTP and WebSocket contexts.
- Recorded the user's plan to put their own Cloudflare zone in front later, and the required switch to range-checked `CF-Connecting-IP` when that happens.

Files touched:

- `raw/sources/2026-10-11-bora-client-ip-app-platform.md`
- `wiki/sources/bora-client-ip-app-platform.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Rate limits apply per caller IP instead of to all customers combined.

Follow-ups:

- Key signup, sign-in and OTP limits on the email or phone, and `refreshToken` on the session.
- Update `getClientIp` before enabling the user's own Cloudflare proxy.

## [2026-10-11] ingest | Record Bora KYC BCL Agreed Outcome Rule

What changed:

- Recorded BCL's interim KYC rule: ApprovalStatus only detects pending; after that, the identity lookup decides (identity returned = approved, confirmed miss = rejected with a generic message).
- Recorded Bora's safeguards: provider failures never reject, a stated approval followed by a miss stays pending, and a stated rejection skips the lookup. Only an HTTP 400 with a message counts as a confirmed miss, which deliberately departs from the general `fetchBclData` passthrough rule.
- Recorded the open requests to BCL: explicit outcomes, IdentityID on approval, a rejection reason, and resubmission rules.

Files touched:

- `raw/sources/2026-10-11-bora-kyc-bcl-agreed-outcome-rule.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Customers who receive BCL's approval email see approved on the next app open, and an outage can no longer mark anyone rejected.

Follow-ups:

- Replace the interim rule when BCL returns explicit outcomes with an IdentityID and a rejection reason.

## [2026-10-11] ingest | Record Bora BCL Error Passthrough And Secret-File Rule

What changed:

- Recorded the user's cross-project rule: never read `.env` or other secret-bearing files, even for a live provider call; the user runs credentialed calls.
- Recorded the Bora convention that BCL `fetchdata` status codes are unreliable, so BCL's `Description`/`Message` goes to the frontend as a 400 through the shared `fetchBclData`. A 502 is used only for unreachable or unreadable responses. The same rule now covers Grow Wealth.
- Recorded the new authenticated `getCurrencies` and `getCurrencyRates` lookups and the open BCL questions on rate direction and KYC currency.

Files touched:

- `raw/sources/2026-10-11-bora-bcl-error-passthrough-and-secret-files.md`
- `wiki/sources/bora-bcl-error-passthrough-and-secret-files.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents leave secret files unread in every project, and Bora surfaces BCL's own error text instead of modelling BCL error shapes.

Follow-ups:

- Record BCL's answers on `CurrencyRate` direction and KYC-currency matching when the user has them.

## [2026-10-10] ingest | Record LivelyCura Fleet Jobs Naming Decision

What changed:

- Recorded the user's decision to name the Fleet job entity `FleetJob`/`fleetJobs` across backend, Pharmacy Portal and SERLP Mobile code. It is an exception to the drop-the-Fleet-prefix rule and applies only to jobs.
- Recorded the clarified scope: stored `jobId` becomes `fleetJobId` and the audit entity becomes `FleetJob`, with no migration; URLs, deep links, route constants and visible labels stay.

Files touched:

- `raw/sources/2026-10-10-livelycura-fleet-jobs-naming-decision.md`
- `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/serlp-mobile.md`
- `index.md`
- `log.md`

Key result:

- Fleet jobs carry the `Fleet` prefix in code; every other Fleet entity keeps the no-prefix rule.

Follow-ups:

- None.

## [2026-10-09] ingest | Record Call Center Wider Search Hook And Action Correction

What changed:

- Recorded the user's correction that new request hooks follow the sibling location-hook shape, with no inline response interfaces or custom error classes.
- Recorded that dropdown actions must look clickable, and the `searchLocationWider` integration rules.

Files touched:

- `raw/sources/2026-10-09-call-center-wider-search-hook-and-action-correction.md`
- `wiki/sources/call-center-wider-search-hook-and-action-correction.md`
- `wiki/projects/call-center-web-app.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents copy the nearest sibling's structure instead of introducing new patterns.

Follow-ups:

- Admin-dashboard "Wider Search" usage type awaits the admin repository location.

## [2026-10-09] correction | Record Altin Profile Separate Editors Correction

What changed:

- Recorded the user's correction that the profile photo, phone number and alternate phone use different APIs and must not be saved through one form.
- Recorded the rule that phone inputs take local numbers converted with awesome-phonenumber, as in Check City and the admin portal.

Files touched:

- `raw/sources/2026-10-09-altin-profile-separate-editors-correction.md`
- `wiki/sources/altin-profile-separate-editors-correction.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents give separately saved values their own editors and never make users type a country code.

Follow-ups:

- Decide whether order creation's recipient phone moves to local entry too.

## [2026-10-09] decision | Record Altin Support Chat-First Redo

What changed:

- Recorded the user's decisions: a support subject is derived from the selected category, and an order with an existing live ticket reopens it instead of raising another.
- Recorded Altin Support's chat-first redesign after Check City, the removed order-issue form, and the review findings left for the user.

Files touched:

- `raw/sources/2026-10-09-altin-support-chat-first-redo.md`
- `wiki/sources/altin-support-chat-first-redo.md`
- `wiki/projects/altin-partner-mobile.md`
- `index.md`
- `log.md`

Key result:

- Agents keep Altin Support chat-first and know the one-ticket-per-order rule is visibility-limited until the backend guards it.

Follow-ups:

- User choices pending: live updates, photo-library attachments, closed-ticket new conversation, and a backend duplicate guard. Profile redo is still to come.

## [2026-10-09] correction | Record Altin Formik onSubmit Correction

What changed:

- Recorded the user's correction that Formik `onSubmit` never makes backend requests: form hooks hold state only and screens own submission, following the LivelyCura pharmacy portal, admin portal and Check City.
- Superseded the earlier SERLP onSubmit rules and the same-day "repository committed hooks" rule in the Altin project page and the development manual.
- Recorded the Check City vs Altin Support comparison that the user asked for, ahead of redoing Profile and Support.

Files touched:

- `raw/sources/2026-10-09-altin-formik-onsubmit-correction.md`
- `wiki/sources/altin-formik-onsubmit-correction.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents writing forms in Altin or sibling LivelyCura apps keep requests out of Formik and read the named LivelyCura references first.

Follow-ups:

- Redo Altin Support chat-first and Profile, with the user's decisions on derived subjects and order-issue flow.

## [2026-10-09] correction | Record Altin Profile Inline Edit Correction

What changed:

- Recorded the user's rejection of the Profile → Edit profile → Change phone number route; Profile now edits in place with the SMS code step inline.
- Recorded the correction that form hooks follow the repository's own committed Formik hooks, not SERLP, and the shape those hooks share.

Files touched:

- `raw/sources/2026-10-09-altin-profile-inline-edit-correction.md`
- `wiki/sources/altin-profile-inline-edit-correction.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents check the repository's committed form hooks before any reference project, and keep multi-step edits on one screen.

Follow-ups:

- None.

## [2026-10-08] correction | Record Altin Profile And Support UI Corrections

What changed:

- Recorded the user's correction that UI work is not done until every new or changed screen has been viewed on the running device, after Profile and Support were reported done without device checks.
- Recorded the fixed Support and Profile UI: a SERLP-style reply composer, readable linked-order rows with unlink confirmation, dashed add tiles, and a read-only Profile whose header Edit covers the photo, alternate phone, phone change, and verification.
- Recorded that no Altin web app saves profile edits and the API updates only the photo and alternate phone, plus the proposed backend change.

Files touched:

- `raw/sources/2026-10-08-altin-profile-support-ui-corrections.md`
- `wiki/sources/altin-profile-support-ui-corrections.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents across projects verify UI on the device before reporting it done, and the Altin page records why profile names and details are read-only.

Follow-ups:

- Backend: add first name, last name, city, and about to `UpdateUserProfileInput` and make `profilePictureId` optional.

## [2026-10-08] ingest | Record Altin Profile And Support

What changed:

- Recorded the Profile and Support build in Altin Partner Mobile from the web contracts: ungated routes like the web, `VIEW_ORDERS` for order linking, no ticket triage, and no in-app password change.
- Recorded the user's choice of `expo-image-picker`, the shared REST blob upload with its unverified path, and the `no-cache` rule for the profile's `currentUser` query.
- Added two cross-project lessons to the development manual: check `requireOptionalNativeModule` before importing a native package, give mutation-running modals their own toast host, and keep secondary readers of an app-gating root field out of the cache.

Files touched:

- `raw/sources/2026-10-08-altin-profile-support.md`
- `wiki/sources/altin-profile-support.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- The project page describes Profile and Support as built, with their contracts and the rebuild requirement.

Follow-ups:

- Confirm the blob upload path and whether `updateProfile` accepts partner members during the user's live testing.

## [2026-10-08] ingest | Record Altin Module Builds And Scope Corrections

What changed:

- Recorded the Team, Accounting, Billing, API keys, Webhooks, Notifications, and support-ticket builds in Altin Partner Mobile, with the user's scope answers, and rewrote the stale project summary that called Team, Accounting, and Billing placeholders.
- Recorded the Orders history accordion, arrival tones, sliding bottom sheets, the backdrop and pressed-style fixes, one-time secrets with `expo-clipboard`, and the notification and ticket-reply rules.
- Recorded the Apollo lesson that objects shared with the System query must select `id`, and corrected the Commands claim now that `tests/` was deleted in commit `e4c14fa`.
- Added the user's scope corrections to the personal manual: change only what was asked, treat unanswered proposals as declined, and finish the whole of an update instruction instead of doing part and asking.

Files touched:

- `raw/sources/2026-10-08-altin-module-builds-and-scope-corrections.md`
- `wiki/sources/altin-module-builds-and-scope-corrections.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/personal-operating-manual.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- The Altin project page describes the app as it is, and agents across projects carry the two scope corrections.

Follow-ups:

- Push notifications, `useSystemQuery` first-load hardening, and Android keyboard avoidance for the ticket reply composer remain open.

## [2026-10-08] ingest | Record Altin Permission Gating

What changed:

- Recorded the SERLP-style permission model the user asked for in Altin Partner Mobile: every route stays registered, `withPermission` shows a No access screen, `usePermissions().can` takes inline permissions or named `permissionRules`, and `PermissionGate` hides in-screen controls.
- Recorded the user's correction that mutation hooks do not check permissions because their triggers are already gated, while query skips and organization-context guards remain.
- Recorded per-report Home analytics gating and the Apollo Client 3 lesson that `refetch()` still sends a skipped query.
- Added the cross-project gating rule to the development manual and marked route-registration availability and the deleted `getAppAccess` flags as superseded.

Files touched:

- `raw/sources/2026-10-08-altin-permission-gating.md`
- `wiki/sources/altin-permission-gating.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Vault guidance matches the repository `AGENTS.md`, `docs/fleet.md`, and `docs/outlets.md`, so future agents gate screens with wrappers rather than unregistered routes and leave permission checks out of mutation hooks.

Follow-ups:

- Decide whether opening a support ticket from a notification should also require `VIEW_SUPPORT_TICKETS` for non-reporters.

## [2026-10-07] ingest | Record Altin Theme, Navigation, And Runtime Corrections

What changed:

- Recorded the user's rejection of the brand-book palette and Plus Jakarta Sans / IBM Plex fonts as the Altin Partner app theme; `docs/app-theme-guide.md`, the user's token tuning, and system typography now govern, while brand lockups and icons remain.
- Recorded identical primary icon wells in both appearances, neutral notification/back controls, 0.3 card borders, the Reports tab replacing Notifications, development-build-only OAuth, and the no-stray-Metro rule.
- Updated the project summary for Fleet's first pass and the Home, Search, organization, More, and Reports state, and marked older Notifications-tab claims as superseded.

Files touched:

- `raw/sources/2026-10-07-altin-theme-navigation-runtime-corrections.md`
- `wiki/sources/altin-theme-navigation-runtime-corrections.md`
- `wiki/sources/altin-mobile-brand-system.md`
- `wiki/sources/altin-orders-mobile-web-reference.md`
- `wiki/sources/ceqa-altin-hermes-conversation-harvest-supplement-1.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Vault guidance now matches the repository `AGENTS.md`, `DESIGN.md`, and `PRODUCT.md`, so future agents will not restore the rejected theme or the Notifications tab.

Follow-ups:

- Confirm whether other Altin mobile apps also follow `app-theme-guide.md` over the brand-book palette and fonts.

## [2026-09-29] implementation | Record Bora Live Support Subscription Contract

What changed:

- Recorded the `customerSupportCaseUpdated` contract, client-based audiences, post-commit identifier-only publishing, and silent replays/no-ops.
- Recorded that graphql-middleware authorizes custom-resolve subscription fields per event and that graphql-shield only surfaces returned rule errors.
- Recorded the verified Bora defect where Shield denials surface as `INTERNAL_SERVER_ERROR`, and marked the Phase 2 subscription deferral as superseded.

Files touched:

- `raw/sources/2026-09-29-bora-support-subscription-contract.md`
- `wiki/sources/bora-realtime-support-subscriptions.md`
- `wiki/sources/bora-customer-support-administration.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Frontend and future agents share one live support contract, and GraphQL Shield subscription work guards both stream setup and per-event delivery.

## [2026-09-29] correction | Record Bora Realtime Transport And Functional Code Style

What changed:

- Recorded that Bora support conversations must update live through GraphQL subscriptions, with WebSocket authentication equal to HTTP and per-operation/per-event session revalidation.
- Recorded the user's correction that the single App Platform instance uses LivelyCura's in-memory PubSub; the MongoDB change-stream fan-out stays unwired as a functional factory.
- Generalized the payments-only no-class convention into a user-wide functional code-style rule and added a topology-before-infrastructure lesson.

Files touched:

- `raw/sources/2026-09-29-bora-realtime-support-subscriptions.md`
- `wiki/sources/bora-realtime-support-subscriptions.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Future agents write functional code without classes and confirm deployment topology before adding cross-process infrastructure.

## [2026-09-29] ingest | Connect Claude Code To The Shared Brain

What changed:

- Recorded the user directive to install the Obsidian skills in Claude Code and connect it to the vault.
- Added Claude Code as a third integration layer alongside Hermes and Codex: global `~/.claude/CLAUDE.md` pointer, `OBSIDIAN_VAULT_PATH`, and `~/.claude/skills/` symlinks into `.agents/skills/`.
- Recorded that the Obsidian CLI needs `vault="Work Space"` when invoked outside the vault directory.

Files touched:

- `raw/sources/2026-09-29-claude-code-shared-brain-integration.md`
- `wiki/sources/claude-code-shared-brain-integration.md`
- `wiki/entities/claude-code.md`
- `wiki/concepts/hermes-obsidian-memory-architecture.md`
- `index.md`
- `log.md`

Key result:

- Claude Code now retrieves from and promotes into the same canonical vault, and the vault's skills remain the single skill source.

Follow-ups:

- Decide whether Claude Code transcripts and per-repository auto-memory enter the harvest checkpoint process.

## [2026-09-29] ingest | Add Bora Customer Support Administration

What changed:

- Recorded the customer-owned support case and public conversation contract.
- Added the permission-controlled admin queue, internal notes, assignment, priority, and explicit lifecycle actions.
- Preserved idempotent writes, internal-note isolation, service-owned logic, and the deferral of attachments, subscriptions, and automatic support notifications.

Files touched:

- `raw/sources/2026-09-29-bora-customer-support-administration.md`
- `wiki/sources/bora-customer-support-administration.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Bora's second administration phase now has a durable customer-support API contract, while marketing/news and outbound campaign administration remain later work.

## [2026-09-28] correction | Keep Bora Resolvers Transport-Only

What changed:

- Recorded that resolver functions only extract transport values and delegate to owning services.
- Moved mapping, filtering, calculation, normalization, and response construction into documented services.
- Required generated GraphQL argument types and enums instead of handwritten resolver shapes or string unions.

Files touched:

- `raw/sources/2026-09-28-bora-resolver-domain-logic-and-generated-enum-correction.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Future Bora GraphQL work keeps application logic in services and reuses generated schema types at the resolver boundary.

## [2026-09-28] correction | Restore Bora Resolver And Service Documentation Style

What changed:

- Preserved the correction that resolver functions belong above resolver maps as named, documented constants.
- Required every new or rewritten service function to retain or add repository-style JSDoc.
- Recorded that function rewrites must update existing documentation rather than remove it.

Files touched:

- `raw/sources/2026-09-28-bora-resolver-and-service-documentation-correction.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Future Bora backend work keeps resolver maps declarative and preserves reviewable function documentation throughout service changes.

## [2026-09-28] correction | Align Bora RBAC With Live LivelyCura

What changed:

- Preserved the direct correction that the initial `AccessRole` structure and naming were wrong.
- Made live LivelyCura the authority for Bora role and permission naming and folder ownership.
- Recorded `Role`, `RoleModel`, `platformRoles`, `permissions`, role operations, the separated permission layer, and the staff domain as the durable contract.

Files touched:

- `raw/sources/2026-09-28-bora-rbac-livelycura-naming-correction.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Future Bora RBAC work follows the current live LivelyCura structure and does not reintroduce the rejected `AccessRole`, `accessRoleIds`, `directPermissions`, or `access.*` contract.

## [2026-09-28] ingest | Add Existing Customer Grow Wealth Valuations

What changed:

- Recorded the BCL linked-portfolio and linked-portfolio-valuation sequence for existing customers.
- Added separate typed GraphQL contracts for the grouped Grow Wealth dashboard and detailed valuation report.
- Preserved authenticated principal ownership and the hold on new-customer Grow Wealth creation.

Files touched:

- `raw/sources/2026-09-28-bora-grow-wealth-existing-customer-valuations.md`
- `wiki/sources/bora-grow-wealth-existing-customer-valuations.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Grow Wealth is no longer wholly deferred: existing linked customers have typed summary and report reads, while new-customer creation remains an explicit open scope.

## [2026-09-27] correction | Remove Preproduction Courier Legacy Compatibility

What changed:

- Recorded that the retired company-facing Courier feature was never used in production.
- Removed the assumption that its history, balances, obligations, migrations, cutover materializers, reconciliation, or Portal UI need preservation.
- Kept current merchant/order requestor references with the active workflows that own them.

Files touched:

- `raw/sources/2026-09-27-livelycura-preproduction-courier-no-legacy-compatibility.md`
- `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/livelycura-backend.md`
- `index.md`
- `log.md`

Key result:

- Future Courier cleanup removes the preproduction company feature directly and does not recreate it under Billing or backend compatibility code.

## [2026-09-26] ingest | Correct Admin Notification Folder Ownership

What changed:

- Recorded direct `src/notifications` ownership for the Admin notification feature.
- Rejected the redundant `src/notifications/inbox` layer.
- Required structural moves to preserve all operation hooks and update imports together.

Files touched:

- `raw/sources/2026-09-26-livelycura-admin-notification-folder-ownership-correction.md`
- `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`
- `wiki/projects/livelycura-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- Future Admin notification work uses the established domain-root folder structure and avoids partial moves that break module loading.

## [2026-09-26] ingest | Separate Admin Inbox From Courier Configuration

What changed:

- Recorded that the Admin notification inbox belongs behind the main-header notification icon.
- Restored Courier Configuration as a separate Courier navigation surface for rider delivery notification settings.
- Marked the earlier settings-removal inference as superseded while preserving its raw evidence and log entry.

Files touched:

- `raw/sources/2026-09-26-livelycura-admin-notification-inbox-and-courier-configuration-correction.md`
- `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`
- `wiki/projects/livelycura-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- Admin has two explicit surfaces with separate responsibilities: the header inbox and Courier Configuration.

## [2026-09-26] correction | Remove Admin Courier Notification Settings

What changed:

- Recorded removal of the redundant Admin Courier notification settings page, route, and sidebar item.
- Preserved rider notification delivery as system behavior.
- Required any future Admin notification surface to provide a coherent operational workflow and complete controls.

Files touched:

- `raw/sources/2026-09-26-livelycura-admin-courier-notification-settings-removal.md`
- `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`
- `wiki/projects/livelycura-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- Admin Courier no longer exposes two redundant switches as a standalone feature.

## [2026-09-26] correction | Preserve Courier Requestor Identity

What changed:

- Recorded that Customer, Facility, and Organization are all valid delivery requestors.
- Clarified that requestor references support delivery, order, billing, and remittance workflows without restoring organization/facility ownership of riders or providers.
- Prohibited coercing Facility requestors to Organization at the GraphQL boundary.

Files touched:

- `raw/sources/2026-09-26-livelycura-courier-requestor-identity-correction.md`
- `wiki/sources/livelycura-graphql-contract-compatibility.md`
- `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- Future Courier cleanup preserves merchant requestor identity while keeping Fleet and platform rider ownership separate.

## [2026-09-25] correction | LivelyCura Fleet Filter URL Parsing

- What changed: preserved the user's pagination and status parsing correction; refined the Fleet source, Pharmacy Portal project convention, and index.
- Files touched: `raw/sources/2026-09-25-livelycura-fleet-filter-url-parsing-correction.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: Fleet list hooks use the Portal's numeric pagination defaults and nullable enum filters, without custom clamping or `ALL` sentinels.
- Follow-ups: none.

## [2026-09-25] ingest | LivelyCura Fleet Filters And Icons

- What changed: preserved the user's Fleet filter-hook and icon correction; updated the Fleet source, Pharmacy Portal project page, and index.
- Files touched: `raw/sources/2026-09-25-livelycura-fleet-filter-hooks-and-tab-icons.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: Fleet list hooks follow Portal URL-filter conventions and visible Fleet navigation/detail tabs have icons.
- Follow-ups: none.

## [2026-09-25] ingest | LivelyCura Fleet Contract And Filter Naming

- What changed: preserved the user's correction and updated Fleet source and project conventions plus the index.
- Files touched: `raw/sources/2026-09-25-livelycura-fleet-graphql-and-filter-naming-correction.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-backend.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: Fleet naming covers services, GraphQL, and interfaces together; list filters use the established date-bound patterns.
- Follow-ups: none.

## [2026-09-24] ingest | LivelyCura Fleet Internal Naming

- What changed: preserved the direct naming correction and updated the Fleet source, Backend and Pharmacy Portal project conventions, and index.
- Files touched: `raw/sources/2026-09-24-livelycura-fleet-internal-naming-correction.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-backend.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: Fleet-owned internal functions and file basenames omit redundant `Fleet`; public GraphQL and model contracts keep their established names.
- Follow-ups: none.

## [2026-09-24] ingest | LivelyCura Fleet Error Scope

- What changed: preserved the direct error-copy correction and updated the Fleet source, Backend project, and index.
- Files touched: `raw/sources/2026-09-24-livelycura-fleet-error-scope-and-maintenance-slice.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-backend.md`, `index.md`, and `log.md`.
- Key result: Fleet errors name the missing record and say facility when `facilityId` is present, otherwise organization; feature work continues one slice at a time.
- Follow-ups: none.

## [2026-09-24] ingest | LivelyCura Fleet Input Prompts

- What changed: preserved the direct Fleet input-prompt correction and updated the Fleet source, Pharmacy Portal project, and index.
- Files touched: `raw/sources/2026-09-24-livelycura-fleet-input-prompts.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: create-page fields show useful placeholders; list-header filter inputs use placeholders without visible labels.
- Follow-ups: none.

## [2026-09-24] ingest | LivelyCura Fleet Date Picker Convention

- What changed: preserved the direct Fleet date-input correction and updated the Fleet source, Pharmacy Portal project, and index.
- Files touched: `raw/sources/2026-09-24-livelycura-fleet-date-picker-correction.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: Fleet date-only and date-time controls follow the Portal’s Mantine pickers while retaining form and filter value contracts.
- Follow-ups: none.

## [2026-09-24] ingest | Altin Search Browse Restoration

- What changed: preserved the direct Browse correction and reconciled the Search Source Record, Altin project, and index.
- Files touched: `raw/sources/2026-09-24-altin-search-browse-restoration.md`, `wiki/sources/altin-search-browse-grouping.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: empty-query Search shows Browse, Actions, and Suggestions; typing and results remain scoped to their existing sections.
- Follow-ups: none.

## [2026-09-24] ingest | Altin Search Empty Query Scope

- What changed: preserved the scope correction and updated the existing Search Source Record, Altin project, and index.
- Files touched: `raw/sources/2026-09-24-altin-search-empty-query-correction.md`, `wiki/sources/altin-search-browse-grouping.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: only the empty-query landing view is simplified to Actions and Suggestions; typing and results retain their existing sections.
- Follow-ups: none.

## [2026-09-24] ingest | Altin Search Isolation and Sections

- What changed: preserved the direct Search presentation correction and updated the existing Search Source Record, Altin project, and index.
- Files touched: `raw/sources/2026-09-24-altin-search-isolation-sections.md`, `wiki/sources/altin-search-browse-grouping.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: Search owns its styles and rows; the idle sections are Browse, Actions, and Suggestions.
- Follow-ups: none.

## [2026-09-24] ingest | Altin Search Browse Grouping

- What changed: preserved the direct Search grouping correction and updated the Altin project and index.
- Files touched: `raw/sources/2026-09-24-altin-search-browse-grouping.md`, `wiki/sources/altin-search-browse-grouping.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: available apps appear in one Search Browse card with feature previews; the Apps directory keeps its own grouping.
- Follow-ups: none.

## [2026-09-23] ingest | Altin Mobile Brand System

- What changed: preserved the supplied brand book and direct correction, then updated Altin project and cross-project mobile brand guidance.
- Files touched: `raw/assets/altin-brand-book-v1.0.pdf`, `raw/sources/2026-09-23-altin-mobile-brand-decision.md`, `wiki/sources/altin-mobile-brand-system.md`, `wiki/projects/altin-partner-mobile.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: Paper `#F8F6F3` and the three supplied font families supersede the earlier web-era mobile colors and type.
- Follow-ups: check adoption in other Altin app repositories when those apps are next edited.

## [2026-09-21] ingest | CheckCity TypeScript Test Convention

- What changed: preserved the explicit TypeScript test correction and linked it from the CheckCity project and index.
- Files touched: `raw/sources/2026-09-21-checkcity-typescript-tests.md`, `wiki/sources/checkcity-typescript-tests.md`, `wiki/projects/livelycura-check-city-app.md`, `index.md`, and `log.md`.
- Key result: Cart tests use TypeScript with typed mocks and fixtures.
- Follow-ups: none for the requested Cart scope.

## [2026-09-21] ingest | CheckCity Delivery Warning Threshold Correction

- What changed: preserved the direct threshold correction and superseded the independent 10 km trigger in the delivery Source Record, project, and index.
- Files touched: `raw/sources/2026-09-21-checkcity-delivery-warning-threshold-correction.md`, `wiki/sources/checkcity-delivery-location-confirmation.md`, `wiki/projects/livelycura-check-city-app.md`, `index.md`, and `log.md`.
- Key result: warning requires both GH₵60+ and at least 15 km; the reported 10.2 km / GH₵41 case does not warn.
- Follow-ups: preserve the distinction between the user’s 15–20 km range and the assistant’s chosen 15 km lower boundary.

## [2026-09-21] ingest | Fleet Operator Details Page

- What changed: preserved the routed complete-detail correction; updated the Fleet Source Record, Pharmacy Portal ownership conventions, and index.
- Files touched: `raw/sources/2026-09-21-fleet-operator-details-page.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: operator viewing is a protected page owned by `src/fleet/operatorDetails`, backed by the by-ID query and complete profile, compliance, work-state, location, audit, document, and timestamp presentation.
- Follow-ups: continue the Fleet frontend one rebuilt feature at a time; unrelated unfinished Fleet and Billing drafts still block the repository-wide TypeScript check.

## [2026-09-21] ingest | Fleet Operator Document Previews And Upload State

- What changed: preserved the document-preview and upload-loading correction; updated the Fleet Source Record, Pharmacy Portal project convention, cross-project development manual, and index.
- Files touched: `raw/sources/2026-09-21-fleet-operator-document-previews-and-upload-state.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: operator image/PDF uploads render inline previews, saved update-form documents resolve through temporary URLs, and each upload button owns its loading state.
- Follow-ups: continue the Fleet frontend one rebuilt feature at a time; unrelated unfinished Fleet and Billing drafts still block the repository-wide TypeScript check.

## [2026-09-21] ingest | Fleet Operator Profile Image Preview

- What changed: preserved the profile-image preview correction and updated the Fleet Source Record, Pharmacy Portal project convention, and index.
- Files touched: `raw/sources/2026-09-21-fleet-operator-profile-image-preview.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: operator create and update forms show the selected image itself, while update forms also resolve the saved private image through the existing temporary URL query.
- Follow-ups: continue the Fleet frontend one rebuilt feature at a time; unrelated unfinished Fleet and Billing drafts still block the repository-wide TypeScript check.

## [2026-09-21] ingest | Fleet Operator Accordion And Component-File Correction

- What changed: preserved the operator-form presentation and component-file correction; updated the Fleet Source Record, Pharmacy Portal project convention, cross-project development manual, and index.
- Files touched: `raw/sources/2026-09-21-fleet-operator-accordion-and-component-files.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: repeatable Fleet operator person/compliance sections use accordions with their add actions inside, and independent editor components remain in separate owned files.
- Follow-ups: continue the Fleet frontend one rebuilt feature at a time; unrelated unfinished Fleet and Billing drafts still block the repository-wide TypeScript check.

## [2026-09-21] ingest | Fleet Create Folder Ownership Correction

- What changed: preserved the create-folder ownership correction and updated the Fleet Source Record, Pharmacy Portal project convention, and index.
- Files touched: `raw/sources/2026-09-21-fleet-create-folder-ownership-correction.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: `src/fleet/createOperator` owns all creation-specific page, component, interface, and mutation code; `src/fleet/operators` owns roster and update behavior only.
- Follow-ups: continue the Fleet frontend one feature at a time; unrelated unfinished Fleet drafts and Billing contract mismatches still block a clean full TypeScript check.

## [2026-09-21] ingest | Fleet Operator Create Page And Courier Route Removal

- What changed: preserved the routed operator-registration and complete Courier-route cleanup corrections; updated the Fleet Source Record, Pharmacy Portal project conventions, and index.
- Files touched: `raw/sources/2026-09-21-fleet-operator-create-page-and-courier-route-removal.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: operator creation is a protected page with page-owned mutation behavior and shared form fields, while Pharmacy Portal no longer contains Courier routes, redirects, notices, or route constants.
- Follow-ups: unfinished Fleet draft screens and existing Billing contract mismatches still prevent a clean full TypeScript check; continue rebuilding Fleet one feature at a time.

## [2026-09-21] ingest | Pharmacy Portal Fleet Route Endpoint Correction

- What changed: preserved the direct route-architecture correction and updated the existing Fleet Source Record, Pharmacy Portal project conventions, and index.
- Files touched: `raw/sources/2026-09-21-pharmacy-portal-fleet-route-endpoints.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: Fleet paths are declared once in `routeEndpoints` and reused by the app registry, menu, router, redirects, and tests; module and operator permission guards retain the established parent/child route ownership.
- Follow-ups: continue the Fleet frontend one rebuilt feature at a time; no deployment or broader Fleet-screen completion claim.

## [2026-09-21] ingest | Fleet Operator Frontend And Retired Module Login

- What changed: preserved the frontend sequencing and login-failure request; updated the Fleet Source Record, Backend and Pharmacy Portal project conventions, and index.
- Files touched: `raw/sources/2026-09-21-fleet-operator-frontend-and-retired-module-login.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-backend.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: Pharmacy Portal Fleet people use the operator contract, established feature structure, focused command hooks, complete person profiles, and separate live work state; stale stored `COURIER` module values are filtered at GraphQL serialization without restoring Courier as an organization module.
- Follow-ups: continue rebuilding the remaining Fleet frontend areas one at a time; no migration, deployment, or production-login verification claim.

## [2026-09-20] ingest | Fleet GraphQL Architecture Correction

- What changed: preserved the direct Fleet resolver, type-definition composition, and Shield ownership correction; updated the Fleet Source Record, backend project conventions, cross-project development manual, and index.
- Files touched: `raw/sources/2026-09-20-fleet-graphql-architecture-correction.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-backend.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: Fleet GraphQL follows the HRM module shape; resolvers call services directly, Shield owns endpoint permission/context checks, SDL and resolver maps use explicit repository composition patterns, and the rejected Fleet principal/module/facility validation layer must not return.
- Follow-ups: continue reviewing the remaining Fleet features one at a time; shared-principal removal does not establish that their service architectures are accepted.

## [2026-09-19] ingest | Fleet Model Update-Method Correction

- What changed: preserved the direct Mongoose persistence correction and updated the existing Fleet Source Record, backend conventions, and index.
- Files touched: `raw/sources/2026-09-19-fleet-model-update-method-correction.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-backend.md`, `index.md`, and `log.md`.
- Key result: Fleet update services use owning-model update methods with deliberate atomic operators, updated return values, audit-visible writes, and preserved transaction sessions; document `.save()` must not return.
- Follow-ups: no migration, client rollout, or production deployment claim.

## [2026-09-19] ingest | Fleet Operator Work-State Correction

- What changed: preserved the direct operator-state correction and updated the existing Fleet Source Record, backend conventions, and index.
- Files touched: `raw/sources/2026-09-19-fleet-operator-work-state-correction.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-backend.md`, `index.md`, and `log.md`.
- Key result: Fleet operator profile, lifecycle, and live dispatch state are separate; online presence, accepting work, capacity, heartbeat expiry, current coordinates, derived load, and actual availability use purpose-specific operations.
- Follow-ups: no migration, client rollout, or production deployment claim.

## [2026-09-18] ingest | Bora Oye Website Grounding

- What changed: preserved the user report of incorrect Oye answers and recorded the official website grounding and customer-query privacy boundaries.
- Files touched: `raw/sources/2026-09-18-bora-oye-website-grounding.md`, `wiki/sources/bora-oye-website-grounding.md`, `wiki/projects/bora-capital-backend.md`, `index.md`, and `log.md`.
- Key result: Bora-specific answers require current `boradvisors.com` evidence, exact citations, and fail-closed behavior; public-site search receives allowlisted topic terms only.
- Follow-ups: evaluate the deployed model with anonymized real meeting questions when available.

## [2026-09-18] ingest | Bora Production CI Audit Scope

- What changed: preserved the user correction and recorded production-only CI audit placement.
- Files touched: `raw/sources/2026-09-18-bora-production-ci-audit-scope.md`, `wiki/sources/bora-production-ci-audit-scope.md`, `wiki/projects/bora-capital-backend.md`, `index.md`, and `log.md`.
- Key result: reusable PR/staging verification excludes the audit; production deployment remains gated by it.
- Follow-ups: no live GitHub Actions run claimed.

## [2026-09-18] ingest | Bora KYC Provider Description Uncertainty

- What changed: preserved the direct user correction and qualified existing KYC supervision claims.
- Files touched: `raw/sources/2026-09-18-bora-kyc-supervision-description-uncertainty.md`, `wiki/sources/bora-kyc-supervision-and-statement-update.md`, `wiki/projects/bora-capital-backend.md`, `index.md`, and `log.md`.
- Key result: only pending supervision is provider-confirmed; approved/rejected mappings are provisional implementation assumptions. Grow Wealth remains unfinished.
- Follow-ups: obtain sanitized BCL approved/rejected responses or an authoritative contract before claiming end-to-end final-outcome support.

## [2026-09-18] ingest | Fleet Service Architecture Correction

- What changed: preserved the direct service-layer correction and updated the Fleet Source Record, backend conventions, cross-project development manual, and index.
- Files touched: `raw/sources/2026-09-18-fleet-service-architecture-correction.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-backend.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: Fleet feature services own database operations; helpers stay pure; transactions belong only to the concrete multi-document workflows that need them. The rejected global transaction/idempotency and generic persistence/query layers must not return.
- Follow-ups: no Fleet migration, deployment, or client rollout claim.

## [2026-09-18] ingest | Fleet Deletion And Revision Fields

- What changed: preserved the direct field-removal correction and updated the existing Fleet Source Record, backend conventions, and index.
- Files touched: `raw/sources/2026-09-18-fleet-deletion-and-version-fields.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-backend.md`, `index.md`, and `log.md`.
- Key result: Fleet omits deletion timestamps and custom revision contracts while retaining established archive metadata and transactional operation checks.
- Follow-ups: no migration or deployment claim; unrelated domains retain their own conventions.

## [2026-09-17] ingest | Fleet Validation And Archiving Conventions

- What changed: preserved the direct model-validation and archive-pattern corrections; updated the existing Fleet Source Record, backend conventions, and index.
- Files touched: `raw/sources/2026-09-17-fleet-model-validation-and-archiving-correction.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-backend.md`, `index.md`, and `log.md`.
- Key result: validation belongs in services; model constraints must follow reference code. Archiving reuses Departments/MLS metadata and ARCHIVED status, distinct from INACTIVE and deletedAt.
- Follow-ups: no deployment or migration completion claim.

## [2026-09-17] ingest | Fleet People Naming And Registration

- What changed: preserved the direct naming/profile and revision-counter corrections; updated the existing Fleet Source Record, backend conventions, and index.
- Files touched: `raw/sources/2026-09-17-fleet-person-profile-correction.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-backend.md`, `index.md`, and `log.md`.
- Key result: company Fleet people records must accommodate both riders and drivers, capture fuller registration information, and omit the rejected custom revision counter.
- Follow-ups: exact replacement naming and field choices remain implementation decisions; no rollout or migration claim recorded.

## [2026-09-17] ingest | Courier Backend Ownership Correction

- What changed: preserved the direct correction and merchant/order clarification, updated the existing architecture Source Record, backend conventions, and index.
- Files touched: `raw/sources/2026-09-17-courier-backend-boundary-correction.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, `wiki/projects/livelycura-backend.md`, `index.md`, and `log.md`.
- Key result: Courier has no company ownership; merchant/order links serve billing and cash remittance only. Backend architecture and cleanup precede Fleet migrations and client work.
- Follow-ups: historical financial handling remains separate; no implementation completion claim recorded.

## [2026-09-17] ingest | Independent Fleet And Platform Dispatch

- What changed: preserved the direct product decision, added its Source Record, and updated five affected project notes plus the index.
- Files touched: `raw/sources/2026-09-17-livelycura-independent-fleet-decision.md`, `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`, project notes for Backend, Pharmacy Portal, Admin Portal, SERLP Mobile, and Courier Mobile, `index.md`, and `log.md`.
- Key result: company Fleet and LivelyCura network dispatch have separate product ownership; optional network enrollment remains explicit.
- Follow-ups: define optional company network participation terms; no production rollout claim recorded.

## [2026-09-16] ingest | Keks Single Employee PUT Correction

- What changed: preserved the explicit endpoint correction, updated the existing Source Record and Keks conventions, and synchronized the index.
- Files touched: `raw/sources/2026-09-16-keks-single-employee-put-correction.md`, `wiki/sources/keks-backend-errors-and-bulk-time-punches.md`, `wiki/projects/keks-admin-portal.md`, `index.md`, and `log.md`.
- Key result: individual edits use PUT /users with internal id and editable employee_id; bulk imports retain PATCH /users/bulk. The earlier read-only-ID conclusion is rejected.
- Follow-ups: none.

## [2026-09-16] ingest | Keks Step Validation Correction

- What changed: preserved the explicit rejection of submit-time step jumping, expanded the existing Keks Source Record, and updated the project convention and index.
- Files touched: `raw/sources/2026-09-16-keks-step-validation-correction.md`, `wiki/sources/keks-backend-errors-and-bulk-time-punches.md`, `wiki/projects/keks-admin-portal.md`, `index.md`, and `log.md`.
- Key result: use existing Formik blur/touched errors and disable Next for invalid current steps; do not invent a different validation interaction.
- Follow-ups: none.

## [2026-09-16] ingest | Keks Backend Errors And Bulk Time Punches

- What changed: preserved the user correction and relevant API contract evidence, added a Source Record, and updated Keks conventions and index.
- Files touched: `raw/sources/2026-09-16-keks-backend-errors-and-bulk-time-punches.md`, `wiki/sources/keks-backend-errors-and-bulk-time-punches.md`, `wiki/projects/keks-admin-portal.md`, `index.md`, and `log.md`.
- Key result: backend error details take precedence over generic notifications; required-field choices carry through labels and serialization; bulk manual overrides run sequentially for unique employee IDs with progress.
- Follow-ups: verify current backend contracts before future changes; selected shifts do not override pending-request semantics.

## [2026-09-14] ingest | LivelyCura Result PDF And OTP Contract

- What changed: preserved the sanitized user correction, expanded the existing result-delivery Source Record, updated backend/customer-portal constraints, and synchronized the index.
- Files touched: `raw/sources/2026-09-14-livelycura-result-pdf-and-otp-correction.md`, `wiki/sources/livelycura-result-link-environments.md`, `wiki/projects/livelycura-backend.md`, `wiki/projects/livelycura-customer-portal.md`, `index.md`, and `log.md`.
- Key result: result emails require actual PDF attachments; LivelyCura SMS identity remains separate from the serlp.com email sender; generic OTP acceptance is not proof of sending and recipients need the newest link.
- Follow-ups: verify deployed delivery separately from local rendering and provider-payload checks.

## [2026-09-14] ingest | doorDrop Expo Image Native ABI Alignment

- What changed: preserved the sanitized crash evidence, recorded the installed-package mismatch and verified remediation, updated the doorDrop runtime convention, and synchronized the index.
- Files touched: `raw/sources/2026-09-14-doordrop-expo-image-native-abi-crash.md`, `wiki/sources/doordrop-expo-image-native-abi-alignment.md`, `wiki/projects/livelycura-choproute-app.md`, `index.md`, and `log.md`.
- Key result: SDK 57 Expo native packages must stay on one compatible patch graph; Expo Image upgrades require dependency alignment plus a clean native rebuild and simulator launch verification.
- Follow-ups: none for this incident.

## [2026-09-14] ingest | doorDrop Rebrand And Flat Assets

- What changed: preserved the direct rebrand and asset-structure instructions, updated the existing consumer-marketplace project record, and synchronized the index.
- Files touched: `raw/sources/2026-09-14-doordrop-rebrand-and-asset-structure.md`, `wiki/sources/doordrop-rebrand-and-asset-structure.md`, `wiki/projects/livelycura-choproute-app.md`, `index.md`, and `log.md`.
- Key result: the public app and repository are now doorDrop; static images remain flat under `assets` and runtime imports go through `assets/images.js`; the ChopRoute backend client key remains a compatibility boundary.
- Follow-ups: decide separately whether to migrate the backend marketplace record and `CHOPROUTE_MARKETPLACE` identifier.

## [2026-09-14] ingest | CheckCity Warning-Only Delivery Correction

- What changed: preserved the user correction, updated the delivery Source Record and project convention, and synchronized the index.
- Files touched: `raw/sources/2026-09-14-checkcity-delivery-warning-correction.md`, `wiki/sources/checkcity-delivery-location-confirmation.md`, `wiki/projects/livelycura-check-city-app.md`, `index.md`, and `log.md`.
- Key result: warning at GH₵60 or above (or beyond 10 km); customer may review location or confirm and continue. Latest direction supersedes the earlier 20 km hard cap.
- Follow-ups: distance warning remains tunable.

## [2026-09-14] ingest | CheckCity Delivery Location Confirmation

- What changed: preserved the duplicate-place-name concern and explicit 20 km hard-cap instruction; recorded the assistant-selected initial warning thresholds separately from user decisions.
- Files touched: `raw/sources/2026-09-14-checkcity-delivery-location-confirmation.md`, `wiki/sources/checkcity-delivery-location-confirmation.md`, `wiki/projects/livelycura-check-city-app.md`, `index.md`, and `log.md`.
- Key result: verify destination and willingness to pay after estimating; initial warnings above 10 km or GH₵50, with no override beyond 20 km.
- Follow-ups: adjust warning values after user evaluation.

## [2026-09-14] ingest | CheckCity Support Conditional Rendering

- What changed: preserved the direct rejection of nested support-screen rendering and linked it to the existing support Source Record, CheckCity conventions, and index.
- Files touched: `raw/sources/2026-09-14-checkcity-support-conditional-rendering.md`, `wiki/sources/checkcity-order-support-card-layout.md`, `wiki/projects/livelycura-check-city-app.md`, `index.md`, and `log.md`.
- Key result: support-screen branches use the shared Conditional component with safe nullable data access.
- Follow-ups: none.

## [2026-09-14] ingest | CheckCity Single Order Chat

- What changed: preserved the direct single-chat requirement and updated the existing support Source Record, CheckCity project convention, and index.
- Files touched: `raw/sources/2026-09-14-checkcity-single-order-chat.md`, `wiki/sources/checkcity-order-support-card-layout.md`, `wiki/projects/livelycura-check-city-app.md`, `index.md`, and `log.md`.
- Key result: one conversation per order; opened and closed chats remain visible inside the Help card, with reopening available.
- Follow-ups: none.

## [2026-09-12] ingest | Mutation Toast Errors and Submission State

- What changed: preserved the direct rejection of mutation error-return/throwing layers and the saving-ref question; verified SERLP's caught-error Toast and null-result mutation pattern.
- Files touched: `raw/sources/2026-09-12-altin-toast-mutation-errors.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: actual API validation messages belong in mutation-owned toasts; forms retain client validation/drafts, advance on success only, and use Formik/Apollo submission state without saving refs. Earlier conflicting assistant rules are superseded.
- Follow-ups: preserve the user's live-testing boundary; offline tests do not establish user acceptance.

## [2026-09-12] ingest | Rejected Form Layers and Schema Controller

- What changed: preserved the user's explicit outletForm rejection and the full rejected code attachment; checked SERLP direct form bindings and numeric/seeding examples.
- Files touched: `raw/sources/2026-09-12-altin-form-layer-rejection.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: unnecessary form features, wrappers and relocated abstractions are not accepted consistency; preserve the user's createOrder folder rename and consult actual source.
- Follow-ups: review replacement code against reference ownership and simplicity. Tests and assistant completion claims are not user acceptance.

## [2026-09-12] ingest | Cross-project Form Code Consistency

- What changed: preserved the user's rejection of the first Formik/Yup migration and verified the actual SERLP hook/component structure.
- Files touched: `raw/sources/2026-09-12-altin-cross-project-form-structure.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: consistency includes schema placement, form-hook ownership, direct mutation calls, returned state and component bindings. Library installation and passing tests do not establish architectural conformity or user acceptance.
- Follow-ups: compare actual source before implementing; retain workflow requirements without inventing alternate form controllers.

## [2026-09-12] ingest | Required Formik and Yup Forms

- What changed: preserved the user's explicit Formik/Yup correction and verified the SERLP form-hook pattern.
- Files touched: `raw/sources/2026-09-12-altin-formik-yup-correction.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: Formik and Yup are required; custom form state/validation and duplicated field gates are rejected. Feature ownership and workflow guards remain compatible with that convention.
- Follow-ups: consult actual reference form hooks before implementation; verification does not imply user acceptance.

## [2026-09-12] ingest | Exact Apollo Hook Examples and Project-wide Correction

- What changed: preserved the user's supplied query/mutation examples and explicit instruction to update every mismatching hook and remove combined aliased overview requests.
- Files touched: `raw/sources/2026-09-12-altin-exact-apollo-hook-pattern.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: query data/pageInfo/display flags and full Apollo results, named typed mutation actions with refetch/error-feedback flow, one operation per hook, and reference-project/vault consultation are now explicit. Prior assistant interpretations remain marked superseded.
- Follow-ups: use these examples before implementing; do not treat a refactor or passing tests as user acceptance.

## [2026-09-12] ingest | Altin Mobile Query Architecture Correction

- What changed: preserved the user's second rejection and corrected the earlier assistant-authored function-body-only gql interpretation against actual mobile query examples.
- Files touched: `raw/sources/2026-09-12-altin-mobile-query-architecture-correction.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: direct Apollo query hooks follow local Home/SERLP architecture; the web clone supplies product/API contracts. Earlier raw evidence remains intact and its interpretation is explicitly superseded.
- Follow-ups: inspect real mobile hooks before implementing another feature; do not promote an inferred fix as user acceptance.

## [2026-09-12] ingest | Altin Fleet Query Ownership Correction

- What changed: preserved the user's renewed rejection of the exported aliased Fleet overview document and linked it into existing project guidance.
- Files touched: `raw/sources/2026-09-12-altin-fleet-query-ownership-correction.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: operation ownership remains explicit; the source distinguishes the assistant's inlining/separate-read remediation from user acceptance.
- Follow-ups: apply the established hook ownership convention before adding further Fleet operations.

## [2026-09-12] ingest | CheckCity Order Support Card Layout

- What changed: preserved the user correction and linked the card-layout convention to CheckCity.
- Files touched: `raw/sources/2026-09-12-checkcity-order-support-card-layout.md`, `wiki/sources/checkcity-order-support-card-layout.md`, `wiki/projects/livelycura-check-city-app.md`, `index.md`, and `log.md`.
- Key result: Help and order chats share one card with divider-separated rows.
- Follow-ups: none.

## [2026-09-11] maintenance | Courier Appearance Controls And Dark Surfaces

- What changed: recorded the explicit rejection of segmented theme selection and the semantic-token requirement for delivery-detail utility cards.
- Files touched: `wiki/projects/livelycura-courier-mobile.md`, `index.md`, and `log.md`.
- Key result: Courier account appearance uses accessible descriptive choice rows, while task-detail cards preserve surface/text contrast in dark mode.
- Follow-ups: native visual acceptance remains pending on a running simulator or device.

## [2026-09-11] ingest | Altin Input Placeholders

- What changed: recorded the explicit placeholder requirement and updated the existing Orders/Outlets Source Records, project conventions, and index.
- Files touched: `raw/sources/2026-09-11-altin-input-placeholders.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/sources/altin-outlets-mobile.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: all form inputs include useful placeholders, with omissions caught by the shared component type.
- Follow-ups: preserve visible labels and keep guidance separate from submitted values.

## [2026-09-11] ingest | Altin Create Forms And Inputs

- What changed: recorded the clarification that SERLP references apply to visible create/edit forms and inputs, not only mutation architecture.
- Files touched: `raw/sources/2026-09-11-altin-create-form-input-patterns.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/sources/altin-outlets-mobile.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: form panels, bordered fields, compact labels, selection triggers and Screen footer composition are shared with Altin tokens and feature-owned behavior.
- Follow-ups: preserve user edits and the prohibition on production mutation testing.

## [2026-09-11] ingest | Altin Detail Headers And Direct Mutations

- What changed: preserved the explicit detail-header and mutation-simplicity correction, updated existing Orders/Outlets Source Records, the Altin project, and index.
- Files touched: `raw/sources/2026-09-11-altin-detail-headers-direct-mutations.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/sources/altin-outlets-mobile.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: details have no drawer; Order details report from the right header action; feature mutations use Apollo directly with local form ownership, superseding the generic wrapper guidance.
- Follow-ups: maintain the production testing restriction and preserve user edits.

## [2026-09-11] ingest | Altin Outlet Bulk Import

- What changed: preserved the explicit bulk-import scope addition and updated the Outlets Source Record, Altin project, and index.
- Files touched: `raw/sources/2026-09-11-altin-outlet-bulk-import.md`, `wiki/sources/altin-outlets-mobile.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: CSV bulk import belongs in both Outlets Quick actions and drawer, with combined create/update permission gates and a 500-row atomic API contract.
- Follow-ups: production imports remain excluded from development verification; the user owns live testing after changing the endpoint.

## [2026-09-11] ingest | Altin Module Actions And Consistency

- What changed: preserved the direct overview/drawer/action correction and the instruction to consult the cloned web project; updated existing Orders/Outlets Source Records, the Altin project, and index.
- Files touched: `raw/sources/2026-09-11-altin-module-actions-consistency.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/sources/altin-outlets-mobile.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: supported actions belong in both Quick actions and module drawers; omit redundant organization headers and share View all. Create order and issue reporting supersede their earlier deferral. Resource-hook questions are not treated as deletion authorization.
- Follow-ups: no production writes for validation; source-contract checks do not establish the cause of missing organization-scoped records or user acceptance of the UI.

## [2026-09-11] ingest | Altin Outlets Scope And Rounded Statuses

- What changed: preserved the direct Outlets/create-edit/testing instruction and shared rounded-status rule; added the focused Source Record and updated existing Altin project/Orders links and index.
- Files touched: `raw/sources/2026-09-11-altin-outlets-scope.md`, `wiki/sources/altin-outlets-mobile.md`, `wiki/projects/altin-partner-mobile.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `index.md`, and `log.md`.
- Key result: Outlets includes API-integrated create/edit, but production testing is explicitly excluded; the user owns endpoint switching and live testing. Shared resources/presentation preserve module ownership.
- Follow-ups: native UI and live API validation remain unverified; source review is not visual acceptance.

## [2026-09-11] ingest | Altin Refresh And Tip Text

- What changed: captured the tip-text and endless-refresh report, and promoted the verified state/text ownership lessons into the existing Altin source/project notes and index.
- Files touched: `raw/sources/2026-09-11-altin-refresh-and-tip-text.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: background focus loads and explicit refresh need distinct state; custom title typography must not inherit a smaller fixed line box. Production verification remains read-only.
- Follow-ups: local state tests and the iOS Back-navigation check do not prove every native gesture or platform.

## [2026-09-11] ingest | Altin Apps Stack Navigation

- What changed: preserved the direct Apps navigation instruction and updated the existing Orders Source Record, Altin project, and index; recorded shared detail presentation ownership without claiming visual acceptance.
- Files touched: `raw/sources/2026-09-11-altin-apps-stack-navigation.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: the center Apps control opens a root-stack directory with Back while the other four controls remain tabs. The earlier five-route contract is explicitly superseded.
- Follow-ups: source and native checks do not establish user acceptance or untested platform readiness.

## [2026-09-10] maintenance | Altin Command Reference Cleanup

- What changed: removed the obsolete standalone Orders GraphQL validator command from the Altin project command reference after its repository script/package entry were removed.
- Files touched: `wiki/projects/altin-partner-mobile.md` and `log.md`. The existing project index date remains current.
- Key result: project guidance no longer directs agents to a nonexistent command; no broader restriction on validation tools is inferred.

## [2026-09-10] ingest | Altin Compact Cards And Production Verification

- What changed: preserved the compact-card/reusable-screen correction and the explicit production-API warning; updated the existing Orders Source Record, Altin project, development manual, and index.
- Files touched: `raw/sources/2026-09-10-altin-compact-cards-production-api.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: show a few scan fields and reveal detail on tap; use actual SERLP shared composition while preserving feature ownership. Treat the running backend as production and keep verification read-only with local tests for artificial scenarios.
- Follow-ups: runtime environment changes need fresh confirmation; implementation/review does not establish user visual acceptance.

## [2026-09-10] ingest | LivelyCura SMS-Only Sender Scope

- What changed: preserved the user's email-domain correction and updated the existing result-link Source Record, backend project, and index.
- Files touched: `raw/sources/2026-09-10-livelycura-result-email-sender-correction.md`, `wiki/sources/livelycura-result-link-environments.md`, `wiki/projects/livelycura-backend.md`, `index.md`, and `log.md`.
- Key result: SMS sender, email address, and portal URL are separate contracts; result email reuses central serlp.com email branding rather than a result-only livelycura.com sender.
- Follow-ups: establish any later email-domain change through explicit scope and provider verification; unit tests do not prove live delivery.

## [2026-09-10] ingest | LivelyCura Result Link Environments

- What changed: preserved the direct routing instruction, added a concise Source Record, and updated the existing backend project and index.
- Files touched: `raw/sources/2026-09-10-livelycura-result-link-environments.md`, `wiki/sources/livelycura-result-link-environments.md`, `wiki/projects/livelycura-backend.md`, `index.md`, and `log.md`.
- Key result: laboratory result links use the customer portal for local, staging, or production; unrelated URLs and private delivery data remain outside this decision.
- Follow-ups: verify deployments separately; the convention is not evidence of a live rollout.

## [2026-09-09] ingest | Restore LivelyCura Sale POS Lab Contract

- What changed: preserved the later reversal as new raw evidence and updated the existing Source Record, both project pages, and the index without rewriting earlier evidence or log entries.
- Files touched: `raw/sources/2026-09-09-livelycura-lab-sale-non-stock-correction.md`, `wiki/sources/livelycura-lab-order-agent-environment-correction.md`, `wiki/projects/livelycura-backend.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: Sale POS creates lab requests; ordinary non-stock services require no inventory, and lab sync must not inherit the catalog's stock default. The order trigger is withdrawn while the Agent environment rule remains.
- Follow-ups: verify existing environment flags and deployment separately; do not infer live writes or clinical lifecycle changes.

## [2026-09-09] ingest | LivelyCura Lab Order And Agent Environment Correction

- What changed: preserved direct user evidence, added its Source Record, and corrected both existing project pages and the index.
- Files touched: `raw/sources/2026-09-09-livelycura-lab-order-agent-environment-correction.md`, `wiki/sources/livelycura-lab-order-agent-environment-correction.md`, `wiki/projects/livelycura-backend.md`, `wiki/projects/livelycura-pharmacy-portal.md`, `index.md`, and `log.md`.
- Key result: Order POS supersedes the earlier automatic sale trigger for non-stock lab tests; Agent environment visibility is separate from build optimization and retains permissions. Historical behavior remains explicit.
- Follow-ups: verify deployment separately and define later order-edit/cancellation effects on clinical work; do not infer permission to change existing staging records.

## [2026-09-09] ingest | Altin React.FC Component Convention

- What changed: preserved the user's direct component-typing correction and extended existing Altin and development guidance.
- Files touched: `raw/sources/2026-09-09-altin-react-fc-convention.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: use React.FC<Props> with separately owned interfaces instead of parameter annotations; preserve typed value boundaries and intervening edits.
- Follow-ups: none for this convention.

## [2026-09-09] ingest | Altin Orders Implementation Corrections

- What changed: preserved the user's technical corrections and updated existing Altin and development guidance without promoting private screenshot data.
- Files touched: `raw/sources/2026-09-09-altin-orders-implementation-corrections.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `wiki/syntheses/software-development-operating-manual.md`, `index.md`, and `log.md`.
- Key result: Conditional, skeletons, sibling detail ownership, inline hook operations, separate cards, plain list headers, reuse of the existing runtime, and preservation of intervening edits are explicit. Later corrections supersede conflicting plan text and prior visual approval.
- Follow-ups: user visual acceptance remains distinct from source or simulator verification.

## [2026-09-09] ingest | Altin Orders Mobile Reference and Ownership

- What changed: preserved the approved Orders decisions and updated the existing Altin project guidance.
- Files touched: `raw/sources/2026-09-09-altin-orders-mobile-web-reference.md`, `wiki/sources/altin-orders-mobile-web-reference.md`, `wiki/projects/altin-partner-mobile.md`, `index.md`, and `log.md`.
- Key result: the web clone supplies product/API contracts while mobile ownership remains authoritative; organization access, reset behavior, and Tips' broader scope are explicit.
- Follow-ups: select the next remaining module; keep deferred write/realtime features separate.

## [2026-09-08] ingest | Keks Conditional Rendering Convention

- What changed: preserved the user's direct correction about ternary rendering and extended the existing Keks analytics source record and project conventions.
- Files touched: `raw/sources/2026-09-08-keks-conditional-rendering-correction.md`, `wiki/sources/keks-analytics-ui-scope-correction.md`, `wiki/projects/keks-admin-portal.md`, `index.md`, and `log.md`.
- Key result: use the existing shared Conditional component for conditional JSX while retaining state exclusivity and the requested UI scope.
- Follow-ups: none for this scoped convention.

## [2026-09-08] ingest | Keks Analytics UI Scope Correction

- What changed: preserved the user's rejection of page-wide redesign and deletion of a disliked addition; recorded restyling-only scope and existing feature architecture.
- Files touched: `raw/sources/2026-09-08-keks-analytics-ui-scope-correction.md`, `wiki/sources/keks-analytics-ui-scope-correction.md`, `wiki/projects/keks-admin-portal.md`, `index.md`, and `log.md`.
- Key result: retain both Workforce Attendance and Needs Attention and preserve unrelated analytics components when improving the new sections.
- Follow-ups: none for this scoped correction.

## [2026-09-07] ingest | Call Center Customer Detail Navigation Correction

- What changed: preserved the user's acceptance of customer styling and rejection of inline profile navigation; recorded separate list/detail route and folder ownership plus the tenant-theme total contrast lesson.
- Files touched: `raw/sources/2026-09-07-call-center-customer-detail-navigation-correction.md`, `wiki/sources/call-center-customer-detail-navigation-correction.md`, `wiki/projects/call-center-web-app.md`, `index.md`, and `log.md`.
- Key result: future customer work must follow the application's existing list-to-detail navigation and plural/singular feature structure.
- Follow-ups: none for this scoped correction.

## [2026-09-07] ingest | Call Center Customer UI Consistency Correction

- What changed: preserved direct user rejection of the initial Customers UI and recorded existing-page comparison plus in-shell visual verification as project guidance.
- Files touched: `raw/sources/2026-09-07-call-center-customer-ui-consistency-correction.md`, `wiki/sources/call-center-customer-ui-consistency-correction.md`, `wiki/projects/call-center-web-app.md`, `index.md`, and `log.md`.
- Key result: future customer-service UI changes must fit the existing call-center application rather than rely on generic component previews.
- Follow-ups: none for this scoped durable correction.

## [2026-09-06] ingest | Bora KYC Supervision And Statement Update

- What changed: preserved direct user clarification and recorded supervised KYC, profile-refresh approval, corrected resubmission, the date-range statement endpoint update, and continued linked-portfolio deferral.
- Files touched: `raw/sources/2026-09-06-bora-kyc-supervision-and-statement-update.md`, `wiki/sources/bora-kyc-supervision-and-statement-update.md`, `wiki/projects/bora-capital-backend.md`, `index.md`, and `log.md`.
- Key result: future Bora changes distinguish submission from approval and retain the user's explicit linked-account scope boundary.
- Follow-ups: clarify the linked-portfolio product requirements; live BCL verification remains a separate provider check.

## [2026-09-04] ingest | Customer Portal Support Rendering Conventions

- What changed: preserved the direct user correction and recorded existing conditional-component reuse, feature-owned support styles, accepted-layout preservation, and latest-chat history previews.
- Files touched: `raw/sources/2026-09-04-customer-portal-support-rendering-conventions.md`, `wiki/sources/customer-portal-support-rendering-conventions.md`, `wiki/projects/livelycura-customer-portal.md`, `index.md`, and `log.md`.
- Key result: future Customer Portal support edits have an explicit, source-backed implementation convention.
- Follow-ups: none for this scoped correction.

## [2026-09-01] maintenance | Rename Marketplace Business Product Listing

What changed:

- Replaced the ambiguous `MarketplaceBusinessProductConfiguration` term with `MarketplaceBusinessProductListing` across the durable marketplace architecture.
- Recorded that a listing owns canonical marketplace categories and publication state for an ordinary ERP product without copying product data.
- Preserved the deployed MongoDB collection name as a compatibility-only implementation detail.

Files touched:

- `index.md`
- `log.md`
- `raw/sources/2026-09-01-marketplace-business-product-listing-rename.md`
- `wiki/sources/marketplace-scoped-admin-catalog-order-restructure.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-admin-portal.md`
- `wiki/projects/livelycura-choproute-app.md`

Key result:

- Future backend and Admin work must use “business product listing,” not “business product configuration,” for this marketplace-owned relationship.

Follow-ups:

- Rename the physical collection only if a separate data migration is later justified; do not silently create a second collection.

## [2026-09-01] maintenance | Require Fresh CheckCity Location And Branch

What changed:

- Recorded device location and nearest-branch selection as app-lifecycle state that refreshes on cold launch and every foreground return.
- Prohibited persisted delivery locations, persisted branches, and arbitrary first-branch fallback from remaining orderable when GPS refresh fails.
- Added the checkout rule that ordering remains blocked until current GPS coordinates and their nearest branch are resolved.

Files touched:

- `index.md`
- `log.md`
- `wiki/projects/livelycura-check-city-app.md`

Key result:

- Future CheckCity changes must never allow customers to submit orders using a stale delivery location or branch after relaunching or returning to the app.

Follow-ups:

- Verify cold-launch, background/foreground, permission-denied, and changed-physical-location behavior in Expo Go on a device or simulator with controlled location updates.

## [2026-08-30] maintenance | Record Shared Customer Support Architecture

What changed:

- Added the cross-application customer-support ownership and routing architecture.
- Linked the backend, Admin, Pharmacy Portal, Customer Portal, Customer Mobile, CheckCity, and ChopRoute project pages to the shared contract.
- Recorded verified-client ownership, channel isolation, responder boundaries, private notes/attachments, lifecycle/idempotency, CRM-module exception, and notification privacy/deep links.

Files touched:

- `index.md`
- `log.md`
- `wiki/concepts/livelycura-customer-support-architecture.md`
- Seven linked LivelyCura project pages.

Key result:

- Future customer channels, including the reserved organization storefront, must reuse the same support domain and derive ownership only from verified backend context.

Follow-ups:

- Add SLA, transfer, automation, guest intake, chatbot, and configurable-retention rules only as explicit later versions.

## [2026-08-30] maintenance | Correct CheckCity App-Rating Trigger

What changed:

- Updated the CheckCity project rule so native app-rating eligibility starts after any successful order creation, including pickup.
- Superseded the earlier delivery-completion and completed-delivery-count gate.
- Preserved the distinction between checkout-created order navigation and ordinary historical order-detail views, plus the Expo Go native-action guard and persisted per-user attempt state.

Files touched:

- `index.md`
- `log.md`
- `wiki/projects/livelycura-check-city-app.md`

Key result:

- Future CheckCity work must not exclude pickup customers from app-rating eligibility or reattach review prompts to delivery completion.

Follow-ups:

- Verify the native prompt in a standalone development build; Expo Go must exercise eligibility without rating the Expo Go host application.

## [2026-08-29] maintenance | Remove Parallel CheckCity Feedback Domain

What changed:

- Recorded the product decision that customer feedback and customer support overlap and should not remain separate features.
- Removed the dedicated feedback route, profile/order entry points, GraphQL contract, persistence model, permissions, and generated types from the current project boundary.
- Preserved delivery activity, app ratings, and the mandatory Expo Go acceptance convention.

Files touched:

- `wiki/projects/livelycura-check-city-app.md`
- `index.md`
- `log.md`

Key result:

- Future customer-contact work should be designed under customer support rather than rebuilding a parallel feedback domain.

Follow-ups:

- Define the customer-support scope before implementing its mobile and backend intake flow.

## [2026-08-29] maintenance | Require Expo Go Acceptance For CheckCity

What changed:

- Updated the CheckCity project stack to Expo SDK 57.
- Recorded the user's correction that Expo-compatible customer-app work is incomplete until it launches through Expo Go with a cleared Metro cache and no optional-native-module crash.
- Recorded the boundary that native eligibility logic should still execute in Expo Go while host-app-native actions such as store review remain suppressed and unrecorded.

Files touched:

- `wiki/projects/livelycura-check-city-app.md`
- `index.md`
- `log.md`

Key result:

- Future CheckCity work now treats real Expo Go startup and affected-flow verification as an explicit acceptance criterion rather than relying on a custom development build alone.

Follow-ups:

- Continue using standalone builds for capabilities that genuinely require native binaries while preserving graceful Expo Go behavior for the rest of the app.

## [2026-08-28] maintenance | Persist Withdrawal Instructions Before OTP Completion

What changed:

- Replaced repeated account, amount, and comment submission with a dedicated pending-withdrawal resource.
- Recorded OTP `resourceId` binding and completion using only `otpRequestId` plus `otp`.
- Recorded atomic request claiming, server-owned BCL date generation, and `PENDING_VERIFICATION`/`PROCESSING`/`SUBMITTED`/`FAILED` lifecycle tracking.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The client submits the financial instruction once; OTP verification retrieves and executes the immutable stored request.

Follow-ups:

- Decide a retention/cleanup policy for expired pending-withdrawal records if operational volume requires it.

## [2026-08-28] maintenance | Make Withdrawal Date Server-Owned

What changed:

- Recorded that public withdrawal OTP and completion inputs must not accept `transactionDate`.
- Bound withdrawal OTPs only to customer-controlled account, amount, and comment fields.
- Recorded backend generation of the current `YYYY-MM-DD` date immediately before the verified BCL withdrawal request.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Clients no longer control BCL withdrawal transaction dates; the execution service owns the timestamp boundary.

Follow-ups:

- Keep deposit date ownership unchanged unless that separate contract is explicitly reviewed.

## [2026-08-28] maintenance | Restore GrowWealth Deferral And Canonical Phone Lookup

What changed:

- Corrected the portfolio boundary: GrowWealth remains service-only until BCL supplies response fields; only SIC is exposed through explicitly named GraphQL operations.
- Removed the recorded Ghana phone-format variants and restored exact lookup of the frontend-supplied canonical `+233…` number.
- Preserved email/phone-first existing-client linking, optional identity ID, and OTP-bound password creation without automatic login.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The durable project record now matches the reviewed implementation and no longer treats a raw `JSON` field as an acceptable placeholder GraphQL contract.

Follow-ups:

- Add GrowWealth GraphQL types and resolvers only after BCL provides the linked-portfolio response shape.

## [2026-08-28] maintenance | Complete Existing-Client Onboarding And Portfolio GraphQL Split

What changed:

- Recorded email/phone-first existing-client linking with optional BCL identity ID.
- Separated OTP verification/password creation from login-token issuance and preserved the normal login-screen transition.
- Recorded equivalent Ghana phone lookup after password recovery and separate typed SIC/raw-JSON GrowWealth GraphQL operations.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Existing clients now have an explicit non-login onboarding completion contract, while portfolio GraphQL distinguishes SIC from GrowWealth without guessing GrowWealth response fields.

Follow-ups:

- Replace the GrowWealth raw `JSON` result with typed fields after BCL supplies the response envelope and field definitions.

## [2026-08-28] maintenance | Separate SIC And GrowWealth Portfolio Contracts

What changed:

- Recorded SIC and GrowWealth as separate BCL-backed portfolio service families.
- Preserved GrowWealth as service-only with a raw provider response until BCL supplies its response fields.
- Recorded the bidirectional app/BCL translation for proof of address and ID front/back KYC images.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Future portfolio and KYC work has an explicit provider-boundary contract without prematurely publishing GrowWealth GraphQL fields.

Follow-ups:

- Add GrowWealth interfaces, normalization, and GraphQL schema only after BCL provides the linked-portfolio response shape.

## [2026-08-21] correction | Keep Paystack Provisioning Manual And Explicit

What changed:

- Recorded the user's rejection of bulk result-order Paystack setup and startup provider migrations.
- Established small, manually invoked, one-portfolio staging and production scripts as the Bora provisioning convention.
- Kept production credentials and settlement account identifiers out of the vault.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Future Paystack provisioning work should favor visible operator-controlled steps over generalized bulk orchestration.

Follow-ups:

- Execute live production setup only after explicit authorization and confirmation of the current Paystack Ghana bank code.

## [2026-08-08] correction | Use Shared Conditional In Marketplace Tables

What changed:

- Recorded the shared `Conditional` component as the required loading/data branch structure inside Admin table bodies.
- Applied the convention to Organization Access, Business Products, and Direct Orders.

Files touched:

- `raw/sources/2026-08-08-marketplace-admin-conditional-table-rendering-correction.md`
- `wiki/sources/marketplace-scoped-admin-catalog-order-restructure.md`
- `wiki/projects/livelycura-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- Marketplace table rendering now follows the same component structure as the existing Admin tables instead of using one-off ternary branches.

Follow-ups:

- Use `Conditional` for later marketplace table loading/data branches from the start.

## [2026-08-08] correction | Restore Marketplace Admin Table Conventions

What changed:

- Recorded mandatory leading row numbers and labeled trailing Actions columns for marketplace tables.
- Added URL-backed organization, category, publication, and status filters according to each GraphQL list contract.
- Preserved feature-owned components, hooks, interfaces, and constants instead of moving list logic into shared or service files.

Files touched:

- `raw/sources/2026-08-08-marketplace-admin-table-filter-action-convention.md`
- `wiki/sources/marketplace-scoped-admin-catalog-order-restructure.md`
- `wiki/projects/livelycura-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- Marketplace administration tables now inherit the existing Admin architecture and interaction model rather than using reduced one-off tables.

Follow-ups:

- Apply this convention to every later marketplace-scoped table before considering the screen complete.

## [2026-08-08] correction | Enforce Marketplace Admin Capability And Table UX

What changed:

- Recorded that disabled marketplace catalog/order capabilities must not appear in the selected-marketplace sidebar.
- Made organization access a searchable table with an explicit Add Organization selection modal.
- Recorded one refresh action per list header and layout-matched skeletons for marketplace loading states.

Files touched:

- `raw/sources/2026-08-08-marketplace-admin-capability-controls-loading-correction.md`
- `wiki/sources/marketplace-scoped-admin-catalog-order-restructure.md`
- `wiki/projects/livelycura-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- Marketplace Admin navigation and table controls now derive from the selected marketplace's enabled capabilities and preserve the normal Admin list-page interaction model.

Follow-ups:

- Retain capability-filtered navigation and skeleton loading as later marketplace admin pages evolve.

## [2026-08-08] maintenance | Correct Marketplace Admin Navigation Ownership

What changed:

- Recorded launchpad-style marketplace cards as the selection experience.
- Superseded the single details page with in-content tabs; selected marketplace sections now belong to the main sidebar and render normal full list/table pages.
- Added live verification evidence for Organizations, Business Products, Direct Orders, route-scoped sidebar links, and a clean browser console.

Files touched:

- `raw/sources/2026-08-08-marketplace-admin-launchpad-sidebar-correction.md`
- `wiki/sources/marketplace-scoped-admin-catalog-order-restructure.md`
- `wiki/projects/livelycura-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- Marketplace selection and navigation now follow the existing Admin shell instead of creating a separate in-page workspace pattern.

Follow-ups:

- Preserve this route/sidebar ownership while implementing later marketplace administration screens.

## [2026-08-08] maintenance | Replace Marketplace Category Projection With Admin Scope

What changed:

- Recorded selected-marketplace Admin ownership for organization access, catalog classification, canonical categories, bidding demand, direct fulfillment Orders, and capability settings.
- Superseded the organization-category projection and ERP marketplace-assignment contract while preserving the historical source record.
- Updated the Backend, Admin Portal, Pharmacy Portal, SERLP Mobile, and ChopRoute project boundaries plus implementation verification evidence.

Files touched:

- `raw/sources/2026-08-08-marketplace-scoped-admin-catalog-order-restructure.md`
- `wiki/sources/marketplace-scoped-admin-catalog-order-restructure.md`
- `wiki/sources/choproute-marketplace-owned-category-taxonomy.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-admin-portal.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/serlp-mobile.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- Admin now owns marketplace publication and canonical classification directly against ordinary products; ERP product/category behavior remains unchanged, existing Marketplace Product/bidding modes remain valid, and the ChopRoute consumer switch stays deferred.

Follow-ups:

- Deploy and run the registered migration after review, then migrate the ChopRoute consumer catalog and later design direct checkout/allocation/payment.

## [2026-08-07] implementation | Establish ChopRoute Canonical Category Taxonomy

What changed:

- Recorded `MarketplaceCategory` as ChopRoute's canonical customer-facing taxonomy and protected organization categories as its adapter into ordinary ERP product relationships.
- Superseded direct ERP-category discovery, same-name merging, and uncategorized product-name fallback.
- Recorded the completed backend, ChopRoute, SERLP, ERP, explicit migration, live-query, and focused-test verification boundaries.

Files touched:

- `raw/sources/2026-08-07-choproute-marketplace-owned-category-taxonomy.md`
- `wiki/sources/choproute-marketplace-owned-category-taxonomy.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- ChopRoute now uses stable canonical category IDs across organizations without duplicating ERP products or consulting procurement product-linking models.

Follow-ups:

- Approve and migrate additional canonical taxonomy entries beyond Fried Rice, Jollof, and Pizza; remove deprecated consumer `categoryIds` after all clients migrate.

## [2026-08-07] remediation | Migrate ChopRoute Navigation Actions To App Hooks

What changed:

- Recorded the authorized whole-source migration from direct feature navigation actions to the two app navigation hooks.
- Updated the earlier convention record from a known violation to a completed remediation.
- Preserved direct `useRoute`/`useNavigationState` as read-only concerns and removed obsolete feature navigation aliases.

Files touched:

- `raw/sources/2026-08-07-choproute-navigation-hook-migration.md`
- `wiki/sources/choproute-navigation-hook-migration.md`
- `wiki/sources/choproute-navigation-hook-convention.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- All ChopRoute navigation actions now cross the established app abstraction boundary, including the custom bottom tab bar and legacy screens.

Follow-ups:

- Consider centrally typing route names and parameters in the app navigation hooks.

## [2026-08-07] correction | Enforce ChopRoute Navigation Hooks

What changed:

- Preserved the correction that all navigation actions must use `useAppNavigation` or `useAppNavigationWithRef`.
- Recorded direct `useNavigation` usage in the newly worked feature surfaces as a known violation, not a competing convention.
- Clarified that `useRoute` remains appropriate for route reads and that typing gaps should be fixed centrally in the wrappers.

Files touched:

- `raw/sources/2026-08-07-choproute-navigation-hook-convention.md`
- `wiki/sources/choproute-navigation-hook-convention.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- Future ChopRoute navigation work must preserve the app-level abstraction instead of importing direct screen navigation actions.

Follow-ups:

- Replace the identified direct navigation actions in a separately authorized remediation step and decide whether to type the wrappers centrally.

## [2026-08-07] correction | Move ChopRoute Catalog Queries Into Owning Features

What changed:

- Preserved the correction that relocating the combined catalog query into global hooks was still wrong.
- Recorded separate Home product/category operations and corresponding feature-owned operations for Explore, Restaurants, Category Products, and Restaurant Details.
- Recorded Redux organization IDs as the required access input for every feature query and removed the global combined hook/filter contract.

Files touched:

- `raw/sources/2026-08-07-choproute-feature-owned-catalog-queries.md`
- `wiki/sources/choproute-feature-owned-catalog-queries.md`
- `wiki/sources/choproute-marketplace-feature-folder-removal.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- `src/hooks/useMarketPlace.ts` is the only general marketplace hook; product/category data operations now belong to their consuming feature folders.

Follow-ups:

- Remove the bounded category-name fallback once ERP product-category relationships are complete.

## [2026-08-07] correction | Remove ChopRoute Marketplace Feature Folder

What changed:

- Preserved the correction that no top-level `src/marketplace` client feature should remain after system and Redux ownership were established.
- Recorded relocation of shared catalog components, hook, interface, helper, and stage UI into the repository's established main folders.
- Superseded the immediately prior allowance for marketplace-owned catalog files without changing the visible catalog behavior.

Files touched:

- `raw/sources/2026-08-07-choproute-marketplace-feature-folder-removal.md`
- `wiki/sources/choproute-marketplace-feature-folder-removal.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- Future ChopRoute work must not recreate `src/marketplace`; system startup, Redux state, shared main-folder utilities, and feature-owned behavior are the client ownership boundaries.

Follow-ups:

- Split Home product and category queries during the next requested data-loading stage.

## [2026-08-07] correction | Align ChopRoute Marketplace Loading With System Structure

What changed:

- Preserved the direct correction that marketplace and access-organization loading belongs in `src/system` beside user startup.
- Recorded `src/hooks/useMarketPlace.ts` as the single general Redux access hook and removed marketplace-owned bootstrap/provider ownership.
- Recorded removal of the obsolete ChopRoute custom-app client feature while distinguishing generated shared-schema CustomApp types.

Files touched:

- `raw/sources/2026-08-07-choproute-system-marketplace-ownership-custom-app-removal.md`
- `wiki/sources/choproute-system-marketplace-ownership-custom-app-removal.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- Future ChopRoute work must load app-wide marketplace identity through the system startup layer and consume it through the one top-level Redux hook; `src/marketplace` remains domain/catalog code only.

Follow-ups:

- Move Home products and categories into separate Home-owned queries in the next integration stage.

## [2026-08-07] correction | Remove ChopRoute Client Branch Feature

What changed:

- Preserved the direct instruction to remove the unused client branch feature and files.
- Superseded the earlier decision to retain dormant branch and checkout code.
- Recorded that delivery location stays customer-facing while facility selection and allocation remain future server responsibilities.

Files touched:

- `raw/sources/2026-08-07-choproute-client-branch-removal.md`
- `wiki/sources/choproute-client-branch-removal.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- Future ChopRoute work must not restore global branch Redux state, hooks, selector routes, or UI; checkout and reorder remain gated until server-side marketplace allocation is implemented.

Follow-ups:

- Define marketplace order allocation separately when the ordering stage begins.

## [2026-08-07] correction | Move ChopRoute Marketplace State To Redux

What changed:

- Preserved the direct correction that the current marketplace and its access-granted organizations are Redux-owned application state, not React context.
- Recorded the staged sequence: complete Redux ownership first, then move Home product and category loading into separate Home-owned query files.
- Updated the ChopRoute project architecture, folder ownership, conventions, rationale, and verification evidence to match the live Redux bootstrap.

Files touched:

- `raw/sources/2026-08-07-choproute-redux-marketplace-state-correction.md`
- `wiki/sources/choproute-redux-marketplace-state-correction.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- Future work will treat Redux as the single client-side source for ChopRoute marketplace identity and accessible organizations, with Home query separation explicitly queued as the next integration stage.

Follow-ups:

- Split Home product and category loading into separate Home-owned query files without mixing in unrelated redesign work.

## [2026-08-06] ingest | Correct ChopRoute Shelf Shape And Home Category Groups

What changed:

- Preserved the failed straight-divider screenshot and the user's exact continuous-shelf correction as raw evidence.
- Clarified that the tab-bar border itself curves around the raised Restaurants action and that a circle over a straight divider is not acceptable.
- Recorded the shared category-group behavior across Home, Explore, and category detail, with ERP relationships authoritative and a bounded fallback only for the current uncategorized, clearly named test products.

Files touched:

- `raw/assets/2026-08-06-choproute-straight-divider-failed-implementation.png`
- `raw/sources/2026-08-06-choproute-shaped-tab-shelf-category-group-correction.md`
- `wiki/sources/choproute-raised-restaurants-navigation-category-correction.md`
- `wiki/sources/choproute-home-restaurants-navigation-direction.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- ChopRoute now has a durable exact shelf-shape contract and internally consistent category-group rendering for the current live test catalog without introducing marketplace product links.

Follow-ups:

- Populate ERP product-category relationships so future catalog growth no longer needs the bounded uncategorized-name fallback.

## [2026-08-06] ingest | Correct ChopRoute Center Navigation And Category Discovery

What changed:

- Preserved the newest navigation references and direct correction as raw evidence.
- Replaced the obsolete five-tab Restaurants contract with four true tabs around a raised center Restaurants stack action.
- Recorded access-scoped ERP category discovery independent of product-category assignments, with same-name category merging at the customer-facing filter layer.
- Reinforced the existing cross-project rule to reread and preserve newer live user edits.

Files touched:

- `raw/assets/2026-08-06-choproute-raised-center-navigation-dark.jpeg`
- `raw/assets/2026-08-06-choproute-raised-center-navigation-light.jpeg`
- `raw/sources/2026-08-06-choproute-raised-restaurants-navigation-category-correction.md`
- `wiki/sources/choproute-raised-restaurants-navigation-category-correction.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- ChopRoute now has a durable four-tab navigation contract with a standalone raised Restaurants action and an access-safe category list sourced directly from ordinary ERP categories.

Follow-ups:

- Decide how marketplace category order is configured once more organizations join.

## [2026-08-06] correction | Restore ChopRoute Feature Structure

What changed:

- Corrected the earlier mistaken flat-feature interpretation of “remove unnecessary folders.”
- Reorganized Explore, categoryProducts, and restaurants around the established components, hooks, interfaces, helpers, and constants subfolder structure.
- Kept obsolete competing top-level Menu, Search, and standalone Categories browse features removed without collapsing Explore's internal ownership.

Files touched:

- `raw/sources/2026-08-06-choproute-explore-feature-structure-correction.md`
- `wiki/sources/choproute-explore-naming-ownership-correction.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- ChopRoute's new browse features now follow the repository's established ownership structure instead of flattening concerns or inventing parallel top-level domains.

Follow-ups:

- Apply the same ownership check before implementing each later-stage feature.

## [2026-08-06] ingest | Consolidate ChopRoute Browse Ownership Under Explore

What changed:

- Preserved Explore as the canonical full-catalog tab and route instead of maintaining a parallel Menu identity.
- Recorded flat `src/explore` ownership for search and filters, plus removal of obsolete top-level Menu, Search, and standalone Categories browse features.
- Updated the ChopRoute project and earlier Home-navigation source to use Explore while retaining shared catalog and product-detail ownership outside the route feature.

Files touched:

- `raw/sources/2026-08-06-choproute-explore-naming-ownership-correction.md`
- `wiki/sources/choproute-explore-naming-ownership-correction.md`
- `wiki/sources/choproute-home-restaurants-navigation-direction.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- ChopRoute now has one durable browse contract: Explore owns its adjacent search/filter experience without unnecessary feature nesting, while cross-entry catalog and product infrastructure stays shared.

Follow-ups:

- Decide which additional Explore filters are needed after backend product-category relationships are populated.

## [2026-08-06] ingest | Separate ChopRoute Home From Restaurant Discovery

What changed:

- Preserved the correction that Home is product-led and must not display restaurant cards.
- Recorded category-specific Home routing, Popular-only Menu routing, and the dedicated Restaurants tab/detail interaction.
- Updated the ChopRoute project contract with access-checked organization filtering and shared product-card ownership.

Files touched:

- `raw/sources/2026-08-06-choproute-home-restaurants-navigation-direction.md`
- `wiki/sources/choproute-home-restaurants-navigation-direction.md`
- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- ChopRoute now has one durable discovery split: Home browses meals by popularity and category, while Restaurants browses access-granted organizations and their ordinary ERP products.

Follow-ups:

- Define Popular ranking and the selection policy for the four Home category sections after product-category data is populated.

## [2026-08-06] maintenance | Resolve ChopRoute Marketplace Client 401

What changed:

- Diagnosed the HTTP 401 as client-context rejection rather than a customer token failure.
- Confirmed the active ChopRoute marketplace existed without an `appIdentifier`, verified `CHOPROUTE_MARKETPLACE` had no marketplace or custom-app collision, and assigned it to that record.
- Updated the ChopRoute project contract with the confirmed runtime identifier and resolver verification.

Files touched:

- `wiki/projects/livelycura-choproute-app.md`
- `index.md`
- `log.md`

Key result:

- `resolveMarketplaceRequestContext("CHOPROUTE_MARKETPLACE")` now resolves the active ChopRoute marketplace and matches the app's `client` header.

Follow-ups:

- Restart the local backend and reload Metro, then visually confirm Check City and Pice Restaurant catalog data.

## [2026-08-06] ingest | Pivot The Existing Pice Scaffold To ChopRoute Stage One

What changed:

- Preserved the correction that the established marketplace plan continues stage by stage rather than being replaced.
- Renamed the active project knowledge from Pice to ChopRoute and retained the Pice material as historical UI evidence for a prospective separate engagement.
- Recorded active marketplace organization access and ordinary ERP products as the stage-one discovery path, with no bidding, MarketplaceProduct linking, duplicate food models, or app-owned delivery branch.

Files touched:

- `raw/sources/2026-08-06-choproute-marketplace-stage-one-correction.md`
- `wiki/sources/choproute-marketplace-stage-one-correction.md`
- `wiki/sources/pice-home-ui-direction.md`
- `wiki/sources/pice-project-bootstrap-directive.md`
- `wiki/projects/livelycura-choproute-app.md`
- `wiki/projects/livelycura-pice-app.md` (renamed/superseded)
- `index.md`
- `log.md`

Key result:

- ChopRoute stage one now has one durable contract: redesign the app and display ordinary products from dynamically access-granted organizations; leave ordering, facility allocation, pickup, payments, and payouts to later stages.

Follow-ups:

- Confirm the live ChopRoute marketplace `appIdentifier`, then visually verify Check City and Pice Restaurant data in the app before starting the next stage.

## [2026-08-05] maintenance | Separate Pice Delivery Address From Branch Selection

What changed:

- Preserved the direct correction that selecting a delivery location must not open the branch modal.
- Established that the Home `Deliver to` control owns address search/GPS while the branch header owns explicit branch selection.
- Recorded that nearest-branch resolution may occur silently after address selection without replacing the address flow.

Files touched:

- `raw/sources/2026-08-05-pice-delivery-address-branch-separation.md`
- `wiki/sources/pice-home-ui-direction.md`
- `wiki/projects/livelycura-pice-app.md`
- `index.md`
- `log.md`

Key result:

- Delivery-address selection and visible branch selection are now separate Pice interaction contracts.

Follow-ups:

- Recheck silent nearest-branch resolution with real backend branches and delivery addresses.

## [2026-08-05] maintenance | Make Pice Cart Emphasis Active-Only

What changed:

- Preserved the supplied active-Cart reference and direct correction.
- Superseded the incorrect rule that item count could trigger Cart's filled treatment.
- Established that selection alone controls tab fill, filled icons, and labels; Cart quantity controls only the badge.

Files touched:

- `raw/sources/2026-08-05-pice-cart-active-state-correction.md`
- `raw/assets/2026-08-05-pice-active-cart-tab-reference.png`
- `wiki/sources/pice-home-ui-direction.md`
- `wiki/projects/livelycura-pice-app.md`
- `index.md`
- `log.md`

Key result:

- An inactive Cart with items is outline-only with a badge and no label; an active Cart is filled and displays `Cart`.

Follow-ups:

- Recheck the same active-only contract if additional tab variants are introduced.

## [2026-08-05] maintenance | Preserve And Share The Approved Pice Menu Item

What changed:

- Preserved the direct correction that the approved Home product card must become the shared `MenuItem` without being redesigned.
- Established that Home and backend-loaded Menu products use the same vertical component, while favourites and recent/order-again use a separate horizontal variant.
- Recorded that generalization means ownership refactoring and never implies permission to restyle approved UI.

Files touched:

- `raw/sources/2026-08-05-pice-shared-menu-item-correction.md`
- `wiki/sources/pice-home-ui-direction.md`
- `wiki/projects/livelycura-pice-app.md`
- `index.md`
- `log.md`

Key result:

- Future Pice product-card work has one canonical vertical `MenuItem`; approved visuals remain unchanged unless the user explicitly requests redesign.

Follow-ups:

- Capture the populated Menu grid after backend test items are added.

## [2026-08-05] maintenance | Align Pice Home And Menu Naming

What changed:

- Preserved the direct correction that Home and Menu names must not be interchanged.
- Established matching route, screen, folder, and deep-link ownership for Home and Menu while keeping Search as an internal Menu capability and `/search` as a compatibility alias.
- Updated the Pice source, project, and index contracts with the naming boundary and implementation verification.

Files touched:

- `raw/sources/2026-08-05-pice-home-menu-naming-correction.md`
- `wiki/sources/pice-home-ui-direction.md`
- `wiki/projects/livelycura-pice-app.md`
- `index.md`
- `log.md`

Key result:

- Future Pice navigation work must use `HomeScreen`/`routes.home` for Home and `MenuScreen`/`routes.menu` for Menu; Search cannot replace Menu as a tab identity.

Follow-ups:

- Continue with the next Pice task after the code and vault checks pass.

## [2026-08-05] correction | Hide Labels On Inactive Pice Tabs

What changed:

- Preserved the direct correction that inactive bottom tabs are icon-only.
- Established that only the selected tab displays its label; Cart badges remain independent of label visibility.
- Updated the Pice source, project, and index contracts to prevent inactive labels from returning.

Files touched:

- `raw/sources/2026-08-05-pice-inactive-tab-label-correction.md`
- `wiki/sources/pice-home-ui-direction.md`
- `wiki/projects/livelycura-pice-app.md`
- `index.md`
- `log.md`

Verification:

- The iOS Simulator shows the Orders label only while Home, Menu, and Cart remain icon-only.
- TypeScript, Prettier, `git diff --check`, and the canonical vault validator passed.

## [2026-08-05] correction | Make Pice Components Match Their Reference States

What changed:

- Preserved the direct correction and three focused reference crops for bottom tabs, delivery, and categories.
- Superseded the permanently raised Cart interpretation with an in-bar state model: empty inactive Cart matches other tabs; Cart with items uses a filled circle and badge without protruding.
- Established the compact delivery card and unheaded six-photo category strip as durable Pice conventions.

Files touched:

- `raw/sources/2026-08-05-pice-component-state-correction.md`
- `raw/assets/2026-08-05-pice-bottom-tab-state-reference.png`
- `raw/assets/2026-08-05-pice-delivery-bar-reference.png`
- `raw/assets/2026-08-05-pice-category-strip-reference.png`
- `wiki/sources/pice-home-ui-direction.md`
- `wiki/projects/livelycura-pice-app.md`
- `index.md`
- `log.md`

Verification:

- Empty and two-item Cart states were captured in the iOS Simulator; the two-item circle and badge stay inside the bar.
- Focused reference and implementation crops were placed in one comparison artifact.
- TypeScript, Prettier, `git diff --check`, Expo web export, and the canonical vault validator passed.

## [2026-08-05] verification | Correct And Visually Verify The Pice Home Composition

What changed:

- Replaced the overlapping floating header with a safe-area header followed by the delivery/search row.
- Recorded the development-only Pice preview menu that preserves the complete home hierarchy when branch data is empty.
- Replaced the unstable animated hero with one stable full-width promotion and verified the corrected screen against both supplied references.

Files touched:

- `wiki/projects/livelycura-pice-app.md`
- `log.md`

Verification:

- A live iOS Simulator capture was placed beside both supplied reference images in one comparison artifact.
- TypeScript, Prettier, and `git diff --check` passed after the correction.

## [2026-08-05] correction | Match Pice Tabs To The References And Remove Background Decor

What changed:

- Preserved the direct correction that the uploaded UI—not the inherited code—controls Pice bottom-navigation composition.
- Superseded the detached-right Cart interpretation with Home, Menu, raised center Cart, and Orders in one full-width rounded bar.
- Established the app-wide prohibition on global patterns and screen/modal background-decoration layers.

Files touched:

- `raw/sources/2026-08-05-pice-ui-correction-bottom-tabs-background.md`
- `wiki/sources/pice-home-ui-direction.md`
- `wiki/projects/livelycura-pice-app.md`
- `index.md`
- `log.md`

Verification:

- Prettier, TypeScript, `git diff --check`, and a fresh Expo web export passed.
- Source search found no remaining runtime imports or renders of `BackgroundDecoration` or `PatternBackground`.
- The canonical vault validator was run after this correction.

## [2026-08-05] design | Establish The Pice Home UI Contract

What changed:

- Preserved the direct Pice home-screen direction and both supplied visual references as raw evidence.
- Recorded the CheckCity-independent home hierarchy, the Home/Menu/Orders plus detached-Cart navigation contract, header-only profile access, and provisional color status.
- Updated the Pice project page and vault index with the implemented design boundary and current verification state.

Files touched:

- `raw/sources/2026-08-05-pice-home-ui-direction.md`
- `raw/assets/2026-08-05-pice-home-ui-reference-1.jpg`
- `raw/assets/2026-08-05-pice-home-ui-reference-2.jpg`
- `wiki/sources/pice-home-ui-direction.md`
- `wiki/projects/livelycura-pice-app.md`
- `index.md`
- `log.md`

Verification:

- The Pice repository passed Prettier, TypeScript, and Expo web export; the export included all five generated food assets.
- The in-app browser blocked the local preview URL, so visual comparison remains pending rather than being reported as passed.
- The canonical vault validator was run after this focused update.

## [2026-08-04] setup | Bootstrap The LivelyCura Pice Food-Ordering App

What changed:

- Preserved the direct request to create Pice as a food-ordering brand distinct from CheckCity.
- Created the Pice project record with its Expo 57 stack, feature ownership, client identity, deployment boundaries, provisional brand state, and verification evidence.
- Indexed the directive Source Record and the new project page.

Files touched:

- `raw/sources/2026-08-04-pice-project-bootstrap-directive.md`
- `wiki/sources/pice-project-bootstrap-directive.md`
- `wiki/projects/livelycura-pice-app.md`
- `index.md`
- `log.md`

Verification:

- The Pice repository passed dependency installation, TypeScript, Prettier, Expo public-config evaluation, locally mapped dependency compatibility, web export, and a local HTTP 200 startup check.
- The independent Git repository is clean on `main` at root commit `56c4f7e` with no remote configured.
- The vault canonical validator was run after the focused update.

## [2026-08-02] correction | Make Call Center Root Category Filters Descendant-Aware

What changed:

- Corrected the selector convention: exact category matching uses `categoryIds`, while the root-category browser uses slug-backed `categoryPaths` so products assigned to children are included.
- Recorded the failed intermediate state where a root `_id` was valid but too narrow for root browsing.
- Updated the Call Center project page and vault index to reflect the corrected request semantics.

Files touched:

- `wiki/sources/call-center-product-category-filter-contract.md`
- `wiki/projects/call-center-web-app.md`
- `index.md`
- `log.md`

Verification:

- The focused category-filter regression and all 32 frontend tests passed.
- Frontend lint, TypeScript compilation, and the Vite production build passed.

## [2026-08-01] maintenance | Make Call Center Product Grid Panel-Responsive

What changed:

- Preserved the requested `base: 1`, `sm: 3`, `md: 3`, `lg: 4`, and `xl: 5` product-grid progression.
- Recorded that these breakpoints are evaluated against the draggable Products panel rather than the browser viewport.
- Linked the source evidence into the Call Center project page and vault index.

Files touched:

- `raw/sources/2026-08-01-call-center-product-grid-container-responsiveness.md`
- `wiki/sources/call-center-product-grid-container-responsiveness.md`
- `wiki/projects/call-center-web-app.md`
- `index.md`
- `log.md`

Verification:

- The focused container-query regression passed.
- Frontend lint and the Vite production bundle passed; the repository-wide TypeScript step remains blocked by the existing product-family test/export mismatch.

## [2026-08-01] maintenance | Record Call Center Category Filter Contract

What changed:

- Preserved the backend distinction between ID-backed `categoryIds` and slug-backed `categoryPaths` product filters.
- Recorded that the Call Center category selector uses category `_id` values and must clear the alternate path field.
- Linked the new source evidence into the Call Center project page and vault index.

Files touched:

- `raw/sources/2026-08-01-call-center-product-category-filter-contract.md`
- `wiki/sources/call-center-product-category-filter-contract.md`
- `wiki/projects/call-center-web-app.md`
- `index.md`
- `log.md`

Verification:

- The focused frontend category-filter regression passed.
- Frontend lint and the Vite production bundle passed; the repository-wide TypeScript step remains blocked by an unrelated existing product-family test/export mismatch.

## [2026-08-01] correction | Keep TypeScript Service Control Flow Explicit

What changed:

- Recorded that chained or nested conditional expressions must not orchestrate backend service workflows.
- Recorded that loading, validation, calculation, and document construction belong in documented, domain-owned helpers.
- Reinforced the existing typed data-object parameter convention.

Files touched:

- `raw/sources/2026-08-01-typescript-service-conditional-flow-decision.md`
- `wiki/sources/typescript-service-conditional-flow-decision.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Verification:

- Direct delivery-task creation-helper coverage passed 12 of 12 tests; the focused courier agreement, creation, and order-link set passed 74 of 74.
- The full backend command passed 615 unit files/3,110 tests and 50 integration files/344 tests.
- Backend TypeScript build and lint passed after the final test changes.

## [2026-07-31] correction | Group And Isolate Backend GraphQL Tests

What changed:

- Recorded that GraphQL tests live under their owning domain folder rather than as feature-specific files at the GraphQL test root.
- Recorded that backend unit tests must not read sibling frontend/mobile repositories that happen to exist in the local workspace.
- Recorded executable-schema and Shield-map contracts as the backend-owned courier and order-dispatch coverage boundary.

Files touched:

- `raw/sources/2026-07-31-livelycura-backend-graphql-test-organization-decision.md`
- `wiki/sources/livelycura-backend-graphql-test-organization-decision.md`
- `wiki/projects/livelycura-backend.md`
- `index.md`
- `log.md`

Verification:

- Focused courier and order-dispatch GraphQL tests passed 96 of 96.
- The formerly failing CI unit shard 2/4 passed 152 files and 696 tests.
- Backend lint and build passed.
- Vault validation was run after this update.

## [2026-07-31] maintenance | Record Bora Authentication And Wallet Security Redesign

What changed:

- Recorded canonical unique email/phone persistence, dual-channel signup ownership verification, phone/password plus email-OTP sign-in, and challenge-ID verification/resend.
- Recorded shared adaptive cooldowns, hashed signup-IP throttling, immutable wallet destinations, and resource-bound SMS verification for pending mobile-money wallets.
- Superseded stale claims about process-local-only throttling and unawaited post-readiness migrations; startup now fails closed before index creation, listening, and crons.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Verification:

- Fresh Bora `yarn run check` passed formatting, TypeScript, 83 test suites/396 tests, and the production dependency-audit gate.
- Repository `git diff --check` passed; live email/SMS delivery and deployment against legacy production data remain external checks.

## [2026-07-31] decision | Keep Missing-Price POS Products Visible But Unsellable

What changed:

- Recorded that the POS displays a missing facility price as zero instead of replacing it with an instructional message.
- Recorded that the cart action remains disabled until a persisted facility price exists.
- Preserved configured zero-price products as valid sellable products by distinguishing them through facility-price identity rather than numeric value.

Files touched:

- `raw/sources/2026-07-31-livelycura-pos-missing-price-decision.md`
- `wiki/sources/livelycura-pos-missing-price-decision.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `index.md`
- `log.md`

Verification:

- Confirmed `PosProductCard` displays zero, disables its cart action without a facility-price ID, and does not invoke the add callback from the disabled card.
- The focused `PosProductCard` suite passed 2 of 2 tests.

## [2026-07-31] repair | Preserve Bora Brand Text In Gmail iOS Dark Mode

What changed:

- Recorded that Gmail iOS full inversion changed light header/footer text to dark while the navy gradient remained fixed, producing unreadable dark-on-navy branding.
- Added the durable compatibility contract: the email body marker, Gmail-targeted selectors, navy gradient, and nested `screen`/`difference` blend wrappers must stay together.
- Limited the workaround to header/footer light text so existing light mode and the otherwise coherent dark content design remain unchanged.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `log.md`

Verification:

- Compared both user-supplied Gmail iOS screenshots with the compiled React Email output and confirmed the failure was full-invert text behavior, not responsive layout.
- Verified the Gmail compatibility regression red before implementation and green afterward.
- Confirmed compiled HTML retained two blend-wrapper pairs and the Gmail selector, and browser rendering introduced no black fallback blocks.
- Bora passed `yarn run check` with formatting, build, 70 suites/349 tests, and the production audit gate.
- Vault validation was run after this update.

## [2026-07-31] repair | Correct Bora Hubtel Gateway Mismatch

What changed:

- Corrected the durable Hubtel contract from `sms.hubtel.com` to the user-verified `smsc.hubtel.com` simple-message GET endpoint.
- Recorded that the failing and known-working requests differed in both hostname and Client ID even though their path and query-field shapes matched.
- Recorded that both gateways exist but produce distinct status-`100` responses, so they must not be treated as interchangeable.
- Preserved allowlisted provider diagnostics and removed temporary raw Axios console serialization that exposed credentials, recipient, and OTP content.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Verification:

- Used deliberately invalid probe credentials rather than replaying exposed live values or sending another SMS.
- Verified both endpoint and no-console-log regressions red before their fixes and green afterward.
- Bora passed the focused Hubtel test and `yarn run check` with formatting, build, 70 suites/348 tests, and the production audit gate.
- Vault validation was run after this update.

## [2026-07-31] repair | Preserve Legacy Order Reads After Remittance Field Addition

What changed:

- Recorded the failure cause: old delivery tasks returned `null` for the new non-null `cashRemittanceAmount`, which nulled the linked task and prevented ERP order reads.
- Recorded the no-migration compatibility rule: use the persisted amount when present, otherwise derive order-owned remittance from COD less delivery fee or default a manual task to full COD.

Files touched:

- `wiki/projects/livelycura-backend.md`
- `log.md`

Verification:

- Confirmed the exact GraphQL nullability error in the live backend log rather than attributing the page failure to the adjacent transient cron timeout.
- Added focused service and GraphQL field-resolver coverage and reran the backend build.
- Vault validation was run after this update.

## [2026-07-30] decision | Make Courier Remittance Receiver-Confirmed

What changed:

- Recorded that the rider never confirms their own cash handover: the courier provider confirms rider receipt, and the requesting business confirms direct or final receipt.
- Recorded separate `cashOnDeliveryAmount` and `cashRemittanceAmount` contracts; order-owned COD remits `order.total - order.deliveryFee`, leaving the delivery price with the rider.
- Recorded that Orders-only businesses confirm through entity-scoped `orders.update`, while Courier Mobile presents remittance as read-only pending/confirmed history.

Files touched:

- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/livelycura-courier-mobile.md`
- `index.md`
- `log.md`

Verification:

- Reread the live project pages, index, and log immediately before the focused edits.
- Current backend, portal, and Courier Mobile implementations and focused tests were checked against the recorded boundary.
- Vault validation was run after this update.

## [2026-07-30] decision | Keep Courier Pickup Codes In Authorized ERP Views

What changed:

- Recorded that pickup verification codes are generated idempotently when an assigned route becomes ready and are not sent by SMS.
- Recorded that only authorized ERP order/task viewers can read the code, while rider and other clients receive no code.
- Recorded the presentation boundary: existing full-order details, the order pipeline drawer, and per-stop courier task routes show pending codes; Courier Mobile has no pickup resend action, while drop-off delivery remains separate.

Files touched:

- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/livelycura-courier-mobile.md`
- `index.md`
- `log.md`

Verification:

- Reread the live project pages, index, and log immediately before the focused edits.
- Current backend, portal, and Courier Mobile implementations were checked against the recorded boundary.
- Vault validation was run after this update.

## [2026-07-30] maintenance | Record Hubtel Credential Rejection And Log Containment

What changed:

- Recorded that Hubtel HTTP 400/provider status `100` proves the simple-message request reached the provider but the supplied Messaging/SMS Client ID was not recognized.
- Recorded the required incident response: rotate the exposed pair, replace both staging values together, purge or restrict external log copies, redeploy, and run one controlled delivery without reusing leaked values.
- Recorded the code containment boundary: retain the current LivelyCura transport while logging only allowlisted error type/code, HTTP status, and provider status metadata—never the raw Axios error, credential-bearing URL, recipient, OTP, or message.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `log.md`

Verification:

- Reread the live Bora project page, index, and log immediately before the focused edits.
- Bora passed 17 focused notification tests and `yarn run check` with formatting, build, 70 suites/348 tests, and the production audit gate.
- Vault validation was run after this update.

## [2026-07-30] maintenance | Record Call Center Product Picker Fallback

What changed:

- Recorded that the opened catalog product, not any configured family sibling, determines whether the modal shows family-dimension options.
- Recorded the empty-`familyConfig` fallback to local size/preferences and the mixed-family regression case reported for Jollof Mini Bucket products.
- Corrected stale test-suite status: the focused product regression, lint, and build pass, but the current app-router test emits cross-realm `AbortSignal` rejections and keeps the full run nonzero despite passing assertions.

Files touched:

- `wiki/projects/call-center-web-app.md`
- `index.md`
- `log.md`

Verification:

- Reread the live project page, index, and log immediately before the focused edits.
- Repository verification passed the focused product test, lint, production build, and `git diff --check`; the isolated app test reproduced the unrelated full-suite blocker.
- Vault validation was run after this update.

## [2026-07-30] maintenance | Preserve Live References And Record Bora Notification Contracts

What changed:

- Strengthened the cross-project rule that a named live sibling implementation and newer user edits outrank earlier agent-authored code; agents must reread and compare the exact current reference before editing.
- Recorded Bora's shared React Email Tailwind layout, explicit dark-mode palette and navy anti-inversion fallback for email headers/footers.
- Recorded the LivelyCura-compatible Hubtel simple-SMS GET/query contract and the requirement to keep credential-bearing URLs and raw request errors out of logs.

Files touched:

- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Verification:

- Reread the live manual, Bora project page, index, and log immediately before the focused edits.
- Bora verification passed 14 focused notification tests, compiled HTML dark-mode inspection, build, formatting, 70 full suites/348 tests, and the production audit gate; live Hubtel staging delivery remains unexercised locally.
- Vault validation was run after this update.

## [2026-07-29] maintenance | Record Call Center Account And Product UI Boundaries

What changed:

- Recorded separate feature ownership for agent-account UI and active-brand switching, plus the protected `/account` route and user-menu hierarchy.
- Recorded bounded scrolling for growing product choices, the accessible grid/list segmented control, and resilient active-brand logo rendering.
- Added authenticated mock-backed browser evidence for the account menu/page, logo fallback, twelve-size picker, and unauthenticated account redirect.

Files touched:

- `wiki/projects/call-center-web-app.md`
- `log.md`

Verification:

- Reread both live notes immediately before the focused edits.
- Repository verification passed with 22 tests, lint, production build, and `git diff --check`; browser smoke checks exercised the changed UI without JavaScript errors.
- Vault validation was run after this update.

## [2026-07-29] maintenance | Record Call Center Multi-Brand Account Boundary

What changed:

- Recorded the self-scoped account query, suspended-brand limbo gate, same-token tenant switching, and local/server logout behavior.
- Established explicit tenant arguments and tenant-isolated query keys for shared catalog reads including family variants, plus cart/filter/query-cache invalidation and authenticated-layout remounting after a switch.
- Recorded fail-closed reconciliation for ambiguous switch responses, fail-soft suspended-login preservation, complete error-screen logout cleanup, transport-level 401 propagation, and blocking unsuccessful self-read envelopes without recursive 403 refetch.
- Superseded the historical nonzero full-test result with current lint, 22-test, production-build, and unauthenticated browser verification evidence while retaining the unexercised authenticated staging boundary.

Files touched:

- `wiki/projects/call-center-web-app.md`
- `index.md`
- `log.md`

Verification:

- Reread the live project page, index, and log before the focused edits.
- Repository checks passed with `yarn lint`, `yarn test --run`, and `yarn build`; the local login route rendered without JavaScript errors.
- `python3 scripts/wiki_tool.py check` was run after the vault update.

## [2026-07-29] convention | Enforce One GraphQL Operation Per Hook

What changed:

- Established that each GraphQL operation hook owns exactly one query, mutation, or subscription.
- Required separate hook files for separate operations, with composition at the screen or component boundary.
- Rejected hooks that combine queries, mutations, or subscriptions even when one feature consumes them together.

Files touched:

- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Verification:

- Reread the live manual, index, and log before the focused edits.
- `python3 scripts/wiki_tool.py check` passed after the update.

## [2026-07-29] convention | Replace Courier Task Polling With Lifecycle Events

What changed:

- Replaced the temporary polling guidance with an authorized, task-scoped GraphQL lifecycle subscription.
- Established one silent screen-focus refetch as the recovery path for missed events.
- Required task-detail loading skeletons to remain initial-load-only so OTP, proof, payment, and handover state stays mounted.

Files touched:

- `wiki/projects/livelycura-courier-mobile.md`
- `index.md`
- `log.md`

Verification:

- Reread the live project, index, and log before the focused edits.
- `python3 scripts/wiki_tool.py check` passed after the update.

## [2026-07-28] convention | Keep Courier Verification Stable During Synchronization

What changed:

- Recorded that task polling and refetching must preserve populated task content instead of showing the initial-loading skeleton.
- Established that OTP, proof, payment, and handover workflows remain mounted while task data synchronizes.
- Required nonessential task polling to pause while those rider inputs are active.

Files touched:

- `wiki/projects/livelycura-courier-mobile.md`
- `index.md`
- `log.md`

Verification:

- Reread the live project, index, and log before the focused edits.
- `python3 scripts/wiki_tool.py check` passed after the update.

## [2026-07-28] convention | Make System Provider Own Courier Rider Refresh

What changed:

- Recorded that authenticated rider mutations refetch and await the active `System` query.
- Established the System provider’s Redux user snapshot as the canonical rider state for Station status and task-action guards.
- Rejected feature-local availability state that can contradict the authenticated delivery agent.

Files touched:

- `wiki/projects/livelycura-courier-mobile.md`
- `index.md`
- `log.md`

Verification:

- Reread the live project, index, and log before the focused edits.
- `python3 scripts/wiki_tool.py check` passed after the update.

## [2026-07-28] convention | Tighten TypeScript And GraphQL Function Boundaries

What changed:

- Added the durable rule that related function parameters travel through one domain-owned typed data object rather than positional arguments.
- Added the GraphQL rule that root operations needing multiple client values expose one generated input-object argument and use generated resolver argument types.
- Added the boundary rule that domain services never receive `GraphqlContext`; GraphQL adapters extract and pass only the specific actor and scope values each service requires.
- Kept authorization and business logic in services behind thin resolvers.

Files touched:

- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Verification:

- Reread the live files before the focused edits and preserved existing entries.
- `python3 scripts/wiki_tool.py check` passed after the update.

## [2026-07-22] maintenance | Add Vault Command And Audit Tooling

What changed:

- Added `scripts/wiki_tool.py` as the unified entry point for canonical validation, advisory audit, and combined checks.
- Added a standard-library-only, read-only semantic/provenance audit with text, JSON, and explicit strict modes.
- Added an executable but inactive `.githooks/pre-commit` hook that runs the non-strict combined check when a user opts into `core.hooksPath`.
- Registered five automation files in schema v4 and connected command usage to the vault authority, workflows, lint checklist, local skills, index, and welcome page.

Files touched:

- `scripts/wiki_tool.py`, `scripts/audit_vault.py`, `scripts/validate_vault.py`, and `scripts/README.md`
- `.githooks/pre-commit`
- `AGENTS.md`, `welcome.md`, `index.md`, and `log.md`
- `schema/README.md`, `schema/workflows.md`, `schema/lint-checklist.md`, and `schema/vault-structure.json`
- `.agents/skills/vault-maintenance/SKILL.md` and `.agents/skills/llm-wiki-lint/SKILL.md`

Verification:

- `python3 scripts/wiki_tool.py check` passed canonical validation with five registered automation files and reported 11 advisory audit findings separately without modifying the vault.
- JSON output parsed, strict audit and strict combined modes exited 1 as documented, and the wrapper passed when invoked outside the vault root.
- The optional hook was executable and passed while `core.hooksPath` remained inactive.
- The read-only hash was unchanged across an audit run; `git diff --check` passed and no raw evidence changed.

## [2026-07-22] maintenance | Add Obsidian Graph Color Groups

What changed:

- Replaced the single schema-only graph group with nine folder-based color groups for projects, concepts, entities, questions, syntheses, Source Records, raw evidence, schema, and templates.
- Preserved the live graph's existing filter, display, force, zoom, orphan, and attachment settings.
- Linked the graph configuration from the maintenance section of `index.md` so the visual taxonomy is discoverable.

Files touched:

- `.obsidian/graph.json`
- `index.md`
- `log.md`

Verification:

- `jq` parsed the configuration and confirmed all nine expected group queries in order.
- `python3 scripts/validate_vault.py` passed with nine local skills, 63 of 63 raw sources covered, 56 of 56 Source Records indexed, and 885 checked wikilinks.
- `git diff --check` passed and no raw evidence changed.

## [2026-07-22] maintenance | Add LLM Wiki Operation Skills

What changed:

- Added repository-owned `llm-wiki-ingest`, `llm-wiki-query`, and `llm-wiki-lint` skills with generated `agents/openai.yaml` metadata.
- Kept `vault-maintenance` as the sole shared mutation and validation foundation; no competing maintenance skill was added.
- Registered all nine required local skills and documented the selection boundaries between ingest, query, lint, and maintenance.
- Linked each canonical operating workflow to its matching skill without moving authority out of `AGENTS.md` or `schema/`.

Files touched:

- `.agents/skills/llm-wiki-ingest/`, `.agents/skills/llm-wiki-query/`, and `.agents/skills/llm-wiki-lint/`
- `.agents/skills/README.md`, `AGENTS.md`, `index.md`, `welcome.md`, and `log.md`
- `schema/local-skills.md`, `schema/vault-structure.json`, and `schema/workflows.md`

Verification:

- The skill creator's `quick_validate.py` passed for all three skills; each generated `agents/openai.yaml` parsed and exposed the intended `$skill-name` default prompt.
- `python3 scripts/validate_vault.py` passed with nine validated local skills, 63 of 63 raw sources covered, 56 of 56 Source Records indexed, 96 wiki pages, and 885 checked wikilinks.
- Separate disposable-vault forward tests confirmed the ingest evidence/record/index/log chain, a read-only query, and a read-only lint report that separated structural validation from semantic findings.
- Local Markdown links resolved, the focused secret scan returned no findings, `git diff --check` passed, and no raw evidence changed.
- The unrelated `.obsidian/graph.json` change was preserved and excluded from this scoped commit; no push was performed.

## [2026-07-22] maintenance | Tighten Raw Evidence And Source Record Model

What changed:

- Kept `raw/sources/` as immutable evidence and retained `wiki/sources/` as the stable curated layer, now named Source Records throughout active navigation and operating guidance.
- Defined Source Records as concise provenance and retrieval nodes containing decision-relevant claims, connections, tensions, and questions rather than copies of exhaustive raw evidence.
- Applied the concision rule prospectively and to records when otherwise touched; no existing Source Record was bulk-rewritten.
- Added schema-v3 policy for required raw references, complete raw coverage, index connections, aggregation, shared evidence, and permitted direct raw citations.
- Extended the canonical validator to enforce the policy and report raw/source coverage counters.

Files touched:

- `AGENTS.md`, `welcome.md`, `index.md`, and `log.md`
- `_template/source-summary-template.md` and `.agents/skills/vault-maintenance/SKILL.md`
- Source-model documentation and policy under `schema/`
- `scripts/README.md` and `scripts/validate_vault.py`
- The source architecture, ingest/query/lint, Codex harvest, and first-ingest guidance pages

Verification:

- `python3 scripts/validate_vault.py` passed with 63 of 63 raw files covered, 56 of 56 Source Records indexed, 64 record-to-raw relationships, five aggregated records, one shared-evidence case, 96 wiki pages, and 885 checked wikilinks.
- Isolated temporary-vault tests correctly rejected an orphan raw file, a missing raw target, and an unindexed Source Record; a positive case also resolved a raw filename containing spaces. The temporary copies were removed afterward.
- Local Markdown links resolved, the focused secret-assignment scan returned no findings, and `git diff --check` passed.
- No file under `raw/sources/` changed; the concurrent `.obsidian/graph.json` change was preserved and excluded from this maintenance commit.

## [2026-07-22] maintenance | Correct Vault Operations Documentation Ownership

What changed:

- Moved the schema reference, workflow guidance, naming conventions, lint checklist, and local-skill documentation out of `wiki/concepts/` and into their canonical `schema/` ownership layer.
- Kept the six actual skill implementations under `.agents/skills/` and linked the schema-layer skill catalog directly to them.
- Registered all five schema documents in `schema/vault-structure.json` and extended the canonical validator to require both their files and exact `index.md` connections.
- Removed the five duplicate concept pages and updated the architecture, workflow overview, personal operating manual, scripts guide, skills catalog, and index to point to the canonical schema documents.
- Corrected the durable rule: vault additions belong in their canonical layer and must be indexed; being tracked in the wrong layer is insufficient.

Files touched:

- `AGENTS.md`, `index.md`, and `log.md`
- `schema/README.md`, `schema/workflows.md`, `schema/naming-conventions.md`, `schema/lint-checklist.md`, `schema/local-skills.md`, and `schema/vault-structure.json`
- `scripts/README.md` and `scripts/validate_vault.py`
- `.agents/skills/README.md`
- `wiki/concepts/raw-source-wiki-schema-architecture.md`, `wiki/concepts/ingest-query-lint-workflows.md`, and `wiki/syntheses/personal-operating-manual.md`
- Removed the five superseded `wiki/concepts/` operations-reference pages.

Verification:

- `python3 scripts/validate_vault.py` passed with 96 wiki pages, 885 checked wikilinks, five registered schema documents, five schema-document index links, six configured templates, and six validated local skills.
- All local Markdown links in the changed documentation resolved, the focused secret-assignment pattern scan returned no findings, and `git diff --check` passed.
- The concurrent `.obsidian/graph.json` change was preserved and excluded from this correction commit.

## [2026-07-22] maintenance | Add Vault Operations Reference Pages

What changed:

- Corrected the distinction between tracked repository infrastructure and first-class vault knowledge.
- Added five linked concept pages covering the vault schema, maintenance workflow, naming conventions, lint checklist, and project-local Agent Skills.
- Connected the detailed pages to the existing architecture and ingest/query/lint overview notes instead of creating competing ownership.
- Added all five pages to `index.md`, with schema and workflow guidance also exposed under Start Here and every requested topic exposed under Maintenance.
- Recorded the durable preference that “add to the vault” requires linked, indexed wiki content; tracked infrastructure files alone are insufficient.

Files touched:

- `wiki/concepts/vault-schema-reference.md`
- `wiki/concepts/vault-workflow-guide.md`
- `wiki/concepts/vault-naming-conventions.md`
- `wiki/concepts/vault-lint-checklist.md`
- `wiki/concepts/project-local-agent-skills.md`
- `wiki/concepts/raw-source-wiki-schema-architecture.md`
- `wiki/concepts/ingest-query-lint-workflows.md`
- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Schema documentation, workflow guidance, naming rules, lint completion checks, and local-skill guidance are now visible and navigable as durable Obsidian knowledge, not only as repository implementation files.

Verification:

- `python3 scripts/validate_vault.py` passed with 101 wiki pages, 934 checked wikilinks, six configured templates, and six validated local skills.
- Git whitespace checks passed before commit review.
- A concurrent `.obsidian/graph.json` change was preserved but excluded from this maintenance commit.

Follow-ups:

- Consider automating orphan and duplicate-stem reporting only after the semantic rules are agreed.

## [2026-07-21] ingest | Frozen Non-Subagent Hermes Ledger Complete — 130/130

What changed:

- Classified the final ten populated non-subagent exact IDs: six default-profile Bora wallet/auto-top-up continuations, two misleadingly titled Bora backend records, and two generic-titled Altin Partner Mobile records.
- Closed the frozen non-subagent exact-ID ledger at 130/130; no direct exact IDs remain pending.
- Preserved three concise reports and created three schema-v2 source summaries with corrected project attribution.
- Promoted owner-scoped wallet/provider boundaries, canonical lookup and auto-top-up eligibility, Bora session/release closure, Altin Apps/module ownership, and shared-list-versus-feature ownership.
- Recorded remaining current tensions: ownerless internal auto-top-up fallback, Bora logger/deposit/email defects, deleted historical hardening plan, Altin empty-data shells, and inactive rejected generic module files.
- Kept the separate 90-record `source='subagent'` population explicitly unreconciled and did not start it automatically.

Files touched:

- Three immutable raw reports and three schema-v2 source summaries
- Bora backend and Altin Partner Mobile project pages
- Software-development manual, harvest-status synthesis, `index.md`, and `log.md`

Verification:

- Manual privacy review passed for all three preserved reports and three source summaries; no credentials, private payloads, transcript dumps, system prompts, environment values, or secret values were retained.
- An automated privacy-pattern script was blocked by execution consent and was not retried or bypassed.
- `python3 scripts/validate_vault.py` passed with 96 wiki pages, 885 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- No current project command, build, test, service, database mutation, migration, provider call, deployment, repository mutation, commit, push, or vault publication was performed centrally.

Follow-up:

- Reconcile the 90 frozen `source='subagent'` records against their parents only when explicitly resumed.

## [2026-07-21] ingest | Bora Quality And Deployment Closure 51–52

What changed:

- Classified the final two substantive coder-profile Bora continuations, advancing the frozen exact-ID ledger from 118 to 120 of 130 and leaving 10.
- Promoted exact closure for common-domain ownership, uppercase persisted enums plus migration, complete JSDoc/AST-backed checks, deliberate catch outcomes, and layered deployment evidence.
- Preserved the startup/migration race, current unchanged-rethrow violations, and exact-record boundary that #52 did not implement Sentry despite later dirty-tree Sentry source.
- Independently reconciled the final ten pending exact IDs twice; both methods returned the same three families.

Files touched:

- One immutable raw report and one schema-v2 source summary
- Bora backend project page
- Harvest-status synthesis, `index.md`, and `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 93 wiki pages, 863 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- No current project command, build, test, service, database mutation, migration, provider call, deployment, repository mutation, commit, push, or vault publication was performed centrally.

Follow-up:

- Audit the final six default Bora, two Partner Mobile Setup, and two Casual Greeting/Altin continuations.

## [2026-07-21] ingest | Bora Runtime And Payment Safety 36–50 — Fast Mode

What changed:

- Classified fifteen consecutive substantive Bora records, advancing the frozen exact-ID ledger from 103 to 118 of 130 and leaving 12.
- Merged three concise reports into one source covering runtime restoration, scoped filter sanitization, BCL/Paystack transaction boundaries, webhook inboxes, reconciliation, session families, and enum/interface ownership.
- Preserved reversed control-removal work, rejected GO claims, the current successful-finalization state-guard regression, and the missing BCL idempotency/status-lookup dependency.
- Added one reusable scoped-filter-sanitization rule.
- Continued in fast durable-knowledge mode without replay arithmetic or exhaustive intermediate-test timelines.

Files touched:

- Three immutable raw reports and one schema-v2 source summary
- Bora backend project page and software-development manual
- Harvest-status synthesis, `index.md`, and `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 92 wiki pages, 855 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- No current project command, build, test, service, database mutation, migration, provider call, deployment, repository mutation, commit, push, or vault publication was performed centrally.

Follow-up:

- Audit final Bora continuations `20260718_035439_fd6fd5` and `20260718_042843_74753d`, then regenerate the remaining ten candidates.

## [2026-07-21] ingest | Bora Authentication And Session Hardening 21–35 — Fast Mode

What changed:

- Classified fifteen consecutive substantive Bora records, advancing the frozen exact-ID ledger from 88 to 103 of 130 and leaving 27.
- Merged three concise reports into one source covering hash-only OTPs, atomic attempts, transactional login, rejected challenge IDs, refresh rotation, JWT constraints, secret hygiene, and structured redaction.
- Preserved unresolved operator obligations for likely historical credentials and the non-transactional password-reset/session-family revocation boundary.
- Added one reusable rule requiring every transport for one security operation to delegate to one owning service with transport-level regression coverage.
- Continued in fast durable-knowledge mode without replay arithmetic or exhaustive intermediate-test timelines.

Files touched:

- Three immutable raw reports and one schema-v2 source summary
- Bora backend project page and software-development manual
- Harvest-status synthesis, `index.md`, and `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 91 wiki pages, 846 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- No current project command, build, test, service, database mutation, migration, provider call, deployment, repository mutation, commit, push, or vault publication was performed centrally.

Follow-up:

- Continue the verified Bora lineage from `20260717_160904_8adba5` in grouped fast mode.

## [2026-07-21] ingest | Bora Security Hardening Continuations 6–20 — Fast Mode

What changed:

- Classified fifteen consecutive substantive Bora records, advancing the frozen exact-ID ledger from 73 to 88 of 130 and leaving 42.
- Merged three concise audit reports into one source covering principal-bound GraphQL contracts, wallet/provider credential isolation, resolver/service ownership, financial notification isolation, and purpose-aware recovery.
- Preserved historical/current contradictions around wallet key rotation, plaintext credential migration, challenge-index rollout, challenge identity, and process-local rate limiting.
- Added one non-duplicate general communication rule: define necessary abbreviations and project-local shorthand at first use.
- Continued in fast durable-knowledge mode without replay arithmetic or exhaustive intermediate-test timelines.

Files touched:

- Three immutable raw reports and one schema-v2 source summary
- Bora backend project page and software-development manual
- Harvest-status synthesis, `index.md`, and `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 90 wiki pages, 837 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- No current project command, build, test, service, database mutation, migration, provider call, deployment, repository mutation, commit, push, or vault publication was performed centrally.

Follow-up:

- Continue the verified Bora lineage from `20260716_171024_ddce8b` in grouped fast mode.

## [2026-07-21] ingest | Bora Canonical Identity And Authorization Chain

What changed:

- Classified four replay-heavy substantive Bora continuations, advancing the frozen exact-ID ledger from 69 to 73 of 130 and leaving 57.
- Attributed canonical-ID completion, owner-scoped auto-top-up cancellation, principal-bound deposit initialization, public/internal wallet contract separation, and principal-bound investment-account lookup to their exact records.
- Preserved that deposit Fix 17 closes only in the fourth record and that all test/build/codegen counts are historical session outcomes rather than current verification.
- Updated Bora backend/mobile provenance without duplicating operating-manual rules already present.
- Paused further full-message forensic harvesting after user feedback about duration; no successor batch was started.

Files touched:

- One immutable raw report and one schema-v2 source summary
- Bora backend and mobile project pages
- Harvest-status synthesis, `index.md`, and `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 89 wiki pages, 828 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- No project command, build, test, service, database mutation, migration, provider call, deployment, repository mutation, commit, push, or vault publication was performed centrally.

Follow-up:

- Await explicit direction to stop permanently or resume in faster durable-knowledge-only mode.

## [2026-07-21] ingest | Standalone Scope Correction Ownership And ID-Collision Fix

What changed:

- Classified default records `20260721_155121_9e9cc3` and `20260721_162605_759657`, advancing the frozen exact-ID ledger from 67 to 69 of 130 and leaving 61.
- Classified the default cleanup body of `20260721_164555_84be3a` inside a store-qualified composite with +0 exact-ID increment because a different populated coder body under the same ID was already classified.
- Attributed unsupported Standalone writes and the correction request to `155121`, corrective writes and explicitly approved deletions to `162605`, and final log/validation closure to the default `164555` body.
- Corrected active sources so MovieFlix and GoAPI remain placeholders while Let’s Ride is active from later direct Hermes evidence.
- Reframed the 130 denominator as a frozen exact-ID ledger rather than a guaranteed physical-conversation count.
- Preserved all immutable raw manifests and superseded log evidence; restored no deleted page or repository-only rule.

Files touched:

- One immutable raw report and one schema-v2 source summary
- Coverage, scope-correction, Standalone, no-cwd, and Portfolio source summaries
- Harvest-status synthesis, `index.md`, and `log.md`

Verification:

- Direct read-only SQLite checks confirmed coder/default `20260721_164555_84be3a` are different populated bodies with 137 and 103 messages respectively.
- `python3 scripts/validate_vault.py` passed with 88 wiki pages, 818 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- No project command, build, test, service, database mutation, migration, provider call, deployment, repository mutation, commit, push, or vault publication was performed centrally.

Follow-ups:

- Regenerate the pending candidate list from the frozen manifest using store-qualified collision checks.
- Design a future composite-identity recount without silently changing the frozen denominator.

## [2026-07-21] ingest | Portfolio Integration And CompFlow Auth/Payroll/RBAC

What changed:

- Classified seven verified records and advanced coverage from 60 to 67 of 130, leaving 63.
- Resolved Portfolio Batch 1 integration ownership to `20260721_113041_3f113d`; classified `20260721_150209_773080` as interrupted unrelated Standalone reconnaissance with no write/validation closure.
- Classified five CompFlow Backend Authentication continuations, including #6 as a human-intent shell carrying meaningful execution/verification for #5.
- Promoted customer-driven onboarding, Moolre/Paystack provider separation, dual-channel OTP success semantics, mocked-versus-live evidence boundaries, payroll/minor-unit/lifecycle architecture, modular correction, service ownership, RBAC/Shield, and organization lifecycle.
- Preserved unresolved Moolre default, allow-fallback Shield dependency, four retained legacy payroll files, stale Admin contract, and missing final #6 rerun.
- Added reusable provider-test, multi-channel notification, and authorization-map coverage rules to both operating manuals.

Files touched:

- Two immutable raw reports and two schema-v2 source summaries
- Portfolio and CompFlow source/project pages
- Software and bootstrap operating manuals
- Harvest-status synthesis, `index.md`, and `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 87 wiki pages, 800 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- No project command, build, test, service, database mutation, migration, provider call, deployment, application-repository mutation, commit, push, or vault publication was performed centrally.

Follow-ups:

- Audit Standalone correction chain `20260721_155121_9e9cc3` → `20260721_162605_759657` → `20260721_164555_84be3a`.
- Regenerate the remaining candidate list from the frozen manifest with exact session/message verification.

## [2026-07-21] ingest | Reconciliation Closure And Invalid Locator Correction

What changed:

- Classified two valid default-profile records and advanced coverage from 58 to 60 of 130, leaving 70.
- Attributed successful focused C.E.Q.A reconciliation closure to `20260721_032543_0fdcc0` without assigning schema/template or underlying Codex ownership.
- Recorded `20260721_112003_2f277e` as interrupted Portfolio reconnaissance with no integration; its direct successor is the Portfolio write-ownership candidate.
- Directly verified seven selector-supplied IDs against coder and default stores. All had zero session and message rows, are outside the denominator, and contribute +0 coverage.
- Replaced the invalid Backend Auth targets with the verified CompFlow Backend Authentication Setup continuations #2–#6.
- Confirmed no live title match for “Hermes Workspace Memory Setup”; no memory/bootstrap ownership was reassigned.

Files touched:

- Three immutable raw audit reports and two schema-v2 source summaries
- Prior vault-reconciliation source summary
- Harvest-status synthesis
- `index.md` and `log.md`

Verification:

- Direct read-only SQLite checks confirmed all seven selector-supplied locators had zero session and message rows in both coder and default stores.
- Direct title and exact-ID queries confirmed the corrected CompFlow chain and both default Portfolio successors are populated and lineaged.
- `python3 scripts/validate_vault.py` passed with 85 wiki pages, 777 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- No project build, test, service, database mutation, migration, provider, deployment, or native runtime was executed centrally.

Follow-ups:

- Audit default Portfolio successors `20260721_113041_3f113d` and `20260721_150209_773080`.
- Audit verified CompFlow auth continuations `20260711_221940_e79205` through `20260712_155404_4a08ff`.

## [2026-07-21] ingest | Harvest Vault Reconciliation, Product/MLS, And CompFlow Stack

What changed:

- Classified ten unique non-subagent records: one interrupted process-control continuation, five substantive Product/MLS/stock records, and four substantive CompFlow continuations.
- Advanced coverage from 48 to 58 of 130, leaving 72.
- Resolved the unanswered Product lab badge request while preserving current Products-table supersession and missing browser acceptance.
- Promoted item-driven stock/non-stock behavior, BOM-backed bundles, derived purpose, UOM-aware relief, and exact return identity as earlier provenance under the later movement-ledger contract.
- Added the apparent pure-bundle BOM creation guard conflict as an explicit current static tension.
- Promoted CompFlow Client Portal creation, database-managed plans, Apollo feature ownership, fake-contract removal, record-derived tenant scoping, and the registered developer-role migration.
- Preserved current CompFlow contradictions: migrations are not awaited/fail-closed, Admin still queries removed `adminOverview`, plan management is absent, and Atlas health is unknown.
- Recorded that `20260721_031558_72a825` did not integrate C.E.Q.A/Altin or author schema v2; its direct successor remains pending classification.

Files touched:

- Three immutable raw reports and three focused source summaries
- LivelyCura Backend and Pharmacy Portal project pages
- All four CompFlow project pages
- Prior Portfolio/LivelyCura and vault-continuation source summaries
- Software-development, new-project-bootstrap, and harvest-status syntheses
- `index.md` and `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 83 wiki pages, 762 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- The first validation correctly rejected three nonconforming source-summary heading sets; all three were aligned to schema v2 and validation was rerun successfully.
- Repository reconciliation remained static/read-only; no project build, test, service, database, provider, migration, deployment, or native runtime was executed centrally.

Follow-ups:

- Audit default records `20260721_032543_0fdcc0` and `20260721_112003_2f277e`, then Backend Auth Flow chain `20260713_201517_37251f` onward.

## [2026-07-21] ingest | Harvest Vault Reconnaissance, Courier, Portfolio Skills, And MLS Tail

What changed:

- Classified seven unique non-subagent records: one interrupted process-control reconnaissance, two substantive Courier records, and four substantive mixed Portfolio/LivelyCura records.
- Advanced coverage from 41 to 48 of 130, leaving 82.
- Promoted exact sibling implementation transfer, Courier-owned OTP adaptation, restored flat navigation, mounted-layer color normalization, and rounded-border overlays.
- Attributed the accepted equal-card Swiper baseline, six-group Skills foundation, current Skills motion, Featured Projects hover interaction, and background polish to their exact Portfolio records.
- Promoted only the replay-heavy child’s unique LivelyCura MLS-sale fallback and test closure; replayed Portfolio context was not promoted twice.
- Recorded that the default-profile continuation performed reconnaissance only and did not integrate C.E.Q.A Batch 3 or own the six-template/direct-project schema.
- Corrected the stale software-manual statement that Let’s Ride remained only a provenance placeholder.

Files touched:

- Three immutable raw reports and three focused source summaries
- Courier Mobile, Portfolio Client Portal, LivelyCura Backend, and Pharmacy Portal project pages
- Prior Portfolio and vault-continuation source summaries
- Software-development and harvest-status syntheses
- `index.md` and `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 80 wiki pages, 731 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- Repository reconciliation remained static/read-only; no project build, test, service, database, provider, migration, deployment, or native runtime was executed centrally.

Follow-ups:

- Audit default successor `20260721_031558_72a825` and the Product Lab Badge/MLS chain beginning `20260624_123800_8292b3`.

## [2026-07-21] ingest | Harvest Vault Validation, Ride/LivelyCura, And Portfolio Featured Projects

What changed:

- Classified eight unique non-subagent records: one process-control vault continuation, four substantive Ride-titled Let’s Ride/LivelyCura records, two substantive Portfolio Featured Projects records, and one Portfolio replay-only shell.
- Advanced coverage from 33 to 41 of 130, leaving 89. The replay shell contributes no knowledge but counts as fully classified.
- Replaced the Let’s Ride placeholder with direct-Hermes-backed foundation architecture, canonical identity, deliberate domain exclusions, and explicit Mongo/runtime/test/deployment gaps.
- Added earlier direct implementation provenance to LivelyCura’s product-level sale lines, exact COGS, movement-based returns/rollback, migrations, interface ownership, and CI closure without duplicating later canonical rules.
- Added Portfolio Featured Projects architecture, repeated design correction, parent import failure, child import repair, current Swiper supersession, and unresolved visual acceptance.
- Preserved that the vault child validated the inherited five-template transitional model but did not own the later six-template/direct-project schema or complete its reconnaissance harvest.

Files touched:

- Three immutable raw reports and three focused source summaries
- Let’s Ride Backend, LivelyCura Backend, and Portfolio Client Portal project pages
- Existing Portfolio and vault-infrastructure source summaries
- Harvest-status synthesis, `index.md`, and `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 77 wiki pages, 703 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- Current repository reconciliation remained static/read-only; no project build, service, database, provider, migration, deployment, or native runtime was executed centrally.

Follow-ups:

- Audit default-profile successor `20260721_030948_da545b` and continue ordinary non-subagent classification.

## [2026-07-21] ingest | Harvest Stock/Sales 3, Vault Infrastructure, And GraphQL/Bora Chain

What changed:

- Classified four unique non-subagent records: Stock/Sales #3, one default-profile vault continuation, and two substantive GraphQL/Bora records.
- Advanced coverage from 29 to 33 of 130, leaving 97.
- Promoted final historical full-suite reporting, defensive migration diagnostics, Product non-null data repair, unique Pharmacy menu registration, and real Bora portfolio subaccounts with dedicated settlement metadata.
- Added reusable cautions for provider-side-effect migrations: once-after-success is not exactly-once; use stable keyed mapping, provider idempotency, partial-failure reconciliation, redacted output, and rerun tests.
- Added the direct communication correction to disagree plainly when technical reasoning warrants it.
- Preserved unresolved boundaries: LivelyCura startup still swallows migration failures, exact-session vault validation did not pass before compression, and real Paystack provisioning did not complete.

Files touched:

- Three immutable raw reports and three focused source summaries
- Two predecessor source summaries
- LivelyCura Backend, Pharmacy Portal, and Bora Capital Backend project pages
- Personal, software-development, bootstrap, and harvest-status syntheses
- `index.md`
- `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 74 wiki pages, 674 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- Current repository reconciliation remained static/read-only; no project build, provider call, migration, deployment, or native runtime was executed centrally.

Follow-ups:

- Audit default-profile successor `20260721_020029_f66b3b` and identify the separate Ride Ordering Backend chain.

## [2026-07-21] ingest | Harvest Stock/Sales And Bootstrap Continuations

What changed:

- Classified `20260629_193407_346702` as a substantive child continuation and `20260721_001007_1b1aea` as process-control with independent workflow outcomes after replay de-duplication.
- Advanced unique non-subagent coverage from 27 to 29 of 130, leaving 101.
- Promoted exact-cost fixture closure, sale-return identity/index/data/API/client migration, and accepted startup-safe optional native-module loading.
- Preserved historical verification boundaries: the first record compressed before final full-suite reporting, and native runtime was not rebuilt/exercised.
- Added execution provenance for the initial bounded Codex-harvest/bootstrap artifacts and public-vault Git publication while preserving that full archive ingestion remained incomplete.
- Directly verified that requested Portfolio locator `20260627_145719_58520f` is absent from both live stores and the frozen manifest; it was excluded from coverage and promoted no claim.

Files touched:

- Two immutable raw reports and two focused source summaries
- `wiki/sources/hermes-no-cwd-process-triage-batch-1.md`
- `wiki/sources/livelycura-stock-sales-hermes-supplement-1.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/serlp-mobile.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/concepts/codex-project-knowledge-harvest.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 71 wiki pages, 631 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- Live-store verification confirmed the rejected Portfolio locator is absent from coder/default stores and the frozen manifest.

Follow-ups:

- Process direct successors `20260712_183956_816de0` and `20260721_013536_83fcd9` next.

## [2026-07-21] ingest | Complete No-CWD/Home Hermes Batch 1

What changed:

- Integrated five exact no-cwd/home conversation reports from the bounded read-only agent batch.
- Classified three substantive/process records and two duplicates/reference-only records, advancing unique non-subagent coverage from 22 to 27 of 130 and leaving 103.
- Promoted LivelyCura stock/sales knowledge: one active product line per sale, `saleItemId` return identity, exact `lineCost` COGS, compatible stock flags, and runner-owned production migrations.
- Promoted Call Center cached-location operations, provider-session token lifecycle, coordinate naming, estimate normalization, and tooling provenance while preserving the unsupported direct-payment mutation-field claim.
- Mapped the engineering-partner, audit-correction, and shared-brain parent records to existing canonical pages without duplicating knowledge.

Files touched:

- Three immutable raw evidence reports and three focused source summaries
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/serlp-mobile.md`
- `wiki/projects/call-center-web-app.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 69 wiki pages, 602 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- Current project reconciliation remained static/read-only; no repository command was executed during centralized integration.

Follow-ups:

- Process direct child continuations `20260629_193407_346702` and `20260721_001007_1b1aea` before broader ordinary-session triage.

## [2026-07-21] ingest | Harvest Generalized Skills And Courier Recovery Session

What changed:

- Classified coder-profile session `20260622_115444_d37ddc` as substantive.
- Captured the correction that exact project skills and generalized backend/frontend-web/frontend-mobile skills are complementary layers, with source inventories preserving provenance.
- Verified the current active profile exposes the historical generalized baseline and later web additions.
- Promoted Courier Mobile’s minimum-consumer-contract recovery rule and verified the current three-file radii design-system structure.
- Patched the reusable project-skill-import workflow with an explicit cross-project synthesis path.
- Advanced unique non-subagent coverage from 21 to 22 of 130, leaving 108.

Files touched:

- One raw report and one source summary for this session
- `wiki/projects/livelycura-courier-mobile.md`
- `wiki/syntheses/personal-operating-manual.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- Active `project-skill-library-import` skill
- `index.md`
- `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 66 wiki pages, 572 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- Current skill discovery returned six backend, eight frontend-web, and six frontend-mobile skills; current Courier source contains the three-file radii design-system contract.

Follow-ups:

- Integrate the five no-cwd/home reports and continue ordinary continuation chains.

## [2026-07-21] ingest | Harvest LivelyCura Skills, Keks, And Pharmacy Hermes Chain

What changed:

- Classified coder-profile sessions `20260621_010814_92d057` and `20260621_024824_d0e17a` as substantive.
- Recovered the exact 42-skill LivelyCura import workflow and original Keks Chakra v3 report-log fix.
- Preserved the Pharmacy Portal failure history: false first completion, direct user correction, regex corruption, manual restoration, and limited historical verification.
- Reconciled current Pharmacy source: ten matching components import prop contracts from `../interfaces` and use explicit `React.FC<...>` declarations.
- Promoted the reusable rule that every touched file must be reread and relevant checks run; cached/tool-success output and regex bulk edits are not completion proof.
- Advanced unique non-subagent coverage from 19 to 21 of 130, leaving 109.

Files touched:

- One raw report and one source summary for this chain
- `wiki/projects/keks-admin-portal.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 65 wiki pages, 558 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- Current static Pharmacy inspection found ten matching `testRequestDetails` components importing prop contracts from `../interfaces` and using `React.FC<...>`.

Follow-ups:

- Integrate the five no-cwd/home reports and continue the remaining ordinary continuation chains.

## [2026-07-21] ingest | Classify Hermes Short Shell Batch 1

What changed:

- Read three exact two-message coder-profile records directly from the Hermes state store.
- Classified two repeated Keks Chakra v3 completed-fix summaries as reference-only/duplicate and one Portfolio undo request as interrupted with no outcome.
- Added one sanitized raw report and source summary; no project page changed because the Keks rule already existed and the Portfolio request lacked a completed action.
- Advanced unique non-subagent coverage from 16 to 19 of 130, leaving 111 conversations before source-marked subagent triage.

Files touched:

- `raw/sources/2026-07-21-hermes-short-shell-triage-batch-1.md`
- `wiki/sources/hermes-short-shell-triage-batch-1.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Verification:

- `python3 scripts/validate_vault.py` passed with 64 wiki pages, 545 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.

Follow-ups:

- Integrate the five no-cwd/home reports now in progress, then process ordinary continuation chains.

## [2026-07-21] correct | De-duplicate Hermes Coverage Denominator

What changed:

- Reconciled the immutable 225-row audit manifest by exact session ID across coder/default stores.
- Corrected the active interpretation from 132 non-subagent store records to 130 unique non-subagent conversations; five IDs occur in both stores, and three empty coder aliases resolve to populated default conversations.
- Preserved 90 unique `source='subagent'` conversations. Clarified that `parent_session_id` also links ordinary CLI/TUI/Desktop continuations and cannot define subagent status.
- Corrected active coverage from 16 of 132 with 116 remaining to 16 of 130 with 114 remaining. Historical log entries remain unchanged and are superseded by this correction.
- Started a bounded read-only classification of all five no-cwd/home conversations.

Files touched:

- `wiki/sources/hermes-session-coverage-audit-2026-07-21.md`
- `wiki/syntheses/personal-operating-manual.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- Coverage now counts unique user-facing conversation IDs rather than physical store rows and preserves ordinary continuation chains for classification.

Verification:

- `python3 scripts/validate_vault.py` passed with 63 wiki pages, 538 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- Focused active-wiki search found no stale `16 of 132`, `116 primary`, or `131-primary` coverage claims.

Follow-ups:

- Integrate the five no-cwd/home evidence reports, then process the remaining ordinary continuation chains before source-marked subagent triage.

## [2026-07-21] ingest | Harvest Hermes Explicit-Project-CWD Batch 1

What changed:

- Classified 15 previously unprocessed primary Hermes sessions from the coder/default SQLite stores: 13 substantive and two interrupted.
- Added three sanitized raw evidence reports and source summaries for C.E.Q.A/Altin, CompFlow/CheckCity, and Kusantec/Bora without copying transcripts, tool chatter, secrets, private payloads, screenshots, or environment values.
- Added direct Hermes provenance to Altin, Keks, four CompFlow surfaces, CheckCity, and Bora Backend; left Call Center and Bora Mobile unchanged where the exact records supported no new implementation claim.
- Corrected the earlier limited-search claim that no direct C.E.Q.A Hermes implementation session existed.
- Promoted only durable cross-project rules: saved-skill references are file-level checklists, principal identity overrides caller identity, provider-backed reads require ownership checks, and a question is not authorization to edit.
- Advanced the canonical checkpoint from one to 16 of 132 directly classified primary Hermes sessions, leaving 116 primary sessions before parent-aware subagent triage.

Files touched:

- Three raw evidence reports under `raw/sources/`
- Three source summaries under `wiki/sources/`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/projects/keks-admin-portal.md`
- `wiki/projects/compflow.md`
- `wiki/projects/compflow-admin.md`
- `wiki/projects/compflow-client-portal.md`
- `wiki/projects/compflow-backend.md`
- `wiki/projects/livelycura-check-city-app.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/ceqa-altin-project-knowledge-harvest-batch-3.md`
- `wiki/syntheses/personal-operating-manual.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- Direct Hermes evidence now materially contributes to the project pages instead of remaining in temporary session storage, while archive-specific counts and current-versus-historical boundaries remain explicit.

Verification:

- `python3 scripts/validate_vault.py` passed with 63 wiki pages, 538 resolved wikilinks, six configured templates, and all six template-index links.
- `git diff --check` passed.
- Focused stale-claim search found only the intentionally historical “before the audit” statement in the Personal Operating Manual; the active C.E.Q.A absence claim is corrected.
- Repository reconciliation remained read-only. No project build, test, API, provider, database, migration, deployment, or Git-history mutation was performed.

Follow-ups:

- Classify the remaining 116 primary Hermes sessions by actual request/outcome, prioritizing no-cwd records, then triage subagents against their parents.

## [2026-07-21] maintenance | Audit Missing Hermes Conversation Coverage

What changed:

- Audited the coder and default Hermes SQLite session stores read-only after the user challenged the claimed shared-brain coverage.
- Added an immutable metadata-only manifest covering 225 records while excluding message bodies, system prompts, tool payloads, secrets, and private identifiers.
- Recorded 132 primary sessions with user messages, 90 subagent sessions requiring duplicate triage, and only one previously documented direct Hermes project-session promotion.
- Corrected the operating model: the same model, stored session history, profile memory, Codex evidence, and repository inspection do not automatically integrate Hermes knowledge into Obsidian.
- Made substantive Hermes-session evaluation or exact-ID checkpointing an explicit vault rule and started bounded read-only evidence reviews for 15 previously unprocessed explicit-project-cwd sessions.

Files touched:

- `AGENTS.md`
- `raw/sources/2026-07-21-hermes-session-coverage-audit.md`
- `wiki/sources/hermes-session-coverage-audit-2026-07-21.md`
- `wiki/concepts/hermes-obsidian-memory-architecture.md`
- `wiki/syntheses/personal-operating-manual.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- The vault now states the real coverage boundary and carries a resumable Hermes backlog instead of implying that Codex-heavy project pages equal Hermes-history completion.

Verification:

- `python3 scripts/validate_vault.py` passed with 60 wiki pages, 494 checked wikilinks, six configured templates, and all six template-index links.
- Focused scanning of the nine touched audit, source, operating, index, schema, and log files found no private-key blocks, bearer values, credential-bearing database URIs, assigned secret values, or email addresses.
- `git diff --check` passed. The vault already contained substantial unrelated/uncommitted knowledge-base work; this operation did not alter project repositories or Git history.

Follow-ups:

- Reconcile and promote the 15 explicit-project-cwd session reports, then classify the 131-primary-session backlog and triage subagents against their parents.

## [2026-07-21] correct | Retract Repository-Only Conversation-Harvest Claims

What changed:

- Captured the user's direct Hermes correction that a Hermes-conversation harvest requires direct Hermes conversation evidence; filesystem or Git-root discovery may verify conversation-derived claims but cannot independently create them.
- Permanently deleted the unsupported Magical Goodall, mywork Git History Generator, Playground, and Portfolio Mock-up Prototype project pages.
- Replaced the old `cando-backend.md` page with the user-confirmed [[wiki/projects/lets-ride-backend|Let's Ride Backend]] name and reduced it to a provenance-review placeholder.
- Reduced MovieFlix Mobile and GoAPI to identifier-only provenance-review placeholders; removed repository-derived stack, architecture, command, runtime, and convention claims.
- Marked Standalone Projects batch 1 superseded, retracted the false 30-Git-root completion boundary, and removed the unsupported package-script safety rule from both development manuals.
- Added the requested-archive provenance rule to `AGENTS.md`, the Personal Operating Manual, the software-development manual, the harvest checkpoint, and the Codex harvest procedure.
- Preserved immutable raw manifests and prior log entries as an audit trail rather than rewriting history.

Files touched:

- `AGENTS.md`
- `raw/sources/2026-07-21-hermes-conversation-harvest-scope-correction.md`
- `wiki/sources/hermes-conversation-harvest-scope-correction.md`
- `wiki/sources/standalone-projects-project-knowledge-harvest-batch-1.md`
- `wiki/sources/portfolio-project-knowledge-harvest-batch-1.md`
- `wiki/sources/kusantec-bora-project-knowledge-harvest-batch-1.md`
- `wiki/projects/movieflix-mobile.md`
- `wiki/projects/go-api.md`
- `wiki/projects/lets-ride-backend.md`
- Deleted: `wiki/projects/magical-goodall.md`, `wiki/projects/mywork-git-history-generator.md`, `wiki/projects/playground.md`, `wiki/projects/portfolio-mockup-prototype.md`, and `wiki/projects/cando-backend.md`
- `wiki/concepts/codex-project-knowledge-harvest.md`
- `wiki/syntheses/personal-operating-manual.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- Conversation-harvest provenance is now archive-specific: no project page or durable claim may be promoted from repository discovery alone, and Let's Ride Backend is the canonical project name.

Verification:

- `python3 scripts/validate_vault.py` passed with 59 wiki pages, 481 checked wikilinks, six configured templates, and all six template-index links.
- Focused link search found zero active wikilinks to the five removed paths.
- Focused filename search found only `wiki/projects/lets-ride-backend.md` among the old/new filename set.
- The only remaining `Cando Backend` mentions in active wiki pages explicitly identify the old label as renamed or superseded.
- Focused synthesis search found zero remnants of the unsupported package-script safety rule.

Follow-ups:

- Rebuild or expand project knowledge only from directly relevant Hermes conversations in bounded, provenance-preserving batches; inspect repositories afterward only to verify those conversation-derived claims.

## [2026-07-21] ingest | Harvest Standalone Projects Project Knowledge Batch 1

What changed:

- Inventoried the final six discovered Git roots read-only: dirty MovieFlix Mobile, the clean but destructive `mywork` Git-history generator, unborn Playground, empty-commit Magical Goodall, clean GoAPI, and clean Cando Backend.
- Matched active/archived Codex rollout metadata and index shells by direct working directory/title; found zero standalone records and processed zero transcript bodies.
- Explicitly excluded two broad `/Users/acazumah/Documents` rollouts: the indexed harvest session is process control, while the unindexed record remains unassigned rather than guessed.
- Added one sanitized raw manifest, one source summary, and six repository-scoped project pages, including first-class seed pages for the two content-empty repositories.
- Updated the Software Development Operating Manual with the standalone map and completed 30-repository discovery boundary.
- Updated both operating manuals only with the supported reusable safety rule that package-script names do not establish harmless behavior.
- Closed the staged family queue for the repositories and direct historical records discovered on 2026-07-21; no next project-family batch was fabricated.

Files touched:

- `raw/sources/2026-07-21-standalone-projects-project-knowledge-harvest-batch-1.md`
- `wiki/sources/standalone-projects-project-knowledge-harvest-batch-1.md`
- `wiki/projects/movieflix-mobile.md`
- `wiki/projects/mywork-git-history-generator.md`
- `wiki/projects/playground.md`
- `wiki/projects/magical-goodall.md`
- `wiki/projects/go-api.md`
- `wiki/projects/cando-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- The canonical brain now covers all 30 Git roots discovered under the approved scope, while standalone knowledge remains honestly repository-only: empty-project intent, MovieFlix’s dirty state, `mywork` side effects, GoAPI’s prototype limits, and Cando’s naming/foundation gaps are explicit rather than inferred away.

Verification:

- Before this entry, `python3 scripts/validate_vault.py` passed with 62 wiki pages, 486 checked wikilinks, six configured templates, and all six template-index links.
- The approved focused public-vault scan checked 12 touched files and found no credential assignments, private-key blocks, bearer values, credential-bearing database URIs, recognized token/key formats, email addresses, phone-number patterns, or trailing whitespace.
- Git whitespace checks passed.
- Final repository-state checks matched every pre-harvest baseline: MovieFlix retained only its original three modified files at `cf26207fe998`; `mywork`, Magical Goodall, GoAPI, and Cando remained clean at their recorded revisions; Playground remained unborn and empty.
- No project file, dependency, test/build output, service, database, migration, deployment, remote, or Git history was changed.

Follow-ups:

- No project-family batch is pending. On a future rescan, reopen the checkpoint only for a newly discovered Git root or direct historical record, preserving the one-family/eight-record limit.

## [2026-07-21] ingest | Harvest Portfolio Project Knowledge Batch 1

What changed:

- Inventoried five Portfolio Git roots read-only: the dirty/diverged parent launcher, clean backend, clean admin portal, clean client portal, and clean historical mock-up prototype.
- Classified exactly five Codex records: four substantive direct working-directory rollouts and one index-only shell with no surviving rollout or promotable claim.
- Reconciled the initial three-application architecture, app-local Yarn correction, backend/admin/client ownership, project visibility, and repeated Hero/About design corrections against current clean nested revisions.
- Preserved current-versus-historical boundaries: the parent is not a coherent aggregate snapshot; admin restructuring was historically unfinished; test claims are inconsistent and current runners permit empty suites; current client supersedes collage, Build Console, glowing CTA, global rail, and Threads experiments.
- Added one sanitized raw manifest, one source summary, and five repository-scoped project pages.
- Updated the Software Development Operating Manual and New Project Bootstrap Operating Manual only with supported app-boundary, data-backed-claim, feature-ownership, asset, responsive-rail, visibility, and verification rules.
- Closed Portfolio coverage for the discovered set and advanced the checkpoint to Standalone Projects batch 1.

Files touched:

- `raw/sources/2026-07-21-portfolio-project-knowledge-harvest-batch-1.md`
- `wiki/sources/portfolio-project-knowledge-harvest-batch-1.md`
- `wiki/projects/portfolio-workspace.md`
- `wiki/projects/portfolio-backend.md`
- `wiki/projects/portfolio-admin-portal.md`
- `wiki/projects/portfolio-client-portal.md`
- `wiki/projects/portfolio-mockup-prototype.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- Portfolio now has repository-scoped current knowledge and sanitized five-record Codex provenance, with the dirty parent topology and superseded UI states explicit rather than flattened into a false monorepo history.

Verification:

- `python3 scripts/validate_vault.py` passed with 55 wiki pages, 448 checked wikilinks, six configured templates, and all six template-index links.
- Focused validation passed: all five project pages retain required sections, all five record IDs have provenance, exactly one top log entry exists, no trailing whitespace was found, and no assigned sensitive value, private-key block, bearer value, or credential-bearing database URI matched the touched batch files.
- Git whitespace checks passed. The Portfolio parent remained at its pre-harvest 55 status entries and unchanged revision `8621a0286205`; backend, admin, client, and prototype remained clean at their recorded revisions. No project repository was modified.

Follow-ups:

- Resume Standalone Projects batch 1: inventory remaining repositories under `/Users/acazumah/Documents` outside completed named families and process at most the eight most recent direct records after discovery.

## [2026-07-21] ingest | Harvest CompFlow Hermes Project Knowledge Supplement 1

What changed:

- Processed exactly the checkpointed Hermes session `20260710_173537_54b264` from the canonical Hermes state database, using its partial retry dump and targeted logs only as supplemental provenance.
- Preserved the explicit correction from an accidental root monorepo to the existing independent `compflow`, `compflow-admin`, and `compflow-backend` folders with Yarn.
- Reconciled the session’s initial architecture, historical tests/builds, service starts, and HTTP smoke claims against the three first commits and all four clean current CompFlow repositories.
- Recorded current evolution: public plan lookup supersedes the minimal landing scaffold; admin still queries/falls back from scaffold-era `adminOverview`; current backend retains health but no longer exposes `adminOverview`; the later client portal was outside the session.
- Added one sanitized raw manifest and one source summary; updated only the three session-targeted project pages. The client-portal project page remained unchanged.
- Updated the Software Development Operating Manual and New Project Bootstrap Operating Manual only with the supported separate-folder/Yarn provenance and reusable rule that a shared parent folder is not monorepo authorization.
- Closed CompFlow coverage at zero discovered Codex sessions and one processed Hermes session, connected the supplement through `index.md`, and advanced the checkpoint to Portfolio batch 1.

Files touched:

- `raw/sources/2026-07-21-compflow-hermes-project-knowledge-harvest-supplement-1.md`
- `wiki/sources/compflow-hermes-project-knowledge-harvest-supplement-1.md`
- `wiki/projects/compflow.md`
- `wiki/projects/compflow-admin.md`
- `wiki/projects/compflow-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- CompFlow’s independent-repository and Yarn boundaries now have direct user/Hermes provenance, while historical bootstrap verification and current integration drift remain clearly separated.

Verification:

- `python3 scripts/validate_vault.py` passed with 49 wiki pages, 411 checked wikilinks, six configured templates, and all six template-index links.
- Focused secret-pattern scanning found no assigned credential, token, private-key, API-key, client-secret, password, or authorization values in the touched batch notes.
- Git whitespace checks passed. All four CompFlow repositories remained clean and read-only; no repository files, dependencies, generation, tests, builds, services, browser sessions, API calls, databases, migrations, deployments, or Git history were changed during the harvest.

Follow-ups:

- Resume Portfolio batch 1: inventory the family and process at most the eight most recent direct historical records.

## [2026-07-21] ingest | Harvest C.E.Q.A/Altin Project Knowledge Batch 3

What changed:

- Rechecked the three C.E.Q.A repositories read-only at their unchanged clean branches/base commits and processed exactly the checkpointed final five records.
- Reconciled Keks standalone launchpad ownership, accessible button semantics, shared System/Dark/Light state, reduced-motion behavior, and responsive employee-hero ownership.
- Reconciled call-center branch changes and line repricing, fulfillment-state invalidation, exact-location/search/map synchronization, MoMo order search, delivery totals, import boundaries, and threshold-discount calculation.
- Preserved three unresolved current tensions: Announcements metadata without an active route, mixed same-feature call-center imports, and uncertain backend role authorization for the Altin estimate flow.
- Added one sanitized raw evidence manifest and one source summary; updated the supported Keks and Call Center project pages and added repository-only current-state corrections to Altin without inventing session evidence.
- Reconciled Hermes history: found no direct C.E.Q.A implementation session, corrected stale Keks deployment and call-center lint claims, and checkpointed the newly discovered CompFlow session `20260710_173537_54b264` as a separate one-session supplement.
- Updated the two operating manuals only with supported reusable accessibility, shared-theme, alias/import, dependent-state, and pricing rules.
- Closed C.E.Q.A/Altin at 21 of 21 classified Codex records, advanced the immediate checkpoint to the CompFlow Hermes supplement before Portfolio batch 1, and connected batch 3 through `index.md`.

Files touched:

- `raw/sources/2026-07-21-ceqa-altin-project-knowledge-harvest-batch-3.md`
- `wiki/sources/ceqa-altin-project-knowledge-harvest-batch-3.md`
- `wiki/projects/keks-admin-portal.md`
- `wiki/projects/call-center-web-app.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- C.E.Q.A/Altin Codex-history coverage is complete at 21 of 21 records, with no additional direct Hermes family session found. Repository corrections and the source-specific CompFlow history gap remain explicit and provenance-preserving.

Verification:

- `python3 scripts/validate_vault.py` passed before the log edit with 48 wiki pages and 392 checked wikilinks; after Hermes reconciliation it passed again with 48 wiki pages, 393 checked wikilinks, six configured templates, and all six template-index links.
- Focused secret-pattern scanning found no assigned credential, token, private-key, API-key, or client-secret values in the touched batch notes.
- Git whitespace checks passed. All three project repositories remained clean. No repository files, dependencies, generation, tests, builds, services, browser sessions, external integrations, databases, deployments, or Git history were changed.

Follow-ups:

- Resume exactly the one-session CompFlow Hermes supplement for `20260710_173537_54b264`; then continue to Portfolio batch 1.

## [2026-07-21] ingest | Harvest C.E.Q.A/Altin Project Knowledge Batch 2

What changed:

- Rechecked the three C.E.Q.A repositories read-only at their unchanged branches/base commits and processed exactly the checkpointed next eight records.
- Reconciled Keks report endpoint/filter contracts, present-day native date ranges, exception formatting, filter continuity, feature-file separation, and current nested settings routes.
- Reconciled call-center family dimensions/preferences, safe optional rendering, delivery-area/exact-location interaction, courier-type price dispatch, Formik/Yup authority, reverse-geocode ordering, Altin estimate invalidation, and unavailable-item modal behavior.
- Classified the family-config guide as reference-only because that record completed no repository change and no current maintained guide was found.
- Preserved two current-versus-historical drifts: Keks settings superseded the intermediate tab shell, and the call-center product modal again owns mapped picker loops despite the explicit separation correction.
- Added one sanitized raw evidence manifest and one source summary; updated only the supported Keks and Call Center project pages. Altin Partner Mobile remained unchanged because no batch-2 record targeted it.
- Updated the Software Development Operating Manual only with reusable API-filter, feature-ownership, safe-rendering, form-validity, and async-state rules.
- Updated the New Project Bootstrap Operating Manual only with reusable frontend ownership and atomic async-form-state foundation rules.
- Advanced the checkpoint to C.E.Q.A/Altin batch 3 at 16 of 21 records, with the exact final five IDs, and connected batch 2 through `index.md`.

Files touched:

- `raw/sources/2026-07-21-ceqa-altin-project-knowledge-harvest-batch-2.md`
- `wiki/sources/ceqa-altin-project-knowledge-harvest-batch-2.md`
- `wiki/projects/keks-admin-portal.md`
- `wiki/projects/call-center-web-app.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- C.E.Q.A/Altin is checkpointed at 16 of 21 classified records. Current code, explicit user conventions, historical outcomes, reference-only input, and later structural drift remain distinguishable and sourced.

Verification:

- `python3 scripts/validate_vault.py` passed before the log edit with 47 wiki pages, 379 checked wikilinks, six configured templates, and all six template-index links; final validation was rerun afterward.
- Focused secret-pattern scanning found no assigned credential, token, password, private-key, API-key, or client-secret values in the touched batch notes.
- Git whitespace checks passed. All three project repositories remained clean. No repository files, dependencies, generation, tests, builds, services, browser sessions, APIs, maps, databases, migrations, deployments, or Git history were changed.

Follow-ups:

- Resume exactly C.E.Q.A/Altin batch 3 and process the final five record IDs listed in the checkpoint.

## [2026-07-21] ingest | Harvest C.E.Q.A/Altin Project Knowledge Batch 1

What changed:

- Inventoried three clean, independently versioned repositories read-only: Altin Partner Mobile, Keks Admin Portal, and Call Center Web App.
- Discovered 21 direct current/legacy C.E.Q.A/Pizzaman working-directory records and processed exactly the eight most recent, leaving thirteen pending.
- Classified one image-only duplicate shell and one repeatedly interrupted search precursor without promoting them as independent successful implementations.
- Reconciled current code with Designations separation, Keks permission/API-key/search work, the Chakra Select fix, call-center checkout idempotency, and exact-location ordering corrections.
- Added one sanitized raw evidence manifest, one source summary, and three first-class `type: project` pages under `wiki/projects/`.
- Updated the Software Development Operating Manual with the linked family map and supported idempotency, permission, search, one-time-secret, and location-ordering rules.
- Updated the New Project Bootstrap Operating Manual only with reusable permission-layering, retry-idempotency, and public-mobile OAuth/PKCE foundation rules.
- Preserved unresolved contradictions without exposing secrets: Altin centralized module shells and stale README/config, incomplete Keks route coverage, interrupted Select verification, and call-center live-staging Codegen, missing lint config, and unhandled full-test errors.
- Advanced the checkpoint to C.E.Q.A/Altin batch 2 with the exact next eight record IDs and connected the new source/projects through `index.md`.

Files touched:

- `raw/sources/2026-07-21-ceqa-altin-project-knowledge-harvest-batch-1.md`
- `wiki/sources/ceqa-altin-project-knowledge-harvest-batch-1.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/projects/keks-admin-portal.md`
- `wiki/projects/call-center-web-app.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- C.E.Q.A/Altin now has a repository-provenance map for all three applications and a bounded historical checkpoint at eight of 21 direct records. Current implementation, desired architecture, interrupted work, and historical verification outcomes remain explicitly distinguished.

Verification:

- `python3 scripts/validate_vault.py` passed with 46 wiki pages, 366 checked wikilinks, six configured templates, and all six template-index links before the log-only edit; final validation was rerun afterward.
- Focused secret-pattern scanning found no assigned credential, token, password, private-key, API-key, or client-secret values in the touched batch notes.
- Git whitespace checks passed. All three project repositories remained clean. No repository files, dependencies, generation, tests, builds, services, APIs, maps, identity providers, databases, migrations, deployments, or Git history were changed.

Follow-ups:

- Resume exactly C.E.Q.A/Altin batch 2 and process the eight record IDs listed in the checkpoint.

## [2026-07-21] ingest | Harvest Kusantec/Bora Project Knowledge Batch 1

What changed:

- Inventoried the Bora backend and Expo mobile repositories read-only, recording their branches, base commits, and pre-existing dirty-tree limitations.
- Processed all six directly matched historical Bora sessions: Fidelity requirements/questionnaire, Expo push notifications, Resend/Oye, KYC fixture repair, and Paystack integration.
- Excluded the separate Cando `letsride-backend`, the current harvest task, unrelated LivelyCura contexts, and Portfolio/CV/job sessions that only carried Bora path references.
- Added one sanitized raw evidence manifest, one source summary, and two first-class `type: project` pages under `wiki/projects/`.
- Updated the Software Development Operating Manual with the linked Bora map and supported provider, notification, Oye, and repository-local skill conventions.
- Updated the New Project Bootstrap Operating Manual only with reusable repository-skill precedence and financial-provider ownership/idempotency rules.
- Preserved unresolved contradictions without exposing secrets: authenticated-principal versus explicit-input deposit identity, planned Fidelity versus active Paystack, configuration validation gaps, dirty current trees, stale mobile documentation, and configured-but-disabled OTA updates.
- Advanced the checkpoint to C.E.Q.A/Altin batch 1 and connected the new source and project pages through `index.md`.

Files touched:

- `raw/sources/2026-07-21-kusantec-bora-project-knowledge-harvest-batch-1.md`
- `wiki/sources/kusantec-bora-project-knowledge-harvest-batch-1.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/projects/bora-capital-mobile-app.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- Kusantec/Bora is documented as two independently versioned applications with repository and session provenance. Its discovered boundary is complete at two repositories and six direct historical sessions, while implementation conflicts remain explicit for future decisions.

Verification:

- `python3 scripts/validate_vault.py` passed with 42 wiki pages, 343 checked wikilinks, six configured templates, and all six template-index links before the log-only edit; final validation was rerun afterward.
- Focused secret-pattern scanning found no assigned credential, token, password, private-key, or client-secret values in the touched batch notes.
- Git whitespace checks passed. Repository status was rechecked and matched the pre-harvest dirty state: backend 30 modified, four deleted, and two untracked paths; mobile one modified lockfile. No repository files, dependencies, builds, tests, services, databases, payment providers, migrations, deployments, or Git history were changed.

Follow-ups:

- Resume exactly C.E.Q.A/Altin batch 1 from the checkpoint.

## [2026-07-21] ingest | Harvest CompFlow Project Knowledge Batch 1

What changed:

- Inventoried the four known CompFlow repositories read-only at recorded clean branches/commits: public frontend, internal admin, business client portal, and backend.
- Searched active/archived Codex session metadata and the session index; found zero historical CompFlow sessions, excluded the current harvest conversation, and promoted no transcript-derived preference or rationale.
- Added one sanitized raw evidence manifest, one source summary, and four first-class `type: project` pages under `wiki/projects/`.
- Updated the Software Development Operating Manual with a linked CompFlow map and current coverage boundary.
- Updated the New Project Bootstrap Operating Manual only with reusable evidence about independent app boundaries, competing lockfiles, and verifying Codegen config/schema inputs.
- Recorded current contradictions without exposing secrets: transitional client/demo paths, onboarding/auth mismatch, incomplete GraphQL generation wiring, mixed client lockfiles, and stale backend database-bypass documentation.
- Advanced the checkpoint to Kusantec/Bora batch 1 and connected the new source/projects through `index.md`.

Files touched:

- `raw/sources/2026-07-21-compflow-project-knowledge-harvest-batch-1.md`
- `wiki/sources/compflow-project-knowledge-harvest-batch-1.md`
- `wiki/projects/compflow.md`
- `wiki/projects/compflow-admin.md`
- `wiki/projects/compflow-client-portal.md`
- `wiki/projects/compflow-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- CompFlow is now documented as four independently versioned applications with repository/branch/commit provenance. Its discovered boundary is complete at four repositories and zero historical sessions rather than being padded with the current harvest task or inferred intent.

Verification:

- `python3 scripts/validate_vault.py` passed with 39 wiki pages and 321 checked wikilinks before the log-only edit; the final validation was rerun after it.
- Focused secret-pattern scanning found no credential, token, private-key, connection-string, or bearer-token values in the batch artifacts.
- Git whitespace checks passed. All four project repositories remained clean and no installs, generation, tests, builds, services, databases, payments, migrations, deployments, or Git mutations were run.

Follow-ups:

- Resume exactly Kusantec/Bora batch 1 from the checkpoint.

## [2026-07-21] maintenance | Connect Project Template To Index

What changed:

- Added the missing `Project` template link to the Maintenance template catalog in `index.md`.
- Updated the human operating schema to require the index to link every template registered in `schema/vault-structure.json`.
- Extended the canonical validator to check the schema-to-index template connection, preventing registered templates from being omitted from navigation.

Files touched:

- `index.md`
- `AGENTS.md`
- `scripts/validate_vault.py`
- `log.md`

Key result:

- All six configured templates—Source Summary, Concept, Entity, Project, Question, and Synthesis—are now linked from the index and validated as a complete set.

Verification:

- The canonical validator passed with six templates and six template-index links.
- The Project template link resolves to `_template/project-template.md`; JSON, wikilink, and Git whitespace checks passed.

Follow-ups:

- None. Future template registrations will fail validation until their index connection is added.

## [2026-07-21] maintenance | Promote Projects To First-Class Wiki Pages

What changed:

- Moved all ten project notes from `wiki/entities/projects/` to the canonical `wiki/projects/` folder without changing their substantive project knowledge.
- Changed project frontmatter from `type: entity` to `type: project` and repaired every moved note's relative source paths.
- Updated source summaries, the project-harvest checkpoint and procedure, the software-development manual, and `index.md` so all real project wikilinks target `wiki/projects/`.
- Added `project` to the human-readable and JSON frontmatter schemas, registered `wiki/projects/` as a required canonical directory, added a project template, and made the validator enforce page-type directory ownership.
- Kept generic entities under `wiki/entities/`, gave projects their own index section, preserved historical log entries unchanged, and left project repositories untouched.

Files touched:

- `AGENTS.md`
- `schema/vault-structure.json`
- `schema/wiki-frontmatter.schema.json`
- `scripts/validate_vault.py`
- `_template/project-template.md`
- `welcome.md`
- `wiki/concepts/codex-project-knowledge-harvest.md`
- Ten project notes moved to `wiki/projects/`
- `wiki/sources/livelycura-project-knowledge-harvest-batch-1.md`
- `wiki/sources/livelycura-project-knowledge-harvest-batch-2.md`
- `wiki/sources/livelycura-project-knowledge-harvest-batch-3.md`
- `wiki/sources/livelycura-project-knowledge-harvest-batch-4.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Projects are now a first-class vault category rather than nested entities: path, frontmatter type, template, index, harvest workflow, backlinks, and machine validation all agree on `wiki/projects/`.

Verification:

- `python3 scripts/validate_vault.py` passed with 12 required directories, 6 templates, 34 wiki pages, and 283 checked wikilinks.
- Exactly ten Markdown notes exist directly under `wiki/projects/`; all ten use `type: project`, all frontmatter source paths resolve, and `wiki/entities/projects/` no longer exists.
- No live old-path references remain outside append-only historical log text and Obsidian's ignored user-local recent-file state. Obsidian's workspace has recognized the new folder and note paths.
- JSON parsing, frontmatter contracts, Git whitespace checks, and provenance-link checks passed. No project repositories were modified.

Follow-ups:

- Create future repository pages from `_template/project-template.md` directly under `wiki/projects/`; the validator will reject project pages placed elsewhere.

## [2026-07-21] maintenance | Complete Core Vault Infrastructure

What changed:

- Added root `schema/`, `.agents/skills/`, and `scripts/` infrastructure.
- Moved the five Obsidian page scaffolds from `wiki/templates/` to root `_template/` and configured Obsidian's enabled core Templates plugin through `.obsidian/templates.json`.
- Added a machine-readable path/section manifest and JSON Schema for wiki frontmatter.
- Vendored the five previously scanned `kepano/obsidian-skills` skills at revision `a1dc48e68138490d522c04cbf5822214c6eb1202`, preserved their MIT license, and added the repository-local `vault-maintenance` skill.
- Added the stdlib-only canonical structural validator and connected the new paths through `AGENTS.md`, `index.md`, and `welcome.md`.

Files touched:

- `AGENTS.md`
- `index.md`
- `log.md`
- `welcome.md`
- `.obsidian/templates.json`
- `_template/`
- `schema/`
- `.agents/skills/`
- `scripts/`

Key result:

- Human-facing rules, machine-readable contracts, Obsidian template configuration, project-local agent capabilities, and executable structural validation now share one path contract.

Verification:

- `python3 scripts/validate_vault.py` passed with six Agent Skills, five templates, eleven required directories, thirty-four wiki pages, eight JSON files, and 283 resolved wikilinks.
- Vendored upstream skill directories were compared against the scanned Hermes installations, and all new root paths were checked for Git trackability.

Follow-ups:

- Restart or open a fresh Codex/OpenCode/skills-compatible agent session so its project skill catalog includes `.agents/skills/`.
- Keep vendored upstream skill revision and license metadata synchronized when updating those skills.

## [2026-07-21] ingest | Harvest LivelyCura Project Knowledge Batch 5

What changed:

- Processed exactly the five final LivelyCura-working-directory sessions fixed by the batch-4 checkpoint; no project repository files or Git state were modified.
- Classified four unindexed records as `guardian` approval-review subagents duplicating the already-processed AI-result-validation task and classified the indexed personalized-pet session as unrelated work.
- Created one sanitized provenance manifest and one source summary. Generated images, pet binaries, copied approval payloads, tool chatter, credentials, and raw private identifiers were excluded.
- Promoted no project architecture, convention, or scaffolding claim because the batch contained zero unique project sessions. Project entity pages and the New Project Bootstrap Operating Manual therefore remain unchanged.
- Updated only the Software Development Operating Manual’s evidence/coverage boundary, the checkpoint, and the index; LivelyCura is complete for all 37 discovered sessions and CompFlow batch 1 is next.

Files touched:

- `raw/sources/2026-07-21-livelycura-project-knowledge-harvest-batch-5.md`
- `wiki/sources/livelycura-project-knowledge-harvest-batch-5.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- The LivelyCura harvest boundary is closed without inflating approval subagents or unrelated artifacts into project knowledge: 32 substantive sessions, four duplicate guardian records, and one unrelated session equal 37 classified records.

Verification:

- The five manifest IDs match the former checkpoint batch exactly; classification arithmetic is `32 + 4 + 1 = 37`, with zero LivelyCura records pending.
- Touched wiki frontmatter and source paths parse/resolve; real wikilinks and local Markdown links resolve; secret-pattern scanning found no secret-like values in the new artifacts.
- No project page or bootstrap-manual edits were made because no unique implementation or scaffolding evidence required promotion. Repository tests, builds, apps, migrations, and external artifacts were not exercised.

Follow-ups:

- Process CompFlow batch 1 only: inventory its four known repositories, discover matching Codex sessions, and process at most eight relevant sessions.

## [2026-07-21] ingest | Harvest LivelyCura Project Knowledge Batch 4

What changed:

- Processed exactly the eight lab-research, courier release/task, Pharmacy Portal delivery-type, and CheckCity interaction sessions fixed by the batch-3 checkpoint; no project repository files or Git state were modified.
- Created one sanitized provenance manifest and one source summary, excluding transcripts, images/binaries, credentials, review-account values, and raw private identifiers.
- Reconciled historical corrections against current Backend, Pharmacy Portal, courier mobile, and CheckCity source, then updated those four project pages.
- Preserved material reversals instead of hardening stale work: JIT/backflush lab research is not implemented, the App Store auth-copy change ended in a revert, the reusable courier OTP component is now unused, and the historical CheckCity grid loader differs from current code.
- Promoted supported reusable rules into the two operating manuals: canonical consumer-boundary ID mapping, caller-owned presentation spacing, native OTP/platform QA, Android elevation/system-bar checks, floating-header refresh insets, and store-review metadata/access preparation.
- Advanced the checkpoint from 24 to 32 processed LivelyCura sessions. Five sessions remain in one exact final relevance-triage batch.

Files touched:

- `raw/sources/2026-07-21-livelycura-project-knowledge-harvest-batch-4.md`
- `wiki/sources/livelycura-project-knowledge-harvest-batch-4.md`
- `wiki/entities/projects/livelycura-backend.md`
- `wiki/entities/projects/livelycura-pharmacy-portal.md`
- `wiki/entities/projects/livelycura-courier-mobile.md`
- `wiki/entities/projects/livelycura-check-city-app.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- The canonical brain now records `SERLP Dispatch` as the courier app’s public identity, one `taskId` consumer contract, structural standalone/multi-pickup classification, and current CheckCity floating-header/modal behavior while keeping superseded lab/auth/loader approaches visibly historical.

Coverage boundary:

- Thirty-seven sessions use a LivelyCura working directory. Thirty-two are processed and five remain. Batch 5 is a bounded relevance triage of one indexed personalized-pet session plus four unindexed sessions; it must explicitly close or defer LivelyCura history before CompFlow begins.

Verification:

- Touched wiki frontmatter parsed successfully; all real wikilinks, local Markdown links, and frontmatter source paths resolve; all four project pages retain required sections; the eight manifest IDs match checkpoint batch 4; and checkpoint arithmetic is `32 + 5 = 37` with no overlap in batch 5.
- Secret-pattern scanning found no secret-like values in the new manifest/source. Current implementation claims were verified read-only against the four clean project worktrees.
- Repository tests, builds, apps, external screenshots, and store workflows were not rerun. Historical outcomes are labeled transcript-reported; binaries and reviewer credentials were excluded.

Follow-ups:

- Process exactly the five-session LivelyCura batch 5 relevance triage recorded in `wiki/syntheses/project-knowledge-harvest-status.md`.
- Keep the JIT proposal, unused courier OTP component, historical CheckCity loader, and reviewer-account verification questions open until current evidence resolves them.

## [2026-07-21] maintenance | Prepare Public Git Versioning

What changed:

- Initialized the vault as an independent Git repository on `main`.
- Configured `https://github.com/ACAZUMAH/my-obsidian-vault.git` as `origin`; the GitHub repository was confirmed public and empty before the first commit.
- Added `welcome.md` as the human-facing entry point with architecture, agent workflow, and public-repository safety guidance.
- Added a security-conscious `.gitignore` covering Obsidian-local state, plugin payloads, OS/editor files, credentials, certificates, signing material, databases, archives, dependencies, build output, caches, logs, and agent-local state.
- Linked the welcome page from `index.md`.

Files touched:

- `.gitignore`
- `welcome.md`
- `index.md`
- `log.md`

Verification:

- Reviewed the exact staged commit set: 56 text files and no ignored Obsidian workspace/plugin payloads.
- Scanned every staged file for common private-key, access-token, JWT, secret-assignment, and credential-bearing database URI formats; no matches were found.
- Searched Markdown for email-address and Ghanaian phone-number patterns; no matches were found.
- Confirmed the only miscellaneous raw asset contains public UI inspiration site names, not private data.

Key result:

- The canonical second brain is prepared for public Git versioning with explicit safety boundaries and reproducible navigation.

Follow-ups:

- Keep reviewing every staged diff because `.gitignore` cannot detect secrets already written into ordinary Markdown.
- Treat the public GitHub remote as a publishing boundary, not as a private backup destination.

## [2026-07-21] ingest | Harvest LivelyCura Project Knowledge Batch 3

What changed:

- Processed exactly the eight distribution-artwork, MLS cleanup, custom-app, Live Activity, native-update, cart/tab, and theme sessions fixed by the batch-2 checkpoint; no project repository files or Git state were modified.
- Created one sanitized provenance manifest and one source summary. Private allow-list identifiers were replaced by `[two allow-listed organizations]`, and historical binaries/transcripts were not copied.
- Reconciled history against six current repositories and updated their project pages: Backend, Admin Portal, Pharmacy Portal, CheckCity, Loop, and SERLP Mobile.
- Preserved three material implementation gaps: the catalog-cleanup migration is currently unregistered, historical store-artwork outputs are absent, and Live Activities exist only on deferred branches whose app snapshot still uses the superseded custom-module approach.
- Promoted only supported reusable rules into the two operating manuals: real screenshot/platform-correct store artwork, maintained-package research, resilient optional native modules, automatic system appearance plus native rebuild, conditional native file config, and isolated deferred-feature branches.
- Advanced the canonical checkpoint from 16 to 24 processed LivelyCura sessions, leaving 13 pending and fixing the exact eight-session batch-4 boundary.

Files touched:

- `raw/sources/2026-07-21-livelycura-project-knowledge-harvest-batch-3.md`
- `wiki/sources/livelycura-project-knowledge-harvest-batch-3.md`
- `wiki/entities/projects/livelycura-backend.md`
- `wiki/entities/projects/livelycura-admin-portal.md`
- `wiki/entities/projects/livelycura-pharmacy-portal.md`
- `wiki/entities/projects/livelycura-check-city-app.md`
- `wiki/entities/projects/livelycura-loop-app.md`
- `wiki/entities/projects/serlp-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- The canonical brain now separates custom-app assignment, ERP banner management, and mobile consumption; records Live Activities as deferred rather than current; and keeps store-artwork conventions without claiming missing artifacts still exist.

Coverage boundary:

- Thirty-seven sessions use a LivelyCura working directory. Twenty-four are processed and thirteen remain. Batch 4 contains the next eight indexed sessions; the final five then require relevance/unique-evidence triage.

Verification:

- Touched wiki frontmatter parsed successfully; all real wikilinks, local Markdown links, and frontmatter source paths resolve; all six project pages retain their required sections; the eight manifest IDs match checkpoint batch 3; and checkpoint arithmetic is `24 + 13 = 37` with no overlap in the eight-session batch 4.
- Secret-pattern scanning found no secret-like values in the new manifest/source. The backend, Pharmacy Portal, CheckCity, Loop, and SERLP Mobile repositories remained clean. Admin Portal retained only its pre-existing modified generated GraphQL files, which this harvest excluded and did not touch.
- Repository test suites and historical artwork binaries were not exercised because the harvest is read-only. Session-reported outcomes are labeled historical, and current claims come from source inspection.

Follow-ups:

- Process LivelyCura batch 4 exactly as recorded in `wiki/syntheses/project-knowledge-harvest-status.md`.
- Keep the stale migration, deferred Live Activity package replacement, and missing artwork ownership questions open until a scoped implementation or maintenance task resolves them.

## [2026-07-21] ingest | Harvest LivelyCura Project Knowledge Batch 2

What changed:

- Processed exactly the eight MLS, ERP, and CheckCity sessions fixed by the batch-1 checkpoint; no project repository files or Git state were modified.
- Created a sanitized provenance manifest and source summary, then reconciled historical plans and corrections against current backend, pharmacy portal, and CheckCity source.
- Updated the three affected project pages with sale-to-request transaction behavior, TestDefinition/catalog/lifecycle boundaries, technician-facing builder/renderer ownership, standalone POS architecture, Samples/Departments behavior, and reduced-motion-aware theme transitions.
- Promoted reusable scoped-change, lifecycle-operation, existing-catalog, transaction-owner, flow-ownership, mapper-boundary, live-UI-verification, and motion rules into the two operating manuals.
- Advanced the canonical checkpoint from 8 to 16 processed LivelyCura sessions and fixed the exact eight-session batch-3 boundary.

Files touched:

- `raw/sources/2026-07-21-livelycura-project-knowledge-harvest-batch-2.md`
- `wiki/sources/livelycura-project-knowledge-harvest-batch-2.md`
- `wiki/entities/projects/livelycura-backend.md`
- `wiki/entities/projects/livelycura-pharmacy-portal.md`
- `wiki/entities/projects/livelycura-check-city-app.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `index.md`
- `log.md`

Key result:

- The canonical brain now records current MLS behavior as one `TestRequest` per lab-linked `SaleItem` inside the ordinary sale transaction, explicitly superseding the older parent-request/many-tests PDF proposal. It also separates durable technician-facing and lifecycle conventions from the builder/action layouts that changed during review.

Coverage boundary:

- Thirty-seven sessions use a LivelyCura working directory. Sixteen are now processed; twenty-one remain pending, including the exact eight-session batch 3 recorded in the checkpoint.

Verification:

- Touched wiki frontmatter parsed successfully; real wikilinks and the source-summary raw link resolve; checkpoint totals and the exact eight-session next batch were validated; the raw manifest contains no detected secret-like assignments.
- The three inspected project repositories remained clean. Repository test suites were not rerun because this harvest was read-only; historical test/build/browser outcomes are labeled as transcript evidence.

Follow-ups:

- Process LivelyCura batch 3 exactly as recorded in `wiki/syntheses/project-knowledge-harvest-status.md` before continuing to later families.
- Preserve the clinical-request grouping question, historical builder-layout churn, and codegen/runtime verification gaps until future evidence resolves them.

## [2026-07-21] ingest | Harvest LivelyCura Project Knowledge Batch 1

What changed:

- Inventoried ten independently versioned LivelyCura/SERLP repositories without modifying repository code or Git state.
- Processed eight bounded Codex sessions and preserved only sanitized provenance, durable corrections, decisions, verification history, and short supporting statements.
- Created one project page per repository, a raw evidence manifest, a source summary, and the canonical resumable harvest checkpoint.
- Promoted cross-project domain-ownership and infrastructure-reuse rules into the software-development operating manual.
- Left the new-project bootstrap manual unchanged because this batch reinforced existing repository-boundary and Yarn/TypeScript guidance without proving a new universal default.

Files touched:

- `raw/sources/2026-07-21-livelycura-project-knowledge-harvest-batch-1.md`
- `wiki/sources/livelycura-project-knowledge-harvest-batch-1.md`
- `wiki/syntheses/project-knowledge-harvest-status.md`
- `wiki/syntheses/software-development-operating-manual.md`
- Ten pages under `wiki/entities/projects/` for the LivelyCura/SERLP repositories.
- `index.md`
- `log.md`

Key result:

- The canonical brain now distinguishes live LivelyCura implementation from historical intent. MLS workflow boundaries and public result delivery are verified; the broader courier-provider, payout, collection, and remittance model is preserved as desired architecture that current persistence has not yet completed.

Coverage boundary:

- Thirty-seven sessions use a LivelyCura working directory. This batch processed eight; twenty-nine remain unprocessed or pending relevance triage.

Follow-ups:

- Process the exact eight-session LivelyCura batch 2 recorded in `wiki/syntheses/project-knowledge-harvest-status.md` before moving to CompFlow.
- Preserve the Customer Portal lockfile conflict and stale README claims until an explicit maintenance task resolves them.

## [2026-07-21] synthesis | Add Codex Knowledge Harvest And New Project Bootstrap Manual

What changed:

- Recorded the user's correction that Project Knowledge is incomplete because relevant evidence also exists in Codex conversations and live repositories.
- Located 67 indexed Codex threads, 77 Codex transcript/index JSONL files, and 39 project manifests as the recoverable evidence surface at inspection time.
- Added a paste-ready Codex procedure that processes one project family or at most eight sessions per batch, maintains a checkpoint, redacts secrets, distinguishes current code from historical intent, and writes project-specific entity pages.
- Added an evidence-backed new-project bootstrap manual covering backend, web/admin, and Expo mobile foundations before feature logic.
- Marked the software-development operating manual as a compact, currently incomplete project map and linked its expansion path.

Files touched:

- `raw/sources/2026-07-21-project-knowledge-completion-and-bootstrap-directive.md`
- `wiki/sources/project-knowledge-completion-and-bootstrap-directive.md`
- `wiki/concepts/codex-project-knowledge-harvest.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Codex now has a safe, resumable prompt for completing project knowledge from its own archive, while all agents have a detailed shared definition of what constitutes a complete project foundation before screens, pages, or domain logic.

Coverage boundary:

- This operation discovered and mapped the evidence sources but did not claim to have ingested every Codex transcript. Full project completion remains a staged follow-up recorded by the harvest checkpoint.

Follow-ups:

- Run the master prompt in Codex from `/Users/acazumah/Documents` and process the first project-family batch.
- Resolve the open defaults for canonical reference backend, web folder variant, test runner, CI, deployment, and observability as the harvest supplies stronger cross-project evidence.

## [2026-07-20] setup | Unify Shared Brain Across All Hermes Profiles And Codex

What changed:

- Configured `OBSIDIAN_VAULT_PATH=/Users/acazumah/Documents/Work Space` for the `default`, `coder`, `devops`, `personal`, and `researcher` Hermes profiles.
- Added compact shared-brain pointers and communication preferences to every profile's `USER.md` and `MEMORY.md`, with role-specific retrieval and contribution hints.
- Preserved the former default and coder profile memories as raw evidence, then promoted their durable development knowledge into a shared software development operating manual.
- Created Codex global instructions at `~/.codex/AGENTS.md` and exposed the vault path through `~/.codex/config.toml`.
- Expanded the architecture from a single-profile Hermes–Obsidian link into a Hermes–Codex–Obsidian canonical knowledge plane with concurrent-write controls.
- Recorded that the user prefers direct, concise, technically sophisticated explanations that show architecture, relationships, and rationale.

Files touched:

- `AGENTS.md`
- `index.md`
- `log.md`
- `raw/sources/2026-07-20-shared-brain-all-agents-directive.md`
- `raw/sources/2026-07-20-hermes-persistent-memory-import.md`
- `wiki/sources/shared-brain-all-agents-directive.md`
- `wiki/sources/hermes-persistent-memory-import.md`
- `wiki/concepts/hermes-obsidian-memory-architecture.md`
- `wiki/entities/hermes-agent.md`
- `wiki/entities/codex.md`
- `wiki/entities/obsidian.md`
- `wiki/syntheses/personal-operating-manual.md`
- `wiki/syntheses/software-development-operating-manual.md`
- All five Hermes profiles' `.env`, `memories/USER.md`, and `memories/MEMORY.md` files.
- `~/.codex/AGENTS.md`
- `~/.codex/config.toml`

Key result:

- Hermes profiles and Codex now use one canonical Obsidian brain while retaining tool and role specialization through compact local context layers.

Verification:

- All five Hermes profile environment paths, memory files, character limits, and canonical-vault pointers passed validation.
- Codex global instructions and TOML environment configuration passed validation.
- Required vault artifacts exist and all real wikilinks in the touched shared-brain notes resolve.
- An ephemeral, read-only Codex run loaded the global instructions and correctly reported the canonical vault, both operating-manual paths, and the user's preferred communication style.

Follow-ups:

- Split project sections into dedicated linked pages as their sources and conventions grow.
- Introduce a coordinated write queue only if simultaneous vault-edit conflicts become frequent.

## [2026-07-20] setup | Connect Hermes To The Obsidian Second Brain

What changed:

- Configured the active `coder` Hermes profile with `OBSIDIAN_VAULT_PATH=/Users/acazumah/Documents/Work Space`.
- Ingested the user's directive to use Obsidian as Hermes's linked, durable second brain.
- Added a layered memory architecture that separates Hermes memory, Obsidian knowledge, executable skills, and temporary session history.
- Created a personal operating manual and seeded it with durable working preferences already known to Hermes.
- Updated the vault schema with selective workflow-capture, retrieval, linking, privacy, and anti-noise rules.

Files touched:

- `AGENTS.md`
- `index.md`
- `log.md`
- `raw/sources/2026-07-20-hermes-obsidian-second-brain-kickoff.md`
- `wiki/sources/hermes-obsidian-second-brain-kickoff.md`
- `wiki/concepts/hermes-obsidian-memory-architecture.md`
- `wiki/entities/hermes-agent.md`
- `wiki/entities/obsidian.md`
- `wiki/syntheses/personal-operating-manual.md`
- `wiki/syntheses/llm-wiki-operating-model.md`

Key result:

- Future Hermes sessions can discover this vault from compact persistent memory, consult linked operating knowledge before asking the user to repeat it, and keep the second brain updated with durable ways of working.

Follow-ups:

- Add focused project or workflow pages as recurring patterns emerge.
- Promote mature repeatable procedures into Hermes skills when exact operational steps become valuable.

## [2026-05-13] setup | Initialize LLM Wiki Second Brain

What changed:

- Created the root operating schema in `AGENTS.md`.
- Created the content index in `index.md`.
- Created this chronological log in `log.md`.
- Created folder conventions for raw sources, assets, wiki pages, templates, and tools.
- Treated the user's pasted LLM Wiki idea file as the first source and created starter wiki pages from it.

Files touched:

- `AGENTS.md`
- `index.md`
- `log.md`
- `raw/sources/2026-05-13-llm-wiki-idea.md`
- `wiki/sources/llm-wiki-idea.md`
- `wiki/concepts/persistent-compounding-wiki.md`
- `wiki/concepts/raw-source-wiki-schema-architecture.md`
- `wiki/concepts/ingest-query-lint-workflows.md`
- `wiki/entities/obsidian.md`
- `wiki/syntheses/llm-wiki-operating-model.md`
- `wiki/templates/source-summary-template.md`
- `wiki/templates/concept-template.md`
- `wiki/templates/entity-template.md`
- `wiki/templates/question-template.md`
- `wiki/templates/synthesis-template.md`
- `wiki/questions/first-ingest-example.md`

Key result:

- The vault now has a working LLM Wiki scaffold and one fully ingested seed source.

Follow-ups:

- Add the next raw source to `raw/sources/` and ask the agent to ingest it.
- Decide whether to add optional search tooling once the wiki grows beyond what `index.md` and `rg` can comfortably cover.

## [2026-09-21] correction | Align Fleet Operator Forms With Portal Ownership

What changed:

- Recorded the removal of the premature `src/fleet/shared` ownership layer.
- Required feature-owned Formik/Yup hooks for Fleet operator create and update forms.
- Clarified that pages and modals coordinate mutations, payloads, and navigation while form components render supplied state.
- Added the general rule that shared feature folders follow proven reuse rather than acting as default dumping grounds.

Files touched:

- `raw/sources/2026-09-21-fleet-frontend-form-and-shared-folder-correction.md`
- `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Future Fleet frontend work must copy the Portal's existing feature ownership and Formik/Yup structure instead of inventing a generic Fleet shared layer or combining form responsibilities in one component.

Verification:

- `python3 scripts/wiki_tool.py check` completed after the update.

## [2026-09-21] correction | Limit Fleet Operator Detail Metadata

What changed:

- Recorded that Fleet operator details follow established project detail pages and present operational person information.
- Excluded database, account, organization, facility, and duplicate operator IDs from the visible page.
- Excluded routine created/updated timestamps and inactive archive placeholders; archive context appears only for archived operators.

Files touched:

- `raw/sources/2026-09-21-fleet-operator-detail-information-scope.md`
- `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `index.md`
- `log.md`

Key result:

- Future Fleet detail pages distinguish useful operator information from internal persistence and tenancy metadata.

## [2026-09-21] fix | Align LivelyCura GraphQL Compatibility Boundaries

What changed:

- Recorded enum-list serialization handling for historical CRM marketing-message application values.
- Recorded that Admin Courier consumes the standalone platform-rider contract without `agentType` or company ownership fields.
- Required client queries, filters, views, generated types, and fixtures to move together when backend fields are removed.

Files touched:

- `raw/sources/2026-09-21-livelycura-graphql-contract-compatibility-fixes.md`
- `wiki/sources/livelycura-graphql-contract-compatibility.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/livelycura-admin-portal.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Retired enum data no longer breaks record reads, and Admin Courier no longer drifts from the platform-rider GraphQL schema.

## [2026-09-21] correction | Complete Fleet Operator UI And Vehicle Slice

What changed:

- Recorded CRM/Product-style Fleet operator details and the revised profile-image presentation.
- Required one typed service parameter named `data`, actor IDs instead of user documents, service-owned user lookup, and Shield-owned endpoint permission checks.
- Recorded the one-feature-at-a-time sequence and the completed Vehicles backend/frontend ownership pattern.

Files touched:

- `raw/sources/2026-09-21-fleet-operator-ui-and-vehicle-feature-slice.md`
- `wiki/sources/livelycura-independent-fleet-and-platform-dispatch.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Future Fleet slices must finish the backend contract and complete feature-owned Portal UI before routing, using a single `data` service object and actor IDs only.

## [2026-09-28] implementation | Add Bora Fund Administration And Hybrid Staff Access

What changed:

- Recorded database-backed role/direct-permission unions, staff invitation/admin authentication, privilege ceilings, and immediate admin revocation.
- Recorded the one-fund/one-draft/one-publication model with no version history, BCL live-price ownership, outage fallback, and customer visibility rules.
- Recorded the exact-PDF production seed boundary for BBF1100, BFI1100, and BGF1100 plus the deferred later admin phases.

Files touched:

- `raw/sources/2026-09-28-bora-fund-administration-access-control-plan.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Future Bora admin work must preserve request-time hybrid permissions and the versionless draft/published fund boundary while treating BCL as the live-price source.

## [2026-09-30] implementation | Add Bora Notifications, Campaigns, And Banners

What changed:

- Recorded the stored-notification design (inbox row plus per-channel delivery rows, leased retry worker, paced Hubtel SMS), client-scoped inboxes, and admin-inbox-only staff support notifications.
- Recorded the marketing consent decision (never asked, opt-out per push/email/SMS, in-app never gated, send-time consent check), resumable campaigns, and RFC 8058 one-click email unsubscribe without a web page.
- Recorded home-screen banners on LivelyCura's custom-app banner upload pattern, the dead storage helper and stale `node_modules` findings, and reusable lessons on proving infrastructure is live, validating before upload, and compile-safe mutation checks.

Files touched:

- `raw/sources/2026-09-30-bora-notifications-campaigns-banners.md`
- `wiki/sources/bora-notifications-marketing.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Future Bora notification work goes through `notifyUsers` and the delivery worker, keeps staff alerts inbox-only, preserves opt-out consent, and uploads files the LivelyCura way.

## [2026-10-01] implementation | Add Bora Biometric Login And Consolidate Frontend Handoff

What changed:

- Recorded server-backed biometric login: hashed per-device token, password-free enrolment within 10 minutes of an OTP sign-in, 90-day inactivity lapse, and revocation by logout, password change or reset, and account disablement.
- Recorded the two-file frontend handoff (customer app and admin portal) that replaced the per-feature docs, and the schema validation that caught stale Grow Wealth query names.
- Recorded the open questions on a current-user permissions query and on docs deleted outside the session.

Files touched:

- `raw/sources/2026-10-01-bora-biometric-login-and-handoff-docs.md`
- `wiki/sources/bora-biometric-login-and-handoff-docs.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Future Bora frontend-facing changes update `docs/frontend-handoff-app.md` and `docs/frontend-handoff-admin.md`, and biometric work keeps the device-token design and the `biometric` assurance level in every allow-list.

## [2026-10-01] implementation | Add Bora Current-User Permissions And Customer Inbox Items

What changed:

- Recorded the user's correction that each frontend handoff covers only changes since the previous one.
- Recorded `getMyPermissions` for admin menus and the event-keyed inbox items for welcome, KYC, deposit, and withdrawal notifications; the sign-in welcome-back push stays out of the inbox.
- Resolved the open questions on a current-user permissions query and on the deleted docs, and replaced a stale handoff path.

Files touched:

- `raw/sources/2026-10-01-bora-handoff-delta-permissions-inbox.md`
- `wiki/sources/bora-biometric-login-and-handoff-docs.md`
- `wiki/sources/bora-notifications-marketing.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Future Bora handoffs list only new changes, and customer events that send their own email, SMS, and push also add an event-keyed inbox item.

## [2026-10-01] implementation | Put Bora Campaign SMS On Hold

What changed:

- Recorded the user's decision to hold campaign SMS until Hubtel bulk sending is investigated, and the `CAMPAIGN_SMS_ENABLED` flag that lifts it.
- Replaced the open question on capping SMS campaigns with the hold, and recorded that `.env.default` is not tracked by git.

Files touched:

- `raw/sources/2026-10-01-bora-campaign-sms-hold.md`
- `wiki/sources/bora-notifications-marketing.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- No campaign SMS can be scheduled, sent, tested, or queued unless `CAMPAIGN_SMS_ENABLED` is `true`; OTP and transaction SMS are unaffected.

## [2026-10-01] correction | Correct Bora Frontend Handoff Scope

What changed:

- Recorded the user's correction that only withdrawals, investment accounts, and goals and top-ups were in the previous frontend handoff; Grow Wealth, existing-customer onboarding, KYC, and statements were wrongly assumed sent and are back in the app handoff.
- Replaced the inferred list of sent features with the user's list and a rule to ask rather than infer.

Files touched:

- `raw/sources/2026-10-01-bora-handoff-scope-correction.md`
- `wiki/sources/bora-biometric-login-and-handoff-docs.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Future handoff trims leave out only features the user explicitly names as already sent.

## [2026-10-04] decision | Record LivelyCura Marketplace Single Delivery

What changed:

- Recorded the product owner's decision, relayed by the user, to remove split marketplace fulfillment and all multi-stop courier routes for launch.
- Recorded the follow-up answers: full-coverage single winner, one delivery task per marketplace order created at award, LivelyCura-paid riders, rider request on payment, rider release before pickup, winner-only pickup code, and Admin cancel/refund.
- Replaced multi-pickup route conventions on the Courier Mobile and Pharmacy Portal pages and added the marketplace delivery conventions to the Backend page.

Files touched:

- `raw/sources/2026-10-04-livelycura-marketplace-single-delivery-decision.md`
- `wiki/sources/livelycura-marketplace-single-delivery.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-courier-mobile.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `index.md`
- `log.md`

Key result:

- Future agents treat courier deliveries as single tasks and must not reintroduce routes, stops, or split marketplace awards.

## [2026-10-04] decision | Record Marketplace Delivery Design Review Answers

What changed:

- Recorded the user's acceptance of the design-review recommendations: buyer-total ranking, no manual-bid substitutes, a 60-minute payment window, Admin-confirmed parcel returns, buyer cancellation until pickup, distance-only bidder view, and platform payment credentials for bid-order checkout.
- Recorded the deferrals (delivery-fee accounting, parcel-lost action) and the decision to fix the user-account access hole first.

Files touched:

- `raw/sources/2026-10-04-livelycura-marketplace-single-delivery-decision.md`
- `wiki/sources/livelycura-marketplace-single-delivery.md`
- `log.md`

Key result:

- The marketplace single-delivery Source Record now carries the full launch rule set the implementation follows.

## [2026-10-05] implementation | Record Marketplace Single-Delivery Implementation Conventions

What changed:

- Added the implemented conventions to the LivelyCura Backend page: marketplace-order requestor with derived platform payer, settlements keyed by the accepting offer, DRAFT-until-paid publishing, same-task parcel return with custody blocks, and the dry-run-first dev-data cleanup script.

Files touched:

- `wiki/projects/livelycura-backend.md`
- `log.md`

Key result:

- Future backend work on courier finance and marketplace delivery follows the implemented single-task model.

## [2026-10-05] correction | Replace Courier Dev Cleanup With A Migration

What changed:

- The user asked to migrate existing test data instead of deleting it. The delete-first cleanup script was replaced by the registered migration `2026-10-05-single-delivery-courier-marketplace`; the backend page now names the migration.

Files touched:

- `wiki/projects/livelycura-backend.md`
- `log.md`

Key result:

- Courier and marketplace dev data is migrated in place; only untaken multi-stop route tasks are cancelled.

## [2026-10-05] implementation | Record Courier Cleanup Completion Conventions

What changed:

- Replaced the Courier Mobile convention about separate courier-company and standalone provider modes with the independent-rider model and the new Failed deliveries segment.
- Replaced the Backend note about deriving `cashRemittanceAmount` for unmigrated tasks with the stored-amount rule and the exception-review field rename from the provider-model cleanup migration.

Files touched:

- `wiki/projects/livelycura-courier-mobile.md`
- `wiki/projects/livelycura-backend.md`
- `index.md`
- `log.md`

Key result:

- Project pages match the finished courier cleanup.

## [2026-10-06] decision | Record Courier Cleanup Follow-Up Decisions

What changed:

- Recorded the user's answers on customer cancellation windows, immediate replacement delivery tasks with automatic re-request, SMS-only customer tracking at pickup with a status/timeline/ETA page, and leaving Admin Connect Users on hold.

Files touched:

- `raw/sources/2026-10-06-livelycura-courier-cleanup-decisions.md`
- `wiki/sources/livelycura-marketplace-single-delivery.md`
- `wiki/projects/livelycura-backend.md`
- `index.md`
- `log.md`

Key result:

- Backend conventions now carry the cancellation, replacement-dispatch, and tracking rules.

## [2026-10-06] implementation | Update Courier Mobile Leftover-File Note

What changed:

- Replaced the Courier Mobile note about dormant HomeHeader and AnimatedTabItem files with their deletion during the courier cleanup.

Files touched:

- `wiki/projects/livelycura-courier-mobile.md`
- `index.md`
- `log.md`

Key result:

- The project page no longer describes deleted files as present.

## [2026-10-26] decision | Record LivelyCura Match-Existing-UI Correction

What changed:

- Recorded the user's correction that new LivelyCura screens copy existing ones: placeholders instead of hint text under inputs, no extra links or shortcuts in forms, no "Private" tags or lock badges, aligned grids, and HRM date inputs as DD MMM YYYY.

Files touched:

- `raw/sources/2026-10-26-livelycura-match-existing-ui.md`
- `wiki/sources/livelycura-match-existing-ui.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/serlp-mobile.md`
- `wiki/projects/livelycura-loop-app.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Portal, serlp-mobile and Loop conventions and the development manual now carry the UI-matching rule.

## [2026-10-30] update | Record Bora Remaining Funds Production Scripts

What changed:

- Recorded that production BCL now returns `BFI1100`, `BGF1100` and the new `CBF1100` alongside `BBF1100`. Fixed Income and Global Balanced received production Paystack setup and hidden fund seeds from the 30 Sep 2026 sheets, with Paystack bank code `240100` for both Fidelity accounts. `CBF1100` waits for a fact sheet and settlement account.

Files touched:

- `raw/sources/2026-10-30-bora-remaining-funds-production-scripts.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The project page no longer says `BBF1100` is the only production portfolio.

## [2026-11-03] update | Record Bora CDH Balanced Paystack Setup

What changed:

- Recorded that `CBF1100` (CDH Balanced Fund) received production Paystack setup with Republic Bank code `110100`. Its fund seed still waits for a fact sheet.

Files touched:

- `raw/sources/2026-11-03-bora-cdh-balanced-paystack.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The project page no longer says `CBF1100` has no settlement account.

## [2026-11-03] decision | Record Bora No Same-Database Guard Rule

What changed:

- Recorded the user's correction that Bora production scripts carry no guard against `PROD_MONGODB_URI` equalling `MONGODB_URI`, because the user sets both values. Agents must not add the guard, test for it, or flag its absence.

Files touched:

- `raw/sources/2026-11-03-bora-no-same-database-guard.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- The backend project page now states the rule next to the production-script conventions.

## [2026-11-04] decision | Record Bora Node 26 Runtime And Shield chain() Ban

What changed:

- Recorded the production `util.isUndefined` incident and its cause: the buildpack installed the newest Node, and graphql-shield `chain()` calls `util.isUndefined`, which Node 23 removed.
- Recorded the user's decisions: replace `chain()` with `allInOrder()` and run Node 26 LTS everywhere (`>=26.12.1 <27`).

Files touched:

- `raw/sources/2026-11-04-bora-node-26-and-shield-chain.md`
- `wiki/sources/bora-node-runtime-and-shield-composition.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The backend project page states the Node policy and the `chain()`/`race()` ban.

## [2026-11-04] update | Record Bora Dependency Advisories Cleared

What changed:

- Recorded the user-approved dependency upgrade. The unused nodemailer senders and package were removed, `fast-uri` is pinned to 3.1.9, and `qs`, `@protobufjs/utf8` and `uuid` were refreshed. The production audit is down from 20 moderate and 7 low findings to one unreachable low (`deepmerge`).

Files touched:

- `raw/sources/2026-11-04-bora-dependency-advisories-cleared.md`
- `wiki/sources/bora-node-runtime-and-shield-composition.md`
- `index.md`
- `log.md`

Key result:

- The source record no longer lists the advisories as open.

## [2026-11-10] update | Record LivelyCura Red And Hot App Kickoff

What changed:

- Recorded the owner's new project: Red and Hot, a second branded food-ordering app copied from Check City with identical logic and its own UI later. Captured the identity-only port, the unconfirmed identity defaults, the release-setup steps (including that `eas init` does not restore `updates.url`), the adversarial review result, and inherited Check City defects left unchanged.

Files touched:

- `raw/sources/2026-11-10-livelycura-red-and-hot-app-kickoff.md`
- `wiki/sources/livelycura-red-and-hot-app-kickoff.md`
- `wiki/projects/livelycura-red-and-hot-app.md`
- `wiki/projects/livelycura-check-city-app.md`
- `index.md`
- `log.md`

Key result:

- Red and Hot has its own project page linked to Check City, with the "logic identical, fixes in both apps" convention.

## [2026-11-10] update | Record Red And Hot UI Direction

What changed:

- Recorded the owner's choice of the "Chop Bar" UI direction for Red and Hot, the rule that the UI must look totally different from Check City, what is kept (card price sticker and add button) and what is redesigned (tab bar, product card image, item detail).

Files touched:

- `raw/sources/2026-11-10-livelycura-red-and-hot-ui-direction.md`
- `wiki/sources/livelycura-red-and-hot-ui-direction.md`
- `wiki/projects/livelycura-red-and-hot-app.md`
- `index.md`
- `log.md`

Key result:

- The Red and Hot project page carries the direction, the distinctness rule and the `black` token prerequisite.

## [2026-11-10] update | Record Red And Hot Chop Bar Picks And Build

What changed:

- Recorded the owner's Chop Bar part picks (Signboard plank tab bar, Edge to edge card, Torn paper item screen, photo fill), the build into the app, and that the owner chooses designs by seeing and clicking options.

Files touched:

- `raw/sources/2026-11-10-livelycura-red-and-hot-chop-bar-picks.md`
- `wiki/sources/livelycura-red-and-hot-ui-direction.md`
- `wiki/projects/livelycura-red-and-hot-app.md`
- `log.md`

Key result:

- The Red and Hot pages carry the final picks and the pending device review.

## [2026-11-11] update | Record Red And Hot Brand Colours

What changed:

- Recorded the owner's real logo and brand colours (red and white, red and black), the R&H app icon, the Menu tab icon and the rounded tab bar corners.

Files touched:

- `raw/sources/2026-11-11-livelycura-red-and-hot-brand-colours.md`
- `wiki/sources/livelycura-red-and-hot-ui-direction.md`
- `log.md`

Key result:

- The UI direction record now carries the brand colours that replace Chop Bar's warm palette.

## [2026-11-16] update | Record Agent Workload Limit

What changed:

- Recorded the owner's limit for multi-agent runs on their 16 GB laptop (about four agents at once, a shared two-slot limiter for heavy commands, one headless Chrome at a time) and added it to the software development manual.

Files touched:

- `raw/sources/2026-11-16-agent-workload-limit-on-owner-laptop.md`
- `wiki/sources/agent-workload-limit-on-owner-laptop.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Every agent reading the manual sees the workload limit before starting a parallel run.

## [2026-11-19] ingest | Whole Fix And No Dev Test People Direction

What changed:

- Preserved the owner's direction that an approved fix is delivered whole, including review findings, without "leftovers" questions, and that agents never create test people on the shared dev database for on-screen checks.
- Added both rules to the Personal Operating Manual's change-work preferences.

Files touched:

- `raw/sources/2026-11-19-whole-fix-and-no-dev-test-people-direction.md`
- `wiki/sources/whole-fix-and-no-dev-test-people-direction.md`
- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Every agent sees that approved fixes are finished in one pass and that on-screen checks never seed the shared dev database.

## [2026-11-20] ingest | SERLP AI Tab And Chats Drawer Direction

What changed:

- Preserved the owner's correction that SERLP AI stays a bottom tab whose tap slides in a full-screen AI screen (no header button, no swipe between pages), that the chats drawer pushes the chat aside like the Claude and ChatGPT apps, and that "tab" in the owner's action descriptions means "tap".
- Added it to the SERLP Mobile project page's durable conventions.

Files touched:

- `raw/sources/2026-11-20-serlp-ai-tab-and-chats-drawer-direction.md`
- `wiki/sources/serlp-ai-tab-and-chats-drawer-direction.md`
- `wiki/projects/serlp-mobile.md`
- `index.md`
- `log.md`

Key result:

- Every agent working on serlp-mobile sees how SERLP AI opens and how its drawer moves, and reads the owner's "tab" as "tap".

## [2026-11-20] update | SERLP AI Drawer Reference And Icons Reversal

What changed:

- Preserved the owner's follow-up: the chats drawer copies the Claude and ChatGPT iPhone apps (from screenshots and a recording), the organization and credits sit at the drawer's foot, and the arrow-up send and boxed-pencil New chat icons go back after the owner withdrew the earlier change.
- Corrected the Source Record and the SERLP Mobile convention, which still said the opposite about the icons.

Files touched:

- `raw/sources/2026-11-20-serlp-ai-drawer-reference-and-icons-reversal.md`
- `wiki/sources/serlp-ai-tab-and-chats-drawer-direction.md`
- `wiki/projects/serlp-mobile.md`
- `index.md`
- `log.md`

Key result:

- Agents see the current drawer design and icons, not the withdrawn ones.

## [2026-11-22] update | Bora Backlog Committed And Deposits Script Made Local-Only

What changed:

- Preserved the owner's "commit everything" instruction and the decision to gitignore `scripts/deposits_production`, like the other production script folders.
- Recorded commit `ca3cfa1` on `feature/updates`: the audit fixes and deposit and withdrawal backlog work that the project page listed as uncommitted, plus the 2026-11-22 handoff. Not pushed.

Files touched:

- `raw/sources/2026-11-22-bora-backlog-committed-and-deposits-script-gitignored.md`
- `wiki/sources/bora-local-only-scripts.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents know the backlog work is committed, not loose in the working tree, and that `scripts/deposits_production` must never be committed.

## [2026-11-22] update | Bora Emails Matched Ignoring Letter Case

What changed:

- Preserved the owner's reversal of the same day's "lookups stay exact" decision and the approval of case-insensitive matching, with emails still stored and sent exactly as typed.
- Recorded the `email_ci_1` collation index, the users-query guard, the migration, the read-only production audit, and the new same-day handoff `docs/frontend-handoff-2026-11-22-emails.md`.
- Replaced the project convention that stored emails lowercase.

Files touched:

- `raw/sources/2026-11-22-bora-email-case-insensitive-matching.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/sources/bora-frontend-handoff-frozen.md`
- `log.md`

Key result:

- Agents know Bora matches emails ignoring letter case and never lowercases a stored or sent email, and that the app's no-lowercase build must ship after this backend.

## [2026-11-23] ingest | Record LivelyCura HRM Roles Decide For All HRM

What changed:

- Preserved the product owner's 2026-11-23 answer verbatim: "roles decide" (HR-led through roles) now covers every HRM approval and action, including open-shift pickups, overtime and leave.
- Added a Source Record and one decision line, plus the source, on the Backend, Pharmacy Portal and SERLP Mobile pages, and an index entry.

Files touched:

- `raw/sources/2026-11-23-livelycura-hrm-roles-decide-all-hrm.md`
- `wiki/sources/livelycura-hrm-roles-decide-all-hrm.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/serlp-mobile.md`
- `index.md`
- `log.md`

Key result:

- Agents design every HRM approval and approver notification around roles at the record's branch, with organization-wide roles counting everywhere: HR runs it all where a business has an HR team, branch managers only when given the permissions.

Follow-ups:

- Check the existing HRM approvals and approver notifications against the rule.

## [2026-11-23] ingest | Record Altin Partner Glass UI Redesign

What changed:

- Preserved the user's 2026-11-23 request for a premium glassmorphism look and what the session built and verified.
- Added a Source Record; a convention, evidence line and contradiction on the Altin Partner Mobile page; one React Native glass-gotchas bullet in the development manual; and an index entry.

Files touched:

- `raw/sources/2026-11-23-altin-glass-ui-redesign.md`
- `wiki/sources/altin-glass-ui-redesign.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Altin Partner Mobile's look is glass over warm light, carried by theme tokens and shared components, with real blur only on non-modal chrome; agents avoid the four React Native pitfalls the pass hit.

Follow-ups:

- Check the glass on Android, where chrome falls back to opaque fills.

## [2026-11-24] ingest | Record Altin UI SERLP Reference Correction

What changed:

- Preserved the user's 2026-11-24 corrections rejecting the 2026-11-23 glassmorphism pass and naming SERLP Mobile as the reference, with the side-by-side comparison and the rebuilt shell.
- Added a Source Record; marked the glass redesign record superseded; replaced the Altin Partner Mobile look convention, contradiction and evidence lines; made SERLP the Altin UI shell reference in the development manual and added two React Native findings; updated the index.

Files touched:

- `raw/sources/2026-11-24-altin-ui-serlp-reference-correction.md`
- `wiki/sources/altin-ui-serlp-reference-correction.md`
- `wiki/sources/altin-glass-ui-redesign.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Altin Partner Mobile looks like SERLP Mobile: grouped surfaces, Liquid Glass only on floating controls, solid content and header fades, with no decorative glows; agents open the reference app and compare before UI work.

Follow-ups:

- Decide whether Altin moves to a newer Expo SDK for the native iOS 26 tab bar.

## [2026-11-24] update | Correct Altin UI SERLP Reference To Method, Not Copy

What changed:

- Preserved the owner's second 2026-11-24 correction: SERLP Mobile is a reference for the redesign method and quality, not a look to paste into Altin; the apps do different jobs.
- Rewrote the SERLP reference Source Record's claims around the transferable method; corrected the Altin project convention and contradiction lines, the development manual's Altin family bullet, and the index entry.

Files touched:

- `raw/sources/2026-11-24-altin-serlp-reference-not-copy.md`
- `wiki/sources/altin-ui-serlp-reference-correction.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents reuse the SERLP redesign method in Altin's own identity and never describe Altin's UI as matching SERLP.

Follow-ups:

- Owner decision on the 0.3 card border rule versus no-outline light cards.

## [2026-11-24] ingest | Record LivelyCura Loop Renamed SERLP Team

What changed:

- Preserved the product owner's 2026-11-24 request listing six name combinations and their answer, which accepted the session's pick: the staff app Loop is renamed "SERLP Team" in both stores and on the phone.
- Added a Source Record, a summary line, a convention line and a superseded note for the old artwork identity on the Loop project page, and an index entry.

Files touched:

- `raw/sources/2026-11-24-livelycura-loop-renamed-serlp-team.md`
- `wiki/sources/livelycura-loop-renamed-serlp-team.md`
- `wiki/projects/livelycura-loop-app.md`
- `index.md`
- `log.md`

Key result:

- Agents write the staff app's name as "SERLP Team" in everything people read and keep "loop" only in IDs, schemes, storage keys, wire values and identifiers.

Follow-ups:

- Record the Expo SDK on the project page once the upgrade is verified.

## [2026-11-24] update | LivelyCura Loop Stack Now Expo SDK 58

What changed:

- Updated the Loop project page's stack line from Expo SDK 54 to SDK 58 (React Native 0.88, React 19.3, TypeScript 6). The Xcode 27 workarounds are gone, and the lowest supported iOS is now 16.4. This closes the follow-up from the SERLP Team rename record.

Files touched:

- `wiki/projects/livelycura-loop-app.md`
- `log.md`

Key result:

- Agents treat Loop as an SDK 58 app that builds on Xcode 27 without patches or config-plugin workarounds.

Follow-ups:

- None.

## [2026-11-24] ingest | Record LivelyCura Credit SERLP Not LivelyCura

What changed:

- Preserved the product owner's 2026-11-24 correction verbatim. Credit lines in SERLP products say SERLP, not LivelyCura: "SERLP Team · by SERLP", "SERLP Mobile v… · by SERLP", and portal PDFs "Generated by SERLP".
- Added a Source Record, a convention line on the Loop, SERLP Mobile and Pharmacy Portal pages, and an index entry.

Files touched:

- `raw/sources/2026-11-24-livelycura-credit-serlp-not-livelycura.md`
- `wiki/sources/livelycura-credit-serlp-not-livelycura.md`
- `wiki/projects/livelycura-loop-app.md`
- `wiki/projects/serlp-mobile.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `index.md`
- `log.md`

Key result:

- Agents credit SERLP in every product footer and document, and keep LivelyCura only for its real delivery service.

Follow-ups:

- None.

## [2026-11-25] ingest | Record LivelyCura SERLP Team Matches SERLP Mobile Design

What changed:

- Preserved the product owner's 2026-11-24 request verbatim: SERLP Team gets SERLP Mobile's pattern, redesign, dark mode and colours. Recorded how conflicts with SERLP Team's older design-system rules were resolved (SERLP Mobile wins) and the two readability exceptions.
- Added a Source Record, a convention line on the Loop project page, and an index entry.

Files touched:

- `raw/sources/2026-11-25-livelycura-serlp-team-matches-serlp-mobile-design.md`
- `wiki/sources/livelycura-serlp-team-matches-serlp-mobile-design.md`
- `wiki/projects/livelycura-loop-app.md`
- `index.md`
- `log.md`

Key result:

- Agents style SERLP Team after SERLP Mobile and treat SERLP Mobile as the reference when the two apps' design rules disagree.

Follow-ups:

- None.

## [2026-11-25] update | SERLP Team Drops Header Fades

What changed:

- Preserved the product owner's 2026-11-25 request verbatim ("remove the header fades away") and recorded it as a SERLP Team exception to matching SERLP Mobile: no fade under screen headers.
- Updated the SERLP Team design Source Record and the convention line on the Loop project page.

Files touched:

- `raw/sources/2026-11-25-livelycura-serlp-team-no-header-fade.md`
- `wiki/sources/livelycura-serlp-team-matches-serlp-mobile-design.md`
- `wiki/projects/livelycura-loop-app.md`
- `log.md`

Key result:

- Agents keep SERLP Team's headers as a solid band with no fade, while SERLP Mobile keeps its own.

Follow-ups:

- None.

## [2026-11-25] update | Record Altin No Header Fade Decision

What changed:

- Preserved the owner's 2026-11-25 decision that Altin headers are a solid band with no fade under them, after the owner removed the fade themselves and confirmed "remove everywhere".
- Updated the Altin project convention, the SERLP reference Source Record, the development manual's Altin bullet and the index.

Files touched:

- `raw/sources/2026-11-25-altin-no-header-fade.md`
- `wiki/sources/altin-ui-serlp-reference-correction.md`
- `wiki/projects/altin-partner-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents do not add fades under Altin headers; the tab bar and report export bar fades stay.

## [2026-11-25] update | Record Altin App Feature Names Stay On One Line

What changed:

- Preserved the user's 2026-11-25 correction rejecting wrapped feature-name lines under app rows on Search and the Apps directory.
- Added the rule to the Altin project UI direction and the SERLP reference Source Record; updated the index source count.

Files touched:

- `raw/sources/2026-11-25-altin-app-feature-names-one-line.md`
- `wiki/sources/altin-ui-serlp-reference-correction.md`
- `wiki/projects/altin-partner-mobile.md`
- `index.md`
- `log.md`

Key result:

- Agents keep app feature names on one truncated line and do not "fix" the truncation by wrapping.

## [2026-11-25] update | Record Altin UI Redesign Commits

What changed:

- Recorded that the owner-approved Altin UI rework landed on `feature/apps` (`ec4c43f`), with behaviour fixes as separate commits and the owner's environment switch left uncommitted.

Files touched:

- `wiki/projects/altin-partner-mobile.md`
- `log.md`

Key result:

- The Altin project page no longer describes the UI rework as under review.

## [2026-11-25] update | Record Issue-Options-Recommendation Write-Up For Owner Decisions

What changed:

- Preserved the user's 2026-11-25 HRM follow-ups correction asking for the issue explained, the options, and the recommendation, instead of a lone recommendation.
- Added the per-item write-up shape to the LivelyCura HRM feature-by-feature review Source Record and one Communication And Learning bullet to the Personal Operating Manual; refreshed both index entries.

Files touched:

- `raw/sources/2026-11-25-livelycura-hrm-issue-options-recommendation.md`
- `wiki/sources/livelycura-hrm-feature-by-feature-review.md`
- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents put each decision item to the owner as: the issue (how it works today, with an example person), numbered options with what each covers or leaves out (including ones that won't work, and why), then "My recommendation" with the reasons.

## [2026-11-25] ingest | Record LivelyCura "Request For" A Shift Wording

What changed:

- Preserved the product owner's 2026-11-25 wording correction verbatim ("it should either request for this shift or just request not request this shift") and the pick "Option 1": staff copy says "request for" a shift everywhere staff read it; "request" as a noun stays.
- Added a Source Record, one convention line on the Loop app page, and index entries. Built in livelycura-loop-app `a6d0662` and livelycura-backend `2f72bdf57`.

Files touched:

- `raw/sources/2026-11-25-livelycura-request-for-wording.md`
- `wiki/sources/livelycura-request-for-wording.md`
- `wiki/projects/livelycura-loop-app.md`
- `index.md`
- `log.md`

Key result:

- Agents write "Request for this shift", "Request for this shift?", "You can't request for this shift.", "you can request for it again." and "Tap to request for it.", never "request this shift" / "request it".

## [2026-11-25] ingest | Record LivelyCura SERLP Dispatch Matches SERLP Mobile Design

What changed:

- Preserved the product owner's 2026-11-25 words verbatim: move the redesign on to the courier app, and "Keep removed" for the "SERLP DISPATCH" and "Rider account" labels. Recorded how the sessions applied SERLP Mobile's design to SERLP Dispatch (restyle only, no header fades, one Dark mode switch with the crossfade, sign-in artwork kept) and the new native packages.
- Added a Source Record, a convention line on the Courier Mobile project page (marking the older flat-layout and theme-choice-row rules as superseded), and index entries.

Files touched:

- `raw/sources/2026-11-25-livelycura-serlp-dispatch-matches-serlp-mobile-design.md`
- `wiki/sources/livelycura-serlp-dispatch-matches-serlp-mobile-design.md`
- `wiki/projects/livelycura-courier-mobile.md`
- `index.md`
- `log.md`

Key result:

- Agents style SERLP Dispatch after SERLP Mobile, as SERLP Team, and do not bring back the "SERLP DISPATCH" or "Rider account" labels.

Follow-ups:

- None.

## [2026-11-25] update | SERLP Dispatch Redesign Committed, Switch Lessons

What changed:

- Added the commit hashes for the SERLP Dispatch redesign (owner: "Commit and push") and the Dark mode fixes carried to SERLP Mobile and SERLP Team (owner: "yes fix them"), plus two reusable lessons: React Native's iOS Switch sits high in taller rows unless given `alignSelf: "center"`, and overtaken taps are resolved by counting taps rather than comparing values.

Files touched:

- `wiki/sources/livelycura-serlp-dispatch-matches-serlp-mobile-design.md`
- `log.md`

Key result:

- Agents centre every iOS switch in a row and count taps when a later tap can overtake an earlier one still waiting.

Follow-ups:

- None.

## [2026-11-26] ingest | Record SERLP Mobile Create Actions In The Drawer

What changed:

- Preserved the product owner's 2026-11-26 correction verbatim ("remove the add job title button from the job titles screen, it's supposed to be at the create section of the drawer"): in serlp-mobile, list screens don't carry their own "Add X" button at the top; creating goes in the module drawer's Create section and the module home's matching actions as "New X", behind the same permission; a list's empty-state button may stay.
- Added a Source Record, one convention line each on the SERLP Mobile project page and the Software Development Operating Manual, and index entries. Applied in serlp-mobile `0635209b` on `feature/hrm` ("New job title" after "New department" in HRM; the Job titles list lost its top button).

Files touched:

- `raw/sources/2026-11-26-livelycura-serlp-mobile-create-in-drawer.md`
- `wiki/sources/livelycura-serlp-mobile-create-in-drawer.md`
- `wiki/projects/serlp-mobile.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents put serlp-mobile create actions in the module drawer's Create section (and home actions) as "New X", never as a list screen's top button.

Follow-ups:

- Other serlp-mobile lists still have a top create button (HRM Assignments; SMS Segments, Templates, Opt-outs, Lists); whether they move was not discussed with the owner (open question on the Source Record).

## [2026-11-26] ingest | Record LivelyCura Dispatch Offers Ring Until Answered

What changed:

- Preserved the product owner's 2026-11-26 request verbatim (offers keep ringing until the rider answers, like inDrive; customer "driver is here" ringing) and the answer "Yes, build it". Recorded the built design (in-app loop, insistent Android alert, 30 s time-sensitive iPhone repeats, offer-closed message, same who-rings rules, known iPhone limits) and three technical lessons (Expo title pushes are FCM notification messages on Android, so looping needs data-only pushes and the app's own messaging service; anchor `/android` and `/ios` in `.easignore`; cancel-then-repost an insistent alert first posted during a call).
- Added a Source Record, a convention line on the Courier Mobile project page, and an index entry.

Files touched:

- `raw/sources/2026-11-26-livelycura-dispatch-offers-ring-until-answered.md`
- `wiki/sources/livelycura-dispatch-offers-ring-until-answered.md`
- `wiki/projects/livelycura-courier-mobile.md`
- `index.md`
- `log.md`

Key result:

- Agents treat ringing-until-answered as the approved offer behaviour in SERLP Dispatch and send Android ring offers as data-only pushes.

Follow-ups:

- Customer-side "rider is here" ringing waits for the owner's choice of party (open question on the Source Record).

## [2026-11-27] update | SERLP Dispatch Ringing Uses Packages, Ringtone 1C

What changed:

- Preserved the product owner's 2026-11-27 words verbatim: use a package for Android instead of a custom module ("notify-kit route"; "I don't want us to build any module we either use the package and make sure it works"), make the ringtone "something disturbing" and pick 1C, accept the short start-up gap on a fully closed app, keep the app efficient for Android riders in Ghana, and test on the owner's iPhone 17 Pro Max simulator.
- Updated the Dispatch ringing Source Record (architecture now react-native-notify-kit + Expo background task, expo-task-manager 57.0.24 lessons, foreground data-only lesson corrected) and the Courier Mobile project page (ringing line, speed-first convention), and refreshed index entries.

Files touched:

- `raw/sources/2026-11-27-livelycura-dispatch-ringing-packages-and-ringtone.md`
- `wiki/sources/livelycura-dispatch-offers-ring-until-answered.md`
- `wiki/projects/livelycura-courier-mobile.md`
- `index.md`
- `log.md`

Key result:

- Agents build SERLP Dispatch native features with maintained packages, not custom modules, keep expo-task-manager on the SDK's latest patch, and design for low-end Android on weak data first.

Follow-ups:

- Android emulator and real-phone checks of the ringing; customer-side "rider is here" ringing still waits for the owner's choice of party.

## [2026-11-27] update | SERLP Dispatch Android Push Keys

What changed:

- Preserved what the session observed when an Android emulator test of the ringing failed (Expo holds an FCM V1 key only for SERLP Dispatch's store app id; dev and preview builds have none; dev variant id `.dev` doesn't match the dev Firebase file) and the product owner's 2026-11-27 decision, verbatim: "okay then we have to test it in production, and if it didn't work we can fix it".
- Added the push-key lesson to the Dispatch ringing Source Record and an Android push line to the Courier Mobile project page.

Files touched:

- `raw/sources/2026-11-27-livelycura-dispatch-android-push-keys.md`
- `wiki/sources/livelycura-dispatch-offers-ring-until-answered.md`
- `wiki/projects/livelycura-courier-mobile.md`
- `log.md`

Key result:

- Agents know SERLP Dispatch dev and preview Android builds can't receive pushes and check Android push behaviour on production builds.

Follow-ups:

- Real-phone checks of the ringing on the production build; customer-side "rider is here" ringing still waits for the owner's choice of party.

## [2026-11-27] ingest | Call Center Agent Dashboard Shows The Agent's Own Live Fulfilled Sales

What changed:

- Preserved the user's 2026-11-27 request and their manager's relayed request, verbatim, for a dashboard showing only the signed-in agent's own sales, counted on fulfilled orders and updated live, plus read-only probes from an agent session of which totals, reports and chat reads an agent may use.
- Added a Source Record and updated the Call Center Web App project page (dashboard ownership line, agent-scoping rule, verification step, evidence, open question) and index entries.

Files touched:

- `raw/sources/2026-11-27-call-center-agent-dashboard-contract.md`
- `wiki/sources/call-center-agent-dashboard-contract.md`
- `wiki/projects/call-center-web-app.md`
- `index.md`
- `log.md`

Key result:

- Agents know the call-center totals queries are brand-wide unless `callCenterAgentId` is passed, sales count on `DELIVERED`/`COMPLETED`, and the sales and chat operations reports are admin-only.

Follow-ups:

- A self-scoped agent chat-stats read on the backend would replace paging the brand's closed support queue.

## [2026-11-28] update | Call Center Agent Dashboard UI Rework And BarChart Lessons

What changed:

- Preserved the user's 2026-11-28 request, verbatim ("this is okay but improve the ui"), the layout a design panel chose, and three Mantine BarChart behaviours seen in the browser.
- Updated the agent dashboard Source Record (second raw file, UI and chart lessons) and the Call Center Web App dashboard ownership line.

Files touched:

- `raw/sources/2026-11-28-call-center-agent-dashboard-ui.md`
- `wiki/sources/call-center-agent-dashboard-contract.md`
- `wiki/projects/call-center-web-app.md`
- `log.md`

Key result:

- Agents keep the dashboard to one dominant net-sales figure in the Customers page shell, and know that on recharts 3 Mantine bars must stay unanimated, the grid needs `syncWithTicks`, and tick contrast needs `--chart-text-color`.

Follow-ups:

- The app-wide `primaryShade: 5` makes some light-mode `-light` text low-contrast; that needs its own pass.

## [2026-11-28] update | Call Center Agent Dashboard Rebuilt As Analytics

What changed:

- Preserved the user's 2026-11-28 request, verbatim ("I want to see that analytics feel in it"), the agent-readable data confirmed by probe (per-branch list, delivery/pickup and payment filters), what was built, and the chart and state lessons from a five-lens review.
- Updated the agent dashboard Source Record and the Call Center Web App dashboard ownership line.

Files touched:

- `raw/sources/2026-11-28-call-center-agent-dashboard-analytics.md`
- `wiki/sources/call-center-agent-dashboard-contract.md`
- `wiki/projects/call-center-web-app.md`
- `log.md`

Key result:

- Agents know the call-center dashboard is an analytics page built from four aliased, agent-scoped operations, and how to avoid the comparison, accessibility and offline-state traps the review found.

Follow-ups:

- Commit on the user's word; app-wide `primaryShade: 5` contrast still needs its own pass.

## [2026-11-28] update | Call Center Agent Dashboard Rearranged As A Bento Grid

What changed:

- Preserved the user's 2026-11-28 request, verbatim ("arrangement and the refresh button is not necessary"), what the three inspiration shots had in common, the bento layout built from them, and two layout lessons.
- Updated the agent dashboard Source Record, the Call Center Web App dashboard ownership, convention and verification lines, and the index entry.

Files touched:

- `raw/sources/2026-11-28-call-center-agent-dashboard-bento.md`
- `wiki/sources/call-center-agent-dashboard-contract.md`
- `wiki/projects/call-center-web-app.md`
- `index.md`
- `log.md`

Key result:

- Agents lay the call-center dashboard out as a bento grid of separate cards under a greeting header, with no manual refresh button, and balance the rows that a spanning card covers.

Follow-ups:

- Commit on the user's word.

## [2026-11-28] update | Call Center Dashboard Cut To Six Cards; Orders Tab Agent Filter

What changed:

- Preserved the user's 2026-11-28 request, verbatim, to keep only six dashboard cards and add an Orders-tab filter for an agent's latest orders, plus what was built and checked against the live API.
- Updated the agent dashboard Source Record (scope, the Orders filter contract, the now-moot chat-stats question), the Call Center Web App ownership, convention, verification and open-question lines, and both index entries.

Files touched:

- `raw/sources/2026-11-28-call-center-dashboard-six-cards-and-orders-filter.md`
- `wiki/sources/call-center-agent-dashboard-contract.md`
- `wiki/projects/call-center-web-app.md`
- `index.md`
- `log.md`

Key result:

- Agents keep the dashboard to the six cards the user named, send agents to the Orders tab's "Taken by: Me" filter for their own latest orders, and persist that filter as a choice, never an agent id.

Follow-ups:

- Commit on the user's word. The Orders filter badge counts an unset status as active, a bug that predates this change.

## [2026-11-28] update | Call Center Dashboard Area Chart Restored At The Bottom

What changed:

- Preserved the user's 2026-11-28 request, verbatim, to show the area chart at the bottom of the dashboard, plus what was built and checked in the browser.
- Updated the agent dashboard Source Record (raw list and a chart line amending the six-card scope), the Call Center Web App ownership and convention lines, and both index entries.

Files touched:

- `raw/sources/2026-11-28-call-center-dashboard-area-chart-at-bottom.md`
- `wiki/sources/call-center-agent-dashboard-contract.md`
- `wiki/projects/call-center-web-app.md`
- `index.md`
- `log.md`

Key result:

- The dashboard is the six named cards plus the this-period-vs-last area chart as one full-width bottom row at every size; a failed breakdown's error fills the breakdown rows so the gap above the chart stays even.

Follow-ups:

- Commit on the user's word.

## [2026-11-28] update | Altin Booking-First UI: The Drafts Are The Visual Target

What changed:

- Preserved the user's 2026-11-28 rejection of the built booking-first UI, verbatim, with what had been built and what the session's audit found.
- Added a Source Record making the approved drafts the visual target, and a matching Durable Conventions line and Evidence entry on the Altin Partner Mobile project page.

Files touched:

- `raw/sources/2026-11-28-altin-booking-first-ui-not-drafted.md`
- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `wiki/projects/altin-partner-mobile.md`
- `index.md`
- `log.md`

Key result:

- Booking-first screens are built from the drafted PNGs on changed shared primitives and checked side by side on the device, not just reworded.

- Recorded the user's same-day decisions: the organization line ships on tab headers, the drafts' type scale caps weights at 700, and one outline icon set is used everywhere.

Follow-ups:

- Card border stays 0.3 until the user decides on the drafts' 0.5.

## [2026-11-28] update | Altin Book Flow First And Real iOS Glass

What changed:

- Preserved the user's instruction, verbatim, to build the shipper Book screens S1 to S3 first, with an organization-switcher-and-bell header, a searched To address and real iOS Liquid Glass on the tab bar and buttons.
- Added it to the drafts-are-the-target Source Record and the Altin project page's booking-first UI convention.

Files touched:

- `raw/sources/2026-11-28-altin-book-flow-and-glass-direction.md`
- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `wiki/projects/altin-partner-mobile.md`
- `index.md`
- `log.md`

Key result:

- The Book tab is rebuilt from S1 to S3 before the Orders tab, and members never type coordinates.

## [2026-11-28] update | Altin Book Flow Built: Glass And Pricing Outcomes

What changed:

- Recorded how the Book flow and glass were built. Covers regular interactive glass, the tab-bar fade confined to the strip under the capsule, the native `BottomTabs` attempt being dropped, To searched through the API's `geocodeByAddress`, and when prices are fetched.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows the glass and pricing choices already made and why, pending the owner's sign-off.

## [2026-11-28] update | Altin Book Tab Corrections: Header, Pickers, Google Search, Booking Folder

What changed:

- Recorded the owner's corrections:
  - The pre-redesign organization header.
  - Search-in-header pickers with a smaller back button and lighter shadow.
  - The To chevron.
  - One-tap quick picks.
  - A visible Change on the summary.
  - Google Places address search.
  - The `src/booking` folder.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- Booking is its own feature folder, and To is searched on Google as on the web.

## [2026-11-28] update | Altin Book Tab: Google Places Key Constraint

What changed:

- Recorded that the mobile address search uses Places API (New) only, because the legacy Places web service can't serve an app-restricted key, and what the key needs (Places API (New), iOS bundle ids, Android package plus signing SHA-1).

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent sets up or debugs the Google key without rediscovering why the legacy fallback was removed.

## [2026-11-29] update | Altin Book Tab: Smaller Tab Bar, Solid Search Fields

What changed:

- Recorded the owner's corrections: a slightly smaller tab bar (56 pt capsule, 21 pt icons), and search fields that are solid with no shadow, because Liquid Glass's own shadow can't be turned down.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- Search stays out of glass, and the tab bar keeps the smaller size the owner asked for.

## [2026-11-29] update | Altin Search Fields Stay Glass

What changed:

- Corrected the same day's entry: the owner rejected solid search fields. Search stays Liquid Glass with the buttons' shadow, fixed by giving the field a fixed height so the glass radius is capped.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- Search fields are glass like the header buttons; never flatten them to drop the shadow.

## [2026-11-29] update | Altin Tab Bar: Sliding Selection Pill

What changed:

- Recorded that Altin's tab bar now uses the sliding Reanimated selection pill from SERLP Mobile and Loop, after the owner flagged the missing tab-change animation.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- Working controls from the owner's other apps get ported, not re-invented.

## [2026-11-29] update | Altin Tab Bar: Native iOS 26 Bar Like SERLP

What changed:

- Recorded that Altin's tab bar is now Apple's native Liquid Glass bar on iPhone, as on SERLP Mobile, with the version pins it needs on Expo 54 and why.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows the native bar is the target, the drawn bar is only the fallback, and which versions must stay pinned.

## [2026-11-29] update | Altin Orders Header Search And Fallback Bar Height

What changed:

- Recorded the owner's corrections: the drawn fallback tab bar matches the native bar's 62 pt, and the Orders tab drops its organization line, with Search swapping the segment chips for a search field and Cancel swapping them back.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The Orders header's search behaviour and the fallback bar size are on record.

## [2026-11-29] update | Altin Order Page (S6) And Book Again

What changed:

- Recorded the rebuilt order page: the S6 layout, the riders relay, and Book again, plus why Share and Cancel are left out and how Book again finds the pickup outlet.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows the S6 layout decisions and the Book again outlet-matching rule.

## [2026-11-29] update | Altin Money Tab (S7)

What changed:

- Recorded the owner's sign-off on the order page and the Money tab built to draft S7, with the API gaps that shape it and the production data facts behind the count pill and invoice titles.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows what S7 shows, what waits on the backend (spend and discount totals, invoice due date, paying an invoice), and why.

## [2026-11-29] update | Altin Money Header Correction

What changed:

- Recorded the owner's correction to the Money tab header: the organization switcher is removed and the notifications bell sits on the right.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent won't restore the organization line on Money.

## [2026-11-29] update | Altin Money Invoice Rows Correction

What changed:

- Recorded the owner's correction to Money's invoice rows: no View button; tapping the row opens the invoice.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent won't add View buttons back to invoice rows.

## [2026-11-29] update | Altin Money Invoices Ledger

What changed:

- Recorded the redesigned Money invoices section: an owed sentence over ledger rows with right-aligned totals, and how the owed figure is computed.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows the invoices layout and that "You owe" subtracts recorded payments and never shows a partial sum.

## [2026-11-29] update | Altin More Tab (S8)

What changed:

- Recorded the owner's sign-off on Money and the More tab built to draft S8, with Discounts, Saved items, Team outlet limits and the shorter outlet form, and the open question of the portal's address.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows what S8 shows, which writes it adds, and what still waits (portal address, map pin).

## [2026-11-29] update | Altin More: Web Extras Over Saved Items

What changed:

- Recorded the owner's correction to More: Saved items removed; Tips, Sponsored discounts and Dispatch links added, read-only as on the web.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent keeps More aligned with the web partner app's Orders extras and won't bring Saved items back.

## [2026-11-29] update | Altin More Features Live Under src/more

What changed:

- Recorded the owner's folder rule: features reached from More live under `src/more/<feature>`.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent puts More features in `src/more` instead of new top-level folders.

## [2026-11-29] update | Altin Outlet Staff (S9)

What changed:

- Recorded the outlet staff build: regulars with Again on Book, the outlet on More's card, and the orders API's 100-per-page limit.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows what S9 adds and what it leaves out.

## [2026-11-29] update | Altin Fleet Tabs (F1–F6)

What changed:

- Recorded the fleet build (Today, Riders, rider page, Orders, Money, More), the web rules it follows, and what production showed (100-per-page limit, the paused COD report, no waiting-orders API).

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows what the fleet tabs show and which gaps wait on the backend.

## [2026-11-29] update | Altin Fleet Headers And Today Redesign

What changed:

- Recorded the owner's correction that fleet tab headers follow the shipper ones (switcher and bell on the first tab, title only elsewhere), and the rejection and redesign of fleet Today in Money's card language.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `wiki/projects/altin-partner-mobile.md`
- `log.md`

Key result:

- The next agent knows the header rule across tab sets and why Today departs from draft F1.

## [2026-11-29] update | Altin Fleet App Signed Off

What changed:

- Recorded the owner's sign-off of the fleet app (F1–F6, redesigned Today, shared headers); every booking-first draft is now built and signed off.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows the booking-first build is complete and awaits only the owner's word to commit.

## [2026-11-29] update | Altin Fleet Sign-Off Corrected

What changed:

- Corrected the previous entry: the owner signed off only the shared headers and the redesigned Today screen, not the fleet app; recorded what remains (rider page, fleet Orders, fleet Money, Needs you's four kinds).

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The record no longer claims the booking-first build is complete.

## [2026-11-29] update | Altin Fleet Screens Reworked To Drafts

What changed:

- Recorded the rework of Needs you (four kinds), the rider page, fleet Orders (Waiting) and fleet Money after the owner's correction, and the production findings behind it (courier balance null for partners; riders' cash from unreconciled cash orders; fleets see waiting orders).

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows where riders' cash comes from and that waiting orders are visible to fleets.

## [2026-11-30] update | Altin Reassign Button, Rider Map, Orders By Stage

What changed:

- Recorded the owner's three corrections (Reassign as a real button, the rider map, Moving vs All by stage), the react-native-maps install and rebuild, and the post-rebuild Metro race.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows actions are never pills, where the rider pin comes from, and how fleet Orders splits.

## [2026-11-30] update | Altin Fleet Orders Opens On All

What changed:

- Recorded the owner's correction that fleet Orders' All chip comes first and is the default view.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The chip order is settled: All, Moving, Waiting, Done today, Failed.

## [2026-11-30] update | Altin Rider Map To Draft

What changed:

- Recorded the rider map's rebuild to draft F3 (muted, labelled place sentence, freshest pin) and why Apple's attribution must stay.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent won't try to hide Apple's map attribution.

## [2026-11-30] update | Altin Rider Map On OpenStreetMap; Sessions Filter Bug

What changed:

- Recorded the switch to OpenStreetMap (MapLibre, OpenFreeMap), the owner's size and zoom rules, and the root cause of the wrong pin: the API ignores the sessions query's courier filter.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent never trusts the sessions courier filter and keeps the map full size at street level.

## [2026-11-30] update | Altin Availability History Matches The Rider

What changed:

- Recorded the fix to a rider's Availability history (sessions matched to the rider on the phone, capped at 1,000) and that the API's vehicle filter works while its courier filter doesn't.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows which session filters the API honours.

## [2026-11-30] update | Altin Rider Map And Availability History Signed Off

What changed:

- Recorded the owner's sign-off of the fleet rider map (OpenStreetMap, current location) and a rider's Availability history; the rest of the rider page, Needs you, fleet Orders and fleet Money still await sign-off.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent knows exactly which fleet pieces the owner approved and which remain.

## [2026-11-30] update | Altin Rider Page Signed Off

What changed:

- Recorded the owner's sign-off of the whole fleet rider page; Needs you, fleet Orders and fleet Money still await sign-off.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent leaves the rider page as approved and moves to the remaining fleet screens.

## [2026-11-30] update | Altin Needs You Signed Off

What changed:

- Recorded the owner's sign-off of the fleet Needs you list; fleet Orders and fleet Money still await sign-off.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent leaves Needs you as approved and moves to fleet Orders.

## [2026-11-30] update | Altin Search Field Alignment And Size

What changed:

- Recorded the owner's search field correction: the input fills the well so the placeholder centres on the icon, and the field that swaps in for chips on Riders and Orders is 48 pt.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent keeps search inputs full-height in their well and uses the 48 pt size where the field replaces chips.

## [2026-11-30] update | Altin Search Field Fix Approved

What changed:

- Recorded the owner's approval of the search field alignment and 48 pt swap-in size.

Files touched:

- `wiki/sources/altin-booking-first-ui-mockups-are-the-target.md`
- `log.md`

Key result:

- The next agent treats the search field sizes and full-height input as approved.

## [2026-11-30] update | SERLP Lead Generation Directive

What changed:

- Recorded the owner's lead-generation directive: research multi-branch Ghana businesses, keep leads in SERLP HQ's own CRM, skip prospects that already have their own developers or mandated systems, and do outreach one-to-one only.

Files touched:

- `raw/sources/2026-11-30-serlp-lead-generation-directive.md`
- `wiki/sources/serlp-lead-generation-directive.md`
- `wiki/projects/serlp.md`
- `index.md`
- `log.md`

Key result:

- The next agent adds leads in SERLP HQ → CRM → Leads, applies the exclusion rule, and never sends outreach without the owner's yes.

## [2026-11-30] update | SERLP Outreach Plan

What changed:

- Recorded the owner's direction that first outreach messages show a general plan for running software across many branches, modelled on the full client proposals already written.

Files touched:

- `raw/sources/2026-11-30-serlp-outreach-plan-directive.md`
- `wiki/sources/serlp-lead-generation-directive.md`
- `wiki/projects/serlp.md`
- `index.md`
- `log.md`

Key result:

- The next agent attaches the multi-branch plan to first messages and keeps it general (no client names, no price figures).

## [2026-12-01] update | Bora BCL Withdrawal Postdata Contract

What changed:

- Recorded BCL's new withdrawal contract (postdata `WithdrawalRequest` with an XML `xmlDetail` and `PayoutDetails`) and the backend change that uses it.

Files touched:

- `raw/sources/2026-12-01-bora-bcl-withdrawal-postdata-contract.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Withdrawals go to `/api/partner/postdata`, not `addcicashwithdrawal_bcl`; values are XML-escaped; BCL's response shape and acceptance of omitted payout fields are still unconfirmed.

## [2026-12-01] ingest | Foundry Backend Bootstrap

What changed:

- Recorded the Foundry Backend directive (general multi-client backend modelled on LivelyCura), its verified foundation, and the GraphQL Codegen bootstrap lesson.

Files touched:

- `raw/sources/2026-12-01-foundry-backend-bootstrap-directive.md`
- `wiki/sources/foundry-backend-bootstrap-directive.md`
- `wiki/projects/foundry-backend.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Backend codegen reads a resolver-free SDL module; Codegen CLI 8 on Node 26 bypasses path aliases and reports false success, so the CommonJS 5.x line stays pinned.

## [2026-12-01] update | Bora Payout Details Rules Settled

What changed:

- Recorded the owner's correction: which payout fields each type needs, and that no `walletId` means no `PayoutDetails` (BCL holds the details in Flex). Removed the item from the BCL open list.

Files touched:

- `raw/sources/2026-12-01-bora-payout-details-rules-owner-correction.md`
- `wiki/sources/bora-deposit-withdrawal-flow-decisions-and-fix-backlog.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents stop listing omitted payout fields or a missing `PayoutDetails` as questions for BCL.

## [2026-12-01] update | Foundry Backend Shutdown Correction

What changed:

- Recorded the user's correction that backend bootstraps need no app-level stop function; shutdown logs and exits like LivelyCura.

Files touched:

- `raw/sources/2026-12-01-foundry-backend-shutdown-correction.md`
- `wiki/sources/foundry-backend-bootstrap-directive.md`
- `wiki/projects/foundry-backend.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `log.md`

Key result:

- Signal handlers in new backends log and exit; Apollo's own drain plugins stay inside the GraphQL server factory as in the reference.

## [2026-12-01] update | Bora Store Review Account Decision

What changed:

- Recorded the owner's decisions for the App Store / Play Store review account: fixed code for signup, sign-in, forgot-password and existing-customer codes; phone and code as source constants, not environment variables; withdrawal and wallet codes stay random; no send cooldown for its fixed codes; account already created in production.

Files touched:

- `raw/sources/2026-12-01-bora-store-review-account-fixed-code-decision.md`
- `wiki/sources/bora-store-review-account.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents build the review account on source constants and never propose environment variables for it.

## [2026-12-01] update | Foundry Backend Environment Contract

What changed:

- Recorded that Foundry's environment contract is its own `.env.default`; LivelyCura's variables are not copied.

Files touched:

- `raw/sources/2026-12-01-foundry-backend-env-contract-decision.md`
- `wiki/sources/foundry-backend-bootstrap-directive.md`
- `wiki/projects/foundry-backend.md`
- `log.md`

Key result:

- Foundry reads only `NODE_ENV`, `PORT`, `MONGO_URL`, `JWT_SECRET_KEY` and `CORS_ALLOWED_ORIGINS`; new variables arrive with the feature that reads them.

## [2026-12-01] update | Bora Store Review Account Built

What changed:

- Recorded the build of the store review account's fixed code (uncommitted): where the rule lives, which flows skip sending and the cooldown, and the verification results.

Files touched:

- `wiki/sources/bora-store-review-account.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Agents know the review-account code is built and where to find it.

## [2026-12-01] update | Bora Store Review Account Committed

What changed:

- Recorded that the store review account's fixed code was committed as `a607d70` and pushed to `feature/updates` at the owner's instruction; not deployed.

Files touched:

- `wiki/sources/bora-store-review-account.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Agents treat the review-account code as committed and pushed, awaiting deploy.

## [2026-12-01] ingest | Imperium Vault Guard Platform Brief

What changed:

- Ingested the draft Imperium Vault Guard brief with the user's architecture decisions and created the project hub, architecture and build plan, and the existing customer-portal assessment.

Files touched:

- `raw/sources/2026-12-01-imperium-vault-guard-platform-brief.md`
- `wiki/sources/imperium-vault-guard-platform-brief.md`
- `wiki/projects/imperium-vault-guard.md`
- `wiki/projects/imperium-customer-portal.md`
- `wiki/concepts/imperium-vault-guard-platform-architecture.md`
- `wiki/projects/foundry-backend.md`
- `index.md`
- `log.md`

Key result:

- Foundry is multi-tenant with Imperium as first tenant; website and customer portal are separate apps; UK/GBP first; build starts with the backend foundation and the marketing website.

## [2026-12-01] update | Foundry Backend Phase 1 Slice 1

What changed:

- Recorded Foundry's migrations runner, organization and client-app registry, `client` header resolution, the user's move of the env module and switch to a hosted development cluster.

Files touched:

- `wiki/projects/foundry-backend.md`
- `log.md`

Key result:

- Imperium's organization and three client apps exist through migration `2026-12-01-imperium-organization-v1`; every app request now carries its tenant.

## [2026-12-01] update | Foundry Customer Authentication

What changed:

- Recorded the user's auth decisions (revocable sessions, Argon2id, Resend) and the built customer authentication slice.

Files touched:

- `raw/sources/2026-12-01-foundry-auth-decisions.md`
- `wiki/sources/imperium-vault-guard-platform-brief.md`
- `wiki/projects/foundry-backend.md`
- `wiki/concepts/imperium-vault-guard-platform-architecture.md`
- `log.md`

Key result:

- Customers register, verify by emailed code, sign in and hold rotating refresh sessions scoped to one organization; email needs Resend keys in `.env`.

## [2026-12-01] ingest | Foundry LivelyCura Structure Correction

What changed:

- Recorded the user's correction and answers, and rewrote the Foundry page around the LivelyCura layout: users, auth, crm/customers, notifications/emails, tenant-neutral platform, shared admin portal.

Files touched:

- `raw/sources/2026-12-01-foundry-livelycura-structure-correction.md`
- `wiki/sources/foundry-livelycura-structure-correction.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/imperium-vault-guard.md`
- `wiki/concepts/imperium-vault-guard-platform-architecture.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Map a named reference backend's domain ownership before creating domains; Foundry now mirrors LivelyCura's structure without tenant names, verified by 102 tests and an adversarial review.

## [2026-12-01] update | Foundry CORS Not In Env

What changed:

- Recorded the user's instruction that allowed CORS origins are not environment configuration, and the LivelyCura-style origin rule that replaced the variable.

Files touched:

- `raw/sources/2026-12-01-foundry-cors-not-in-env.md`
- `wiki/sources/foundry-livelycura-structure-correction.md`
- `wiki/projects/foundry-backend.md`
- `log.md`

Key result:

- Production CORS accepts built-in app domains and registered apps' `webBaseUrl`; development and staging accept every origin.

## [2026-12-01] ingest | Foundry Admin And Tenants Portal Directive

What changed:

- Recorded the user's directive for two built-in apps: Foundry admin for the platform owner, and the shared tenants portal. Then recorded the verified backend slice: platform roles, organizations, hrm roles/employees/assignments, a permission catalog, Shield permission rules, per-app login access, the separation rule and the grant script.

Files touched:

- `raw/sources/2026-12-01-foundry-admin-and-tenants-portal-directive.md`
- `wiki/sources/foundry-admin-and-tenants-portal-directive.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/imperium-vault-guard.md`
- `wiki/concepts/imperium-vault-guard-platform-architecture.md`
- `index.md`
- `log.md`

Key result:

- Imperium staff use the shared tenants portal, and Foundry admin is the owner's console. Platform roles never grant access inside an organization. This is verified by 125 tests and 4 caught mutants.

## [2026-12-02] update | Foundry Admin And Tenants Portal Foundations

What changed:

- Added project pages for the two built-in Foundry apps, and linked them from the Foundry Backend page.

Files touched:

- `wiki/projects/foundry-admin-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/foundry-backend.md`
- `index.md`
- `log.md`

Key result:

- Both portals have a session foundation that is verified in a real browser and mutation-checked: login, refresh, cross-tab sync, logout, the separation between platform and tenant access, and the organization switcher. Neither has business screens yet.

## [2026-12-02] ingest | Foundry Own UI Design Directive

What changed:

- Recorded the user's instruction that Foundry gets its own UI, colors and design, and that reference projects are never copied visually. Promoted this into the development and bootstrap manuals as a general rule.

Files touched:

- `raw/sources/2026-12-02-foundry-own-ui-design-directive.md`
- `wiki/sources/foundry-own-ui-design-directive.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/syntheses/new-project-bootstrap-operating-manual.md`
- `wiki/projects/foundry-admin-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `index.md`
- `log.md`

Key result:

- Reference projects supply structure, naming, flows and method; each new product designs its own visual identity.

## [2026-12-02] ingest | Design Skills Install

What changed:

- Recorded the user's install directive: frontend-design and ui-ux-pro-max are global; Impeccable is installed per Foundry project with its hooks off.

Files touched:

- `raw/sources/2026-12-02-design-skills-install-directive.md`
- `wiki/sources/design-skills-install.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Every project can use the two global design skills; Foundry projects also have Impeccable.

## [2026-12-02] ingest | LivelyCura PostHog One Project

What changed:

- Recorded the owner's decision to move every LivelyCura app, portal, the SERLP website and the backend onto one PostHog Production project and one Staging project, with apps told apart by a permanent `app_name` tag added in `before_send`. Added the rule to the LivelyCura Family section of the development manual and settled Red and Hot's PostHog open question.

Files touched:

- `raw/sources/2026-12-02-livelycura-posthog-one-project.md`
- `wiki/sources/livelycura-posthog-one-project.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/projects/livelycura-red-and-hot-app.md`
- `index.md`
- `log.md`

Key result:

- New LivelyCura apps reuse the shared PostHog keys and pick a new `app_name`; no new PostHog project.

## [2026-12-02] update | SERLP Proposals By Audience

What changed:

- Recorded the owner's direction to split sales proposals by audience: restaurant full plan, call-centre-only and app-only proposals for restaurants, and a core ERP proposal for pharmacies, retailers, supermarkets and single-branch businesses, all price-free and limited to verified features.

Files touched:

- `raw/sources/2026-12-02-serlp-proposals-by-audience-directive.md`
- `wiki/sources/serlp-lead-generation-directive.md`
- `wiki/projects/serlp.md`
- `index.md`
- `log.md`

Key result:

- The next agent picks the proposal by the lead's audience and never claims an unbuilt feature.

## [2026-12-02] ingest | Owner Reports Are Facts Correction

What changed:

- Recorded the owner's correction that a reported observation (CI didn't start) is fact, and that the agent finds the cause instead of saying what it can't see. Added it to the personal operating manual.

Files touched:

- `raw/sources/2026-12-02-owner-reports-are-facts-correction.md`
- `wiki/sources/owner-reports-are-facts-correction.md`
- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- For CI that didn't run, check GitHub's public status page first and lead with the cause.

## [2026-12-02] update | Foundry Admin Portal Refactor And Register Design

What changed:

- Recorded the admin portal's state after it was refactored to the user's own frontend code standard and given the approved register design. Organizations, Users and Roles are built with slide-over detail; React Hook Form replaced Formik; the standard is enforced by a structure test and ESLint.

Files touched:

- `wiki/projects/foundry-admin-portal.md`
- `log.md`

Key result:

- 548 tests pass; the three registers were checked in a browser, light and dark, against a seeded backend.

## [2026-12-02] update | Foundry Admin Full-Width Pages

What changed:

- Recorded the user's correction that admin pages were boxed into the middle of the screen. Content now fills the width beside the sidebar; only create forms keep a left-aligned 80rem cap.

Files touched:

- `wiki/projects/foundry-admin-portal.md`
- `log.md`

Key result:

- No centred max-width on Foundry admin pages.

## [2026-12-02] update | Foundry Admin Slide-Over, Toast And Title Choices

What changed:

- Recorded three design choices the user made for Foundry admin: every slide-over uses tabs with a pinned footer, toasts sit bottom-right, and page titles are 24px.

Files touched:

- `wiki/projects/foundry-admin-portal.md`
- `log.md`

Key result:

- One slide-over pattern across organizations, users and roles.

## [2026-12-02] update | Foundry Admin Screens Approved

What changed:

- Recorded the user's approval of the Foundry admin screens (Organizations, Users, Roles with tabbed slide-overs) and the move to the tenants portal mock.

Files touched:

- `wiki/projects/foundry-admin-portal.md`
- `log.md`

Key result:

- Admin look and structure are the approved baseline for the tenants portal.

## [2026-12-02] update | Foundry Tenants Portal Design Approved

What changed:

- Recorded the user's approval of the tenants portal mock (switcher-topped sidebar, Organization overview cards, No workspace, Sign in) and the decision to drop the Home launcher.

Files touched:

- `wiki/projects/foundry-tenants-portal.md`
- `log.md`

Key result:

- The tenants portal build follows the approved mock and the user's code standard.

## [2026-12-03] update | Foundry Tenants Portal Built To Approved Mock

What changed:

- Recorded that the tenants portal was rebuilt to the approved mock and the user's code standard (switcher-topped sidebar, organization overview, auth screens, React Hook Form, structure and import-ban tests), with the session and workspace infrastructure unchanged.

Files touched:

- `wiki/projects/foundry-tenants-portal.md`
- `log.md`

Key result:

- 417 tests pass; verified in a browser against the seeded backend. Open: `isSystem` in the session fragment; no tenant-readable permission catalog.

## [2026-12-03] update | Bora Withdrawal Flow Handoff

What changed:

- Recorded the new customer-app handoff `docs/frontend-handoff-2026-12-03-withdrawals.md`, which describes the whole withdrawal flow and restates the 24 Nov payout and reason changes the app has not built.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Agents know the withdrawal-flow handoff exists and that the app's `develop` still lacks the 24 Nov withdrawal changes.

## [2026-12-03] ingest | Foundry Portal Runtime Reference Correction

What changed:

- Captured the user's correction that the Foundry portals' Redux, Apollo configuration and providers don't follow the user's standard and that Foundry admin lacks a `SystemProvider`. Recorded that the "frozen" session files were an agent constraint, not a user rule, and that a backend contract difference justifies behavior, not a foreign structure. Added the rule to the software development manual and corrected both Foundry portal project pages.

Files touched:

- `raw/sources/2026-12-03-foundry-portal-runtime-reference-correction.md`
- `wiki/sources/foundry-portal-runtime-reference-correction.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/foundry-admin-portal.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents no longer treat the agent-built session layer as the user's standard. The remediation design (cross-tab policy, renewal strategy, organization-loss handling) is pending the user's decision.

## [2026-12-03] ingest | Chat Summaries Carry The Full Write-Up

What changed:

- Captured the user's correction during LivelyCura payroll P2: a decision message must explain each item (the issue with an example, the options, the pick and its reasons) in the chat itself. Many items in one message is fine; a raw, compressed summary or a pointer to a document is not. Added the raw evidence, extended the HRM write-up source record and the personal operating manual's communication rule.

Files touched:

- `raw/sources/2026-12-03-livelycura-chat-summary-needs-full-write-up.md`
- `wiki/sources/livelycura-hrm-feature-by-feature-review.md`
- `wiki/syntheses/personal-operating-manual.md`
- `log.md`

Key result:

- Agents present decision items in full in chat and never send terse or shorthand summaries to the owner.

## [2026-12-03] ingest | Foundry Portal Runtime Decisions

What changed:

- Captured the user's adoption ("Adopt all") of the four runtime decisions for the Foundry portals: the LivelyCura pharmacy portal's runtime shape in both portals, token refresh on HTTP 401 inside the Apollo errorLink, a backend reuse grace window for a just-retired refresh token with a small `SystemProvider` storage-follow hook for multiple tabs, and the pharmacy `lostOrganization` workspace check in the tenants portal. Marked the admin page's agent-built Refresh and Cross-tab conventions as superseded.

Files touched:

- `raw/sources/2026-12-03-foundry-portal-runtime-decisions.md`
- `wiki/sources/foundry-portal-runtime-reference-correction.md`
- `wiki/projects/foundry-admin-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `index.md`
- `log.md`

Key result:

- The runtime rework has an agreed design. Each remediation step still needs its own go-ahead.

## [2026-12-03] update | Foundry Admin SystemProvider

What changed:

- Recorded rework step 2 on the Foundry admin project page: `src/providers/system/SystemProvider` (named export, Keks' form) replaced the agent-built `SessionProvider`; its `useCurrentUserQuery` hook moved under it and writes the session through `useAppAuthentication().updateAuthentication`. Admin keeps the LivelyCura admin portal's hook name.

Files touched:

- `wiki/projects/foundry-admin-portal.md`
- `log.md`

Key result:

- Agents find admin's session loading in `src/providers/system`, as in the pharmacy portal and Keks.

## [2026-12-03] ingest | Reference, Never Copy And Paste (Third Repeat)

What changed:

- Captured the user's third correction against copying from reference projects ("how many times do you want to tell you reference rather than coping and pasting?"), given after the agent wrote "the pharmacy portal wins" into both Foundry portals' `AGENTS.md`, justified changes by matching pharmacy files, and asked which reference's names Foundry admin should copy. Promoted the rule to a cross-project bullet in the software development manual and reworded the runtime source record and both Foundry project pages from "take the pharmacy portal's shape" to "follow the user's method, written for Foundry".

Files touched:

- `raw/sources/2026-12-03-foundry-reference-not-copy-correction.md`
- `wiki/sources/foundry-portal-runtime-reference-correction.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/projects/foundry-admin-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `index.md`
- `log.md`

Key result:

- Agents treat reference projects as the user's method, in every project and every layer, and never copy their files, names or details or ask which reference to copy.

## [2026-12-04] update | Foundry Access Recheck (Rework Step 3)

What changed:

- Recorded rework step 3 on both Foundry project pages: `useAccessRecheck` in each `SystemProvider` asks `CurrentUser` again on focus, tab shown and a `FORBIDDEN` answer, at most once per 30 s; `accessRefusalLink` in front of `errorLink` hears refusals, including on retried requests; every `CurrentUser` answer reaches the session. The first version had ported the pharmacy portal's recheck hook and listener bus with renamed identifiers; it was rewritten in Foundry's own terms after review.
- Added a reusable Apollo Client 3 lesson to the software development manual: a query mirrored into Redux needs `notifyOnNetworkStatusChange` and an error guard when other code writes the same state, and a check that must hear every answer sits in its own link in front of a retrying link.

Files touched:

- `wiki/projects/foundry-admin-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents know how Foundry rechecks access while the app stays open, and avoid Apollo's repeated-answer and first-attempt-only traps in every project.

## [2026-12-04] update | Foundry Refresh-Token Reuse Window

What changed:

- Preserved the user's grace window answer as raw evidence: after asking why a repeated refresh token should not get a new pair, the user approved option 1. A repeat within 30 seconds gets the same next refresh token and a fresh access token; a real refresh always returns a new pair; a token family was not chosen.
- Added it to the Foundry portal runtime Source Record.
- Recorded on the Foundry Backend page the implemented rotation (next token as an HMAC of the presented token and a per-refresh random salt, `rotatedAt`, `REFRESH_TOKEN_REUSE_GRACE_SECONDS`), the decision and its rejected alternatives, the review finding that led to the salt, the plain-index fix and drop migration, the 2026-12-04 verification, and the open reuse-detection decision.
- Added a MongoDB lesson to the software development manual: equality lookups never use a `$type` partial index, and Mongoose keeps an old index silently, so an index change needs a drop migration.
- Recorded the user's decision to leave reuse detection as built (it matches only a token one refresh old) as an accepted risk, with the declined fixes.

Files touched:

- `raw/sources/2026-12-04-foundry-refresh-reuse-grace-decision.md`
- `raw/sources/2026-12-04-foundry-refresh-reuse-detection-left-as-is.md`
- `wiki/sources/foundry-portal-runtime-reference-correction.md`
- `wiki/projects/foundry-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents know how Foundry-Backend tolerates a repeated refresh token, why it hands back the same replacement, that its one-step reuse detection is an accepted risk, and how to index equality lookups in MongoDB.

## [2026-12-04] update | Foundry Auth Folder Correction

What changed:

- Preserved the user's correction that Foundry-Backend's auth folder had too many files nobody could explain and that the dummy password check for a missing user was unwanted.
- Added it to the Foundry portal runtime Source Record, a service-file convention to the Foundry Backend page, and a general lesson to the software development manual.
- After the user said "fix everything", recorded the cleanup on the Foundry Backend page: LivelyCura described as a method-only reference, the 16-file auth layout, logout's 401 without a session, the removed session fields, the two-way rate limits, and the 2026-12-04 verification.

Files touched:

- `raw/sources/2026-12-04-foundry-auth-folder-too-many-files-correction.md`
- `wiki/sources/foundry-portal-runtime-reference-correction.md`
- `wiki/projects/foundry-backend.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `log.md`

Key result:

- Agents keep single-caller steps inside their flow, write no pass-through wrappers, and add no defensive code the owner did not ask for.

## [2026-12-04] update | Foundry Cross-Tab Follow (Rework Step 4)

What changed:

- Recorded rework step 4 on both Foundry portal pages: the Web Lock, in-lock storage re-read, user pinning and the old cross-tab modules are gone. `useSessionFromOtherTabs` in each `SystemProvider` follows other tabs through the same `getStoredSessionAction` rules (R1 reset, R2 reload, R3 adopt or write back, R4 reload or write back), and a refresh answer counts only while the store still holds the refresh token that was sent.
- Recorded on the tenants page that logout now drops the active organization (the slice's `reset` returns the initial state), pending the user's answer.

Files touched:

- `wiki/projects/foundry-admin-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `log.md`

Key result:

- Agents know how both portals follow other tabs after step 4, with no Web Lock and one rule set shared by both.

## [2026-12-04] ingest | Fix All Steps, Not Step By Step

What changed:

- Captured the user's correction that an approved multi-step plan runs whole, with no per-step go-ahead, and that logout drops the tenants portal's active organization.
- Added the rule to the personal operating manual (Change And Remediation Work) and the software development manual (Change Control); extended the Foundry runtime Source Record and marked its per-step go-ahead reading superseded.

Files touched:

- `raw/sources/2026-12-04-foundry-fix-all-steps-correction.md`
- `wiki/sources/foundry-portal-runtime-reference-correction.md`
- `wiki/syntheses/personal-operating-manual.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `log.md`

Key result:

- Agents execute an approved plan to the end instead of pausing between its steps.

## [2026-12-05] update | Foundry Portal Rework Steps 5 To 15 Done And Pushed

What changed:

- Recorded on both Foundry portal pages that rework steps 5 to 15 are done: refresh only on HTTP 401 inside `errorLink` (no Web Lock, timeout, clock offset or operation list), the cache cleared before every reset, `useLogoutMutation` in `src/hooks`, the navigation registry and landing hook in `layouts/main`, router loaders with a `RouteError` error page, and the vite env check. On the tenants page: login opens the first organization, a lost organization leads to `/access-lost` (no silent switch), logout drops the active organization (user decision), and the session fragment selects `isSystem`.
- Replaced the stale step-4 notes (timeout, clock offset, "awaiting the user's answer", `/no-workspace` return exclusion) with the current behaviour, and added the 2026-12-05 verification records.
- Recorded the first commits, pushed to the Foundry-Ltd GitHub organization at the user's request: admin `6c88426`, tenants `dd29d89`.

Files touched:

- `wiki/projects/foundry-admin-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `log.md`

Key result:

- Both portal pages describe the runtime as built and pushed.

## [2026-12-05] ingest | Foundry Page Width Cap And Switcher Rework

What changed:

- Preserved the user's correction verbatim in `raw/sources/2026-12-05-foundry-page-width-and-switcher-correction.md`: "widen the pages" meant do not cramp content at laptop size; the MacBook width is the cap for wider screens. The user also rejected the tenants portal's built organization switcher.
- Added both claims to the Foundry Own UI Design Directive Source Record.
- Recorded on both portal pages the `--content-max` cap (74rem, fluid up to the 14" MacBook Pro width, then centred), and on the tenants page the reworked switcher (no frame, sidebar monogram hues, the role line back, a menu as wide as the sidebar's content).

Files touched:

- `raw/sources/2026-12-05-foundry-page-width-and-switcher-correction.md`
- `wiki/sources/foundry-own-ui-design-directive.md`
- `wiki/projects/foundry-admin-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `log.md`

Key result:

- Page width in Foundry follows "fluid to the MacBook width, then capped and centred".

## [2026-12-05] ingest | Foundry Tenants Switcher Shows No Role

What changed:

- Preserved the user's correction verbatim in `raw/sources/2026-12-05-foundry-switcher-no-role-correction.md`: the tenants organization switcher shows no role, on its button or its menu rows.
- Added the claim to the Foundry Own UI Design Directive Source Record, with the lesson that a mock detail the user objects to is dropped.
- Corrected the tenants portal page: the switcher shows the monogram tile and the name only.

Files touched:

- `raw/sources/2026-12-05-foundry-switcher-no-role-correction.md`
- `wiki/sources/foundry-own-ui-design-directive.md`
- `wiki/projects/foundry-tenants-portal.md`
- `log.md`

Key result:

- The tenants switcher is tile and name only.

## [2026-12-05] ingest | Imperium Website Full Redesign Directive

What changed:

- Preserved the user's directive verbatim in `raw/sources/2026-12-05-imperium-website-full-redesign-directive.md`: the website starts now in `imperium-vault-gaurd`, the old UI and logo are replaced with a new premium identity, and every service and product category must be on the site.
- Added the Imperium Website Redesign Directive Source Record and indexed it.
- Updated the Imperium Vault Guard and Imperium Customer Portal project pages and the platform architecture: the website repository, the replaced brand, and the superseded "keep the crest logo and dark-vault-and-gold look" decision.

Files touched:

- `raw/sources/2026-12-05-imperium-website-full-redesign-directive.md`
- `wiki/sources/imperium-website-redesign-directive.md`
- `wiki/projects/imperium-vault-guard.md`
- `wiki/projects/imperium-customer-portal.md`
- `wiki/concepts/imperium-vault-guard-platform-architecture.md`
- `index.md`
- `log.md`

Key result:

- The Imperium brand and website are a full redesign; the old look is evidence only.
- Same entry, later the same day: preserved the user's product answers (SERLP stack, sell-back listed, no confirmed facts, labelled stock imagery) in `raw/sources/2026-12-05-imperium-website-product-answers.md` and added them to the Source Record.

## [2026-12-05] ingest | Imperium Website Direction From Real Inspiration

What changed:

- Preserved the user's correction in `raw/sources/2026-12-05-imperium-website-inspiration-correction.md`: two rounds of agent-drawn concept sketches were rejected as "looking too ai"; the look comes from real references on the internet and UI inspiration sites, and the site gets motion design.
- Added it to the Imperium Website Redesign Directive Source Record, the Imperium Vault Guard project page and its index entry.
- Extended the software development manual's "agree a new visual identity from real references" rule to marketing websites and to agent-drawn sketches.

Files touched:

- `raw/sources/2026-12-05-imperium-website-inspiration-correction.md`
- `wiki/sources/imperium-website-redesign-directive.md`
- `wiki/projects/imperium-vault-guard.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Visual directions are picked from real screenshots, never from the agent's own drawings.

## [2026-12-05] ingest | Imperium Website Direction Picked

What changed:

- Preserved the user's pick from the 17-reference gallery in `raw/sources/2026-12-05-imperium-website-direction-pick.md`: "A, with C and 13, 15".
- Added the pick to the Imperium Website Redesign Directive Source Record, the Imperium Vault Guard project page and its index entry.

Files touched:

- `raw/sources/2026-12-05-imperium-website-direction-pick.md`
- `wiki/sources/imperium-website-redesign-directive.md`
- `wiki/projects/imperium-vault-guard.md`
- `index.md`
- `log.md`

Key result:

- The website builds on dark maison with gold as light, catalogue grammar for objects, and Cartier and Bulgari motion.

## [2026-12-05] ingest | Imperium Website Images Carry No Credits

What changed:

- Preserved the user's instruction in `raw/sources/2026-12-05-imperium-website-no-image-credits.md`: visible credits and captions come off the website's photographs.
- Updated the Imperium Website Redesign Directive Source Record (superseding the "labelled stock" answer) and the Imperium Vault Guard project page.

Files touched:

- `raw/sources/2026-12-05-imperium-website-no-image-credits.md`
- `wiki/sources/imperium-website-redesign-directive.md`
- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- Website photographs show no credit; provenance stays in the repository.

## [2026-12-08] update | Imperium Website Pages Built

What changed:

- Recorded on the Imperium Vault Guard project page that every public website page is built in the approved homepage system, from shared inner-page components. Unconfirmed wording stays hidden, and the forms say that sending is not available yet because the backend has no engagement module.

Files touched:

- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- The project page shows the website's current build state.

## [2026-12-08] decision | Bora CDH Balanced Fund Live Without A Benchmark

What changed:

- Recorded that `CBF1100` (CDH Balanced Fund) is seeded live from its 31 Oct 2026 sheet, that a fund's benchmark became optional because the sheet prints none, that fact formats read calendar quarters and Cocoa bonds, and that its journey keeps only its two dated points (user decisions).

Files touched:

- `raw/sources/2026-12-08-bora-cdh-balanced-fund-live.md`
- `wiki/sources/bora-fund-administration-access-control.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The project page no longer says the CDH fund seed waits for a fact sheet, and it records the optional benchmark.


## [2026-12-08] ingest | Imperium Courier Service Moves Into The Website

What changed:

- Preserved the user's message in `raw/sources/2026-12-08-imperium-courier-service-merge.md`. The courier service, which collects customers' gold for the vault and delivers gold to buyers, is part of Imperium's offer. Its own website (https://www.imperiumsecurelogistics.com/), order tracking included, moves into the new website.
- Updated the Imperium Website Redesign Directive Source Record and the Imperium Vault Guard project page.

Files touched:

- `raw/sources/2026-12-08-imperium-courier-service-merge.md`
- `wiki/sources/imperium-website-redesign-directive.md`
- `wiki/projects/imperium-vault-guard.md`
- `index.md`
- `log.md`

Key result:

- The courier part is planned after the new photographs and the storage and delivery pages.


## [2026-12-08] update | CI/CD Convention Hardening From The Imperium Website

What changed:

- Added "Hardening Found When Copying It (2026-12-08)" to the Bora Admin Portal CI/CD Convention Source Record. It records agent findings, not a user directive, from two independent reviews of the Imperium website's copy of the shared workflows. The findings cover:
  - deploy order (a latest-commit gate job, a recheck inside the concurrency group, and `queue: max`);
  - fork-proof "already passed" marker lookups;
  - `CHANGELOG.md` in `.prettierignore`;
  - a pinned netlify-cli installed without the token;
  - environment reviewers not gating repository-level secrets (open decision);
  - robots and origin guards for single-origin marketing sites.

Files touched:

- `wiki/sources/bora-admin-portal-ci-cd-convention.md`
- `log.md`

Key result:

- The findings also apply to the reference `livelycura-pharmacy-portal` workflows. They have not yet been observed on a real GitHub run.

## [2026-12-09] ingest | Bora Walk-In Ghana Card Verification Page

What changed:

- Recorded the user's 2026-12-09 request and decisions for a walk-in Ghana Card page with two NIA REST endpoints in `bora-capital-backend`: no login, a secret link carrying `WALK_IN_ACCESS_KEY`, isolation from the app and admin APIs, and the NIA record shown only for a match.
- Added the walk-in rules and the build-and-verification history to the project page, including the review fix that keys the card limit with an HMAC of the PIN.

Files touched:

- `raw/sources/2026-12-09-bora-walk-in-nia-verification.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Built and verified locally, uncommitted. Not live-checked against NIA's KYC endpoint, and the access key is not set in any environment yet.

## [2026-12-09] update | Bora Walk-In Page Moved To /verify

What changed:

- The user moved the walk-in Ghana Card page and its NIA endpoints from `/walk-in` to `/verify`. Updated the paths on the project page and the KYC source page, and recorded that the page now links its files and API relatively so the mount can change again.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- The page renders at `/verify/` on the user's dev server; still uncommitted in the repository and not live-checked against NIA.

## [2026-12-09] update | Bora Ghana Card Verification Naming And Upload Correction

What changed:

- Recorded the user's correction that the `/verify` page must not be named "walk-in" and that staff upload the customer's photo instead of using their own camera. Rewrote the page rule on the project page with the user's own names, the upload processing and the renamed limit scopes, and added the correction to the project history and the KYC source page.

Files touched:

- `raw/sources/2026-12-09-bora-verify-page-naming-and-upload-correction.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- Renamed and upload-only page verified locally (full Jest 226 suites and 2195 tests, compiled app end to end against a fake NIA); still uncommitted in the repository and not live-checked against NIA.

## [2026-12-09] update | Bora Verify Page Error Consistency Correction

What changed:

- Recorded the user's correction that the `/verify` page and the backend must report the same error, and that staff should be able to try a failed check again. Added the rule to the Ghana Card verification page entry, the project history and the KYC source page.

Files touched:

- `raw/sources/2026-12-09-bora-verify-page-error-consistency-correction.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- The server owns every staff-facing error message, the page shows it with the request ID, an unset access key answers an explained 503, and failed checks offer Try again; verified locally, uncommitted in the repository.

## [2026-12-09] update | Bora Mongoose 9 Upgrade For The Production Audit

What changed:

- Recorded the user's choice to upgrade the Bora backend from Mongoose 8 to 9 instead of excepting the critical `mongodb` SRV advisory, the `ws` fix, the Mongoose 9 code conventions (`QueryFilter`, `returnDocument: 'after'`), and the rule that audit advisories are cleared by upgrading.

Files touched:

- `raw/sources/2026-12-09-bora-mongoose-9-upgrade-for-production-audit.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-production-ci-audit-scope.md`
- `log.md`

Key result:

- `yarn run check` passed with full Jest at 226 suites and 2197 tests and the production audit at zero advisories; uncommitted in the repository and not yet run against a real MongoDB.

## [2026-12-09] update | Bora Mongoose 9 Upgrade Committed And Pushed

What changed:

- At the user's request, the Mongoose 9 and `ws` audit fix was committed to `bora-capital-backend` as `e351344` and pushed to `feature/updates`; the project history entry now says so.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- The pre-commit hook reran the full suite (226 suites, 2197 tests); production CI and a real MongoDB run are still ahead.

## [2026-12-10] update | Bora Ghana Card Verification Standalone Rebuild

What changed:

- Recorded the user's decision to rebuild the Ghana Card verification as its own project, out of the Bora backend, to the scope of the client's written proposal (out-of-branch SMS links, in-branch webcam capture, stored records, user management, roles, audit and reports), with access still open between a login and a secret-entry page.

Files touched:

- `raw/sources/2026-12-10-bora-ghana-card-verification-standalone-rebuild.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- The 2026-12-09 `/verify` page decisions are superseded in scope; planning comes first, and nothing is built or removed yet.

## [2026-12-10] update | Bora Ghana Card Verification Staff Login

What changed:

- Recorded the user's choice of staff login, over a secret-entry page, for the standalone Ghana Card verification system.

Files touched:

- `raw/sources/2026-12-10-bora-ghana-card-verification-staff-login.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- Access is settled; hosting, names, NIA account, endpoint, capture, retention and the Bora removal timing are still open.

## [2026-12-10] update | Bora Verification Proposal Is A Reference

What changed:

- Recorded the user's correction that the verification proposal belongs to another company and is only a reference for the system the client wants; the project page no longer calls it the client's proposal or assumes its hosting and NIA account.

Files touched:

- `raw/sources/2026-12-10-bora-ghana-card-verification-proposal-is-reference.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- The reference's features and flows guide the rebuild; its on-premises specifications, client-supplied items and timeline are not requirements.

## [2026-12-10] update | Bora Ghana Card Verification Client And Defaults

What changed:

- Recorded the user's correction that the client is Bora and the existing `/verify` page is the in-branch page, the defaults the agent set for the standalone system, and the rule not to ask what the context answers.

Files touched:

- `raw/sources/2026-12-10-bora-ghana-card-verification-client-is-bora.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- The plan runs on Bora's infrastructure and accounts with stated defaults; only the go-ahead to build is pending.

## [2026-12-10] update | Bora Ghana Card Verification Stays In The Backend

What changed:

- Recorded the user's correction that the Ghana Card verification system keeps `bora-capital-backend` and its database, and only its frontend becomes a separate React project; the second-backend plan is withdrawn and the defaults now reuse Bora's staff accounts, permissions, audit, SMS and NIA client.

Files touched:

- `raw/sources/2026-12-10-bora-ghana-card-verification-same-backend.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- One backend, one database; a new React frontend replaces `public/verify`.

## [2026-12-10] update | Bora Out-Of-Branch Ghana Card Capture

What changed:

- Recorded the user's decision that on an out-of-branch link the customer takes a selfie and types or scans their Ghana Card number, with the agent's defaults (on-device OCR, 24-hour links with 3 checks), and the GraphQL backend built for it in `bora-capital-backend`, which replaced the REST `/verify` page.

Files touched:

- `raw/sources/2026-12-10-bora-ghana-card-verification-out-of-branch-capture.md`
- `wiki/projects/bora-capital-backend.md`
- `wiki/sources/bora-kyc-supervision-and-statement-update.md`
- `log.md`

Key result:

- The verification backend is built and checked; the React frontend is next.

## [2026-12-11] update | Web CI Builds In The Deploy Job

What changed:

- Recorded the user's correction that web CI/CD copies their own `compflow-client-portal` workflows, whose production deploy job writes `.env` from `vars.PRODUCTION_API_BASE_URL`, builds and deploys `dist/`, replacing the agent's build → artifact → deploy and host-side-build layouts; and the DigitalOcean adaptation (push `dist/` to a `production-build` branch, then `doctl apps create-deployment --wait`) first used for `bora-ghana-card-verification`.

Files touched:

- `raw/sources/2026-12-11-web-ci-builds-in-deploy-job-correction.md`
- `wiki/sources/bora-admin-portal-ci-cd-convention.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The manual's web CI rule now points at the user's template; the verification app's CI follows it, uncommitted and not yet run on GitHub.

## [2026-12-11] update | Web CI Jobs Layout Confirmed

What changed:

- Recorded the user's correction that every web CI is split into jobs (reusable install, lint-format, build, test; production build-production → deploy-production), copied from `livelycura-admin-portal`, and withdrew the same day's compflow-based note that the deploy job should build.

Files touched:

- `raw/sources/2026-12-11-web-ci-jobs-layout-correction.md`
- `wiki/sources/bora-admin-portal-ci-cd-convention.md`
- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- The manual and the CI convention page say jobs layout again; the verification app's CI follows `livelycura-admin-portal`, uncommitted and not yet run on GitHub.

## [2026-12-11] update | Bora Admin Portal Production To DigitalOcean

What changed:

- Recorded the user's instruction that the Bora admin portal deploys production to DigitalOcean App Platform while staging stays on Netlify, and the workflow change that does it (bundle pushed to `production-build`, then `doctl apps create-deployment --wait`).

Files touched:

- `raw/sources/2026-12-11-bora-admin-portal-production-to-digitalocean.md`
- `wiki/sources/bora-admin-portal-ci-cd-convention.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- The change is uncommitted on the portal's `develop`; the backend's admin portal domain changes once the DigitalOcean app exists.

## [2026-12-11] update | Bora Admin Portal CI Split Into Jobs

What changed:

- Recorded that the Bora admin portal's reusable CI now follows the jobs layout (Install, Lint and Format, Build Web, Test shards, CI Pipeline) adapted to npm, at the user's go-ahead.

Files touched:

- `wiki/sources/bora-admin-portal-ci-cd-convention.md`
- `log.md`

Key result:

- Uncommitted on the portal's `develop`; the required branch check becomes `ci / CI Pipeline`.

## [2026-12-11] update | Bora Subdomains On boradvisors.com

What changed:

- Recorded that `api.boradvisors.com` belongs to a different server (user, 2026-12-11), superseding the recommendation to use it for the Bora API, and the subdomains the user added: `verify.boradvisors.com` and `staging.app.api.boradvisors.com`, both CNAMEs at Bluehost to App Platform and working over HTTPS.

Files touched:

- `raw/sources/2026-12-11-bora-subdomains-on-boradvisors.md`
- `wiki/sources/bora-accepted-risks-deposit-path-and-api-domain.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- The backend's verification app domain constant still needs to move to `verify.boradvisors.com`.


## [2026-12-11] update | Bora Admin Portal Subdomain

What changed:

- Recorded the user's choice of `admin.app.boradvisors.com` for the production admin portal, the backend constant and CORS change that names it, and that staff invitation links still come from `ADMIN_PORTAL_URL`.

Files touched:

- `raw/sources/2026-12-11-bora-admin-portal-subdomain.md`
- `wiki/sources/bora-accepted-risks-deposit-path-and-api-domain.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- The admin portal's production name is settled; the production API name is still open.

## [2026-12-11] update | Bora Staff Invitation Link From Constants

What changed:

- Recorded the user's decision that staff invitation links use the backend's admin portal constants (staging, local and production literals) instead of the `ADMIN_PORTAL_URL` environment variable.

Files touched:

- `raw/sources/2026-12-11-bora-staff-invite-link-from-constants.md`
- `wiki/sources/bora-accepted-risks-deposit-path-and-api-domain.md`
- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- No Bora client app address is read from an environment variable any more.

## [2026-12-11] update | Bora DigitalOcean Static Sites Build From Source

What changed:

- Recorded the user's correction, backed by the served bundles, that DigitalOcean builds the Bora static sites from source with `VITE_*` variables set in the DigitalOcean app, so CI's `production-build` branch is not what is served.

Files touched:

- `raw/sources/2026-12-11-bora-do-static-sites-build-from-source.md`
- `wiki/sources/bora-admin-portal-ci-cd-convention.md`
- `log.md`

Key result:

- Admin portal configuration errors on DigitalOcean come from missing or misnamed build-time `VITE_*` variables in the DigitalOcean app.

## [2026-12-11] update | Bora Web Envs Baked By CI

What changed:

- Recorded the user's correction that `VITE_*` values come from GitHub CI, superseding the same-day note that told them to set the values in DigitalOcean, with the bundle comparison showing both DigitalOcean apps rebuild from source.

Files touched:

- `raw/sources/2026-12-11-bora-ci-bakes-envs-correction.md`
- `wiki/sources/bora-admin-portal-ci-cd-convention.md`
- `log.md`

Key result:

- DigitalOcean static sites must serve CI's `production-build` without building; the App Spec, not DigitalOcean env vars, is the fix.

## [2026-12-11] update | Say Unknown Instead Of Guessing

What changed:

- Recorded the user's rule to say "I don't know why" when a cause sits in a system the agent cannot see, and marked the earlier "DigitalOcean rebuilds from source" claim as an unverified inference.

Files touched:

- `raw/sources/2026-12-11-say-unknown-instead-of-guessing.md`
- `wiki/sources/bora-admin-portal-ci-cd-convention.md`
- `log.md`

Key result:

- Unverified explanations of external configuration are no longer recorded or presented as fact.

## [2026-12-12] update | Foundry Backend Root Route

What changed:

- Recorded the user's correction that the Foundry backend follows the existing backends' flow: `GET /` answers `Hello world!`, as `livelycura-backend` does.

Files touched:

- `raw/sources/2026-12-12-foundry-backend-root-hello-world.md`
- `wiki/sources/foundry-livelycura-structure-correction.md`
- `wiki/projects/foundry-backend.md`
- `index.md`
- `log.md`

Key result:

- Foundry's Express app matches the reference backends at the root instead of answering 404.

## [2026-12-12] update | Foundry CI/CD

What changed:

- Recorded the GitHub Actions CI/CD now in the three Foundry repositories: the backend's (merged into `develop` and `main`, deploying to DigitalOcean App Platform) and the two portals' (on branch `ci/github-actions`, deploying to Netlify, the agent's default host).

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-admin-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `index.md`
- `log.md`

Key result:

- The project pages no longer say the Foundry repositories have no CI or deployment target.

## [2026-12-12] update | Foundry Fixed Email Sender

What changed:

- Recorded the user's decision that every Foundry email sends from `no-reply@imperiumvaultguard.com` whatever the brand, hardcoded in `getEmailFrom` with no environment variable.

Files touched:

- `raw/sources/2026-12-12-foundry-email-sender-fixed.md`
- `wiki/sources/foundry-livelycura-structure-correction.md`
- `wiki/projects/foundry-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents no longer propose moving the sender address into the environment.

## [2026-12-12] update | Foundry EMAIL_FROM_ADDRESS Removed

What changed:

- Recorded that the unused `EMAIL_FROM_ADDRESS` variable was removed from the Foundry backend (user: "Yes, remove it"), commit `93e789d` on `fix/email-sender`.

Files touched:

- `wiki/projects/foundry-backend.md`
- `log.md`

Key result:

- The backend's environment contract on the project page matches the code.


## [2026-12-14] update | Imperium Site Restructure Pushed

What changed:

- The Imperium Vault Guard project page records the providers and Apollo restructure. It was pushed on `feat/organization-profile` as `1a65a29`, after the session that built it hit its usage limit and the work was recovered from its transcript. An independent check confirmed six of the seven review fixes. The seventh, docs that justified the CI by naming reference repos, was finished in the same commit.

Files touched:

- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- The site's slice 3 branch is complete and waits for the user's PRs. The user's own `clientKey` and `.env.default` edits stay uncommitted.

## [2026-12-14] update | Foundry Slice 4a Media Library

What changed:

- The Foundry Backend page records the uploads and storage domain built for slice 4a, why the S3 client sends checksums only where S3 requires them (DigitalOcean Spaces does not document the SDK's default flexible checksum headers), and the open alias and rate-limit question left for the user.
- The Foundry Tenants Portal page records the media library screen and a React Hook Form lesson: a form that outlives its fields reads errors with `useFormState`, because the parent's `formState` snapshot misses errors cleared while nothing displayed them.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `log.md`

Key result:

- Slice 4a is built and verified on `feat/media-library` in both repositories, uncommitted, waiting for the user's go-ahead to commit and push.

## [2026-12-14] update | Foundry Product Categories

What changed:

- The Foundry Backend page records the `catalog` domain (product categories, their permissions and public read), the `deleteMedia` refusal for a category's photo and its known race, and the `objectIdField` change.
- The Foundry Tenants Portal page records Catalog > Categories and its photo picker from the media library.
- The Imperium Vault Guard page records the user's correction that collection categories are loaded from the backend, how the site reads them, what stays in code by slug, and the stock-photograph wording left for the company's review.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- The collections slice is built and verified end to end in the three repositories, uncommitted, waiting for the user's go-ahead to commit and push.

## [2026-12-15] update | Foundry Enquiries Decisions

What changed:

- The Imperium Vault Guard page records the user's enquiries decisions ("Adopt all"): the live forms stay unconnected behind `enquiryFormsApproved` until the privacy notice is approved, the homepage strip hands off to the request-storage page, the spam controls, the throttled alert email, the statuses, retention and the go-live checks; the categories commits.
- The Foundry Backend page records the `crm/enquiries` design, why an enquiry never creates a customer, the 30-minute alert throttle and the unverified proxy hop; the media library and catalog commits.
- The Foundry Tenants Portal page records the Enquiries > Inbox design on admin's register kit with a record page; the media library and catalog commits.
- `index.md` entries for the three pages are refreshed.

Files touched:

- `wiki/projects/imperium-vault-guard.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `index.md`
- `log.md`

Key result:

- The enquiries slice is decided and being built; slice 4a and categories are committed in the three repositories, not pushed.

## [2026-12-15] update | Foundry Backend Throttle Lessons

What changed:

- The Foundry Backend page records two lessons from the enquiries build: a once-per-window alert throttle checked only before the insert races (18 of 20 alerted in a burst), so it is checked again after the insert, and a concurrency test must call the service directly; a rate-limit test with aliases on a non-null field asserts the one refusal and the stored count.

Files touched:

- `wiki/projects/foundry-backend.md`
- `log.md`

Key result:

- The next throttle or alias-based limit test in Foundry starts from the measured failure mode.

## [2026-12-15] update | Phone Number Standard Across Apps

What changed:

- The Software Development Operating Manual's phone rule now covers all the user's apps, not only LivelyCura: `awesome-phonenumber` for input, E.164 to the API and formatted display, with each app's region. It records the user's correction that agents should know this without being told.
- The Foundry Tenants Portal page records the phone helpers, the contact editor's local-number input in the organization's country, and formatted display on the contact card and enquiry record.
- The Imperium Vault Guard page records the website's end-of-build fixes: the formatted company phone, Send keeping focus after sending, and link choices in the SSR markup.
- `index.md` dates for the manual are refreshed.

Files touched:

- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-vault-guard.md`
- `index.md`
- `log.md`

Key result:

- The next agent in any of the user's apps uses `awesome-phonenumber` for phone numbers without being asked.

## [2026-12-15] update | Phone Numbers Display With Country Code

What changed:

- The Software Development Operating Manual's phone rule now says saved numbers display with their country code ("+44 20 7946 0958"), never in national form, after the user's correction "the number should be displaying with the country code".
- The Foundry Tenants Portal and Imperium Vault Guard pages record the change on the contact card, the editor, the enquiry record and the website's company phone.

Files touched:

- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- Phone displays in the user's apps use the international form.

## [2026-12-15] update | Save Context Before Usage Limits

What changed:

- The Personal Operating Manual's handoff rule now also says to save a snapshot before a usage limit can cut the session off, after the user's instruction "when you are about to hit the weekly limit save the context", given when Foundry build agents stopped at the 5-hour limit.

Files touched:

- `wiki/syntheses/personal-operating-manual.md`
- `log.md`

Key result:

- Long multi-agent builds save a handoff at every round boundary.

## [2026-12-15] update | Foundry Operations Slices Connected End To End

What changed:

- The Foundry Backend, Foundry Tenants Portal and Imperium Vault Guard project pages record the operations slices the user asked for ("everything should have be working, appointment, requesting storage, tracking delivery, customers, kyc, and each collections should have had test products and the ask availability removed"): products, appointments, storage requests, deliveries with public tracking, customers and KYC, built contract-first and checked end to end on a local harness, plus the open questions they leave.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- Website requests reach staff in the tenants portal, and staff delivery updates reach the website's tracking page; the customer portal rebuild is next.

## [2026-12-15] update | Foundry Operations Slices Committed

What changed:

- On the user's "commit", the operations slices and the enquiries work were committed, one commit per repository with only the changed files named and not pushed: Foundry Backend `d9992ae` and Foundry Tenants Portal `6153bc6` on `feat/media-library`, Imperium Vault Guard `a1d1feb` on `feat/catalog-categories`. The project pages' "uncommitted at capture" notes for these slices, the media library, the product categories and the site's client key now give their commits.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- Each branch is three commits ahead of `develop`; pushing and pull requests wait on the user.

## [2026-12-16] update | Foundry Backend Stale Local Server Gotcha

What changed:

- The Foundry Backend project page records that the local `yarn dev` server once kept an orphaned `ts-node` process serving old code on port 8080, so the tenants portal reported unknown GraphQL types for operations the code has, with the check and the fix.

Files touched:

- `wiki/projects/foundry-backend.md`
- `log.md`

Key result:

- An "Unknown type" or "Cannot query field" error in a Foundry frontend is checked against the running server's schema before the code is suspected.

## [2026-12-16] update | Imperium Website Company Details Decision

What changed:

- Preserved the user's 2026-12-16 decision on the website's company details as raw evidence and added it to the Imperium company-details Source Record and the Imperium Vault Guard project page: the name is Imperium Vault Guard, the site shows the name and the profile's address only, and no company number, registered office, VAT number or HMRC and FCA registrations.

Files touched:

- `raw/sources/2026-12-16-imperium-company-details-decision.md`
- `wiki/sources/foundry-hosting-storage-company-info.md`
- `wiki/projects/imperium-vault-guard.md`
- `index.md`
- `log.md`

Key result:

- Agents stop treating the registration facts as pending placeholders on the website; whether the business is a UK limited company stays an open question, because a limited company must show its registered number and office.

## [2026-12-16] update | Imperium Website Footer Contact And Copyright

What changed:

- Recorded the user's request that the website footer show the company profile's phone and email next to the name and address, and end with a copyright line for the current year. The About and legal pages still show the name and address only.

Files touched:

- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- Agents keep phone, email and the copyright line in the footer; the change is on `feat/catalog-categories`, uncommitted at capture.

## [2026-12-16] update | Bora App Live On Play Store

What changed:

- Recorded the user's statement that the Bora customer app is live on the Google Play Store, with the App Store release still pending. The 2026-11-06 TestFlight-only premise no longer holds for Android.

Files touched:

- `wiki/projects/bora-capital-mobile-app.md`
- `index.md`
- `log.md`

Key result:

- Agents no longer assume no customer runs an old build; how breaking GraphQL input changes ship is now an open decision.

## [2026-12-16] update | Documents For The Boss Carry Only Asked-For Content

What changed:

- Recorded the user's corrections to the Bora running-costs PDF: a document the user sends to their boss has no intro blurb, summary cards, unconfirmed "if any" items, or price-source and method footers. Where figures came from belongs in chat.

Files touched:

- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents build the lean version of boss-facing documents first.

## [2026-12-16] update | Bora Moves Monitoring From Sentry To PostHog

What changed:

- Recorded the owner's decision that PostHog replaces Sentry for error tracking, web and product analytics, and logs in the Bora backend, admin portal and Ghana Card verification app, with the customer app handled by a frontend handoff, following LivelyCura's PostHog setup. Noted the PostHog plan limit: free allows 1 project, pay-as-you-go allows 6.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `index.md`
- `log.md`

Key result:

- Agents build Bora monitoring on PostHog with LivelyCura's pattern, not on Sentry.

## [2026-12-16] update | Bora PostHog: One Project, Environments Told Apart By Property

What changed:

- Recorded the owner's decision to keep production and staging in Bora's single free-plan PostHog project for now, separated by an `environment` property on every event, with a later move to a second project needing only a new staging key.

Files touched:

- `wiki/projects/bora-capital-backend.md`
- `log.md`

Key result:

- Agents tag every Bora PostHog event and log with its environment and filter production views and alerts on it.

## [2026-12-16] ingest | Imperium Customer Portal Rebuild Decisions

What changed:

- Preserved the user's four planning answers for the customer portal rebuild and the agent's survey facts as raw evidence, added a Source Record, and recorded the decisions on the customer portal project page: first release scope, no data migration, `account.imperiumvaultguard.com`, and the prototype's payment screen already taken down.

Files touched:

- `raw/sources/2026-12-16-imperium-customer-portal-rebuild-decisions.md`
- `wiki/sources/imperium-customer-portal-rebuild-decisions.md`
- `wiki/projects/imperium-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- Agents start the rebuild with the backend customer realm and the P1 scope, and do not plan a Supabase migration.

## [2026-12-16] ingest | Imperium Customer Portal Design Direction

What changed:

- Preserved the user's choice of design direction for the rebuilt customer portal ("B with C cards" on a board of 28 real reference screenshots) as raw evidence, added a Source Record, recorded the direction on the customer portal project page, and closed the design question on the rebuild decisions record.

Files touched:

- `raw/sources/2026-12-16-imperium-customer-portal-design-direction.md`
- `wiki/sources/imperium-customer-portal-design-direction.md`
- `wiki/sources/imperium-customer-portal-rebuild-decisions.md`
- `wiki/projects/imperium-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- Agents build the portal as an ivory private-bank ledger with photographed object cards, not a dark trading-style console, and show real references before any new look.

## [2026-12-16] ingest | LivelyCura Develop's Accounting Is The Standard

What changed:

- Preserved the owner's verbatim instruction that develop's accounting work is what is live and payroll must follow it, added a Source Record, and recorded the decision on the LivelyCura backend and pharmacy portal project pages.

Files touched:

- `raw/sources/2026-12-16-livelycura-develop-accounting-is-the-standard.md`
- `wiki/sources/livelycura-develop-accounting-is-the-standard.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `index.md`
- `log.md`

Key result:

- Payroll and other feature-branch work follow develop's accounting rules and screens, accounting merge conflicts adopt develop's version, and agents fix every gap in the same run with no follow-ups.

## [2026-12-17] ingest | No Project Copies Recurrence

What changed:

- Preserved the owner's rejection of worktree folders made for the Imperium customer portal rebuild and backend customer realm, and recorded it as a third occurrence on the no-project-copies Source Record and in the personal operating manual.

Files touched:

- `raw/sources/2026-12-17-no-project-copies-recurrence.md`
- `wiki/sources/no-project-copies-direction.md`
- `wiki/syntheses/personal-operating-manual.md`
- `log.md`

Key result:

- A running dev server or uncommitted work in the usual folder is never a reason for a project copy; agents switch in place or ask first.

## [2026-12-17] update | Imperium Customer Portal P1 Built

What changed:

- Recorded the verified P1 build of the customer portal rebuild across its four repositories: the portal's screens and shape, the tenants portal's Portal account card and Book a delivery hand-off, the backend's portal access, invitation and delivery-to-customer link, and the website's portal paths.

Files touched:

- `wiki/projects/imperium-customer-portal.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/imperium-vault-guard.md`
- `index.md`
- `log.md`

Key result:

- A delivery reaches a customer's portal only when staff book it from the customer's record (`customerId`); the end-to-end browser run found that gap after the unit tests passed.

## [2026-12-17] ingest | Customer Onboarding And Tenants Portal Revision

What changed:

- Preserved the user's correction of the P1 KYC scope and onboarding order, with the old prototype's customer table, and their tenants portal screen changes; linked both project pages.

Files touched:

- `raw/sources/2026-12-17-customer-onboarding-and-tenants-revision.md`
- `wiki/sources/customer-onboarding-and-tenants-revision.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- Tenants create screens are pages of their own; KYC collects the old prototype's identity fields; stored items come from the storage request; a collection is booked only after KYC approval.

## [2026-12-17] ingest | Onboarding Revision Decisions

What changed:

- Preserved the user's four answers on the onboarding and tenants revision (KYC fields, catalogue photos, the CRM group, payments) and recorded them on the revision's Source Record.

Files touched:

- `raw/sources/2026-12-17-onboarding-revision-decisions.md`
- `wiki/sources/customer-onboarding-and-tenants-revision.md`
- `log.md`

Key result:

- CRM groups customers, enquiries, appointments and storage requests; catalogue photos upload in their forms; staff record payments; KYC takes the old fields plus an ID number.

## [2026-12-17] update | Tenants Portal Screens Revision Built

What changed:

- Recorded the built R1 screens revision on the tenants portal page: the `/crm` group, the four new-record pages, the KYC reviews tab and media library removed, and catalogue photos uploaded from their forms on Save, with the checks and the browser run that verified it.

Files touched:

- `wiki/projects/foundry-tenants-portal.md`
- `log.md`

Key result:

- A photo goes up only when its record is saved, so Cancel stores nothing, and the uploaded photo replaces the file in the form so a refused save never uploads it twice.

## [2026-12-18] update | Shipping And Tracking Decisions

What changed:

- Recorded the study of the reference logistics site (from the user's screenshots) and the user's four shipping decisions: public tracking without personal details, Shipments naming, international addresses, and Foundry's random reference kept.

Files touched:

- `raw/sources/2026-12-18-shipping-and-tracking-decisions.md`
- `wiki/sources/customer-onboarding-and-tenants-revision.md`
- `index.md`
- `log.md`

Key result:

- Foundry's shipments take the reference site's fields, typed and validated, while public tracking keeps showing only status, places and the timeline, never who sends what to whom.

## [2026-12-18] update | Onboarding Data Built (R2)

What changed:

- Recorded what R2 built in the backend, website, customer portal and tenants portal: typed storage request items, the customer's ID and next of kin, the portal's five-step verification and submission, and a collection that needs verified KYC and carries its storage request.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- `submittedAt` means the first document, not the submission, and the portal's first step is "About you" so it doesn't share a name with the profile page.

## [2026-12-18] update | Shipping And Tracking Built (R3)

What changed:

- Recorded what R3 built in the backend, website, customer portal and tenants portal: shipments with a shipper and a receiver in any country, typed details, ten statuses, updates with a place and a handler that are marked as mistakes instead of deleted, public tracking at town level, and the tenants portal's Shipments screens with a waybill and a tracking print.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- Redirects that must keep the hash run from a component, since React Router strips it from a loader's request, and a gold shipment's weight in kilograms is shown exactly.

## [2026-12-18] update | Login Return Keeps The Hash

What changed:

- Recorded on the tenants portal page that the login guard's `returnTo` now keeps a page's hash, read from the address bar because a loader's request never carries one.

Files touched:

- `wiki/projects/foundry-tenants-portal.md`
- `log.md`

Key result:

- Anything a React Router loader builds from `request.url` has no hash; take it from the address bar only while that shows the same path and query.

## [2026-12-18] update | Website Forms Leave Their Field Before Resetting

What changed:

- Recorded on the Imperium Vault Guard page that every website form now moves focus to its submit before it resets, after the contact, appointment and storage request forms reported an emptied field missing once a visitor who sent with Enter left it.

Files touched:

- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- With React Hook Form's `onTouched` mode, a blur validates even after `reset()`: move focus off the field before resetting a form sent with Enter.

## [2026-12-18] update | Customer Portal Design Round 2

What changed:

- Recorded the user's second design pick for the Imperium customer portal, made from a new board of real reference screenshots after they rejected the ivory build: Maison noir, the website signed in, with holdings as photographed objects on ivory plates. Marked the 2026-12-16 direction superseded.

Files touched:

- `raw/sources/2026-12-18-imperium-customer-portal-design-round-2.md`
- `wiki/sources/imperium-customer-portal-design-round-2.md`
- `wiki/sources/imperium-customer-portal-design-direction.md`
- `wiki/projects/imperium-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- An object-led direction built without its photographs and type scale reads as a different, worse direction; build the imagery in from the first screen.

## [2026-12-18] update | A Portal Is An App, Not A Marketing Site

What changed:

- Recorded the user's rejection of the first Maison noir build of the Imperium customer portal, which carried the website's editorial devices into the app, as a development-manual rule: portals follow the picked references' app structure and take only palette and brand from the marketing site.

Files touched:

- `wiki/syntheses/software-development-operating-manual.md`
- `wiki/sources/imperium-customer-portal-design-round-2.md`
- `raw/sources/2026-12-18-imperium-customer-portal-design-round-2.md`
- `log.md`

Key result:

- Portals get app conventions (nav with icons, real buttons, panels, tables, badges); marketing devices stay on the marketing site.

## [2026-12-19] ingest | LivelyCura Barcode Scanning Decisions

What changed:

- Preserved the owner's verbatim acceptance of the agent's barcode-scanning picks ("okay all you picks, but create new branches") with the listed picks as context, added a Source Record, and recorded the decision on the LivelyCura backend, pharmacy portal and SERLP Mobile project pages.

Files touched:

- `raw/sources/2026-12-19-livelycura-pos-barcode-scanning-decisions.md`
- `wiki/sources/livelycura-pos-barcode-scanning-decisions.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/serlp-mobile.md`
- `index.md`
- `log.md`

Key result:

- Agents build barcode scanning to the agreed rules (match order, one unit per barcode, Add product for unknown codes, search-box scanning elsewhere) on `feature/barcode-scanning` branches cut from develop, not on `feature/hrm`.

## [2026-12-20] update | Imperium Scheduled Billing, Notifications And Support Decisions

What changed:

- Preserved the user's four design answers (hourly in-process billing check, a Billing settings switch that bills the previous month from the 1st, an in-app notification feed plus email, threaded support tickets) with the options as offered, added them to the revision Source Record, and recorded the decision on the backend, tenants portal and customer portal project pages.

Files touched:

- `raw/sources/2026-12-20-billing-notifications-support-decisions.md`
- `wiki/sources/customer-onboarding-and-tenants-revision.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `index.md`
- `log.md`

Key result:

- Agents build scheduled storage billing, portal notifications and support to these choices without asking again.

## [2026-12-20] update | Scheduled Storage Billing Build Correction

What changed:

- Preserved the user's correction that an approved part of a request was left unbuilt, added it to the whole-scope rule in the personal operating manual, and recorded scheduled storage billing as built on the backend and tenants portal project pages.

Files touched:

- `raw/sources/2026-12-20-scheduled-storage-billing-build-correction.md`
- `wiki/sources/scheduled-storage-billing-build-correction.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/syntheses/personal-operating-manual.md`
- `index.md`
- `log.md`

Key result:

- Agents build every part of a request whose design the user answered, in one run.

## [2026-12-20] update | Imperium Email Colours Per-Organization Brand

What changed:

- Preserved the user's directive to draw the emails in Imperium's colours and their choice of a per-organization email brand over hard-coded colours; recorded the build on the backend and tenants portal pages and Imperium's palette on its project page.

Files touched:

- `raw/sources/2026-12-20-imperium-email-colours-per-organization-brand.md`
- `wiki/sources/imperium-email-colours-per-organization-brand.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-vault-guard.md`
- `index.md`
- `log.md`

Key result:

- Agents give a tenant its own look through organization data, never by naming it in Foundry's shared code.

## [2026-12-20] update | Imperium Website Sign In New Tab And Track Your Shipment

What changed:

- Preserved the user's directives that website Sign in opens a new tab and that the tracking page should show under the site in Google; recorded what sitelinks allow, the crawler-shell finding and the rename on the Imperium project page.

Files touched:

- `raw/sources/2026-12-20-imperium-website-sign-in-new-tab-and-track-your-shipment.md`
- `wiki/sources/imperium-website-sign-in-new-tab-and-track-your-shipment.md`
- `wiki/projects/imperium-vault-guard.md`
- `index.md`
- `log.md`

Key result:

- Agents answer sitelink requests with candidate signals (names, links, crawlability), never a promise that a sitelink will appear.

## [2026-12-20] update | Foundry Admin Organization Roles And Staff

What changed:

- Preserved the user's directive that Foundry admin adds staff to an organization with roles created for it, and recorded the access model built for it.

Files touched:

- `raw/sources/2026-12-20-foundry-admin-organization-roles-and-staff.md`
- `wiki/sources/foundry-admin-organization-roles-and-staff.md`
- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- Agents give an organization's staff access from Foundry admin with roles made for that organization, behind the separate `organizations.staff` key.

## [2026-12-21] update | Foundry Admin No Slide-Overs

What changed:

- Preserved the user's correction that Foundry admin opens records on full pages instead of slide-over drawers, and marked the 2026-12-02 slide-over choice as superseded.

Files touched:

- `raw/sources/2026-12-20-foundry-admin-no-slide-overs.md`
- `wiki/sources/foundry-admin-no-slide-overs.md`
- `wiki/projects/foundry-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- Agents build Foundry admin record views as full pages, never slide-overs.

## [2026-12-21] update | Foundry Admin Organization Page Tabs

What changed:

- Preserved the user's correction that the Foundry admin organization page shows its sections in tabs instead of all at once.

Files touched:

- `raw/sources/2026-12-21-foundry-admin-organization-page-tabs.md`
- `wiki/sources/foundry-admin-no-slide-overs.md`
- `wiki/projects/foundry-admin-portal.md`
- `index.md`
- `log.md`

Key result:

- Agents lay out the organization page as tabs (Overview, Apps, Roles, Staff), one on screen at a time.

## [2026-12-21] update | Call Center Sales Status Definition Reported

What changed:

- Preserved a teammate's 2026-12-19 statement, verbatim with the name removed: sales are `ACCEPTED`, `READY`, `DELIVERING`, `DELIVERED` and `COMPLETED`, and the totals API applies that by default when no `status` is passed.
- Added it as an open question on the agent dashboard Source Record and flagged it in the Call Center Web App convention line. It is unverified and not adopted.

Files touched:

- `raw/sources/2026-12-19-call-center-sales-status-definition.md`
- `wiki/sources/call-center-agent-dashboard-contract.md`
- `wiki/projects/call-center-web-app.md`
- `log.md`

Key result:

- Agents know the sales-status definition is disputed (fulfilled only vs accepted onward) and verify the API default before changing the dashboard.

Follow-ups:

- The user decides which definition the dashboard uses; probe the live totals queries with and without `status` first.

## [2026-12-21] update | Call Center Sales Status Default Verified; Dashboard Switched

What changed:

- Preserved a live, read-only probe of the totals API. With no `status`, sales totals and the per-branch list return exactly the `ACCEPTED`-to-`COMPLETED` set, while the order count returns every status.
- Resolved the sales-status open question on the agent dashboard Source Record and added the API-default contract. Updated the Call Center Web App convention and verification lines and both index entries.

Files touched:

- `raw/sources/2026-12-21-call-center-sales-status-api-check.md`
- `wiki/sources/call-center-agent-dashboard-contract.md`
- `wiki/projects/call-center-web-app.md`
- `index.md`
- `log.md`

Key result:

- Agents count a sale from `ACCEPTED` on. They send no `status` for sales totals and lists, but always send the five sales statuses for order counts, which have no default.

Follow-ups:

- Commit on the user's word. Ask the backend to give the order count the same sales default.

## [2026-12-21] update | Imperium Tracking Sends Without The Forms' Approval

What changed:

- The Imperium Vault Guard project page records why the live site's tracking sent nothing (it shared the request forms' privacy gate) and the fix after the user's "why the fuck can't I track on the marketing site?": the lookup sends whenever the API is set.

Files touched:

- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- Tracking works on the live origin once deployed; only the request forms wait on the privacy notice.

## [2026-12-21] update | Imperium Website Sends With No Approval Gate

What changed:

- The Imperium Vault Guard project page now records the user's decision to remove every send gate from the website ("don't fucking be putting any gates on them"): the request forms and the tracking lookup send whenever the API is set, replacing the earlier entry that freed only tracking.

Files touched:

- `wiki/projects/imperium-vault-guard.md`
- `log.md`

Key result:

- Once deployed, the live site's forms and tracking reach the API.

## [2026-12-21] update | No Release Gates

What changed:

- The Software Development Operating Manual's Change Control adds the user's rule that what is pushed is live: no code switches, approval constants or launch flags that must be flipped later; validation, permissions and missing required configuration are not gates.

Files touched:

- `wiki/syntheses/software-development-operating-manual.md`
- `log.md`

Key result:

- Agents ship built features enabled and raise prerequisites in words instead of hiding features behind switches.

## [2026-12-22] update | Imperium Full Tracking And Real Holding Photos

What changed:

- The Imperium Vault Guard project page records the user's decision that website tracking shows the whole shipment once the reference and postcode match, reversing the 2026-12-18 rule that it never showed names, addresses or details.
- The Imperium Customer Portal page records that holdings show staff's real photo of each stored item, never a drawing.

Files touched:

- `wiki/projects/imperium-vault-guard.md`
- `wiki/projects/imperium-customer-portal.md`
- `log.md`

Key result:

- Agents keep the postcode check as tracking's only guard and never put placeholder art on a holding.

## [2026-12-22] update | Invoice Issue Date, VAT And Printed Invoice

What changed:

- The Foundry Backend, Tenants Portal and Imperium Customer Portal pages record the user's decisions on invoices: the issue date is separate from the created date and can be edited, an invoice made without VAT never mentions VAT, and both apps print one document with the company's logo and name.

Files touched:

- `wiki/projects/foundry-backend.md`
- `wiki/projects/foundry-tenants-portal.md`
- `wiki/projects/imperium-customer-portal.md`
- `log.md`

Key result:

- Agents change both printed invoices together and never print a web page's cards as a receipt.

## [2026-12-23] ingest | Branch Opening And Delivery Hours

What changed:

- Added the owner's accepted picks for per-day branch opening and delivery hours in Check City and Red and Hot, edited from the portal and serlp-mobile.

Files touched:

- `raw/sources/2026-12-23-livelycura-branch-opening-delivery-hours-decisions.md`
- `wiki/sources/livelycura-branch-opening-delivery-hours-decisions.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `index.md`
- `log.md`

Key result:

- Agents compute branch open and delivery status from the clock and never flip the online-selling switches on a timer.


## [2026-12-23] update | Simulator Dev-Menu Gear Swallows Taps

What changed:

- Added a verification lesson to the SERLP Mobile project page: the Expo dev-menu floating gear catches taps near it on the iOS Simulator.

Files touched:

- `wiki/projects/serlp-mobile.md`
- `log.md`

Key result:

- Agents move the dev gear before judging a dead tap in the bottom-right corner as an app bug.

## [2026-12-23] update | Finish One Numbered List Before Offering Another

What changed:

- Added a pacing rule to the personal operating manual: finish a numbered list in order, name the list and number in every offer, and explain each item in plain words before and after the work.

Files touched:

- `wiki/syntheses/personal-operating-manual.md`
- `log.md`

Key result:

- Agents stop sliding from one list of work into another without the user noticing.

## [2026-12-25] ingest | LivelyCura Payslips Are Paid From A Chosen Account

What changed:

- Preserved the owner's verbatim instruction that whoever pays generated payslips selects the account and the default one is not used again, added a Source Record, and recorded the decision on the LivelyCura backend, pharmacy portal and SERLP Mobile project pages.

Files touched:

- `raw/sources/2026-12-25-livelycura-payslips-paid-from-chosen-account.md`
- `wiki/sources/livelycura-payslips-paid-from-chosen-account.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/serlp-mobile.md`
- `index.md`
- `log.md`

Key result:

- Paying payslips never starts on or falls back to the default Payroll payment account; the change is not built yet, and whether "Each person's usual account" stays as a choice is open.

## [2026-12-25] ingest | LivelyCura Payslips Are Always Paid From One Account

What changed:

- Preserved the owner's answer that each Mark as paid press pays from one account, and closed that open question on the Source Record, the backend and pharmacy portal project pages and the index.
- Added a constraint to the backend project page: an older branch can rebuild indexes that a newer migration dropped from the shared dev database.

Files touched:

- `raw/sources/2026-12-25-livelycura-payslips-always-one-account.md`
- `wiki/sources/livelycura-payslips-paid-from-chosen-account.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `index.md`
- `log.md`

Key result:

- Whoever pays payslips picks one account for everyone ticked; usual accounts per employee and the default account both go. Not built yet.

## [2026-12-25] update | LivelyCura One-Account Payslip Payments Are Built

What changed:

- The backend, pharmacy portal and serlp-mobile project pages, the Source Record and the index now say the one-account payslip change is built on `feature/hrm` (not yet in `develop`), what each app does, and which stored setting stays.
- Closed the Source Record's open question: Pay deductions and Give salary advance start with no account too, and the Payroll payment account box left the Configuration screens.

Files touched:

- `wiki/sources/livelycura-payslips-paid-from-chosen-account.md`
- `wiki/projects/livelycura-backend.md`
- `wiki/projects/livelycura-pharmacy-portal.md`
- `wiki/projects/serlp-mobile.md`
- `index.md`
- `log.md`

Key result:

- Payroll money always leaves an account someone picks; only payments recorded before each kept its own account still read the stored setting.

## [2026-12-25] ingest | HummyTots Song Voice Direction

What changed:

- Recorded the user's choice of a children's group for the first HummyTots song and the rule that any woman's voice must sound more natural than the first draft's.
- Closed part of the open tool question on the entity page: ElevenLabs makes the songs.

Files touched:

- `raw/sources/2026-12-25-hummytots-song-voice-direction.md`
- `wiki/sources/hummytots-kids-channel-direction.md`
- `wiki/entities/hummytots.md`
- `index.md`
- `log.md`

Key result:

- HummyTots songs use natural-sounding voices; women's voices are picked by the user from samples.

## [2026-12-26] ingest | LivelyCura Branch Hours: Open 24 Hours With Rider Hours

What changed:

- Recorded the owner's follow-up on branch hours: restaurants open all day need rider hours, and 12 AM to 11:59 PM confused customers. Each day is now Closed, Open 24 hours or set times; riders may work past midnight on a 24-hour day; delivery stops when the Branch closes.

Files touched:

- `raw/sources/2026-12-26-livelycura-branch-hours-24h-decision.md`
- `wiki/sources/livelycura-branch-opening-delivery-hours-decisions.md`
- `index.md`
- `log.md`

Key result:

- A Branch can be open around the clock with set rider hours, and customers see "Open 24 hours" instead of "Open until 11:59 PM".

## [2026-12-27] ingest | HummyTots Popular Video References

What changed:

- Recorded the user's popular reference videos and what they show about topics, length and style.
- Noted that ElevenLabs Music cannot be prompted with famous song titles or lyrics.

Files touched:

- `raw/sources/2026-12-27-hummytots-popular-video-references.md`
- `wiki/sources/hummytots-kids-channel-direction.md`
- `wiki/entities/hummytots.md`
- `index.md`
- `log.md`

Key result:

- Letters with vehicles is a proven topic on the closest reference channel, and references are for ideas, not copying.

## [2026-12-27] ingest | HummyTots Many Videos And Reels Direction

What changed:

- Recorded the user's correction to use every reference channel and plan many videos and reels, not one video.
- Added what the reference channels' most popular Shorts show.

Files touched:

- `raw/sources/2026-12-27-hummytots-many-videos-direction.md`
- `wiki/sources/hummytots-kids-channel-direction.md`
- `wiki/entities/hummytots.md`
- `index.md`
- `log.md`

Key result:

- HummyTots work is planned in batches of songs, reels and mixes.

## [2026-12-28] update | HummyTots Full-Body Kids And Flashing Light Rule

What changed:

- Closed the open question about full-body pictures of the boy and girl: they exist and are in use.
- Added the loose-arm method and the limit for flashing lights in videos for young viewers.

Files touched:

- `wiki/entities/hummytots.md`
- `index.md`
- `log.md`

Key result:

- New HummyTots reels can use full-body kids who point and wave, at no extra picture cost.

## [2026-12-28] update | HummyTots Generated Video Preference

What changed:

- Recorded that the user wants generated video clips in new HummyTots videos, not only animated pictures.

Files touched:

- `raw/sources/2026-12-28-hummytots-generated-video.md`
- `wiki/sources/hummytots-kids-channel-direction.md`
- `wiki/entities/hummytots.md`
- `log.md`

Key result:

- New HummyTots videos mix generated clips for the action with local words, timing and rendering.
