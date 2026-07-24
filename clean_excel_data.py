"""
clean_excel_data.py
-------------------
A beginner-friendly script that reads a messy Excel file, cleans it step by
step, and saves a tidy version.

Each step below is a common, real-world cleaning task. Read the comments to see
WHAT each line does and WHY it matters. You can comment out steps you don't need.

How to run:
    1. pip install pandas openpyxl
    2. python create_sample_data.py     (creates messy_data.xlsx to practice on)
    3. python clean_excel_data.py       (reads it, cleans it, saves cleaned_data.xlsx)
"""

import pandas as pd

# File names live in one place so they are easy to change.
INPUT_FILE = "messy_data.xlsx"
OUTPUT_FILE = "cleaned_data.xlsx"


def clean_data(df):
    """Take a messy DataFrame and return a cleaned copy."""

    # Work on a copy so we never accidentally change the original data.
    df = df.copy()

    # ------------------------------------------------------------------
    # STEP 1: Remove rows that are completely empty.
    # how="all" means: only drop a row if EVERY cell in it is blank.
    # ------------------------------------------------------------------
    df = df.dropna(how="all")

    # ------------------------------------------------------------------
    # STEP 2: Tidy up the text columns.
    #   .str.strip()  removes spaces at the start/end  ("  Alice " -> "Alice")
    #   .str.title()  makes capitalisation consistent  ("london"  -> "London")
    # We only do this for columns that hold text (Name, City).
    # ------------------------------------------------------------------
    for column in ["Name", "City"]:
        df[column] = df[column].str.strip().str.title()

    # ------------------------------------------------------------------
    # STEP 3: Fix the Salary column so it holds real numbers.
    #   "$1,200" is text, not a number, because of the "$" and ",".
    #   We remove those characters, then convert the text to a number.
    #   errors="coerce" turns anything that still won't convert into NaN
    #   (missing) instead of crashing.
    # ------------------------------------------------------------------
    df["Salary"] = (
        df["Salary"]
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
    )
    df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")

    # ------------------------------------------------------------------
    # STEP 4: Convert Age to numbers too.
    # ------------------------------------------------------------------
    df["Age"] = pd.to_numeric(df["Age"], errors="coerce")

    # ------------------------------------------------------------------
    # STEP 5: Handle missing values.
    #   - Age:    fill blanks with the average (mean) age, rounded.
    #   - Salary: fill blanks with the average salary.
    #   - Name:   drop rows that have no name (a row with no name is useless).
    # Filling vs. dropping is a choice YOU make depending on your data.
    # ------------------------------------------------------------------
    df["Age"] = df["Age"].fillna(round(df["Age"].mean()))
    df["Salary"] = df["Salary"].fillna(round(df["Salary"].mean()))
    df = df.dropna(subset=["Name"])

    # ------------------------------------------------------------------
    # STEP 6: Remove duplicate rows (keep the first time each one appears).
    # ------------------------------------------------------------------
    df = df.drop_duplicates()

    # ------------------------------------------------------------------
    # STEP 7: Reset the row numbers so they run 0, 1, 2, ... again.
    # After dropping rows the index has gaps; this cleans that up.
    # ------------------------------------------------------------------
    df = df.reset_index(drop=True)

    return df


def main():
    # Read the Excel file into a DataFrame (a table pandas can work with).
    print(f"Reading {INPUT_FILE} ...")
    df = pd.read_excel(INPUT_FILE)

    print("\nBEFORE cleaning:")
    print(df)

    cleaned = clean_data(df)

    print("\nAFTER cleaning:")
    print(cleaned)

    # Save the cleaned table to a new Excel file.
    cleaned.to_excel(OUTPUT_FILE, index=False)
    print(f"\nDone! Saved cleaned data to {OUTPUT_FILE}")


# This line means: only run main() when you execute this file directly
# (not when it is imported from another script).
if __name__ == "__main__":
    main()
