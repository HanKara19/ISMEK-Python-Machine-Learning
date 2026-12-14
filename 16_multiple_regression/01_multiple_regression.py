# Import required libraries
import pandas as pd
from pathlib import Path
from sklearn import linear_model

# Get the directory of the current Python file
base_path = Path(__file__).resolve().parent

# Load the dataset
df = pd.read_csv(base_path / "data.csv")

# Define independent variables
X = df[["Weight", "Volume"]]

# Define the dependent variable
y = df["CO2"]

# Create a multiple linear regression model
regr = linear_model.LinearRegression()

# Train the regression model
regr.fit(X, y)

# Create new input data for prediction
new_data = pd.DataFrame([[2300, 1300]], columns=["Weight", "Volume"])

# Predict CO2 emissions for the new vehicle
result = regr.predict(new_data)

# Display the predicted CO2 emissions
print("Predicted CO2 Emissions:", result)