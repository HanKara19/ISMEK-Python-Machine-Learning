# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier, plot_tree

# get the directory of the current python file 

base_path = Path(__file__).resolve().parent

# load training and testing dataset

train = pd.read_csv(base_path /"train.csv")
test = pd.read_csv(base_path /"test.csv")

# display the first five training records

print(train.head())

# Select relevant columns
cols = ["Survived", "Pclass", "Sex", "Age", "Fare"]

# Select training columns
X_f = train[cols].copy()

# Select testing columns
T_f = test[["Pclass", "Sex", "Age", "Fare"]].copy()

# Create label encoders
train_encoder = LabelEncoder()
test_encoder = LabelEncoder()

# Convert categorical gender values into numerical features
X_f["Sex_n"] = train_encoder.fit_transform(X_f["Sex"])
T_f["Sex_n"] = test_encoder.fit_transform(T_f["Sex"])

# Remove the original categorical column
X_test = T_f.drop(["Sex"], axis="columns")

# Define independent training variables
X_train = X_f.drop(["Survived", "Sex"], axis="columns")

# Define the dependent training variable
y_train = X_f["Survived"]

# Display rows containing missing values
print(X_train[X_train.isna().any(axis=1)])

# Calculate the average passenger age
average_age = X_train["Age"].mean()

# Display the average age
print("Average Age:", average_age)

# Fill missing values with 30
X_train.fillna(30, inplace=True)
X_test.fillna(30, inplace=True)

# Create a decision tree classifier
model = DecisionTreeClassifier()

# Train the decision tree model
model.fit(X_train, y_train)

# Predict passenger survival
predictions = model.predict(X_test)

# Display predictions
print(predictions)

# Create a submission DataFrame
output = pd.DataFrame({
    "PassengerId": test["PassengerId"],
    "Survived": predictions
})

# Display the first five predictions
print(output.head())

# Save predictions to a CSV file
output.to_csv(base_path / "submission.csv", index=False)

# Display confirmation message
print("Your submission was successfully saved!")

# Visualize the decision tree up to depth 3
plt.figure(figsize=(20, 10))

plot_tree(
    model,
    feature_names=X_train.columns,
    class_names=["Died", "Survived"],
    filled=True,
    rounded=True,
    max_depth=3
)

plt.title("Decision Tree Visualization")
plt.show()

# Visualize the complete decision tree
plt.figure(figsize=(40, 20))

plot_tree(
    model,
    feature_names=X_train.columns,
    class_names=["Died", "Survived"],
    filled=True,
    rounded=True
)

plt.title("Complete Decision Tree", fontsize=20)
plt.show()