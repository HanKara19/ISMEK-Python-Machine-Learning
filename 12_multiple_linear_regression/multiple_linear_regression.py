# STEP 1: Import Required Libraries
# Import libraries for data processing and machine learning.

import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
from sklearn import linear_model

# STEP 2: Create the Dataset
# Store house features and prices in a dictionary.

data =  {
    "area": [2600, 3000, 3200, 3600, 4000],
    "bedrooms": [3, 4, None, 3, 5],
    "age": [20, 15, 18, 30, 8],
    "price": [550000, 565000, 610000, 595000, 760000]
}

df = pd.DataFrame(data)
print(df)

# STEP 3: Calculate the median
# Calculate the median of the 'bedrooms' column to fill missing values.

print(df["bedrooms"].median())

# STEP 4: Round Down the Median
# Convert the median into a whole number using math.floor().

import math

median_bedrooms = math.floor(df["bedrooms"].median())
print(median_bedrooms)

# STEP 5: Detect missing values
# Check which bedroom values are missing in the dataset.

print(df["bedrooms"].isna())

# STEP 6: Fill missing values
# Replace missing bedroom values with the calculated median.

df["bedrooms"] = df["bedrooms"].fillna(median_bedrooms)
print(df)

# STEP 7 : Define the input and target variables
# Select house features as inputs and prices as the target 

x = df[["area", "bedrooms", "age"]].values
y = df["price"].values

# STEP 8: Create and train the model
# learn the relationship between house features and prices.

model = linear_model.LinearRegression()
model.fit(x ,y)

# STEP 9: Display model coefficients
# Display the learned coefficent for each input features.

print("Coefficient:", model.coef_)

# STEP 10: Display the intercept
# Display the constant value learned by the model

print("İntercept:", model.intercept_)

# STEP 11: prepare new house features
# Create new house data for price prediction

new_data = [
    [3000, 3, 40],
    [3000, 4, 40],
    [3000, 3, 60]
]

# STEP 12: Predict house prices
# Predict prices for new houses using the trained model

predictions = model.predict(new_data)
print(predictions)