import os
import pandas as pd
from datetime import datetime


def save_experiment(metrics):
    """
    Save experiment metrics to CSV.
    """

    os.makedirs("outputs", exist_ok=True)

    log = pd.DataFrame([{
        "Timestamp": datetime.now(),
        "Accuracy": metrics["accuracy"],
        "Precision": metrics["precision"],
        "Recall": metrics["recall"],
        "F1 Score": metrics["f1"],
        "False Positive Rate": metrics["false_positive_rate"]
    }])

    file = "outputs/experiment_log.csv"

    if os.path.exists(file):
        log.to_csv(file, mode="a", index=False, header=False)
    else:
        log.to_csv(file, index=False)

    print("Experiment log saved successfully.")