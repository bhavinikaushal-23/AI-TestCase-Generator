import csv
import os
import  json
from openai import OpenAI

client = OpenAI(api_key= os.getenv("OPENAI_API_KEY"))

with open("samples/testFeature_Login.txt","r") as pp:
    feature_text = pp.read()
print("the FEATURE : ")
print(feature_text)
with open("prompts/testcase_prompt.txt","r") as testFile:
    prompt_text =testFile.read()
print("PROMPT SENT to api -")

final_input=f""" {prompt_text} 
FEATURE DESCRIPTION :{feature_text} """
print(final_input)
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": final_input}
    ],
    temperature=0.2
)

ai_output = response.choices[0].message.content
testcases_json = json.loads(ai_output)

os.makedirs("output",exist_ok=True)
with open("output/generated_testcases_feature2.json", "w", encoding="utf-8") as f:
    json.dump(testcases_json, f, indent=2)

print("✅ Test cases generated successfully!")