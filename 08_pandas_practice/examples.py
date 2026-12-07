
import numpy as np
import pandas as pd


# 1. Student Grades and Pass/Fail Status

students = pd.DataFrame({
    "student": ["Ali", "Ayşe", "Mehmet", "Zeynep", "Can"],
    "score": [45, 88, 62, 30, 95]
})

students["status"] = np.where(
    students["score"] >= 50, "Pass", "Fail"
)

print("\n--- Student Grades ---")
print(students.sort_values(by="score", ascending=False))


# 2. Average Temperature by City

weather = pd.DataFrame({
    "city": ["Istanbul", "Ankara", "Istanbul",
             "Izmir", "Ankara", "Izmir"],
    "temperature": [18, 12, 20, 24, 14, 26]
})

print("\n--- Average Temperature by City ---")
print(weather.groupby("city")["temperature"].mean())


# 3. Top Three Bestselling Books

books = pd.DataFrame({
    "book": ["1984", "The Alchemist", "Dune",
             "Madonna in a Fur Coat", "Les Misérables"],
    "sales": [420, 310, 580, 490, 275]
})

print("\n--- Top Three Bestselling Books ---")
print(books.nlargest(3, "sales"))


# 4. Handling Missing Values

people = pd.DataFrame({
    "name": ["Ece", "Mert", "Selin", "Kaan", "Deniz"],
    "age": [22, None, 26, None, 30]
})

people["age"] = people["age"].fillna(
    people["age"].mean()
)

print("\n--- Handling Missing Values ---")
print(people)


# 5. School Grade Analysis

rng = np.random.default_rng(1)

n = 100

school = pd.DataFrame({
    "student_id": range(1, n + 1),
    "class": rng.choice(["9-A", "9-B", "10-A", "10-B"], n),
    "mathematics": rng.integers(20, 101, n),
    "physics": rng.integers(20, 101, n),
    "turkish": rng.integers(30, 101, n),
    "absence_days": rng.integers(0, 21, n)
})

subjects = ["mathematics", "physics", "turkish"]


# Calculate the average grade of each student

school["average"] = school[subjects].mean(axis=1).round(1)

print("\n--- School Dataset ---")
print(school.head())


# Calculate average grades by class

class_averages = school.groupby("class")[
    subjects + ["average"]
].mean()

print("\n--- Class Averages ---")
print(class_averages.round(1))


# Find the highest-performing class

print("\nTop Class:")
print(class_averages["average"].idxmax())


# Find the top five students

print("\n--- Top Five Students ---")
print(
    school.nlargest(5, "average")[
        ["student_id", "class", "average"]
    ]
)


# Calculate pass/fail status

school["status"] = np.where(
    school["average"] >= 50, "Pass", "Fail"
)

print("\n--- Pass/Fail Percentages ---")
print(
    school["status"]
    .value_counts(normalize=True)
    .mul(100)
    .round(1)
)


# Find the subject with the lowest average

print("\nLowest Average Subject:")
print(school[subjects].mean().idxmin())


# Calculate the correlation between absences and grades

print("\n--- Correlation Matrix ---")
print(school[["absence_days", "average"]].corr().round(2))


# Compare students based on absence days

school["high_absence"] = school["absence_days"] > 10

absence_averages = school.groupby(
    "high_absence"
)["average"].mean()

print("\n--- Average Grades by Absence Group ---")
print(absence_averages.round(1))

difference = absence_averages[True] - absence_averages[False]

print("\nAverage Difference:", round(difference, 1))
