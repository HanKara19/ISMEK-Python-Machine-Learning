# Module 07 - Pandas

## 1. Introduction to Pandas

Pandas is a Python library used for data analysis and manipulation.

It provides powerful tools for working with structured and tabular data, including Excel spreadsheets, CSV files and databases.

Pandas allows repetitive data processing operations to be automated through code.

### Real-World Applications

- Data analysis
- Data cleaning
- Financial analysis
- Statistical calculations
- Business intelligence
- Machine learning data preparation
- Employee and salary analysis
- Data visualization

### Installation

```bash
pip install pandas numpy matplotlib
```

### Importing Pandas

```python
import pandas as pd
```

The pd alias is the standard naming convention for Pandas.

## 2. Series and DataFrame

Pandas provides two fundamental data structures.

### Series

A Series is a one-dimensional labeled data structure.

It can be considered a single column of a table.

```python
series = pd.Series([10, 20, 30])
```

### DataFrame

A DataFrame is a two-dimensional labeled data structure consisting of rows and columns.

It is similar to an Excel spreadsheet or a database table.

```python
students = [
    {"name": "Ahmet", "surname": "Gunes"},
    {"name": "Mehmet", "surname": "Cevik"}
]

df = pd.DataFrame(students)
```

### Series vs. DataFrame

| Feature | Series | DataFrame |
|---------|--------|-----------|
| Dimensions | One-dimensional | Two-dimensional |
| Structure | Single column-like structure | Rows and columns |
| Index | Yes | Yes |
| Column labels | No separate column axis | Yes |

## 3. Creating a DataFrame

A DataFrame can be created from a list of dictionaries.

```python
students = [
    {"name": "Ahmet", "surname": "Gunes"},
    {"name": "Mehmet", "surname": "Cevik"}
]

df = pd.DataFrame(students)
```

A DataFrame can also be created from a dictionary of lists.

```python
students = {
    "name": ["Ahmet", "Mehmet", "Zehra"],
    "surname": ["Gunes", "Cevik", "Kalkan"]
}

df = pd.DataFrame(students)
```

When using a dictionary of lists, all lists must have the same length.

Otherwise, Pandas raises a ValueError.

## 4. Selecting Columns

Select a single column:

```python
df["surname"]
```

This returns a Series.

A column can also be accessed using dot notation when its name is a valid, non-conflicting Python attribute name.

```python
df.surname
```

Select multiple columns:

```python
df[["name", "surname"]]
```

This returns a DataFrame.

## 5. DataFrame Attributes

| Attribute | Description |
|-----------|-------------|
| df.columns | Returns column labels |
| df.index | Returns row index labels |
| df.shape | Returns the number of rows and columns |

The columns can be converted into a Python list.

```python
df.columns.tolist()
```

The shape attribute returns a tuple.

For example, a DataFrame containing three rows and three columns has the following shape:

```python
(3, 3)
```

## 6. loc and iloc

Pandas provides two important methods of selecting rows and columns.

### loc - Label-Based Selection

The loc indexer selects data using row and column labels.

It also supports Boolean conditions.

```python
df.loc[1]
```

When slicing with labels, the ending label is included if it exists.

### iloc - Integer Position-Based Selection

The iloc indexer selects data according to its integer position.

Positions start from zero.

```python
df.iloc[1]
```

This returns the second row, regardless of its index label.

When slicing, the ending position is excluded.

### Comparison

| Feature | loc | iloc |
|---------|-----|------|
| Selection method | Labels | Integer positions |
| Boolean conditions | Supported | Boolean arrays supported |
| Slice ending | Included | Excluded |
| Depends on index labels | Yes | No |

Example:

```python
df.index = df.index + 5
```

If the original index labels are 0, 1 and 2, the new index labels become 5, 6 and 7.

After this operation:

- df.iloc[1] returns the second row.
- df.loc[1] raises a KeyError because label 1 no longer exists.
- df.loc[6] returns the row with index label 6.

## 7. Reading CSV Files

CSV stands for Comma-Separated Values.

Pandas can load CSV files directly into a DataFrame.

```python
df = pd.read_csv("Salary_Data.csv")
```

The head() method displays the first five rows by default.

```python
df.head()
```

A different number of rows can be requested.

```python
df.head(10)
```

The salary analysis examples in this module use the following columns:

- Age
- Gender
- Education Level
- Job Title
- Years of Experience
- Salary

## 8. Data Selection and Boolean Filtering

Boolean filtering selects rows that satisfy a particular condition.

```python
gender_filter = df["Gender"] == "Male"
```

This expression creates a Boolean Series containing True and False values.

The Boolean Series can then be used to filter the DataFrame.

```python
df[gender_filter]
```

Select employees whose job title is Software Engineer:

```python
df[df["Job Title"] == "Software Engineer"]
```

## 9. Logical Operators in Pandas

Pandas uses element-wise logical operators for combining Boolean conditions.

| Operator | Description |
|----------|-------------|
| & | AND |
| vertical bar | OR |
| ~ | NOT |

Each comparison should be enclosed in parentheses.

### AND Operator

Select female software engineers:

```python
df[
    (df["Job Title"] == "Software Engineer") &
    (df["Gender"] == "Female")
]
```

Both conditions must be true.

### OR Operator

Select software engineers or employees with a master's degree:

```python
df[
    (df["Job Title"] == "Software Engineer") |
    (df["Education Level"] == "Master's Degree")
]
```

At least one condition must be true.

### NOT Operator

Select employees who are not software engineers:

```python
df[~(df["Job Title"] == "Software Engineer")]
```

The tilde operator is the conventional way to invert a Boolean mask in Pandas.

## 10. Filtering With isin()

The isin() method checks whether values belong to a specified collection.

```python
df[
    df["Job Title"].isin([
        "Software Engineer",
        "Data Scientist"
    ])
]
```

This is useful when filtering multiple possible values from the same column.

## 11. Filtering With str.contains()

The str.contains() method checks whether a string contains a specified pattern.

```python
df[df["Job Title"].str.contains("Manager", na=False)]
```

The na parameter determines how missing values are treated.

- na=True includes missing values in the resulting mask.
- na=False excludes missing values from the resulting mask.

## 12. Filtering Numerical Ranges

Multiple conditions can be combined to filter numerical ranges.

Select employees aged between 40 and 50, inclusive:

```python
df[
    (df["Age"] >= 40) &
    (df["Age"] <= 50)
]
```

## 13. Sorting DataFrames

The sort_values() method sorts a DataFrame according to one or more columns.

### Ascending Order

```python
df.sort_values("Age")
```

Sorts from smallest to largest.

### Descending Order

```python
df.sort_values("Age", ascending=False)
```

Sorts from largest to smallest.

### Sorting Parameters

| Parameter | Description |
|-----------|-------------|
| ascending=True | Ascending order |
| ascending=False | Descending order |
| na_position="first" | Places missing values first |
| na_position="last" | Places missing values last |
| inplace=True | Modifies the original DataFrame |
| inplace=False | Returns a new DataFrame |

### Sorting Multiple Columns

```python
df.sort_values(
    ["Age", "Years of Experience"],
    ascending=[True, False]
)
```

This sorts employees by age in ascending order.

Employees with the same age are then sorted by experience in descending order.

## 14. Sorting by Index

The sort_index() method sorts a DataFrame according to its index labels.

```python
df = df.sort_index()
```

This can restore the original row order if the original index labels have been preserved.

## 15. Selecting the Largest and Smallest Values

### nlargest()

Returns rows containing the largest values in a specified column.

```python
df.nlargest(10, "Salary")
```

Returns the ten highest-paid employees.

### nsmallest()

Returns rows containing the smallest values in a specified column.

```python
df.nsmallest(10, "Salary")
```

Returns the ten lowest-paid employees.

## 16. Resetting the Index

Sorting and filtering operations preserve existing index labels.

The reset_index() method creates a new sequential index.

```python
df.reset_index()
```

By default, the old index becomes a new column.

To discard the previous index:

```python
df.reset_index(drop=True, inplace=True)
```

The new index starts from zero.

## 17. Descriptive Statistics

Pandas provides built-in statistical methods.

### describe()

Generates descriptive statistics for numerical columns.

```python
df.describe()
```

The default numerical summary includes:

- count
- mean
- std
- min
- 25%
- 50%
- 75%
- max

### Statistical Methods

| Method | Description |
|--------|-------------|
| mean() | Arithmetic mean |
| median() | Middle value |
| sum() | Sum of values |
| count() | Number of non-missing values |
| min() | Minimum value |
| max() | Maximum value |
| std() | Standard deviation |

Examples:

```python
df["Age"].mean()

df["Age"].median()

df["Salary"].sum()

df["Salary"].mean()
```

Most numerical aggregation methods exclude missing values by default.

## 18. Frequency Analysis

The value_counts() method counts occurrences of unique values.

```python
df["Gender"].value_counts()
```

Education level distribution:

```python
df["Education Level"].value_counts()
```

### Percentage Distribution

```python
df["Education Level"].value_counts(
    normalize=True
) * 100
```

The normalize parameter converts frequencies into proportions.

Multiplying by 100 converts proportions into percentages.

## 19. Grouping Data With groupby()

The groupby() method divides a DataFrame into groups according to one or more categories.

It follows a concept similar to GROUP BY in SQL.

### Split - Apply - Combine

1. Split: Divide the data into groups based on unique category values.
2. Apply: Perform an operation independently on each group.
3. Combine: Combine the results into a new Series or DataFrame.

### Average Salary by Job Title

```python
df.groupby("Job Title")["Salary"].mean()
```

### Total Salary by Job Title

```python
df.groupby("Job Title")["Salary"].sum()
```

Grouping is commonly used for statistical analysis, category comparisons and summary reports.

## 20. Vectorized Operations

Pandas supports operations on entire columns without manually iterating through individual rows.

```python
df["Age"] = df["Age"] + 10
```

This adds ten to every non-missing value in the Age column.

Vectorized operations are generally more efficient than manually written Python loops.

## 21. Using apply()

The apply() method applies a Python function to elements of a Series or along a DataFrame axis.

It can be used with regular functions or lambda functions.

```python
df["Years of Experience"] = (
    df["Years of Experience"].apply(
        lambda x: x + 10
    )
)
```

### Conditional Transformation

```python
df["Years of Experience"] = (
    df["Years of Experience"].apply(
        lambda x: x + 10 if x > 10 else x
    )
)
```

This adds ten years only to values greater than ten.

### apply() With groupby()

The apply() method can also perform customized calculations on grouped data.

For example, calculating the ratio of average salary to average age for each gender group:

```python
df.groupby("Gender")[
    ["Salary", "Age"]
].apply(
    lambda group:
    group["Salary"].mean() / group["Age"].mean()
)
```

Vectorized operations should generally be preferred when they can perform the same task.

## 22. Creating Summary DataFrames

Grouped results can be converted into a regular DataFrame using reset_index().

```python
salary_df = (
    df.groupby("Job Title")["Salary"]
    .mean()
    .reset_index()
)
```

The resulting DataFrame contains job titles and their corresponding average salaries.

## 23. Data Visualization

Pandas integrates with Matplotlib to create visual representations of data.

```python
import matplotlib.pyplot as plt
```

### Line Chart

```python
salary_df.plot(
    x="Job Title",
    y="Salary"
)

plt.show()
```

### Horizontal Bar Chart

A horizontal bar chart is useful for comparing categorical values.

Select the five job titles with the highest average salaries:

```python
top_salaries = salary_df.sort_values(
    "Salary",
    ascending=False
).head()
```

Create a horizontal bar chart:

```python
top_salaries.plot(
    x="Job Title",
    y="Salary",
    kind="barh"
)

plt.show()
```

## 24. Missing Data

Real-world datasets frequently contain missing values.

Common representations include:

- None
- NaN
- NaT
- pd.NA

NaN stands for Not a Number.

Missing data can affect statistical calculations and machine learning models.

### Creating Missing Values

```python
import numpy as np

data = pd.Series([
    "Ege",
    np.nan,
    "Ali",
    "Eda"
])
```

## 25. Detecting Missing Values

### isnull()

Returns True for missing values.

```python
data.isnull()
```

### notnull()

Returns True for non-missing values.

```python
data.notnull()
```

These methods are useful for identifying incomplete observations.

## 26. Removing Missing Values With dropna()

The dropna() method removes rows or columns containing missing values.

### Remove Rows With Any Missing Value

```python
df.dropna()
```

### Remove Completely Empty Rows

```python
df.dropna(how="all")
```

### Remove Completely Empty Columns

```python
df.dropna(axis=1, how="all")
```

### Keep Rows With a Minimum Number of Valid Values

```python
df.dropna(thresh=1)
```

This keeps rows containing at least one non-missing value.

### Understanding axis

| Parameter | Description |
|-----------|-------------|
| axis=0 | Operates along rows for dropna() |
| axis=1 | Operates along columns for dropna() |

## 27. Filling Missing Values With fillna()

The fillna() method replaces missing values with specified values.

### Filling With a Constant

```python
df.fillna(0)
```

Replaces all missing values with zero.

### Filling Different Columns With Different Values

```python
df.fillna({
    0: 15,
    1: 25,
    2: 35
})
```

### Modifying the Original DataFrame

```python
df.fillna(0, inplace=True)
```

The original DataFrame is updated directly.

## 28. Forward Filling With ffill()

Forward filling replaces missing values with the most recent valid value.

```python
df.ffill()
```

The limit parameter restricts how many consecutive missing values are filled.

```python
df.ffill(limit=1)
```

Missing values without a preceding valid value remain missing.

## 29. Filling Missing Values With the Mean

Missing numerical values can be replaced with the mean of the available values.

```python
data = pd.Series([1, 0, np.nan, 5])

data.fillna(data.mean())
```

The mean is calculated using the non-missing values.

### Filling DataFrame Columns With Their Means

```python
df_filled = df.fillna(df.mean())
```

Each missing numerical value is replaced with the mean of its corresponding column.

A completely empty column remains missing because its mean cannot be calculated.

## 30. Missing Data and Machine Learning

Missing data management is an important part of data preprocessing.

Common strategies include:

- Removing incomplete observations
- Removing unnecessary columns
- Filling missing values with constants
- Forward filling
- Mean imputation

The appropriate strategy depends on the dataset and the meaning of the missing values.

Missing values should not automatically be replaced with zero because zero may represent a meaningful observation.

## Key Takeaways

- Pandas provides powerful data analysis and manipulation tools.
- Series represents one-dimensional labeled data.
- DataFrame represents two-dimensional tabular data.
- loc uses labels, while iloc uses integer positions.
- Boolean filtering selects rows according to conditions.
- sort_values() sorts data according to column values.
- sort_index() sorts index labels.
- reset_index() creates a new sequential index.
- Statistical methods summarize numerical data.
- value_counts() calculates frequency distributions.
- groupby() performs category-based analysis.
- apply() supports customized data transformations.
- Matplotlib enables data visualization.
- dropna() removes missing data.
- fillna() replaces missing values.
- ffill() propagates previous valid values.
- Data cleaning is essential for reliable data analysis and machine learning.
