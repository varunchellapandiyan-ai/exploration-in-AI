
import pandas as pd
import os

# Read CSV file
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "experiment_11_prompting_techniques.csv")

df = pd.read_csv(file_path)


# Positive and Negative Words
positive_words = {
    "quick", "perfectly", "excellent", "helpful",
    "love", "early", "great"
}

negative_words = {
    "poor", "dull", "stopped", "broken",
    "slow", "unavailable"
}


# Sentiment Analysis Function
def sentiment_demo(sentence):

    words = set(
        sentence.lower().replace(".", "").replace(",", "").split()
    )

    score = len(words & positive_words) - len(words & negative_words)

    return (
        "Positive" if score > 0
        else "Negative" if score < 0
        else "Neutral"
    )


# Prompt Construction Function
def construct_prompt(row):

    role = row["Role"]
    task = row["Task"]
    text = row["Input_Text"]
    technique = row["Technique"]

    if technique == "Zero-Shot":

        return f"You are a {role}. {task}: {text}"

    elif technique == "One-Shot":

        return (
            f"You are a {role}. {task}. Example: "
            f"{row['Example_Input']} -> {row['Example_Output']}. "
            f"New input: {text}"
        )

    elif technique == "Few-Shot":

        return (
            f"You are a {role}. {task}. Examples: "
            "Excellent service -> Positive; "
            "Poor quality -> Negative. "
            f"New input: {text}"
        )

    else:

        return f"Act as a {role}. {task}: {text}"


# Display Results
print("----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----")

for _, row in df.iterrows():

    prompt = construct_prompt(row)

    if "sentiment" in str(row["Task"]).lower():

        response = sentiment_demo(row["Input_Text"])

    elif "priority" in str(row["Task"]).lower():

        response = (
            "High"
            if "unavailable" in str(row["Input_Text"]).lower()
            else "Low"
        )

    else:

        response = (
            "Suggested rewrite: Please share the project file "
            "at your earliest convenience."
        )

    print(f"\nID: {row['Example_ID']} | Technique: {row['Technique']}")

    print("Constructed prompt:", prompt)

    print("Python demonstration response:", response)


# Final Message
print(
    "\nDemonstration completed. Responses use predefined "
    "Python rules, not a live LLM."
)
