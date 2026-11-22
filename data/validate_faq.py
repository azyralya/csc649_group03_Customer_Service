# StyleAssist FAQ Dataset Validation
# Developer: Haida

from pathlib import Path
import pandas as pd

DATASET_PATH = (
    Path(__file__).resolve().parent / "fashion_faq.csv"
)

def validate_dataset():
    df = pd.read_csv(DATASET_PATH)

    print("StyleAssist FAQ Dataset Validation")
    print("----------------------------------")

    print("Total FAQ pairs:", len(df))
    print("Columns:", df.columns.tolist())

    required_columns = ["Question", "Answer"]

    if df.columns.tolist() != required_columns:
        print("FAILED: Incorrect column names.")
        return

    if len(df) < 30:
        print("FAILED: At least 30 FAQ pairs required.")
        return

    if df.isnull().any().any():
        print("FAILED: Missing values found.")
        return

    if (
        df["Question"].astype(str).str.strip().eq("").any()
        or df["Answer"].astype(str).str.strip().eq("").any()
    ):
        print("FAILED: Empty questions or answers found.")
        return

    if df["Question"].duplicated().any():
        print("FAILED: Duplicate questions found.")
        return

    print("PASSED: Dataset structure is valid.")

    print("\nFirst 5 FAQ pairs:")
    print(df.head().to_string(index=False))


if __name__ == "__main__":
    validate_dataset()