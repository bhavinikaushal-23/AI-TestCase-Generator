
from docx import Document
import json

doc = Document()
doc.add_heading("AI Generated Test Cases", level=1)

with open("output/generated_testcases_feature2.json", "r") as f:
    data = json.load(f)

for tc in data["test_cases"]:
    doc.add_heading(tc["test_case_id"], level=2)
    doc.add_paragraph(tc["title"])
    doc.add_paragraph(f"Priority: {tc['priority']}")
    doc.add_paragraph(f"Type: {tc['test_type']}")

doc.save("output/testcases_in_WORD_DOC.docx")

print("✅ Word file created")
