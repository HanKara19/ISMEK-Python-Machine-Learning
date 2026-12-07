
# Pandas Practice and School Grade Analysis

## Overview

This lesson focuses on practical data analysis using Pandas
and NumPy. It includes data filtering, sorting, grouping,
missing values, and statistical analysis.

## Topics Covered

- Conditional operations
- Sorting data
- Grouping data
- Finding the largest values
- Handling missing values
- Calculating averages
- Correlation analysis
- School grade analysis

## 1. Conditional Operations

The np.where() function assigns values based on a condition.

```python
students["status"] = np.where(
    students["score"] >= 50, "Pass", "Fail"
)
```

Students with a score of 50 or higher pass.
Students with a score below 50 fail.

## 2. Sorting Data

The sort_values() method sorts a DataFrame by a column.

```python
students.sort_values(by="score", ascending=False)
```

- ascending=True: Smallest to largest
- ascending=False: Largest to smallest

## 3. Grouping Data

The groupby() method groups rows based on a column.

```python
weather.groupby("city")["temperature"].mean()
```

This example calculates the average temperature of each city.

Common aggregation methods:

| Method | Description |
| --- | --- |
| mean() | Calculates the average |
| sum() | Calculates the total |
| count() | Counts non-missing values |
| max() | Returns the maximum value |
| min() | Returns the minimum value |

## 4. Finding the Largest Values

The nlargest() method returns the rows containing
the largest values in a selected column.

```python
books.nlargest(3, "sales")
```

This example finds the three bestselling books.

## 5. Handling Missing Values

Missing values can be replaced using fillna().

```python
people["age"] = people["age"].fillna(
    people["age"].mean()
)
```

The mean() method ignores missing values by default.

Replacing missing values with the mean is called
mean imputation.

## 6. Calculating Row Averages

```python
school["average"] = school[subjects].mean(axis=1)
```

- axis=0: Calculates across rows for each column.
- axis=1: Calculates across columns for each row.

The round() method rounds numerical values.

## 7. Finding Minimum and Maximum Labels

```python
class_averages["average"].idxmax()
```

- idxmax(): Returns the label of the maximum value.
- idxmin(): Returns the label of the minimum value.

## 8. Calculating Percentages

```python
school["status"].value_counts(normalize=True).mul(100)
```

The value_counts() method counts unique values.

Using normalize=True returns proportions instead of counts.
Multiplying these proportions by 100 converts them
into percentages.

## 9. Correlation Analysis

The corr() method measures the linear relationship
between numerical variables by default.

```python
school[["absence_days", "average"]].corr()
```

| Correlation | Meaning |
| --- | --- |
| +1 | Perfect positive linear correlation |
| 0 | No linear correlation |
| -1 | Perfect negative linear correlation |

Correlation does not imply causation.

## 10. School Grade Analysis Project

A synthetic dataset of 100 students is created using NumPy.

The dataset contains:

- Student ID
- Class
- Mathematics grade
- Physics grade
- Turkish grade
- Absence days
- Average grade
- Pass/fail status

The project performs the following operations:

1. Calculates student averages.
2. Calculates class averages.
3. Identifies the highest-performing class.
4. Finds the top five students.
5. Calculates pass/fail percentages.
6. Identifies the lowest-performing subject.
7. Examines the correlation between absences and grades.
8. Compares students based on absence days.

The data is randomly generated and does not represent
real student performance.

## Libraries Used

- NumPy
- Pandas

## Learning Outcomes

After completing this lesson, learners should be able to
perform practical data analysis, handle missing values,
group datasets, calculate statistics, and interpret
basic relationships between numerical variables.
