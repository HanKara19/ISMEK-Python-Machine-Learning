# Import required libraries
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LinearRegression

# Get the directory of the current Python file
base_path = Path(__file__).resolve().parent

# Load the dataset
df = pd.read_csv(base_path / "insurance.csv")

# Convert categorical variables into numerical features
df = pd.get_dummies(
    df,
    columns=["sex", "smoker", "region"],
    drop_first=True,
    dtype=int
)

# Define independent variables
X = df.drop("charges", axis=1)

# Define the dependent variable
y = df["charges"]

# Create a linear regression model
model = LinearRegression()

# Train the regression model
model.fit(X, y)

# Predict insurance charges
y_pred = model.predict(X)

# Create an error analysis DataFrame
df_error = pd.DataFrame()

# Add actual values
df_error["actual"] = y

# Add predicted values
df_error["predicted"] = y_pred

# Calculate prediction errors
df_error["error"] = y - y_pred

# Calculate squared errors
df_error["squared_error"] = df_error["error"] ** 2

# Calculate absolute errors
df_error["abs_error"] = np.abs(df_error["error"])

# Calculate absolute percentage errors
df_error["percent_error"] = np.abs((y - y_pred) / y)

# Display the first 10 rows of the error analysis
print("Error Analysis:")
print(df_error.head(10))

# Calculate Mean Squared Error
mse = df_error["squared_error"].mean()

# Calculate Mean Absolute Error
mae = df_error["abs_error"].mean()

# Calculate Mean Absolute Percentage Error
mape = df_error["percent_error"].mean()

# Display the error metrics
print("\nError Metrics:")
print("MSE:", mse)
print("MAE:", mae)
print("MAPE:", mape)
print("MAPE (%):", mape * 100)