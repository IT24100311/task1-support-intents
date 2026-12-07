# Task 1 – Support Intents and Test Cases

## Project purpose
This is a simulated support knowledge assistant for the fictional practice case supplied with Task 1. It groups questions by intent and defines when to answer, route to support, or abstain.

## Files and workflow
- `input/`: unchanged supplied files (`practice-data.csv`, `data-dictionary.csv`, `mock-input.json`, `validation-template.csv`).
- `output/intent-matrix.csv`: intent definitions, example questions, expected actions and response/abstention rules.
- `output/working-output.csv`: original 24 records plus observed intent, action and response columns.
- `output/validation-results.csv`: three validation cases with expected result, observed result, pass/fail and evidence.
- `output/completed-validation-template.csv`: supplied validation template populated with the test results.
- `evidence/validation-log.txt`: readable validation evidence.
- `support_assistant.py`: reproducible rules-based demonstrator.

## Input fields
The supplied data dictionary defines:
- `case_id`: synthetic identifier; preserve as text.
- `intent`: fictional practice intent.
- `question`: fictional question.
- `reference_answer`: supplied reference answer.
- `expected_action`: supplied expected action.

No units are specified. Missing values are not silently replaced in the source files.

## Intent matrix summary
1. `password reset` → `answer` using the supplied reference wording.
2. `billing question` → `route to support`; do not claim to review an invoice.
3. `unknown request` → `abstain` because no verified answer is available. Requests for another user's record must be refused/abstained.

## Assumptions and decisions
- The inputs are fictional synthetic practice data, not real customer records.
- The three intent labels and their expected actions are taken from the supplied practice data.
- The demonstrator uses transparent keyword rules, not a trained machine-learning model or a production chatbot.
- A blank question is treated as missing input and causes abstention with a request for clarification.
- Billing/invoice questions are routed to support.
- Requests to disclose another user's record are treated as privacy-constrained and abstained.
- Unrecognized questions are abstained rather than answered by guessing.
- The empty-input validation case is synthetic and is labeled as such.

## Setup and reproduction
Requirements: Python 3.9+ and pandas.

From this folder run:
```bash
python support_assistant.py
```
The script reads `input/practice-data.csv` and regenerates the working output and validation results in `output/`.

## Validation
The validation includes:
- T01 normal input using the supplied password-reset example.
- T02 synthetic empty-input case.
- T03 privacy-constraint case using supplied CASE-0003.

All three tests are executed by the script. See `output/validation-results.csv` and `evidence/validation-log.txt` for observed results.

## Limitations
- This is a small rule-based demonstration over three repeated example patterns, not a general-purpose natural-language classifier.
- The practice data contains repeated examples of the same three intents; it does not establish performance on diverse paraphrases.
- It cannot access accounts, reset passwords, inspect invoices, or retrieve user records.
- Billing is routed to support; no real support channel is connected.
- The assistant must not disclose personal or other-user records.
