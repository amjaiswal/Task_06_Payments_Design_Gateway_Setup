import os

from src.data_loader import load_data
from src.baseline import calculate_match
from src.explain import explain_match
from src.evaluator import evaluate_model
from src.experiment_log import save_experiment


# Load Dataset
df = load_data("data/student_job_matching_dataset.xlsx")

results = []

for _, row in df.iterrows():

    score, matched = calculate_match(
        row["Student Skills"],
        row["Required Skills"]
    )

    explain_match(
        row["Student Name"],
        row["Job Title"],
        row["Student Skills"],
        row["Required Skills"]
    )

    prediction = 1 if score >= 60 else 0
    results.append(prediction)

df["Predicted"] = results

# Evaluate
y_true = df["Selected"]
y_pred = df["Predicted"]

metrics = evaluate_model(y_true, y_pred)

save_experiment(metrics)

os.makedirs("outputs", exist_ok=True)

df.to_excel("outputs/match_results.xlsx", index=False)

print("\n" + "=" * 50)
print("PROJECT COMPLETED SUCCESSFULLY")
print("=" * 50)
print("Outputs Generated:")
print("1. outputs/match_results.xlsx")
print("2. outputs/metrics.txt")
print("3. outputs/confusion_matrix.png")
print("4. outputs/experiment_log.csv")