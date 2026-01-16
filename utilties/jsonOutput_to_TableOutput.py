import json
from tabulate import tabulate

with open("output/generated_testcases_feature2.json","r") as inputFile:
    data = json.load(inputFile)

table1 = []
for tc in data["test_cases"]:
    table1.append([
        tc["test_case_id"],
        tc["title"],
        tc["priority"],
        tc["test_type"],
        tc["preconditions"],
        tc["steps"],
        tc["expected_result"]



    ])

headers1 = ["ID", "Title", "Priority", "Type","preconditions","steps","expected_result"]

print(tabulate(table1, headers=headers1, tablefmt="grid"))

