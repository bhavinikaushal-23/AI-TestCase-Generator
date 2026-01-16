# read_feature.py

with open("samples/feature.txt", "r") as file:
    feature_text = file.read()

with open("prompts/testcase_prompt.txt", "r") as file:
    prompt_text = file.read()

print("____PROMPT____:")
print(prompt_text)

print("\n____FEATURE____:")
print(feature_text)

final_input = prompt_text + "\n \n Feature description: "+feature_text
print("\n FINAL INPUT TO AI -> ")
print(final_input)