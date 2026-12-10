# Ghana Card verification to be rebuilt as its own project, to the client's proposal

Date: 2026-12-10
Source: direct user message in a `bora-capital-backend` Claude Code session, with screenshots of a written proposal titled "Proposal ID Verification CIDAN" (from BM Technologies to CIDAN) shared by the user (paraphrased; no commercial or pricing content recorded).

User statement: "so from them the system goes way beyond what I had imagined. They didn't explain it to me well so we have to rebuild it, we moving it out from the backend into a project on it's own and we either add login or we provide an input to put the secret inside and verify. let's plan first".

Decisions:

- The Ghana Card verification built into `bora-capital-backend` on 2026-12-09 (the `/verify` page and `POST /verify/api/nia/{yes-no,kyc}`) is to be rebuilt as a separate project, out of the Bora backend.
- Access is still open between a staff login and a page that asks for the secret (instead of the secret link). Not decided at recording.
- Planning comes before any building.

Scope the proposal describes (the reason for the rebuild):

- A centralized web application for authorized client staff, deployable on the client's premises or on cloud infrastructure.
- Out-of-branch verification: an officer starts a request; the system sends a unique, expiring, single-use link by SMS to the customer's registered phone; the customer opens it on a smartphone and takes a live photo with the phone camera; the result goes to the officer and the record is kept for review and audit.
- In-branch verification: a signed-in officer starts a request, enters the customer's details, captures a live photo with the computer's webcam, and sees the result; the record is stored.
- Administration: user management, role-based access, a verification dashboard, client records, SMS integration, verification history, audit logs, reports, and secure authentication.
- Client-supplied items: NIA merchant code, SMS API details, a signed SSL certificate, a domain name, and the list of branches. Suggested server: quad-core CPU, 8 GB RAM, 100 GB storage, a commercial Linux distribution.
- Data protection: HTTPS/TLS, role-based access, encryption of sensitive data at rest where supported, secure photo storage, audit logging, expiring links, backups, and defined retention and deletion, with regard to Ghana's Data Protection Act, 2012 (Act 843).
- An estimated 6 to 8 week timeline across requirements, design, development, integration and testing, UAT, and deployment with training.

Tension with earlier decisions: the 2026-12-09 page stores no PIN, photo or NIA record, has no login, and takes an uploaded photo with no camera; the proposal stores verification records and photos, has per-officer accounts and roles, and uses live camera capture (phone and webcam).
