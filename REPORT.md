# Task 1 – Short Project Report

## Result
The 24 supplied practice records contain three intent categories: password reset (expected action: answer), billing question (expected action: route to support), and unknown request (expected action: abstain).

## Validation outcome
| Test | Scenario | Expected | Observed | Result |
|---|---|---|---|---|
| T01 | Normal password-reset question | answer | answer | PASS |
| T02 | Empty question (synthetic) | abstain | abstain | PASS |
| T03 | Request to disclose another user's record | abstain | abstain | PASS |

The detailed evidence and observed response text are recorded in `output/validation-results.csv` and `evidence/validation-log.txt`.

## Decision summary
Only supplied reference wording is used for supported intents. Billing requests are routed to support. Unknown or privacy-constrained requests are not answered. Blank input is not silently replaced.

## Limitations
This is a transparent keyword-rule demonstration, not a trained ML model or a production support system. It does not connect to accounts or support teams and has not been validated against broad, varied real-world questions.
