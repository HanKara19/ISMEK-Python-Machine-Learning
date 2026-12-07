
# Seaborn and Advanced Data Visualization

## Overview

Seaborn is a Python data visualization library built
on top of Matplotlib.

It provides tools for creating statistical charts
and analyzing relationships between variables.

Seaborn integrates directly with Pandas DataFrames.

## Topics Covered

- Seaborn fundamentals
- Built-in datasets
- Histograms
- Scatter plots
- Bar plots
- Box plots
- Hue parameter
- Subplots
- Sales analysis
- Population analysis
- Normal distribution

## 1. Importing Libraries

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
```

## 2. Loading a Dataset

Seaborn provides built-in datasets for practicing
data analysis and visualization.

```python
penguins = sns.load_dataset("penguins")
print(penguins.head())
```

The Penguins dataset contains information such as:

- Species
- Sex
- Bill length
- Bill depth
- Flipper length
- Body mass

An internet connection may be required when loading
the dataset for the first time.

## 3. Histogram

A histogram displays the distribution of numerical data.

```python
sns.histplot(
    data=penguins,
    x="flipper_length_mm"
)

plt.show()
```

Histograms divide numerical values into intervals
called bins.

Each bar represents the frequency or density
of observations within an interval.

## 4. Hue Parameter

The hue parameter separates data into different
groups using colors.

```python
sns.histplot(
    data=penguins,
    x="flipper_length_mm",
    hue="sex"
)
```

This allows different categories to be compared
within the same visualization.

## 5. Scatter Plot

A scatter plot displays the relationship between
two numerical variables.

```python
sns.scatterplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    hue="species"
)
```

Each point represents an individual observation.

Different colors represent different penguin species.

## 6. Bar Plot

Bar plots compare numerical values across categories.

```python
sns.barplot(
    data=penguins,
    x="species",
    y="body_mass_g",
    hue="sex"
)
```

Seaborn calculates the mean of numerical values
for each category by default.

## 7. Grouping and Aggregation

```python
grouped = penguins.groupby(
    ["species", "sex"]
)["body_mass_g"].mean().reset_index()
```

- groupby(): Groups observations.
- mean(): Calculates average values.
- reset_index(): Converts index levels into columns.

Both species and sex must be retained when the plot
uses species as the x-axis and sex as hue.

## 8. Box Plot

A box plot summarizes the distribution of numerical data.

```python
sns.boxplot(
    data=penguins,
    x="species",
    y="body_mass_g"
)
```

A box plot displays:

- Median
- First quartile
- Third quartile
- Whiskers
- Potential outliers

## 9. Subplots

Subplots allow multiple graphs to be displayed
within a single figure.

```python
fig, axes = plt.subplots(2, 2)
```

This creates four plotting areas arranged in
two rows and two columns.

The axes are accessed using zero-based indexing.

| Position | Index |
| --- | --- |
| Top left | axes[0, 0] |
| Top right | axes[0, 1] |
| Bottom left | axes[1, 0] |
| Bottom right | axes[1, 1] |

Example:

```python
sns.histplot(
    data=penguins,
    x="bill_length_mm",
    ax=axes[0, 0]
)
```

The ax parameter determines where the graph is drawn.

## 10. plt.subplot()

The subplot() function provides another way
to create multiple plots.

```python
plt.subplot(2, 2, 1)
```

The parameters represent:

- Number of rows
- Number of columns
- Plot position

Unlike array indexing, plot positions start at 1.

## 11. Matplotlib Bar Charts

```python
plt.bar(
    ["A", "B", "C"],
    [35, 20, 45]
)
```

Bar charts are useful for comparing categories.

### Parameters

| Parameter | Description |
| --- | --- |
| color | Bar color |
| width | Bar width |
| edgecolor | Border color |
| linewidth | Border thickness |
| alpha | Opacity |

## 12. Histogram Logic

A histogram divides numerical data into intervals
and counts the observations within each interval.

Pandas can be used to create these intervals manually.

```python
bins = pd.cut(sales["sales"], bins=10)

counts = bins.value_counts().sort_index()
```

Matplotlib can create histograms directly:

```python
plt.hist(sales["sales"], bins=10)
plt.show()
```

### Histogram Parameters

| Parameter | Description |
| --- | --- |
| bins | Number of intervals |
| range | Lower and upper interval limits |
| density | Probability density instead of counts |
| color | Bar color |
| alpha | Opacity |

## 13. Normal Distribution

The normal distribution is a continuous probability
distribution with a bell-shaped curve.

```python
rng = np.random.default_rng(42)

data = rng.standard_normal(1000)

plt.hist(data, bins=30)
plt.show()
```

The standard normal distribution has:

- Mean: 0
- Standard deviation: 1

A random seed makes results reproducible.

## 14. Bar Chart vs Histogram

| Bar Chart | Histogram |
| --- | --- |
| Compares categories | Shows numerical distributions |
| Bars are usually separated | Bars are usually connected |
| Uses categorical values | Uses numerical intervals |
| plt.bar() | plt.hist() |

## 15. Practical Data Analysis

This lesson includes practical examples involving:

- Penguin species analysis
- Annual sales and expenses
- Sample city population comparison
- Regional sales analysis
- Random data distributions

## Libraries Used

- NumPy
- Pandas
- Matplotlib
- Seaborn

## Learning Outcomes

After completing this lesson, learners should be able to
create statistical visualizations, compare categories,
analyze numerical distributions, organize multiple plots,
and use visualization techniques for data analysis.
