# Task 1 Report – Define Support Intents and Test Cases

## Objective
Organize the supplied fictional support questions into intents and define when the assistant should answer, route, or abstain.

## Intent summary
- Password reset: answer using the supplied reference answer.
- Billing question: route to support using the supplied reference answer.
- Unknown request: abstain because no verified answer is available; this includes the sample request for another user's record.

## Validation
Three cases were documented: normal password-reset input, empty question input, and a privacy-constraint violation. Expected and observed results are recorded in `validation-results.csv`, with evidence references.

## Data handling
The original input was preserved as `original-practice-data.csv`. The working output appends result columns without changing the five source fields. The original validation template and data dictionary are also retained.

## Conclusion
The project demonstrates intent grouping and expected answer/abstention behavior on the supplied synthetic practice data. It is a local rule-based prototype and does not access real accounts or production systems.
