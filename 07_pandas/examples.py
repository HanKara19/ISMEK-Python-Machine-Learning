# Module 07 - Pandas

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path


# %% 1. Creating a DataFrame From a List of Dictionaries

students = [
    {
        "name": "Ahmet",
        "surname": "Gunes",
        "email": "ahmet@example.com"
    },
    {
        "name": "Mehmet",
        "surname": "Cevik",
        "email": "mehmet@example.com"
    }
]

df = pd.DataFrame(students)

print(df)


# %% 2. Creating a DataFrame With Unequal List Lengths

students = {
    "name": ["Ahmet", "Mehmet", "Zehra"],
    "surname": ["Gunes", "Cevik"],
    "email": [
        "ahmet@example.com",
        "mehmet@example.com",
        "zehra@example.com"
    ]
}

# All column lists must have the same length.
# The following operation raises ValueError.

try:
    df = pd.DataFrame(students)

except ValueError as error:
    print(error)


# %% 3. Creating a DataFrame With Equal List Lengths

students = {
    "name": ["Ahmet", "Mehmet", "Zehra"],
    "surname": ["Gunes", "Cevik", "Kalkan"],
    "email": [
        "ahmet@example.com",
        "mehmet@example.com",
        "zehra@example.com"
    ]
}

df = pd.DataFrame(students)

print(df)


# %% 4. Selecting a Single Column

# Returns a Pandas Series.

print(df["surname"])


# %% 5. Selecting a Column Using Dot Notation

print(df.surname)


# %% 6. Selecting Multiple Columns

# Returns a Pandas DataFrame.

print(df[["name", "surname"]])


# %% 7. Column Names

print(df.columns.tolist())


# %% 8. Row Index

print(df.index)


# %% 9. Selecting Rows With iloc

# Select the second row.

print(df.iloc[1])


# %% 10. Selecting a Specific Cell

print(df.iloc[1]["name"])


# %% 11. Selecting Rows With loc

# Select the row with index label 1.

print(df.loc[1])


# %% 12. Modifying Index Labels

df.index = df.index + 5

print(df)


# %% 13. iloc After Modifying Index Labels

# iloc uses integer positions, not labels.

print(df.iloc[1])


# %% 14. loc After Modifying Index Labels

# Index label 1 no longer exists.

try:
    print(df.loc[1])

except KeyError as error:
    print("Index label not found:", error)

# Select the second row using its new label.

print(df.loc[6])


# %% 15. DataFrame Shape

print(df.shape)


# %% 16. Loading Salary Data

# Load the original CSV file when available.
# Otherwise, use illustrative sample data.

def load_salary_data():

    base_path = (
        Path(__file__).resolve().parent
        if "__file__" in globals()
        else Path.cwd()
    )

    csv_path = base_path / "Salary_Data.csv"

    if csv_path.exists():

        return pd.read_csv(csv_path)

    print("CSV file not found. Using sample data.")

    # Illustrative dataset for educational purposes.

    return pd.DataFrame({

        "Age": [
            25, 30, 35, 40, 45,
            50, 28, 32, 42, 48,
            35, np.nan
        ],

        "Gender": [
            "Male", "Female", "Male",
            "Female", "Male", "Female",
            "Male", "Female", "Male",
            "Female", "Male", "Female"
        ],

        "Education Level": [
            "Bachelor's Degree",
            "Master's Degree",
            "Bachelor's Degree",
            "PhD",
            "Master's Degree",
            "PhD",
            "Bachelor's Degree",
            "Master's Degree",
            "Bachelor's Degree",
            "Master's Degree",
            "Master's Degree",
            np.nan
        ],

        "Job Title": [
            "Software Engineer",
            "Data Scientist",
            "Software Engineer",
            "Senior Manager",
            "Project Manager",
            "Director",
            "Data Analyst",
            "Software Engineer",
            "Sales Manager",
            "Data Scientist",
            "Software Engineer",
            np.nan
        ],

        "Years of Experience": [
            2, 5, 10, 15, 20,
            25, 4, 7, 17, 22,
            12, np.nan
        ],

        "Salary": [
            50000, 85000, 90000,
            120000, 130000, 180000,
            60000, 95000, 110000,
            140000, 105000, np.nan
        ]
    })


df = load_salary_data()

print(df.head())


# %% 17. Boolean Filtering

# Create a Boolean mask.

print(df["Gender"] == "Male")


# %% 18. Storing a Boolean Filter

gender_filter = df["Gender"] == "Male"

print(gender_filter)


# %% 19. Filtering Male Employees

print(df[gender_filter])


# %% 20. Filtering Software Engineers

print(
    df[df["Job Title"] == "Software Engineer"]
)


# %% 21. Combining Conditions With AND

# Select female software engineers.

print(
    df[
        (df["Job Title"] == "Software Engineer") &
        (df["Gender"] == "Female")
    ]
)


# %% 22. Combining Conditions With OR

# Select software engineers or employees
# with a master's degree.

print(
    df[
        (df["Job Title"] == "Software Engineer") |
        (df["Education Level"] == "Master's Degree")
    ]
)


# %% 23. Inverting a Boolean Filter

# Select employees who are not software engineers.

print(
    df[~(df["Job Title"] == "Software Engineer")]
)


# %% 24. Filtering With isin()

job_titles = [
    "Software Engineer",
    "Data Scientist"
]

print(
    df[df["Job Title"].isin(job_titles)]
)


# %% 25. String Filtering Including Missing Values

print(
    df[
        df["Job Title"].str.contains(
            "Manager",
            na=True
        )
    ]
)


# %% 26. String Filtering Excluding Missing Values

print(
    df[
        df["Job Title"].str.contains(
            "Manager",
            na=False
        )
    ]
)


# %% 27. Filtering Numerical Ranges

# Select employees aged between 40 and 50.

print(
    df[
        (df["Age"] >= 40) &
        (df["Age"] <= 50)
    ]
)


# %% 28. Sorting in Ascending Order

print(
    df.sort_values("Age")
)


# %% 29. Sorting in Descending Order

print(
    df.sort_values(
        "Age",
        ascending=False
    )
)


# %% 30. Sorting With Missing Values First

print(
    df.sort_values(
        "Age",
        ascending=False,
        na_position="first"
    )
)


# %% 31. Modifying the Original DataFrame

df.sort_values(
    "Age",
    ascending=False,
    na_position="last",
    inplace=True
)

print(df)


# %% 32. Sorting Multiple Columns

# Sort age and experience in descending order.

print(
    df.sort_values(
        ["Age", "Years of Experience"],
        ascending=[False, False]
    )
)


# %% 33. Sorting With Different Directions

# Age: ascending.
# Experience: descending.

print(
    df.sort_values(
        ["Age", "Years of Experience"],
        ascending=[True, False]
    )
)


# %% 34. Sorting by Index

df = df.sort_index()

print(df)


# %% 35. Selecting the Ten Highest Salaries

print(
    df.nlargest(10, "Salary")
)


# %% 36. Selecting the Ten Lowest Salaries

df = df.nsmallest(10, "Salary")

print(df)


# %% 37. Resetting the Index

# Preserve the previous index as a column.

print(df.reset_index())


# %% 38. Resetting and Dropping the Previous Index

df.reset_index(
    drop=True,
    inplace=True
)

print(df)


# %% 39. Reloading the Original Dataset

df = load_salary_data()

print(df.head())


# %% 40. Descriptive Statistics

print(df.describe())


# %% 41. Calculating the Mean Age

print(
    "Average age:",
    df["Age"].mean()
)


# %% 42. Calculating the Median Age

print(
    "Median age:",
    df["Age"].median()
)


# %% 43. Counting Male Employees

male_employee_count = (
    df[df["Gender"] == "Male"]["Gender"].count()
)

print(
    "Male employee count:",
    male_employee_count
)


# %% 44. Gender Distribution

print(
    df["Gender"].value_counts()
)


# %% 45. Education Level Distribution

print(
    df["Education Level"].value_counts()
)


# %% 46. Percentage Distribution

education_percentages = (
    df["Education Level"]
    .value_counts(normalize=True) * 100
)

print(education_percentages)


# %% 47. Calculating Total Salary

print(
    "Total salary:",
    df["Salary"].sum()
)


# %% 48. Calculating Average Salary

print(
    "Average salary:",
    df["Salary"].mean()
)


# %% 49. Grouping by Job Title

# Calculate the average salary for each job title.

print(
    df.groupby("Job Title")["Salary"].mean()
)


# %% 50. Grouping and Summation

# Calculate the total salary for each job title.

print(
    df.groupby("Job Title")["Salary"].sum()
)


# %% 51. Vectorized Operations

# Add ten years to every employee's age.

df["Age"] = df["Age"] + 10

print(df)


# %% 52. Applying a Lambda Function

# Add ten years to each experience value.

df["Years of Experience"] = (
    df["Years of Experience"].apply(
        lambda x: x + 10
    )
)

print(df)


# %% 53. Conditional Lambda Transformation

# Add ten years only when experience exceeds ten.

df["Years of Experience"] = (
    df["Years of Experience"].apply(
        lambda x: x + 10 if x > 10 else x
    )
)

print(df)


# %% 54. Combining groupby() and apply()

# Calculate the ratio of average salary
# to average age for each gender group.

salary_age_ratio = (
    df.groupby("Gender")[["Salary", "Age"]]
    .apply(
        lambda group:
        group["Salary"].mean() / group["Age"].mean()
    )
)

print(salary_age_ratio)


# %% 55. Creating a Summary DataFrame

salary_df = (
    df.groupby("Job Title")["Salary"]
    .mean()
    .reset_index()
)

print(salary_df)


# %% 56. Line Chart

salary_df.plot(
    x="Job Title",
    y="Salary"
)

plt.title("Average Salary by Job Title")
plt.xlabel("Job Title")
plt.ylabel("Average Salary")
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()


# %% 57. Finding the Five Highest Average Salaries

top_salaries = salary_df.sort_values(
    "Salary",
    ascending=False
).head()

print(top_salaries)


# %% 58. Horizontal Bar Chart

top_salaries.plot(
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


# %% 59. Creating a Series With Missing Values

data = pd.Series([
    "Ege",
    np.nan,
    "Ali",
    "Eda"
])

print(data)


# %% 60. Detecting Missing Values

print(data.isnull())


# %% 61. Detecting Non-Missing Values

print(data.notnull())


# %% 62. Assigning a Missing Value

data[3] = None

print(data)

print(data.isnull())


# %% 63. Removing Missing Values From a Series

print(data.dropna())


# %% 64. Creating a DataFrame With Missing Values

from numpy import nan as NA

df = pd.DataFrame([
    [1, 2, 3],
    [4, NA, 5],
    [NA, NA, NA]
])

print(df)


# %% 65. Removing Rows With Missing Values

print(df.dropna())


# %% 66. Removing Completely Empty Rows

print(
    df.dropna(how="all")
)


# %% 67. Creating a Completely Empty Column

df[1] = NA

print(df)


# %% 68. Removing Completely Empty Columns

print(
    df.dropna(
        axis=1,
        how="all"
    )
)


# %% 69. Keeping Rows With at Least One Valid Value

print(
    df.dropna(thresh=1)
)


# %% 70. Filling Missing Values With Zero

print(df.fillna(0))


# %% 71. Filling Different Columns With Different Values

print(
    df.fillna({
        0: 15,
        1: 25,
        2: 35
    })
)


# %% 72. Permanently Filling Missing Values

df.fillna(
    0,
    inplace=True
)

print(df)


# %% 73. Recreating the Missing DataFrame

df = pd.DataFrame([
    [1, 2, 3],
    [4, NA, 5],
    [NA, NA, NA]
])

print(df)


# %% 74. Forward Filling

# Fill missing values using previous valid values.

print(df.ffill())


# %% 75. Forward Filling With a Limit

# Fill at most one consecutive missing value.

print(
    df.ffill(limit=1)
)


# %% 76. Filling Missing Values With the Mean

data = pd.Series([
    1,
    0,
    NA,
    5
])

print("Original Series:")

print(data)

print("Series mean:")

print(data.mean())

print("Filled Series:")

print(
    data.fillna(data.mean())
)


# %% 77. Filling DataFrame Columns With Their Means

print(
    df.fillna(df.mean())
)


# %% 78. Creating a Cleaned DataFrame

df_filled = df.fillna(df.mean())

print("Original DataFrame:")

print(df)

print("Cleaned DataFrame:")

print(df_filled)
