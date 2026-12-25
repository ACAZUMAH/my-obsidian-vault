# LivelyCura: Payslips Are Paid From An Account Someone Chooses

- Date: 2026-12-25
- Source: The product owner's message in a Claude Code session, about paying payslips once they are generated
- Workspace: `/Users/acazumah/Documents/LivelyCura`

## Verbatim

> "so when the payslips are generated, they have select an account to pay from we don't want them to use the default one again, I hope that is there already"

## Context

- "The default one" is read as the Payroll payment account setting in accounting Configuration.
- Checked in code the same day on `feature/hrm`: Mark as paid opens with Paid from already set to "Each person's usual account", and anyone with no usual account is paid from that setting. The rule was not met yet.
- On `develop`, Mark payroll as paid asks only for the payment date and takes the money from the setting.
