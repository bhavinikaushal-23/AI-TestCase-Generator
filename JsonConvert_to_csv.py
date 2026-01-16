import json
import csv

with open("output/generated_testcases_feature2.json","r") as inputFile:
    data = json.load(inputFile)

test_cases= data["test_cases"]

with open("output/testcases_new.csv", "w", newline="", encoding="utf-8") as csvfile:
    fieldnames = ["test_case_id", "title", "priority", "test_type","preconditions","steps","expected_result"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    writer.writeheader()
    for tc in test_cases:
        writer.writerow({
            "test_case_id": tc["test_case_id"],
            "title": tc["title"],
            "priority": tc["priority"],
            "test_type": tc["test_type"],
            "preconditions":tc["preconditions"],
            "steps":tc["steps"],
            "expected_result":tc["expected_result"]

        })

print("✅ CSV file created: output/testcases_new.csv")
