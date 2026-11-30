
import pandas as pd
import os

# Read CSV file
folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "experiment_10_prompt_evaluation.csv")

df = pd.read_csv(file_path)


# Function to evaluate prompt quality
def evaluate_prompt(prompt):

    text = str(prompt).lower()

    features = {
        "Role": any(w in text for w in ["act as", "you are"]),
        "Context": any(w in text for w in ["student", "manager", "college", "project", "report"]),
        "Clear task": any(w in text for w in ["explain", "draft", "review", "summarize", "compare"]),
        "Constraints": any(w in text for w in ["words", "bullet", "under", "three", "five"]),
        "Output format": any(w in text for w in ["table", "subject", "bullet points", "example"])
    }

    return sum(features.values()), features


# Display prompt evaluation
print("----- PROMPT DESIGN AND EVALUATION -----")

for _, row in df.iterrows():

    weak_score, _ = evaluate_prompt(row["Weak_Prompt"])

    improved_score, features = evaluate_prompt(row["Improved_Prompt"])

    print(f"\nPrompt ID: {row['Prompt_ID']} | Task: {row['Task']}")

    print(f"Weak prompt score : {weak_score}/5")

    print(f"Improved prompt score : {improved_score}/5")

    print("Satisfied features :",
          ", ".join(k for k, v in features.items() if v))

    print("Evaluation :",
          "Improved" if improved_score > weak_score else "Needs review")


# Calculate scores
df["Weak_Score"] = df["Weak_Prompt"].apply(
    lambda x: evaluate_prompt(x)[0]
)

df["Improved_Score"] = df["Improved_Prompt"].apply(
    lambda x: evaluate_prompt(x)[0]
)


# Overall summary
print("\n----- OVERALL SUMMARY -----")

print("Average weak prompt score :",
      round(df["Weak_Score"].mean(), 2))

print("Average improved prompt score :",
      round(df["Improved_Score"].mean(), 2))


# Final message
print("\nEvaluation completed. This is a rule-based prompt-quality checklist, not an LLM evaluation.")
