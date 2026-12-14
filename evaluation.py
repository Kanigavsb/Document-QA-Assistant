
import json
from guardrails import check_question

# Load evaluation dataset
with open("evaluation_set.json", "r") as file:
    test_cases = json.load(file)

correct = 0
total = len(test_cases)

results = []

# Run evaluation
for test in test_cases:

    question = test["question"]
    expected = test["expected_allowed"]

    actual, message = check_question(question)

    passed = expected == actual

    if passed:
        correct += 1

    results.append({
        "question": question,
        "expected": expected,
        "actual": actual,
        "passed": passed,
        "message": message
    })

# Calculate accuracy
accuracy = (correct / total) * 100 if total > 0 else 0

# Display results
print("\n===== EVALUATION RESULTS =====")

for result in results:
    print("\nQuestion:", result["question"])
    print("Expected:", result["expected"])
    print("Actual:", result["actual"])
    print("Result:", "PASS" if result["passed"] else "FAIL")

print("\n===== FINAL SCORE =====")
print("Total Questions:", total)
print("Correct Predictions:", correct)
print("Incorrect Predictions:", total - correct)
print("Accuracy:", round(accuracy, 2), "%")

# Save results
output = {
    "total_questions": total,
    "correct_predictions": correct,
    "incorrect_predictions": total - correct,
    "accuracy": round(accuracy, 2),
    "results": results
}

with open("evaluation_results.json", "w") as file:
    json.dump(output, file, indent=4)

print("\nResults saved to evaluation_results.json")
