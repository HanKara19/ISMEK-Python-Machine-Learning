# Import required libraries 
import pandas as pd 
from pathlib import Path 
from sklearn import linear_model
from sklearn.preprocessing import StandardScaller

# Get the directory of the current Python file
base_path = Path(__file__).resolve().parent

# Load the dataset
df = pd.read_csv(base_path / "data2.csv")

# Define the independet variables 
x = df[["Weight", "Volume"]]

#Define dependet variables
y = df["CO2"]

# Create a StandardScaler object
scaler = StandardScaler()

# fit the scaler and transform the independet variables
scaled_x = scaler.fit_transform(x)

# Create a multiple linear regression model
regr = linear_model.LinearRegression()

# Train the regression model using scaled data
regr.fit(scaled_X, y)

# Create new input data for prediction
new_data = pd.DataFrame([[2300, 1.3]], columns=["Weight", "Volume"])

# Transform the new input data using the fitted scaler
scaled_data = scaler.transform(new_data)

# Predict CO2 emissions using the scaled input data
result = regr.predict(scaled_data)

# Display the predicted CO2 emissions
print("Predicted CO2 Emissions:", result)