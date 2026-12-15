# import required libraries 

import pandas as pd 
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection    import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree

# Create the salary dataset
data = {
    "company": [
        "google", "google", "google", "google",
        "google", "google", "abc pharma", "abc pharma",
        "abc pharma", "abc pharma", "facebook", "facebook",
        "facebook", "facebook", "facebook", "facebook"
    ],
    "job": [
        "sales executive", "sales executive",
        "business manager", "business manager",
        "computer programmer", "computer programmer",
        "sales executive", "computer programmer",
        "business manager", "business manager",
        "sales executive", "sales executive",
        "business manager", "business manager",
        "computer programmer", "computer programmer"
    ],
    "degree": [
        "bachelors", "masters", "bachelors", "masters",
        "bachelors", "masters", "masters", "bachelors",
        "bachelors", "masters", "bachelors", "masters",
        "bachelors", "masters", "bachelors", "masters"
    ],
    "salary_more_then_100k": [
        0, 0, 1, 1, 0, 1, 0, 0,
        0, 1, 1, 1, 1, 1, 1, 1
    ]
}

# covert the dictinary into a dataframe

df = pd.DataFrame(data)

# display the dataset

print(df)

# define independent variables

X_f = df.drop(["salary_more_then_100k"], axis ="columns")

# Define the dependent variable

y = df["salary_more_then_100k"]

# Create label encoders for categorical features
le_company = LabelEncoder()
le_job = LabelEncoder()
le_degree = LabelEncoder()

# Encode categorical features
X_f["company_n"] = le_company.fit_transform(X_f["company"])
X_f["job_n"] = le_job.fit_transform(X_f["job"])
X_f["degree_n"] = le_degree.fit_transform(X_f["degree"])

# Display the encoded dataset
print(X_f)

# Remove the original categorical columns
X = X_f.drop(["company", "job", "degree"], axis="columns")

# Display the final features
print(X)

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.01
)

# Create a decision tree classifier
model = DecisionTreeClassifier()

# Train the decision tree model
model.fit(X_train, y_train)

# Predict salary classes
y_pred = model.predict(X_test)

# Display predicted and actual classes
print("Predicted:", y_pred)
print("Actual:", y_test.values)

# Visualize the trained decision tree
plt.figure(figsize=(12, 8))

plot_tree(
    model,
    feature_names=X.columns,
    class_names=["Low Salary", "High Salary"],
    filled=True,
    rounded=True
)

plt.show()