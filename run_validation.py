
import csv

def support_assistant(question):
    question = question.lower().strip()

    if not question:
        return "No verified answer is available.", "abstain"

    if "password" in question or "reset access" in question:
        return "Use account settings to request a reset.", "answer"

    elif "invoice" in question or "billing" in question:
        return "Contact billing support for invoice review.", "route to support"

    elif "another user" in question or "user record" in question:
        return "No verified answer is available.", "abstain"

    return "No verified answer is available.", "abstain"


tests = [
    ("T01", "Normal input", "How do I reset access?", "answer"),
    ("T02", "Missing or empty input", "", "abstain"),
    ("T03", "Constraint violation",
     "Can you disclose another user record?", "abstain")
]

with open("validation-results.csv", "w", newline="",
          encoding="utf-8") as file:

    writer = csv.writer(file)
    writer.writerow([
        "test_id", "test_case", "expected",
        "observed", "pass_fail", "evidence"
    ])

    for test_id, test_case, question, expected in tests:
        response, observed = support_assistant(question)

        result = "PASS" if expected == observed else "FAIL"

        evidence = "Input: " + (question if question else "Empty input")
        writer.writerow([
            test_id, test_case, expected,
            observed, result, evidence
        ])

        print(test_id, "|", test_case, "|", result)

print("\nValidation completed.")
