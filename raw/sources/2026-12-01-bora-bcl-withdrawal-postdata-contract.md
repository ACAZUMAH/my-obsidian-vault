# Bora: BCL's withdrawal API moved to postdata WithdrawalRequest; backend updated and pushed

Date: 2026-12-01
Source: the owner's message in a Claude Code session on `bora-capital-backend`, with the BCL request sample they pasted; the change is commit `5c759b4` on `feature/updates`, pushed.

## The owner's words (verbatim)

> so the withdrawal api is done:
>
> [BCL request sample, below]
>
> so let's update it then we can push

## BCL's request sample (as pasted; base URL elided by the owner, sample values only)

```
POST {..}/api/partner/postdata
Content-Type: application/json

{
"RequestID":"WithdrawalRequest",
"xmlDetail":"<Request>
<PrimaryEmail>[sample email, redacted]</PrimaryEmail>
<MobileNumber>+233700000000</MobileNumber>
<AccountNumber>BB****</AccountNumber>
<TransactionDate>09 Jan 2026</TransactionDate>
<Amount>1</Amount>
<Comment>Sample Withdrawal</Comment>
<PayoutDetails>
	<PayoutType>BANK</PayoutType>
	<PayoutAccountNumber>23765434567</PayoutAccountNumber>
	<PayoutBankID>1</PayoutBankID>
	<PayoutBankName>Test Bank</PayoutBankName>
	<PayoutNetwork>MTN</PayoutNetwork>
</PayoutDetails>
</Request>"
}
```

No response sample was given.

## What changed in the backend (commit `5c759b4`)

- Withdrawals post to `/api/partner/postdata` (was `/api/partner/addcicashwithdrawal_bcl`) with `RequestID` `WithdrawalRequest` and the fields as one XML string in `xmlDetail`, in BCL's element order.
- Payout fields sit inside `<PayoutDetails>`, with the names Bora gave BCL on 2026-11-24. A bank account sends `PayoutBankID` and `PayoutBankName`; a Mobile Money wallet sends `PayoutType` `MOBILE_MONEY` and `PayoutNetwork` (`MTN`, `TELECEL`, `AT`). Fields of the other type are left out, although BCL's sample shows all of them at once. A withdrawal with no chosen account (older app builds) sends no `PayoutDetails`.
- Every value is XML-escaped with the shared `escapeBclXml`, so the customer's free-text comment cannot change the request.
- Response handling is unchanged: success is `Status[0].Status` `"0"`, and refusals pass BCL's text through. This assumes `postdata` answers in BCL's usual envelope.
- `docs/API_DOC.MD` describes the new contract. No app change, so no frontend handoff.

## Verification

- Full suite 220 suites / 2,105 tests, `tsc` build and Prettier clean; the pre-commit hook ran the suite again.
- Mutation checks: removing the escaping, restoring the old endpoint, dropping the `PayoutDetails` wrapper, or adding bank fields to a Mobile Money payout each fail a test; changing `RequestID` fails to compile (literal type).

## Open with BCL

- Whether `postdata` answers in the usual `Status` envelope (no response sample yet).
- Whether leaving out the other payout type's fields, and `PayoutDetails` entirely for older builds, is accepted.
- Production `fetchbanks` still returned `{}` at last check (2026-11-24).
