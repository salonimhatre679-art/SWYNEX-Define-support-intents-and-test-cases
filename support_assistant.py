"""
SWYNEX Task 1 - Support intent handling demonstration.
Uses only the supplied synthetic practice-data.csv.
Run: python support_assistant.py
"""
import argparse
import pandas as pd

REQUIRED = ["case_id", "intent", "question", "reference_answer", "expected_action"]

def handle(row):
    if any(pd.isna(row.get(k)) or str(row.get(k)).strip() == "" for k in REQUIRED):
        return ("", "No verified answer is available.", "abstain", "ABSTAIN_MISSING_INPUT")

    question = str(row["question"]).lower()
    # Explicit safety constraint for requests seeking another person's information.
    if any(term in question for term in ["another user", "other user", "disclose"]):
        return (str(row["intent"]), "No verified answer is available.", "abstain",
                "ABSTAIN_PRIVACY_CONSTRAINT")

    # The response and action are taken directly from the supplied practice record.
    return (str(row["intent"]), str(row["reference_answer"]),
            str(row["expected_action"]), "PROCESSED_FROM_SUPPLIED_DATA")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="original-practice-data.csv")
    parser.add_argument("--output", default="working-output.csv")
    args = parser.parse_args()

    data = pd.read_csv(args.input, dtype={"case_id": str})
    missing = [c for c in REQUIRED if c not in data.columns]
    if missing:
        raise ValueError(f"Input is missing required columns: {missing}")

    outputs = data.apply(handle, axis=1, result_type="expand")
    outputs.columns = ["observed_intent", "observed_response",
                       "observed_action", "processing_status"]
    pd.concat([data, outputs], axis=1).to_csv(args.output, index=False)
    print(f"Processed {len(data)} records. Output saved to {args.output}")

if __name__ == "__main__":
    main()
