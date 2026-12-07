
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Default Plot Settings

plt.rcParams.update({
    "figure.figsize": (10, 6),
    "xtick.labelsize": 14,
    "ytick.labelsize": 14,
    "axes.labelsize": 16
})


# 1. Loading the Penguins Dataset

penguins = sns.load_dataset("penguins")

print("\n--- Penguins Dataset ---")
print(penguins.head())


# 2. Histogram Without Hue

male = penguins.loc[
    penguins["sex"] == "Male",
    "flipper_length_mm"
]

female = penguins.loc[
    penguins["sex"] == "Female",
    "flipper_length_mm"
]

plt.figure()

sns.histplot(data=female, label="Female", alpha=0.5)
sns.histplot(data=male, label="Male", alpha=0.5)

plt.title("Flipper Length Distribution")
plt.legend()
plt.show()


# 3. Histogram with Hue

plt.figure()

sns.histplot(
    data=penguins,
    x="flipper_length_mm",
    hue="sex",
    alpha=0.5
)

plt.title("Flipper Length by Sex")
plt.show()


# 4. Seaborn Scatter Plot

plt.figure()

sns.scatterplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    hue="species"
)

plt.title("Bill Length vs Bill Depth")
plt.show()


# 5. Seaborn Bar Plot

grouped = penguins.groupby(
    ["species", "sex"]
)["body_mass_g"].mean().reset_index()

print("\n--- Average Body Mass ---")
print(grouped)

plt.figure()

sns.barplot(
    data=grouped,
    x="species",
    y="body_mass_g",
    hue="sex"
)

plt.title("Average Body Mass by Species and Sex")
plt.ylabel("Body Mass (g)")
plt.show()


# 6. Multiple Plots with plt.subplots()

fig, axes = plt.subplots(2, 2, figsize=(12, 10))

sns.scatterplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    hue="species",
    ax=axes[0, 0]
)

axes[0, 0].set_title("Bill Length vs Bill Depth")

sns.boxplot(
    data=penguins,
    x="species",
    y="body_mass_g",
    ax=axes[0, 1]
)

axes[0, 1].set_title("Body Mass by Species")

sns.histplot(
    data=penguins,
    x="bill_length_mm",
    hue="species",
    ax=axes[1, 0]
)

axes[1, 0].set_title("Bill Length Distribution")

axes[1, 1].set_visible(False)

plt.tight_layout()
plt.show()


# 7. Multiple Plots with plt.subplot()

plt.figure(figsize=(14, 11))

plt.subplot(2, 2, 1)

sns.scatterplot(
    data=penguins,
    x="bill_length_mm",
    y="bill_depth_mm",
    hue="species"
)

plt.subplot(2, 2, 2)

sns.histplot(
    data=penguins,
    x="bill_depth_mm",
    hue="sex",
    alpha=0.3
)

plt.tight_layout()
plt.show()


# 8. Creating Synthetic Sales Data

rng = np.random.default_rng(42)

sales = pd.DataFrame({
    "year": np.arange(2010, 2021),
    "sales": rng.integers(100, 500, 11),
    "expenses": rng.integers(50, 400, 11)
})

sales["region"] = rng.choice(
    ["North", "South", "East", "West"],
    len(sales)
)

print("\n--- Sales Dataset ---")
print(sales)


# 9. Sales and Expenses Line Plot

plt.figure()

plt.plot(
    sales["year"],
    sales["sales"],
    label="Sales",
    color="blue",
    linestyle="-",
    marker="o",
    markerfacecolor="black"
)

plt.plot(
    sales["year"],
    sales["expenses"],
    label="Expenses",
    color="green",
    linestyle="--",
    marker="x"
)

plt.title("Annual Sales and Expenses")
plt.xlabel("Year")
plt.ylabel("TRY")

plt.legend()
plt.show()


# 10. Basic Matplotlib Bar Plot

categories = ["A", "B", "C", "D", "E"]
values = [35, 20, 45, 51, 10]

plt.figure()

plt.bar(
    categories,
    values,
    color="red",
    width=0.5,
    edgecolor="blue",
    linewidth=2
)

plt.title("Basic Bar Plot")
plt.show()


# 11. City Population Analysis

population = pd.DataFrame({
    "city": [
        "Ankara",
        "Istanbul",
        "Izmir",
        "Bursa",
        "Antalya"
    ],
    "population": [
        5503985,
        15029231,
        4367251,
        3056120,
        2444535
    ]
})

plt.figure()

plt.bar(
    population["city"],
    population["population"],
    color="skyblue",
    edgecolor="black"
)

plt.title("Population by City (Sample Data)")
plt.xlabel("City")
plt.ylabel("Population")

plt.ticklabel_format(style="plain", axis="y")
plt.show()


# 12. Total Sales by Region

regional_sales = sales.groupby("region")["sales"].sum()

print("\n--- Total Sales by Region ---")
print(regional_sales)

plt.figure()

plt.bar(
    regional_sales.index,
    regional_sales.values
)

plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.show()


# 13. Understanding Histogram Logic

bins = pd.cut(sales["sales"], bins=10)

counts = bins.value_counts().sort_index()

midpoints = [
    interval.mid for interval in counts.index
]

widths = [
    interval.length for interval in counts.index
]

plt.figure()

plt.bar(
    midpoints,
    counts.values,
    width=widths,
    color="red",
    alpha=0.7,
    edgecolor="black"
)

plt.title("Manual Histogram")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.show()


# 14. Matplotlib Histogram

plt.figure()

plt.hist(
    sales["sales"],
    bins=10,
    color="blue",
    alpha=0.5,
    label="Sales Frequency"
)

plt.title("Sales Distribution")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.legend()
plt.show()


# 15. Normal Distribution

normal_data = rng.standard_normal(1000)

plt.figure()

plt.hist(
    normal_data,
    bins=30,
    color="magenta"
)

plt.title("Standard Normal Distribution")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()


# 16. Histogram with a Custom Range

plt.figure()

plt.hist(
    normal_data,
    bins=30,
    range=(-3, 3),
    color="magenta"
)

plt.title("Normal Distribution: -3 to 3")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()
