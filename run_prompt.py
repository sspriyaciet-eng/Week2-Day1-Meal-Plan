
from openai import OpenAI

client = OpenAI()

# Read the complete Markdown file
with open("meal_plan_prompt.md", "r", encoding="utf-8") as file:
    content = file.read()

# Separate Run 1 and Run 2
run1_prompt = content.split("# RUN 2 – MODIFIED USER PROFILE")[0]

run2_prompt = "# RUN 2 – MODIFIED USER PROFILE" + content.split(
    "# RUN 2 – MODIFIED USER PROFILE", 1
)[1]

# Function to execute each 

def execute_prompt(prompt, run_name, output_file):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    result = response.choices[0].message.content

    print(f"\n========== {run_name} ==========\n")
    print(result)

    # Save output into a Markdown file
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(result)

    print(f"\nOutput saved to: {output_file}")


# Execute both runs separately
execute_prompt(run1_prompt, "RUN 1: ORIGINAL MEAL PLAN", "run1_output.md")
execute_prompt(run2_prompt, "RUN 2: MODIFIED MEAL PLAN", "run2_output.md")
