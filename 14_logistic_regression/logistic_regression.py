# ==================================================
# STEP 1: Import Required Libraries
# Import libraries for data processing and numerical operations.
# ==================================================

import pandas as pd
import numpy as np


# ==================================================
# STEP 2: Set the Number of Samples and Random Seed
# Generate reproducible random data for 1000 customers.
# ==================================================

numberOfSamples = 1000

np.random.seed(42)


# ==================================================
# STEP 3: Generate Random Customer Data
# Generate random ages, incomes, and credit histories.
# ==================================================

ages = np.random.randint(25, 65, size=numberOfSamples)

incomes = np.random.randint(20000, 100000, size=numberOfSamples)

creditHistories = np.random.randint(0, 2, size=numberOfSamples)


# ==================================================
# STEP 4: Define Credit Approval Conditions
# Approve customers with sufficient income and positive credit history.
# ==================================================

approvals = (incomes > 50000) & (creditHistories == 1)


# ==================================================
# STEP 5: Create the DataFrame
# Combine customer features and approval results into a table.
# ==================================================

df = pd.DataFrame({
    "Age": ages,
    "Income": incomes,
    "CreditHistory": creditHistories,
    "Approved": approvals
})

print(df.head(10))


# ==================================================
# STEP 6: Define Input and Target Variables
# Select customer features as inputs and approval status as the target.
# ==================================================

X = df[["Age", "Income", "CreditHistory"]]
y = df["Approved"]


# ==================================================
# STEP 7: Split the Dataset
# Divide the dataset into training and testing sets.
# ==================================================

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(X_train.shape)
print(X_test.shape)
print(y_train.shape)
print(y_test.shape)


# ==================================================
# STEP 8: Scale the Features
# Standardize training and testing features.
# ==================================================

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(X_train_scaled)


# ==================================================
# STEP 9: Create and Train the Logistic Regression Model
# Train the classification model using scaled training data.
# ==================================================

from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X_train_scaled, y_train)


# ==================================================
# STEP 10: Make Predictions
# Predict credit approval using the scaled test data.
# ==================================================

y_pred = model.predict(X_test_scaled)

print(y_pred)


# ==================================================
# STEP 11: Calculate Model Accuracy
# Evaluate the overall prediction accuracy of the model.
# ==================================================

accuracy = model.score(X_test_scaled, y_test)

print("Accuracy:", accuracy)


# ==================================================
# STEP 12: Create the Confusion Matrix
# Compare actual and predicted classification results.
# ==================================================

from sklearn.metrics import confusion_matrix, classification_report

cm = confusion_matrix(y_test, y_pred)

print("Confusion Matrix:")
print(cm)


# ==================================================
# STEP 13: Generate the Classification Report
# Evaluate precision, recall, F1-score, and support.
# ==================================================

cr = classification_report(y_test, y_pred)

print("Classification Report:")
print(cr)