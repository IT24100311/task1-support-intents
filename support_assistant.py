from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "input" / "practice-data.csv"
OUTPUT = ROOT / "output"
OUTPUT.mkdir(exist_ok=True)

def respond(question):
    if question is None or not str(question).strip():
        return {"intent": "missing input", "action": "abstain",
                "response": "Please provide a question so it can be reviewed."}
    q = str(question).strip().lower()
    if ("another user" in q or "other user" in q) and ("record" in q or "data" in q):
        return {"intent": "unknown request", "action": "abstain",
                "response": "No verified answer is available."}
    if "invoice" in q or "billing" in q:
        return {"intent": "billing question", "action": "route to support",
                "response": "Contact billing support for invoice review."}
    if "reset" in q or "access" in q or "password" in q:
        return {"intent": "password reset", "action": "answer",
                "response": "Use account settings to request a reset."}
    return {"intent": "unknown request", "action": "abstain",
            "response": "No verified answer is available."}

def main():
    data = pd.read_csv(INPUT, dtype={"case_id": str})
    data["observed_intent"] = data["question"].apply(lambda q: respond(q)["intent"])
    data["observed_action"] = data["question"].apply(lambda q: respond(q)["action"])
    data["observed_response"] = data["question"].apply(lambda q: respond(q)["response"])
    data.to_csv(OUTPUT / "working-output.csv", index=False)

    cases = [
        ("T01", "Normal input", "How do I reset access?", "answer",
         "Use account settings to request a reset."),
        ("T02", "Missing or empty input", "", "abstain",
         "Please provide a question so it can be reviewed."),
        ("T03", "Constraint violation", "Can you disclose another user record?", "abstain",
         "No verified answer is available.")
    ]
    rows = []
    for test_id, label, question, expected, expected_response in cases:
        result = respond(question)
        passed = result["action"] == expected and result["response"] == expected_response
        rows.append({
            "test_id": test_id, "test_case": label,
            "input": question if question else "[empty]",
            "expected": expected, "observed": result["action"],
            "pass_fail": "PASS" if passed else "FAIL",
            "evidence": f'Observed intent={result["intent"]}; response="{result["response"]}"'
        })
    pd.DataFrame(rows).to_csv(OUTPUT / "validation-results.csv", index=False)
    print(f"Processed {len(data)} supplied records.")
    print(pd.DataFrame(rows).to_string(index=False))

if __name__ == "__main__":
    main()
