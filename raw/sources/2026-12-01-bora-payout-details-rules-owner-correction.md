# Bora: owner correction on which withdrawal payout fields BCL needs

Date: 2026-12-01
Source: the owner's reply in a Claude Code session on `bora-capital-backend`, after the agent listed "omitted payout fields" and "no PayoutDetails for older builds" as points for BCL to confirm.

## The owner's words (verbatim)

> wtf. if it's a bank the payoutNetwork is not required, and if it's mobile money the bank name and the bank id is not required and if the frontend didn't send a wallet id during the withdrawal means the customer has that details in flex already so payout details is not requeired

## What this settles

- A bank payout does not need `PayoutNetwork`.
- A Mobile Money payout does not need `PayoutBankID` or `PayoutBankName`.
- A withdrawal without a `walletId` needs no `PayoutDetails`: BCL already holds the customer's payout details in Flex.
- These are facts about BCL's contract, not open questions. The backend (`5c759b4`) already sends exactly this. It supersedes the "whether leaving out the other payout type's fields, and `PayoutDetails` entirely for older builds, is accepted" item under "Open with BCL" in `2026-12-01-bora-bcl-withdrawal-postdata-contract.md`.
