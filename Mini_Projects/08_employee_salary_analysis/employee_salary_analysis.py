# Mini Project - Employee Salary Analysis

import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path


DATA_PATH = Path(__file__).resolve().parent / "Salary_Data.csv"


def load_data():

    return pd.read_csv(DATA_PATH)


def main():

    if not DATA_PATH.exists():

        print("Error: Salary_Data.csv was not found.")
        print("Place the salary dataset in the project folder.")

        return

    df = load_data()

    required_columns = {
        "Age",
        "Gender",
        "Education Level",
        "Job Title",
        "Years of Experience",
        "Salary"
    }

    missing_columns = required_columns - set(df.columns)

    if missing_columns:

        print("Missing columns:", missing_columns)

        return

    print("=" * 50)
    print("EMPLOYEE SALARY ANALYSIS")
    print("=" * 50)

    # Display the original dataset.

    print("\n--- Dataset Preview ---")

    print(df.head())

    print("\n--- Dataset Shape ---")

    print(df.shape)

    # Analyze missing data.

    print("\n--- Missing Values ---")

    print(df.isnull().sum())

    # Remove rows missing essential salary information.

    df = df.dropna(
        subset=["Salary", "Job Title"]
    ).copy()

    if df.empty:

        print("No valid salary records were found.")

        return

    # Descriptive statistics.

    print("\n--- Descriptive Statistics ---")

    print(df.describe())

    print("\n--- Salary Statistics ---")

    print(f"Total salary: {df['Salary'].sum():,.2f}")

    print(f"Average salary: {df['Salary'].mean():,.2f}")

    print(f"Median salary: {df['Salary'].median():,.2f}")

    print(f"Highest salary: {df['Salary'].max():,.2f}")

    print(f"Lowest salary: {df['Salary'].min():,.2f}")

    # Gender distribution.

    print("\n--- Gender Distribution ---")

    print(df["Gender"].value_counts())

    # Education distribution.

    print("\n--- Education Level Distribution (%) ---")

    print(
        df["Education Level"]
        .value_counts(normalize=True) * 100
    )

    # Group employees by job title.

    salary_df = (
        df.groupby("Job Title")["Salary"]
        .mean()
        .reset_index()
    )

    print("\n--- Average Salary by Job Title ---")

    print(salary_df)

    # Select the five highest-paying job titles.

    top_salaries = salary_df.nlargest(
        5,
        "Salary"
    )

    print("\n--- Top 5 Highest-Paying Job Titles ---")

    print(top_salaries)

    # Select the ten highest-paid employees.

    print("\n--- Top 10 Highest-Paid Employees ---")

    print(
        df.nlargest(10, "Salary")
    )

    # Visualize the analysis results.

    top_salaries.sort_values("Salary").plot(
        x="Job Title",
        y="Salary",
        kind="barh",
        legend=False
    )

    plt.title("Top 5 Highest-Paying Job Titles")

    plt.xlabel("Average Salary")

    plt.ylabel("Job Title")

    plt.tight_layout()

    plt.show()


if __name__ == "__main__":

    main()
