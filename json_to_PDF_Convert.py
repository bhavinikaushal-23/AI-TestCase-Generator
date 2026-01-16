import json
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

with open("output/generated_testcases_feature2.json", "r") as f:
    data = json.load(f)

c = canvas.Canvas("output/testcases_in_PDF_new.pdf", pagesize=A4)
text = c.beginText(40, 800)

for tc in data["test_cases"]:
    text.textLine(f"{tc['test_case_id']})) {tc['title']}")
    text.textLine(f"Priority: {tc['priority']}   | Type: {tc['test_type']}")
    text.textLine("__" * 50)

c.drawText(text)
c.save()

print("✅ PDF created: output/testcases_in_PDF.pdf")
