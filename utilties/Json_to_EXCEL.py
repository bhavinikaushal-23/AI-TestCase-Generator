import json
from openpyxl import Workbook

with open("output/generated_testcases_feature2.json", "r") as f:
    data = json.load(f)

wb = Workbook()
sheet = wb.active
sheet.title = "Test_Cases"

headers = ["Test Case ID", "Title", "Priority", "Type"]
sheet.append(headers)

for tc in data["test_cases"]:
    sheet.append([
        tc["test_case_id"],
        tc["title"],
        tc["priority"],
        tc["test_type"]
    ])

wb.save("output/Test_cases.xlsx")

print("✅ Excel file created: output/test_cases.xlsx")
