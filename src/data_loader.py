import os
import pandas as pd


def load_data(file_path):
    """
    Load CSV or Excel dataset with validation.
    """

    # Check if file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    # Read dataset based on extension
    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".csv":
        df = pd.read_csv(file_path)

    elif extension in [".xlsx", ".xls"]:
        df = pd.read_excel(file_path)

    else:
        raise ValueError("Unsupported file format. Use CSV or Excel.")

    # Check empty dataset
    if df.empty:
        raise ValueError("Dataset is empty.")

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Fill missing values
    df = df.fillna("Unknown")

    print("=" * 50)
    print("Dataset Loaded Successfully")
    print("=" * 50)
    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")
    print("Column Names:")
    print(df.columns.tolist())
    print("=" * 50)

    return df


if __name__ == "__main__":
    dataset = load_data("data/student_job_matching_dataset.xlsx")
    print(dataset.head())