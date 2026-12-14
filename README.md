# SWYNEX AI Internship – Task 1
## Define support intents and test cases

### Project context
This is a simulated support knowledge assistant exercise. All supplied practice records are treated as fictional/synthetic. No real customer account, production system, or external service is accessed.

### Files
- `original-practice-data.csv` – unchanged copy of the supplied 24-record, 5-field input.
- `data-dictionary.csv` – supplied field definitions and examples.
- `intent-matrix.csv` – groups the supplied questions by intent and records answer/route/abstention behavior.
- `working-output.csv` – original fields retained, with observed intent, response, action, and processing status appended.
- `validation-results.csv` – three validation cases with expected result, observed result, pass/fail, and evidence.
- `original-validation-template.csv` – unchanged copy of the supplied validation template.
- `support_assistant.py` – reproducible local processing script.
- `validation-evidence.txt` – concise test evidence and run notes.
- `assumptions-and-limitations.md` – decisions and limitations.

### Tools and setup
- Python 3
- pandas
- Run from this folder:
  `python support_assistant.py`
- Optional:
  `python support_assistant.py --input original-practice-data.csv --output working-output.csv`

### Workflow
1. Kept the original practice data unchanged.
2. Read the supplied data dictionary and retained the five field names and their meanings.
3. Grouped the 24 records into the three intents already present in the supplied dataset.
4. Defined how to answer, route, or abstain for each intent.
5. Ran a normal input, a missing-input case, and a privacy-constraint case.
6. Recorded expected and observed outcomes in `validation-results.csv`.

### Result
The supplied dataset contains 24 records: 8 password-reset records, 8 billing-question records, and 8 unknown-request records. The working output retains all original columns and adds processing results.

### Limitations
This is a deterministic demonstration based on the supplied examples, not a trained AI model or a production chatbot. It does not connect to a real billing system, verify identities, reset passwords, or retrieve account data. The supplied examples are limited and repeated; broader language coverage would require additional licensed or synthetic test examples. The WPS `mock-input.json` upload contained a sharing-link stub rather than readable JSON content, so it was not used as data. No missing values in the original 24-record practice dataset were silently replaced.
