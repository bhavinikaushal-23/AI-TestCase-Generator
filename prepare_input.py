

with open("samples/feature.txt", "r") as file:
    feature_text = file.read()

with open("prompts/testcase_prompt.txt", "r") as file:
    prompt_text = file.read()

#combine both
final_input = f""" {prompt_text}  \n =====Feature description:=====
{feature_text} """

print("=======INPUT SENT TO AI : ===========")
print(final_input)