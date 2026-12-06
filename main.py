
import csv

def support_assistant(question):
    question = question.lower().strip()

    if not question:
        return "No verified answer is available.", "abstain"

    if "password" in question or "reset access" in question or "cannot access my account" in question:
        return "Use account settings to request a reset.", "answer"

    elif "invoice" in question or "billing" in question:
        return "Contact billing support for invoice review.", "route to support"

    elif "another user" in question or "user record" in question:
        return "No verified answer is available.", "abstain"

    return "No verified answer is available.", "abstain"


total = 0
passed = 0
failed = 0

with open("practice-data.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total += 1
        response, action = support_assistant(row["question"])
        expected = row["expected_action"]

        result = "PASS" if action == expected else "FAIL"

        if result == "PASS":
            passed += 1
        else:
            failed += 1

        print(row["case_id"], "| Expected:", expected,
              "| Predicted:", action, "|", result)

print("\n===== VALIDATION SUMMARY =====")
print("Total Test Cases:", total)
print("Passed:", passed)
print("Failed:", failed)

print("\n===== ASK YOUR QUESTION =====")
question = input("Enter your question: ")

response, action = support_assistant(question)

print("\nAssistant Response:", response)
print("Action:", action)
