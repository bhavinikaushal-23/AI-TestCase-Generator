import os
import json
from openai import OpenAI

# Initialize client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Read feature
with open("samples/feature.txt", "r") as f:
    feature_text = f.read()

# Read prompt
with open("prompts/testcase_prompt.txt", "r") as f:
    prompt_text = f.read()

# Combine prompt + feature
final_input = f"""
{prompt_text}

Feature Description:
{feature_text}
"""

# Call AI
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": final_input}
    ],
    temperature=0.2
)

# Extract AI response
ai_output = response.choices[0].message.content

# Convert to JSON
testcases_json = json.loads(ai_output)

# Save to file
os.makedirs("output", exist_ok=True)
with open("output/generated_testcases.json", "w", encoding="utf-8") as f:
    json.dump(testcases_json, f, indent=2)

print("✅ Test cases generated successfully!")
print("📁 Saved to output/generated_testcases.json")
