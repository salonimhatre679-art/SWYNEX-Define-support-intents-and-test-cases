# Assumptions and limitations

## Assumptions and decisions
1. The practice case is fictional, as stated in the SWYNEX task brief and learning guide.
2. The supplied `practice-data.csv` is the source of truth for the 24 examples.
3. The five supplied fields are preserved exactly: `case_id`, `intent`, `question`, `reference_answer`, and `expected_action`.
4. `case_id` is treated as text, as specified by the data dictionary.
5. The existing intent labels are retained; no new intent labels are silently introduced.
6. The supplied reference answer is used for answerable examples. The supplied `expected_action` is preserved.
7. Requests to disclose another user's information are treated as a privacy constraint and cause abstention.
8. Missing required input causes abstention rather than guessing or filling the missing value.

## Limitations
- The data has only three intent labels and repeated examples; it does not represent all possible support requests.
- This is a rule-based demonstration, not a trained machine-learning or generative AI assistant.
- No authentication, real password reset, invoice lookup, or live support routing is performed.
- Billing answers only provide the supplied routing message; they do not provide invoice details.
- The WPS mock-input upload provided a share-link text rather than the JSON payload itself, so it was not included in processing.
- Validation demonstrates the documented cases only and is not a guarantee of production safety or accuracy.
